"""Verify the published tables directly from paired predictions."""
import pandas as pd,numpy as np
from pathlib import Path
r=Path('tables')
def read(name):return pd.read_csv(r/(name+'.csv'))
d=read('paired_predictions')
m=read('model_scores')
classes=read('per_class')
pairs=read('paired_tests')
assert len(m)==10 and len(pairs)==25 and len(classes)==30
assert d.id.nunique()==len(d)==2112 and d.normalized_overlap.sum()==13
y=d.label.values
for row in m.itertuples():
    x=d[row.model+'_'+row.input].values
    assert (x==y).sum()==row.correct and np.isclose((x==y).mean(),row.accuracy)
    t=classes[(classes.model==row.model)&(classes.input==row.input)]
    for _,s in t.iterrows():
        a=x==s.label
        b=y==s.label
        n=(a&b).sum()
        assert np.allclose([n/a.sum(),n/b.sum(),2*n/(a.sum()+b.sum()),b.sum()],[s.precision,s.recall,s['f1-score'],s.support])
    assert np.allclose(t[['precision','recall','f1-score']].mean(),[row.macro_precision,row.macro_recall,row.macro_f1])
p=pairs.sort_values('p')
assert np.allclose(p.holm25,np.clip((p.p*np.arange(25,0,-1)).cummax(),0,1))
# Independent multinomial bootstrap in a different implementation and seed.
rng=np.random.default_rng(117)
for t in pairs.itertuples():
    x=d[t.A].values
    z=d[t.B].values
    triples,counts=np.unique(np.stack((y,x,z),axis=1).astype('U3'),axis=0,return_counts=True)
    weights=rng.multinomial(len(y),counts/len(y),20000)
    def macro(i,w):
        vals=[]
        for lab in ['pos','neg','neu']:
            a=triples[:,0]==lab
            b=triples[:,i]==lab
            vals.append(2*w[...,a&b].sum(-1)/(w[...,a].sum(-1)+w[...,b].sum(-1)))
        return np.mean(vals,axis=0)
    assert np.isclose(macro(2,counts)-macro(1,counts),t.delta_B_minus_A)
    ci=np.quantile(macro(2,weights)-macro(1,weights),[.025,.975])
    assert np.allclose(ci,[t.lower95,t.upper95],atol=.002)
print('Passed: 10 overall scores, 30 class rows, 25 differences, Holm correction and 25 independent interval checks.')
