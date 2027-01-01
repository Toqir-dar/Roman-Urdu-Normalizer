"""Export and use the development-selected NB-SVM classifier without pickle."""
from common import *
from sparse_models import features,normalize,LinearSVC
from threadpoolctl import threadpool_limits
def train(a):
    # Same feature and weight calculations as config 48, with coefficients retained.
    d=data('train')
    f=features('rich')
    x=f.fit_transform(d[a])
    weights={}
    for name,vec in f.transformer_list:
        weights[name+'_vocab']=np.asarray(vec.get_feature_names_out(),dtype=str)
        weights[name+'_idf']=vec.idf_
    for k in sorted(labels):
        y=d.label.values==k
        def prop(mask):
            t=1+np.asarray(x[mask].sum(axis=0)).ravel()
            return t/t.sum()
        r=np.log(prop(y)/prop(~y))
        clf=LinearSVC(C=.1,class_weight='balanced',dual=True,random_state=seed,max_iter=3000)
        clf.fit(normalize(x.multiply(r).tocsr()),y)
        weights[k+'_r']=r
        weights[k+'_w']=clf.coef_.ravel()
        weights[k+'_b']=clf.intercept_
    np.savez_compressed(out/f'nbsvm_{a}.npz',**weights)
def predict(a,texts):
    """Pass already processed text in the selected representation."""
    with np.load(out/f'nbsvm_{a}.npz',allow_pickle=False) as w:
        f=features('rich')
        for name,vec in f.transformer_list:
            vec.set_params(vocabulary={s:i for i,s in enumerate(w[name+'_vocab'].tolist())})
            vec.idf_=w[name+'_idf']
        x=f.transform(texts)
        scores=[normalize(x.multiply(w[k+'_r']).tocsr()) @ w[k+'_w'] + w[k+'_b'] for k in sorted(labels)]
    return np.array(sorted(labels))[np.argmax(scores,axis=0)]
if __name__=='__main__':
    import argparse
    parser=argparse.ArgumentParser()
    parser.add_argument('--export',action='store_true')
    parser.add_argument('--check',action='store_true')
    parser.add_argument('--input',choices=arms,default='raw',help='rules applies RuleNormalizer to raw text. llm expects an existing run2 output.')
    parser.add_argument('texts',nargs='*')
    args=parser.parse_args()
    with threadpool_limits(1):
        if args.export:
            for a in arms:
                train(a)
                print('Saved',a,flush=True)
        if args.check:
            d=data('test')
            for a in arms:
                pred=predict(a,d[a])
                expected=pd.read_csv(out/f'NB-SVM_{a}.csv')
                assert expected.id.equals(d.id) and np.array_equal(expected.prediction.values,pred)
                print(a,len(pred),'predictions reproduced')
        if args.texts:
            t=args.texts
            if args.input=='rules':
                from rules import RuleNormalizer
                normalizer=RuleNormalizer()
                t=[normalizer.normalize(s)['normalized_text'] for s in t]
            print(*predict(args.input,t),sep='\n')
