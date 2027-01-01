"""Dev-only tuning, shared across raw, rules and run2. Execute from project root."""
from common import *
from sklearn.pipeline import FeatureUnion
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.svm import LinearSVC
from sklearn.linear_model import LogisticRegression
from sklearn.naive_bayes import ComplementNB
from sklearn.multiclass import OneVsRestClassifier
from sklearn.preprocessing import normalize
from scipy.special import softmax
import joblib
from threadpoolctl import threadpool_limits
from itertools import product
import time

# The same feature recipe is fitted independently in each input condition.
def features(recipe):
    def vec(mode,rng,idf=True,binary=False,symbols=False):
        return TfidfVectorizer(analyzer=mode,ngram_range=rng,min_df=2,
            sublinear_tf=True,use_idf=idf,binary=binary,
            token_pattern=(r'(?u)\w+|[^\w\s]' if symbols else r'(?u)\b\w+\b') if mode=='word' else None)
    word=vec('word',(1,2))
    wb=vec('char_wb',(3,5))
    if recipe=='classic': return FeatureUnion([('word',word),('wb',wb)])
    if recipe=='word': return word
    if recipe=='char': return vec('char',(2,5))
    if recipe=='binary':
        return FeatureUnion([('word',vec('word',(1,2),False,True,True)),
                             ('char',vec('char',(2,5),False,True))])
    if recipe=='rich':
        return FeatureUnion([('word',vec('word',(1,3),symbols=True)),('char',vec('char',(2,6))),('wb',wb)])
    raise ValueError(recipe)
def margins(cfg,x,y,v):
    recipe,kind,c=cfg
    if kind=='NB-SVM':
        scores=[]
        for k in sorted(labels):
            z=y==k
            def cond(mask):
                t=1+np.asarray(x[mask].sum(axis=0)).ravel()
                return t/t.sum()
            ratio=np.log(cond(z)/cond(~z))
            def transform(u):return normalize(u.multiply(ratio).tocsr())
            clf=LinearSVC(C=c,class_weight='balanced',dual=True,random_state=seed,max_iter=3000)
            scores.append(clf.fit(transform(x),z).decision_function(transform(v)))
        return np.column_stack(scores)
    if kind=='SVM':
        clf=LinearSVC(C=c,class_weight='balanced',dual=True,random_state=seed,max_iter=3000)
    if kind=='LR':
        clf=OneVsRestClassifier(LogisticRegression(C=c,class_weight='balanced',random_state=seed,
            solver='liblinear',dual=True,max_iter=1000))
    if kind=='CNB':clf=ComplementNB(alpha=c)
    clf.fit(x,y)
    assert list(clf.classes_)==sorted(labels)
    if kind=='CNB':return clf.predict_log_proba(v)
    return clf.decision_function(v)
recipes=['classic','word','char','binary','rich']
params={'SVM':[.03,.1,.3],'LR':[.3,1.,3.],'CNB':[.05,.5],'NB-SVM':[.1,.5]}
configs=[(r,k,c) for r in recipes for k in params for c in params[k]]
def fit_dev(a):
    train,dev=data('train'),data('dev')
    scores=[]
    for r in recipes:
        start=time.time()
        f=features(r)
        x=f.fit_transform(train[a])
        v=f.transform(dev[a])
        for cfg in configs:
            if cfg[0]!=r:continue
            m=margins(cfg,x,train.label.values,v)
            scores.append(m)
            print(a,cfg,round(f1_score(dev.label,np.array(sorted(labels))[m.argmax(1)],average='macro'),5),round(time.time()-start,1),flush=True)
    np.save(out/f'dev_{a}.npy',scores)
def voting(m):
    # Equal combination after centering and a fixed dev-set scaling per voter.
    z=m-m.mean(axis=-1,keepdims=True)
    return z,z.std(axis=(-2,-1),keepdims=True)
def select():
    dev=data('dev')
    table=pd.DataFrame(configs,columns=['features','family','strength'])
    scores={a:np.load(out/f'dev_{a}.npy') for a in arms}
    def measure(z):
        return f1_score(dev.label,np.array(sorted(labels))[z.argmax(1)],average='macro')
    for a in arms: table[a]=[measure(z) for z in scores[a]]
    table['mean_dev']=table[arms].mean(axis=1)
    candidates={}
    for k in params:
        i=int(table[table.family==k].mean_dev.idxmax())
        candidates[k]=[i]
    for tag,group in [('Vote2',['SVM','LR']),('Vote3',['SVM','LR','NB-SVM']),('Vote4',list(params))]:
        ix=[candidates[k][0] for k in group]
        candidates[tag]=ix
        sc=[]
        for a in arms:
            z,s=voting(scores[a][ix])
            sc.append(measure((z/s).mean(0)))
        table.loc[len(table)]=['+'.join(map(str,ix)),tag,0,*sc,np.mean(sc)]
    selected=table.loc[table.mean_dev.idxmax(),'family']
    table.to_csv(out/'dev_search.csv',index_label='config')
    spec=dict(primary=selected,candidates=candidates)
    (out/'selected.json').write_text(json.dumps(spec,indent=2))
    print(table.nlargest(8,'mean_dev'),spec,flush=True)
    return spec
def evaluate(spec,a):
    train=data('train')
    scale=voting(np.load(out/f'dev_{a}.npy'))[1]
    test=data('test')
    cache={}
    for k in params:
        i=spec['candidates'][k][0]
        cfg=configs[i]
        f=features(cfg[0])
        x=f.fit_transform(train[a])
        m=margins(cfg,x,train.label.values,f.transform(test[a]))
        cache[i]=(m-m.mean(1,keepdims=True))/scale[i]
    for k,ids in spec['candidates'].items():
        z=np.mean([cache[i] for i in ids],axis=0)
        save_one(k,test,a,np.array(sorted(labels))[z.argmax(1)])
if __name__=='__main__':
    with threadpool_limits(1):
        if len(sys.argv)>1:
            fit_dev(sys.argv[1])
        else:
            spec=select()
            for a in arms:evaluate(spec,a)
