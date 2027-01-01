"""Analyze frozen predictions. All scores in the CSVs are fractions."""
from common import *
from sklearn.metrics import classification_report,confusion_matrix
from itertools import combinations
train,dev,test=[data(s) for s in ('train','dev','test')]
spec=json.loads((out/'selected.json').read_text())
primary=spec['primary']
models=list(spec['candidates'])+['bilstm','mbert','xlmr']
def code(series):
    c=pd.Categorical(series,categories=labels).codes
    assert min(c)>=0
    return c
y=code(test.label)
n=len(y)
assert n==2112 and test.id.nunique()==n
wide=test[['id','label','hit_token_limit']].copy()
clean=np.ones(n,dtype=bool)
audit=[]
for a in arms:
    overlap=test[a].isin(pd.concat([train[a],dev[a]])).values
    clean &= ~overlap
    wide['overlap_'+a]=overlap
    audit.append(dict(input=a,train_matches=sum(test[a].isin(train[a])),dev_matches=sum(test[a].isin(dev[a])),any_matches=sum(overlap),test_raw_changed=sum(test[a]!=test.raw)))
pd.DataFrame(audit).to_csv(out/'overlap.csv',index=False)
wide['keep_sensitivity']=clean
def macro(m):
    return (2*m.diagonal(axis1=-2,axis2=-1)/(m.sum(-1)+m.sum(-2))).mean(-1)
def difference(t):
    t=t.reshape(-1,3,3,3)
    return macro(t.sum(2))-macro(t.sum(3))
def adjust(p):
    order=np.argsort(p)
    result=np.empty(len(p))
    result[order]=np.minimum(1,np.maximum.accumulate(p[order]*np.arange(len(p),0,-1)))
    return result
metrics=[];pairs=[];perclass=[];matrices=[]
for model in models:
    print('Analyzing',model,flush=True)
    for a in arms:
        p=pd.read_csv(out/f'{model}_{a}.csv')
        assert p[['id','label']].equals(test[['id','label']])
        pred=code(p.prediction)
        wide[f'{model}_{a}']=p.prediction
        cm=confusion_matrix(y,pred,labels=range(3))
        rep=classification_report(y,pred,labels=range(3),target_names=labels,output_dict=True)
        rng=np.random.default_rng(seed)
        samples=rng.multinomial(n,cm.flatten()/n,size=50000).reshape(-1,3,3)
        lo,hi=np.quantile(macro(samples),[.025,.975])
        r=rep['macro avg']
        metrics.append(dict(model=model,input=a,macro_f1=r['f1-score'],lower=lo,upper=hi,accuracy=rep['accuracy'],precision=r['precision'],recall=r['recall'],correct=np.trace(cm),clean_n=sum(clean),clean_f1=f1_score(y[clean],pred[clean],average='macro')))
        for k,l in enumerate(labels):
            perclass.append(dict(model=model,input=a,label=l,**rep[l]))
            matrices.append(dict(model=model,input=a,actual=l,**dict(zip(labels,cm[k]))))
    for a,b in combinations(arms,2):
        u,v=[code(wide[f'{model}_{k}']) for k in [a,b]]
        counts=np.bincount(9*y+3*u+v,minlength=27)
        diff=difference(counts)[0]
        assert np.isclose(diff,f1_score(y,v,average='macro')-f1_score(y,u,average='macro'))
        rng=np.random.default_rng(seed)
        boot=difference(rng.multinomial(n,counts/n,size=50000))
        lo,hi=np.quantile(boot,[.025,.975])
        swaps=rng.binomial(counts,.5,size=(100000,27))
        null=difference(counts-swaps+swaps.reshape(-1,3,3,3).transpose(0,1,3,2).reshape(-1,27))
        p=(1+(abs(null)>=abs(diff)-1e-12).sum())/(1+len(null))
        pairs.append(dict(model=model,A=a,B=b,delta=diff,lower=lo,upper=hi,bootstrap_B_higher=np.mean(boot>0),permutation_p=p,both_correct=sum((y==u)&(y==v)),B_only=sum((y!=u)&(y==v)),A_only=sum((y==u)&(y!=v)),both_wrong=sum((y!=u)&(y!=v))))
tab=pd.DataFrame(pairs)
tab['holm30']=adjust(tab.permutation_p.values)
sel=tab.model==primary
tab.loc[sel,'primary_holm3']=adjust(tab.loc[sel,'permutation_p'].values)
for key,f in [('predictions',wide),('scores',pd.DataFrame(metrics)),('per_class',pd.DataFrame(perclass)),('confusion',pd.DataFrame(matrices)),('paired',tab)]:
    f.to_csv(out/(key+'.csv'),index=False)
res=dict(primary=primary,seed=seed,bootstrap_draws=50000,randomizations=100000,rows=n,
    scores=[s for s in metrics if s['model']==primary],contrasts=tab[sel].to_dict('records'))
(out/'summary.json').write_text(json.dumps(res,indent=2,default=lambda v:v.item()))
print((out/'summary.json').read_text())
