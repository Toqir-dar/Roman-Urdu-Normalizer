"""Post hoc sensitivity only, using frozen test predictions."""
import zipfile,sys,pandas as pd
from sklearn.metrics import f1_score
z=zipfile.ZipFile(sys.argv[1])
def inputs(s):
    d=pd.read_csv(z.open('sentiment_data/csv/'+s+'.csv'),keep_default_na=False,index_col='id')
    return d.llm_normalized.mask(d.hit_token_limit,d.text)
p=pd.read_csv('results/predictions.csv',index_col='id')
keep=~inputs('test').isin(pd.concat([inputs('train'),inputs('dev')]))
q=p.loc[keep]
print(len(q),[f1_score(q.label,q[a],average='macro') for a in ['raw','normalized']])
