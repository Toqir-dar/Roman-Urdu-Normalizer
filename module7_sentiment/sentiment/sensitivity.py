"""Check exact matches against supplied normalizer data and downstream splits."""
from common import *
d=data('test')
keep=np.ones(len(d),bool)
flags=d[['id','hit_token_limit']].copy()
# Reuse the original normalizer overlap audit flags, without its unrelated training corpus.
saved=pd.read_csv(out/'exclusions.csv')
assert d.id.equals(saved.id)
for key in ['normalize_dev','normalize_dev_full','normalize_train']:
    flags[key]=saved[key]
for a in arms:
    flags[a+'_overlap']=d[a].isin(pd.concat([data('train')[a],data('dev')[a]]))
print(flags.iloc[:,1:].sum())
flags['exclude']=flags.iloc[:,1:].any(axis=1)
print('Union of exclusions',sum(flags.exclude))
flags.to_csv(out/'exclusions.csv',index=False)
if '--audit-only' in sys.argv:sys.exit(0)
from itertools import combinations
test=pd.read_csv(out/'predictions.csv')
assert d.id.equals(test.id)
q=test.loc[~flags.exclude].reset_index(drop=True)
def code(x):return pd.Categorical(x,categories=labels).codes
y=code(q.label)
pred={a:code(q['NB-SVM_'+a]) for a in arms}
def f(y,z):
    return np.mean([2*((y==i)&(z==i)).sum(-1)/((y==i).sum(-1)+(z==i).sum(-1)) for i in range(3)],axis=0)
rng=np.random.default_rng(seed)
samples=[]
for _ in range(500):
    ix=rng.integers(len(y),size=(100,len(y)))
    samples.append([f(y[ix],pred[a][ix]) for a in arms])
bs=np.concatenate(samples,axis=1)
rows=[]
for i,a in enumerate(arms):rows.append([a,len(y),f(y,pred[a]),*np.quantile(bs[i],[.025,.975])])
for i,j in combinations(range(3),2):
    rows.append([arms[j]+' minus '+arms[i],len(y),rows[j][2]-rows[i][2],*np.quantile(bs[j]-bs[i],[.025,.975])])
tab=pd.DataFrame(rows,columns=['metric','n','estimate','lower','upper'])
print(tab)
tab.to_csv(out/'strict_sensitivity.csv',index=False)
