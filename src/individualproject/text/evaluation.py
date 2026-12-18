"""Fold-local Text decisions and explicit controls; no validation labels in selection."""
from collections import Counter
from functools import lru_cache
import numpy as np
import pandas as pd
from nltk.corpus import stopwords
from nltk.stem import PorterStemmer, SnowballStemmer, WordNetLemmatizer
from sklearn.feature_extraction.text import TfidfVectorizer, CountVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.naive_bayes import MultinomialNB
from sklearn.svm import LinearSVC
from sklearn.pipeline import make_pipeline
from sklearn.model_selection import train_test_split, StratifiedKFold, cross_validate
from sklearn.metrics import f1_score, accuracy_score, silhouette_score
from sklearn.preprocessing import normalize
from sklearn.cluster import KMeans
from threadpoolctl import threadpool_limits
from .preprocessing import identity, PROTECTED_TECH, paired_cosine, pair_indices

MORPH_ORDER=('M0 None','M1 Porter','M2 Snowball','M3 WordNet')


def vectorizer(order=1, *, min_df=2, binary=False, bow=False):
    options=dict(tokenizer=identity,preprocessor=None,token_pattern=None,lowercase=False,min_df=min_df,dtype=np.float32)
    if bow:return CountVectorizer(**options,binary=binary)
    return TfidfVectorizer(**options,ngram_range=(1,order),sublinear_tf=True)


def classifier():return LinearSVC(C=1,dual='auto',random_state=42,max_iter=5000)


def subset(documents, indices):return [documents[int(i)] for i in indices]


def metrics(y,pred):return {'Macro F1':f1_score(y,pred,average='macro'),'Accuracy':accuracy_score(y,pred)}


@lru_cache(maxsize=1)
def stop_list():return frozenset(stopwords.words('english'))-{'no','nor','not','never','without',"n't"}


def transform_tokens(documents, stop='S0', morph='M0 None'):
    fn={'M0 None':identity,'M1 Porter':PorterStemmer().stem,'M2 Snowball':SnowballStemmer('english').stem,'M3 WordNet':WordNetLemmatizer().lemmatize}[morph]
    cache={}
    answer=[]
    for doc in documents:
        row=[]
        for word in doc:
            if stop=='S1' and word.lower() in stop_list():continue
            if word not in cache:
                eligible=word.isascii() and word.isalpha() and word.islower() and not PROTECTED_TECH.fullmatch(word)
                cache[word]=fn(word) if eligible and morph!='M0 None' else word
            row.append(cache[word])
        answer.append(row)
    return answer


def collision_rate(before,after):
    mapping={}
    for left,right in zip(before,after):
        for a,b in zip(left,right):mapping[a]=b
    counts=Counter(mapping.values())
    return sum(v for v in counts.values() if v>1)/max(1,len(mapping))


