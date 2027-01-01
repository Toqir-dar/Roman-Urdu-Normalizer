from common import *
import torch, re,copy,time
from torch import nn
from collections import Counter
from torch.nn.utils.rnn import pad_sequence,pack_padded_sequence,pad_packed_sequence
torch.set_num_threads(2)
train,dev=data('train'),data('dev')
def tokens(s):
    return re.findall(r"\w+|[^\w\s]",s.lower())[:64] or ['<unk>']
def encode(d,a,v):
    return [torch.tensor([v.get(t,1) for t in tokens(s)]) for s in d[a]]
def batches(x,shuffle=False):
    order=np.argsort([len(r) for r in x],kind='stable')
    groups=[order[i:i+128] for i in range(0,len(x),128)]
    if shuffle: np.random.shuffle(groups)
    for ix in groups:
        yield ix,pad_sequence([x[i] for i in ix],batch_first=True)
class BiLSTM(nn.Module):
    def __init__(self,n):
        super().__init__()
        self.emb=nn.Embedding(n,96,padding_idx=0)
        self.drop=nn.Dropout(.3)
        self.rnn=nn.LSTM(96,64,batch_first=True,bidirectional=True)
        self.head=nn.Linear(256,3)
    def forward(self,x):
        mask=x.ne(0).unsqueeze(-1)
        ln=mask.sum(1).flatten()
        seq=pack_padded_sequence(self.drop(self.emb(x)),ln,batch_first=True,enforce_sorted=False)
        h,_=pad_packed_sequence(self.rnn(seq)[0],batch_first=True)
        pooled=torch.cat((h.sum(1)/ln[:,None],h.masked_fill(~mask,-1e8).amax(1)),1)
        return self.head(self.drop(pooled))
@torch.no_grad()
def predict(net,x):
    net.eval()
    preds=np.zeros(len(x),int)
    for ix,b in batches(x): preds[ix]=net(b).argmax(1).numpy()
    return np.array(labels)[preds]
y=torch.tensor([labels.index(s) for s in train.label])
loss=nn.CrossEntropyLoss(weight=len(y)/(3*torch.bincount(y).float()))
epochs=10
states={}
scores=[]
for a in arms:
    torch.manual_seed(seed)
    np.random.seed(seed)
    counts=Counter(t for s in train[a] for t in tokens(s))
    v={t:i+2 for i,(t,n) in enumerate(counts.most_common()) if n>=2}
    print(a,len(v),flush=True)
    net=BiLSTM(len(v)+2)
    opt=torch.optim.AdamW(net.parameters(),lr=.003)
    tr,dv=encode(train,a,v),encode(dev,a,v)
    saved=[]
    sc=[]
    for e in range(epochs):
        t=time.time()
        net.train()
        for ix,x in batches(tr,True):
            opt.zero_grad()
            l=loss(net(x),y[ix])
            l.backward()
            nn.utils.clip_grad_norm_(net.parameters(),1.)
            opt.step()
        saved.append(copy.deepcopy(net.state_dict()))
        sc.append(f1_score(dev.label,predict(net,dv),average='macro'))
        print(a,e+1,sc[-1],time.time()-t,flush=True)
    states[a]=(v,net,saved)
    scores.append(sc)
b=choose('bilstm',{'epoch':range(1,epochs+1)},scores)
test=data('test')
preds={}
for a,(v,net,saved) in states.items():
    net.load_state_dict(saved[b])
    preds[a]=predict(net,encode(test,a,v))
save('bilstm',test,preds)
