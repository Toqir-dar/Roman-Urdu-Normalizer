"""Run with python run.py sentiment_data.zip [results_dir]."""
import sys, json, hashlib, zipfile
from pathlib import Path
import numpy as np
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.pipeline import FeatureUnion
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import f1_score, confusion_matrix, classification_report
out=Path(sys.argv[2] if len(sys.argv)>2 else 'results')
out.mkdir(exist_ok=True,parents=True)
seed=42
labels=['pos','neu','neg']
arms=['raw','normalized']
z=zipfile.ZipFile(sys.argv[1])
print('SHA256',hashlib.sha256(Path(sys.argv[1]).read_bytes()).hexdigest())
def read(split):
    d=pd.read_csv(z.open('sentiment_data/csv/'+split+'.csv'),keep_default_na=False,encoding='utf-8-sig')
    assert d.hit_token_limit.dtype==bool and set(d.label)==set(labels)
    d['raw']=d.text
    d['normalized']=d.llm_normalized.mask(d.hit_token_limit,d.text)
    d['split']=split
    print(split,len(d),d.label.value_counts().to_dict(),'fallback',d.hit_token_limit.sum(),
          'blank inputs',[(d[a].str.strip()=='').sum().item() for a in arms])
    return d
train,dev=read('train'),read('dev')
grid=[(c,w) for c in (.1,.3,1.,3.,10.,30.) for w in (None,'balanced')]
def features():
    return FeatureUnion([('words',TfidfVectorizer(ngram_range=(1,2),min_df=2,sublinear_tf=True,token_pattern=r'(?u)\b\w+\b')),
                         ('chars',TfidfVectorizer(analyzer='char_wb',ngram_range=(3,5),min_df=2,sublinear_tf=True))])
def model(i):
    c,w=grid[i]
    return LogisticRegression(C=c,class_weight=w,random_state=seed,solver="lbfgs",max_iter=500,tol=1e-6)
scores=[]
mat={}
for a in arms:
    f=features()
    x=f.fit_transform(train[a])
    v=f.transform(dev[a])
    mat[a]=(f,x)
    scores.append([f1_score(dev.label,model(i).fit(x,train.label).predict(v),average='macro') for i in range(len(grid))])
tab=pd.DataFrame(grid,columns=['C','weight']).fillna('uniform')
tab[arms]=np.array(scores).T
tab['mean']=tab[arms].mean(axis=1)
best=int(tab['mean'].idxmax())
print(tab,'selected',best,flush=True)
tab.to_csv(out/'dev_grid.csv',index=False)
fits={a:model(best).fit(mat[a][1],train.label) for a in arms}
test=read('test')
data=pd.concat([train,dev,test],ignore_index=True)
assert data.id.is_unique
src=pd.DataFrame(json.loads(line) for line in z.open('sentiment_data/jsonl/social_sentiment_run2_llm.jsonl'))
for k in ['text','label','split','llm_normalized','hit_token_limit']:
    assert data.set_index('id')[k].sort_index().equals(src.set_index('id')[k].sort_index()),k
pred=test[['id','label','hit_token_limit']].copy()
rows=[]
for a in arms:
    pred[a]=fits[a].predict(mat[a][0].transform(test[a]))
    print(a,'features',mat[a][1].shape[1],'unique',data[a].nunique(),'test matches train',test[a].isin(train[a]).sum(),'test matches dev',test[a].isin(dev[a]).sum())
    cm=confusion_matrix(test.label,pred[a],labels=labels)
    pd.DataFrame(cm,index=labels,columns=labels).to_csv(out/(a+'_confusion.csv'),index_label='actual')
    print(cm)
    rep=classification_report(test.label,pred[a],labels=labels,output_dict=True)
    for k in labels+['macro avg']:
        rows.append(dict(input=a,category=k,**rep[k],accuracy=rep['accuracy'] if k=='macro avg' else None))
pred.to_csv(out/'predictions.csv',index=False)
metrics=pd.DataFrame(rows)
print(metrics)
metrics.to_csv(out/'metrics.csv',index=False)
print(pd.crosstab(pred.raw==pred.label,pred.normalized==pred.label))
# Joint counts of (truth, raw prediction, normalized prediction).
# Sampling these 27 cells is equivalent to resampling test rows in pairs.
y,r,n=[pd.Categorical(x,categories=labels).codes for x in [pred.label,pred.raw,pred.normalized]]
counts=np.bincount(9*y+3*r+n,minlength=27)
def macro(m):
    return (2*m.diagonal(axis1=-2,axis2=-1)/(m.sum(-1)+m.sum(-2))).mean(-1)
def delta(b):
    t=b.reshape(-1,3,3,3)
    return macro(t.sum(2))-macro(t.sum(3))
observed=delta(counts)[0]
assert np.isclose(observed,rows[-1]['f1-score']-rows[3]['f1-score'])
rng=np.random.default_rng(seed)
boot=delta(rng.multinomial(len(y),counts/len(y),50000))
lo,hi=np.quantile(boot,[.025,.975])
# Under exchangeability, randomly swap the two predictions per row.
s=rng.binomial(counts,.5,size=(100000,27))
null=delta(counts-s+s.reshape(-1,3,3,3).transpose(0,1,3,2).reshape(-1,27))
p=(1+int((abs(null)>=abs(observed)-1e-12).sum()))/(1+len(null))
stats=dict(delta=observed,lower95=lo,upper95=hi,paired_randomization_p=p,bootstrap_samples=len(boot),swaps_samples=len(null),seed=seed)
print(stats)
(out/'inference.json').write_text(json.dumps(stats,indent=2))