def select_text_configuration(corpora, labels, allowed_train_indices, *, seed=42):
    labels=np.asarray(labels); allowed=np.asarray(allowed_train_indices,dtype=int)
    if len(np.unique(allowed))!=len(allowed) or allowed.size==0 or allowed.min()<0 or allowed.max()>=len(labels):raise ValueError('Invalid allowed train indices')
    fit,evaluate=train_test_split(allowed,stratify=labels[allowed],test_size=.2,random_state=seed)
    evidence={'inner_fit':fit.tolist(),'inner_eval':evaluate.tolist(),'morph_folds':[]}
    def score(docs, estimator):
        with threadpool_limits(limits=1):
            estimator.fit(subset(docs,fit),labels[fit])
            return metrics(labels[evaluate],estimator.predict(subset(docs,evaluate)))
    with threadpool_limits(limits=1):
        norm=pd.DataFrame({name:score(docs,make_pipeline(vectorizer(),classifier())) for name,docs in corpora.items()}).T
        selected='N1 protected' if norm.loc['N1 protected','Macro F1']-norm.loc['N0','Macro F1']>=.005 else 'N0'
        docs=corpora[selected]
        stop_docs={s:transform_tokens(docs,s) for s in ('S0','S1')}
        nb=pd.DataFrame({s:score(d,make_pipeline(vectorizer(bow=True),MultinomialNB(alpha=1))) for s,d in stop_docs.items()}).T
        voc={s:len({w for d in subset(ds,fit) for w in d}) for s,ds in stop_docs.items()}
        reduction=1-voc['S1']/max(1,voc['S0']);delta=nb.loc['S1','Macro F1']-nb.loc['S0','Macro F1']
        stop='S1' if delta>=.005 or (abs(delta)<.005 and reduction>=.05) else 'S0'
        base=stop_docs[stop]
        folds=[]
        for a,b in StratifiedKFold(5,shuffle=True,random_state=seed).split(fit,labels[fit]):
            folds.append((fit[a],fit[b]));evidence['morph_folds'].append((fit[a].tolist(),fit[b].tolist()))
        morph_rows=[]
        for name in MORPH_ORDER:
            transformed=transform_tokens(base,morph=name)
            scores=cross_validate(make_pipeline(vectorizer(),LogisticRegression(C=1,max_iter=1000)),transformed,labels,cv=folds,scoring=['f1_macro','accuracy'],n_jobs=1,error_score='raise')
            collision=collision_rate(subset(base,fit),subset(transformed,fit))
            for fold,value in enumerate(scores['test_f1_macro'],1):morph_rows.append({'Morphology':name,'Fold':fold,'Macro F1':value,'Collision':collision})
        morph_table=pd.DataFrame(morph_rows)
        means=morph_table.groupby('Morphology')['Macro F1'].mean();best=means.max()
        eligible=[name for name in MORPH_ORDER[1:] if means[name]>=means[MORPH_ORDER[0]]+.005 and means[name]>=best-.005]
        morph=min(eligible,key=lambda name:(morph_table.loc[morph_table.Morphology.eq(name),'Collision'].iloc[0],MORPH_ORDER.index(name))) if eligible else MORPH_ORDER[0]
        final=transform_tokens(base,morph=morph)
        grams=pd.DataFrame({k:score(final,make_pipeline(vectorizer(k),classifier())) for k in (1,2,3)}).T
        order=min(k for k in (1,2,3) if grams.loc[k,'Macro F1']>=grams['Macro F1'].max()-.005)
    config={'normalization':selected,'stop_words':stop,'morphology':morph,'ngram_order':int(order),'seed':seed}
    evidence.update(normalization=norm,stop_scores=nb,stop_vocab= voc,stop_vocab_reduction=reduction,morph_scores=morph_table,ngram_scores=grams)
    return {'config':config,'evidence':evidence}


def fit_text_configuration(corpora,labels,fit_indices,config):
    docs=transform_tokens(subset(corpora[config['normalization']],fit_indices),config['stop_words'],config['morphology'])
    model=make_pipeline(vectorizer(config['ngram_order']),classifier())
    with threadpool_limits(limits=1):model.fit(docs,np.asarray(labels)[fit_indices])
    return model


