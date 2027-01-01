"""Independent check from row-level predictions, including a direct bootstrap."""
import pandas as pd,numpy as np,json
from pathlib import Path
p=Path('results')
d=pd.read_csv(p/'predictions.csv')
assert len(d)==d.id.nunique()==2112
s=json.loads((p/'inference.json').read_text())
m=pd.read_csv(p/'metrics.csv')
def score(a,idx):
    f=[]
    for label in ['pos','neu','neg']:
        y=(d.label==label).to_numpy()[idx]
        x=(d[a]==label).to_numpy()[idx]
        tp=(x&y).sum(-1)
        f.append(2*tp/(x.sum(-1)+y.sum(-1)))
        if idx.ndim==1:
            r=m[(m.input==a)&(m.category==label)].iloc[0]
            assert np.allclose([tp/x.sum(),tp/y.sum(),f[-1]],[r.precision,r.recall,r['f1-score']])
    return np.mean(f,axis=0)
def diff(i):
    return score('normalized',i)-score('raw',i)
assert np.isclose(diff(np.arange(len(d))),s['delta'])
rng=np.random.default_rng(123)
ci=np.quantile(np.concatenate([diff(rng.integers(len(d),size=(100,len(d)))) for _ in range(200)]),[.025,.975])
print('Independent interval',ci)
assert np.allclose(ci,[s['lower95'],s['upper95']],atol=.002)
