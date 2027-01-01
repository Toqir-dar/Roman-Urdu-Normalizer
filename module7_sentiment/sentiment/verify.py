"""Independent verification using saved predictions. No fitting or remote access."""
from common import *
d=pd.read_csv(out/'predictions.csv')
test=data('test')
assert d[['id','label']].equals(test[['id','label']]) and len(d)==2112
score=pd.read_csv(out/'scores.csv')
paired=pd.read_csv(out/'paired.csv')
assert len(score)==30 and len(paired)==30
y=d.label.values
spec=json.loads((out/'selected.json').read_text())
grid=pd.read_csv(out/'dev_search.csv')
assert np.allclose(grid[arms].mean(axis=1),grid.mean_dev)
assert grid.loc[grid.mean_dev.idxmax(),'family']==spec['primary']
for row in score.itertuples():
    p=d[row.model+'_'+row.input].values
    assert np.isclose(f1_score(y,p,average='macro'),row.macro_f1)
    assert sum(y==p)==row.correct
    assert np.isclose(np.mean(y==p),row.accuracy)
    keep=d.keep_sensitivity
    assert np.isclose(f1_score(y[keep],p[keep],average='macro'),row.clean_f1)
for r in paired.itertuples():
    a,b=(d[r.model+'_'+k].values for k in (r.A,r.B))
    assert np.isclose(r.delta,f1_score(y,b,average='macro')-f1_score(y,a,average='macro'))
    assert sum((y==a)&(y!=b))==r.A_only and sum((y!=a)&(y==b))==r.B_only
for sub,col in [(paired,'holm30'),(paired.loc[paired.model==spec['primary']],'primary_holm3')]:
    t=sub.sort_values('permutation_p')
    assert np.allclose(t[col],np.minimum(1,(t.permutation_p*np.arange(len(t),0,-1)).cummax()))
print('All 30 scores, contrasts, correctness counts, adjustments and overlap sensitivity results verified.')
# Direct row bootstrap of the primary analysis, with an independent seed.
z=np.array([pd.Categorical(d[spec['primary']+'_'+a],categories=labels).codes for a in arms])
truth=pd.Categorical(y,categories=labels).codes
rng=np.random.default_rng(117)
samples=[]
for _ in range(200):
    idx=rng.integers(0,len(y),size=(100,len(y)))
    obs=truth[idx]
    vals=[]
    for pred in z:
        guess=pred[idx]
        vals.append(np.mean([2*((obs==k)&(guess==k)).sum(1)/((obs==k).sum(1)+(guess==k).sum(1)) for k in range(3)],axis=0))
    samples.append(np.array(vals))
f=np.concatenate(samples,axis=1)
for a,x in zip(arms,f):
    s=score[(score.model==spec['primary'])&(score.input==a)].iloc[0]
    ci=np.quantile(x,[.025,.975])
    assert np.allclose(ci,[s.lower,s.upper],atol=.002)
    print(a,ci)
for r in paired[paired.model==spec['primary']].itertuples():
    ci=np.quantile(f[arms.index(r.B)]-f[arms.index(r.A)],[.025,.975])
    assert np.allclose(ci,[r.lower,r.upper],atol=.002)
    print(r.B,'minus',r.A,ci)
