"""Frozen multilingual representations with a regularized softmax classifier."""
from common import *
import torch,time,os
from tokenizers import Tokenizer
from transformers import AutoModel
from sklearn.preprocessing import StandardScaler,Normalizer
from sklearn.linear_model import LogisticRegression
name=sys.argv[2]
root=Path(sys.argv[3])
sha={'mbert':'876f584f15ebf14887dec17539c114bb99a032e96b9e72507a51c41e205337fc','xlmr':'6fd4797bc397c3b8b55d6bb5740366b57e6a3ce91c04c77f22aafc0c128e6feb'}
with open(root/'model.safetensors','rb') as f: assert hashlib.file_digest(f,'sha256').hexdigest()==sha[name]
torch.manual_seed(seed)
torch.set_num_threads(int(os.environ.get('ENC_THREADS',4)))
tok=Tokenizer.from_file(str(root/'tokenizer.json'))
net,info=AutoModel.from_pretrained(root,add_pooling_layer=False,local_files_only=True,output_loading_info=True,attn_implementation='sdpa')
print(info)
assert not info['missing_keys'] and not info['mismatched_keys']
net.eval().requires_grad_(False)
pad=net.config.pad_token_id
limit=128
@torch.no_grad()
def features(d,a):
    t=time.time()
    enc=[e.ids for e in tok.encode_batch(d[a].tolist())]
    print(name,d.shape[0],a,'truncated',sum(len(s)>limit for s in enc),'total tokens',sum(min(len(s),limit) for s in enc),flush=True)
    enc=[s[:limit-1]+[s[-1]] if len(s)>limit else s for s in enc]
    idx=np.argsort([len(s) for s in enc],kind='stable')
    out=np.empty((len(d),768),dtype=np.float32)
    with torch.autocast('cpu',dtype=torch.bfloat16):
        i=0
        tick=0
        while i<len(idx):
            step=min(384,max(8,3072//len(enc[idx[i]])))
            ix=idx[i:i+step]
            width=len(enc[ix[-1]])
            x=torch.tensor([enc[j]+[pad]*(width-len(enc[j])) for j in ix])
            mask=x.ne(pad)
            h=net(input_ids=x,attention_mask=mask.long(),output_hidden_states=True).hidden_states
            pooled=(sum(h[-4:]).float()*mask.unsqueeze(-1)).sum(1)/(4*mask.sum(1,keepdim=True))
            out[ix]=pooled.numpy()
            del h
            i+=len(ix)
            if i>=tick or i==len(idx):
                print(a,i,width,round(time.time()-t,2),flush=True)
                tick=i+2000
    assert np.isfinite(out).all()
    return out
train,dev=data('train'),data('dev')
grid=[(c,w) for c in (.1,.3,1.,3.,10.,30.) for w in (None,'balanced')]
def model(i):
    c,w=grid[i]
    return LogisticRegression(C=c,class_weight=w,random_state=seed,solver='lbfgs',max_iter=500,tol=1e-6)
def norm(x):
    return Normalizer().fit_transform(x).astype('float64')
store={}
scores=[]
for a in arms:
    scaler=StandardScaler()
    x=norm(scaler.fit_transform(features(train,a)))
    v=norm(scaler.transform(features(dev,a)))
    store[a]=(x,scaler)
    scores.append([f1_score(dev.label,model(i).fit(x,train.label).predict(v),average='macro') for i in range(len(grid))])
    print(a,scores[-1],flush=True)
b=choose(name,pd.DataFrame(grid,columns=['C','weight']).fillna('uniform'),scores)
fits={a:model(b).fit(store[a][0],train.label) for a in arms}
test=data('test')
save(name,test,{a:fits[a].predict(norm(store[a][1].transform(features(test,a)))) for a in arms})
