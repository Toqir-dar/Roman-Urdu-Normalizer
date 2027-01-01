from common import *
from itertools import combinations
from sklearn.metrics import classification_report,confusion_matrix
import json
out=Path('tables')
out.mkdir(exist_ok=True)
test=data('test')
train,dev=data('train'),data('dev')
keys=['svm/results','lr','bilstm','mbert','xlmr']
names=['Linear SVM','Logistic Regression','BiLSTM','mBERT','XLM-RoBERTa']
def code(x):return pd.Categorical(x,categories=labels).codes
y=code(test.label)
keep=~test.normalized.isin(pd.concat([train.normalized,dev.normalized]))
assert keep.sum()==2099
wide=test[['id','label','hit_token_limit']].copy()
wide['normalized_overlap']=~keep
scores=[];classes=[];matrices=[];best=[];pairs=[]
for path,m in zip(keys,names):
    p=pd.read_csv(Path(path)/'predictions.csv')
    assert p[['id','label','hit_token_limit']].equals(test[['id','label','hit_token_limit']])
    g=pd.read_csv(Path(path)/'dev_grid.csv')
    assert np.allclose(g['mean'],g[arms].mean(axis=1))
    chosen=g.loc[g['mean'].idxmax()]
    best.append(dict(model=m,**chosen.to_dict()))
    for a in arms:
        assert set(p[a])==set(labels)
        wide[m+'_'+a]=p[a]
        r=classification_report(test.label,p[a],labels=labels,output_dict=True)
        scores.append(dict(model=m,input=a,dev_f1=chosen[a],accuracy=r['accuracy'],correct=int((test.label==p[a]).sum()),macro_precision=r['macro avg']['precision'],macro_recall=r['macro avg']['recall'],macro_f1=r['macro avg']['f1-score'],sensitivity_f1=f1_score(test.label[keep],p[a][keep],average='macro')))
        for lab,row in zip(labels,confusion_matrix(test.label,p[a],labels=labels)):
            classes.append(dict(model=m,input=a,label=lab,**r[lab]))
            matrices.append(dict(model=m,input=a,actual=lab,**dict(zip(labels,row))))
for fname,rows in [('model_scores',scores),('per_class',classes),('confusion',matrices),('dev_selection',best)]:
    pd.DataFrame(rows).to_csv(out/(fname+'.csv'),index=False)
wide.to_csv(out/'paired_predictions.csv',index=False)
def macro(m):
    return (2*m.diagonal(axis1=-2,axis2=-1)/(m.sum(-1)+m.sum(-2))).mean(-1)
def delta(b):
    t=b.reshape(-1,3,3,3)
    return macro(t.sum(2))-macro(t.sum(3))
def compare(group,a,b):
    u,v=code(wide[a]),code(wide[b])
    counts=np.bincount(9*y+3*u+v,minlength=27)
    obs=delta(counts)[0]
    assert np.isclose(obs,f1_score(y,v,average='macro')-f1_score(y,u,average='macro'))
    rng=np.random.default_rng(seed)
    boot=delta(rng.multinomial(len(y),counts/len(y),50000))
    lo,hi=np.quantile(boot,[.025,.975])
    s=rng.binomial(counts,.5,size=(100000,27))
    null=delta(counts-s+s.reshape(-1,3,3,3).transpose(0,1,3,2).reshape(-1,27))
    p=(1+int((abs(null)>=abs(obs)-1e-12).sum()))/(1+len(null))
    pairs.append(dict(group=group,A=a,B=b,delta_B_minus_A=obs,lower95=lo,upper95=hi,p=p,A_only_correct=sum((y==u)&(y!=v)),B_only_correct=sum((y!=u)&(y==v)),both_correct=sum((y==u)&(y==v)),both_wrong=sum((y!=u)&(y!=v))))
for m in names: compare('normalization',m+'_raw',m+'_normalized')
for a in arms:
    for m,n in combinations(names,2):compare(a,m+'_'+a,n+'_'+a)
df=pd.DataFrame(pairs)
order=np.argsort(df.p.to_numpy())
df.loc[order,'holm25']=np.minimum(1,np.maximum.accumulate(df.p.values[order]*np.arange(25,0,-1)))
df['significant_05']=df.holm25<.05
df.to_csv(out/'paired_tests.csv',index=False)
old=json.loads(Path('svm/results/inference.json').read_text())
assert np.allclose(df.iloc[0][['delta_B_minus_A','lower95','upper95','p']].astype(float),[old[k] for k in ['delta','lower95','upper95','paired_randomization_p']])
print(pd.DataFrame(scores).to_string(index=False))
print(df.to_string(index=False))