def nested_text_cv(corpora,labels,document_ids,*,seed=42,n_jobs=1):
    if n_jobs!=1:raise ValueError('Nested CV requires n_jobs=1')
    labels=np.asarray(labels);document_ids=np.asarray(document_ids)
    if len(np.unique(document_ids))!=len(labels):raise ValueError('Document IDs must be unique')
    rows=[];oof=[];evidences=[]
    with threadpool_limits(limits=1):
        for fold,(train,evaluate) in enumerate(StratifiedKFold(3,shuffle=True,random_state=seed).split(np.arange(len(labels)),labels),1):
            result=select_text_configuration(corpora,labels,train,seed=seed);cfg=result['config'];ev=result['evidence']
            ev['outer_train']=train.tolist();ev['outer_eval']=evaluate.tolist();evidences.append(ev)
            assert not set(evaluate)&set(ev['inner_fit']+ev['inner_eval'])
            model=fit_text_configuration(corpora,labels,train,cfg)
            docs=transform_tokens(subset(corpora[cfg['normalization']],evaluate),cfg['stop_words'],cfg['morphology'])
            pred=model.predict(docs)
            rows.append({'Fold':fold,'Train':len(train),'Eval':len(evaluate),**cfg,**metrics(labels[evaluate],pred)})
            oof.extend({'Id':document_ids[i],'position':int(i),'fold':fold,'y_true':truth,'y_pred':prediction} for i,truth,prediction in zip(evaluate,labels[evaluate],pred))
    oof=pd.DataFrame(oof).sort_values('position')
    assert len(oof)==len(labels) and oof.position.nunique()==len(labels)
    return {'folds':pd.DataFrame(rows),'oof':oof,'pooled':metrics(oof.y_true,oof.y_pred),'evidence':evidences}


def sentence_branch_metrics(fit_texts,eval_texts,tokenize):
    vocab={s for text in fit_texts for s in tokenize(text)}
    sentences=[tokenize(t) for t in eval_texts];lengths=[len(x) for x in sentences]
    total=sum(lengths);unknown=sum(s not in vocab for doc in sentences for s in doc)
    return {'documents':len(eval_texts),'eval_sentences':total,'oov_occurrences':unknown,'oov_rate':unknown/total if total else np.nan,'mean_sentences':np.mean(lengths),'mean_sentence_words':np.mean([len(s.split()) for doc in sentences for s in doc]) if total else np.nan}


def geometry_sensitivity(matrices,labels,document_ids,*,size=600):
    from .semantic import stratified_sample
    from scipy import sparse
    valid=np.logical_and.reduce([np.asarray(m.getnnz(axis=1)>0).ravel() if sparse.issparse(m) else np.any(m!=0,axis=1) for m in matrices.values()])
    candidates=np.flatnonzero(valid)
    if len(candidates)<size:raise ValueError('Not enough common nonzero rows for stratified sample')
    labels = np.asarray(labels)
    if len(np.unique(labels[candidates])) != len(np.unique(labels)):
        raise ValueError('Common nonzero rows must represent every class')
    rows=[];samples={};pairs_by_seed={}
    for seed in (42,43,44):
        pos = candidates if len(candidates) == size else stratified_sample(candidates,labels,size,seed)
        y=np.asarray(labels)[pos];pairs=pair_indices(y,500,42)
        samples[seed]=np.asarray(document_ids)[pos].tolist()
        pairs_by_seed[seed]={k:np.asarray(document_ids)[pos][v].tolist() for k,v in pairs.items()}
        for name,matrix in matrices.items():
            unit=normalize(matrix[pos]);within=paired_cosine(unit,pairs['Cùng lớp']).mean();between=paired_cosine(unit,pairs['Khác lớp']).mean()
            clusters=KMeans(n_clusters=3,n_init=20,max_iter=300,random_state=42).fit_predict(unit)
            rows.append({'sample_seed':seed,'algorithm_seed':42,'Representation':name,'N':len(pos),'Cosine within':within,'Cosine between':between,'Cosine delta':within-between,'Label silhouette':silhouette_score(unit,y,metric='cosine'),'Cluster silhouette':silhouette_score(unit,clusters,metric='euclidean')})
    return {'metrics':pd.DataFrame(rows),'sample_ids':samples,'pair_ids':pairs_by_seed}


def tokens_with_reference_cache(documents, reference_cache, tokenize):
    """Reuse tokens only for exact strings; do not retain new variant corpora."""
    rows=[];hits=0
    for document in documents:
        if document in reference_cache:
            rows.append(reference_cache[document]);hits+=1
        else:
            rows.append(tokenize(document))
    return rows,hits
