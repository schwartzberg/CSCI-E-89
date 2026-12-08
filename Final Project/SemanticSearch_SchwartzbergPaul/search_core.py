"""Transparent passage retrieval and evaluation for CSCI E-89 topic 4.
No labels or reference answers are supplied to the retrievers.
"""
import os
os.environ.setdefault('USE_TF','0')
os.environ.setdefault('HF_HUB_DISABLE_TELEMETRY','1')
from pathlib import Path
import re,json,time,hashlib,platform,importlib.metadata
import numpy as np
import torch
from sentence_transformers import SentenceTransformer
from rank_bm25 import BM25Okapi

MODEL='sentence-transformers/all-MiniLM-L6-v2'
REVISION='1110a243fdf4706b3f48f1d95db1a4f5529b4d41'
METHODS=('BM25','MiniLM')

def tokenize(text):
    return re.findall(r'\b\w+\b',text.lower())

def ranked(scores):
    """Descending score. Stable ties retain ascending document index."""
    return np.argsort(-scores,kind='stable')

class SearchEngine:
    def __init__(self,documents,cache_folder=None):
        self.documents=documents
        torch.set_num_threads(4)
        torch.manual_seed(20261201)
        t=time.perf_counter()
        self.model=SentenceTransformer(MODEL,revision=REVISION,device='cpu',cache_folder=cache_folder)
        self.model.eval()
        self.load_seconds=time.perf_counter()-t
        texts=[d['text'] for d in documents]
        lengths=[len(self.model.tokenizer.encode(t,truncation=False)) for t in texts]
        assert max(lengths)<=self.model.max_seq_length,'A passage would be truncated'
        t=time.perf_counter()
        self.bm25=BM25Okapi([tokenize(t) for t in texts],k1=1.5,b=0.75)
        self.bm25_seconds=time.perf_counter()-t
        t=time.perf_counter()
        with torch.inference_mode():
            self.embeddings=self.model.encode(texts,batch_size=32,normalize_embeddings=True,convert_to_tensor=True,show_progress_bar=False)
        self.embedding_seconds=time.perf_counter()-t
        assert tuple(self.embeddings.shape)==(len(documents),384)
        assert torch.allclose(self.embeddings.norm(dim=1),torch.ones(len(documents)),atol=1e-5)

    def score(self,query):
        if not isinstance(query,str) or not query.strip(): raise ValueError('Enter a nonempty question.')
        if len(self.model.tokenizer.encode(query,truncation=False))>self.model.max_seq_length:
            raise ValueError('Query exceeds the model token limit. Shorten it.')
        t=time.perf_counter()
        b=self.bm25.get_scores(tokenize(query))
        br=ranked(b)
        bm25_ms=(time.perf_counter()-t)*1000
        t=time.perf_counter()
        with torch.inference_mode():
            q=self.model.encode(query,normalize_embeddings=True,convert_to_tensor=True,show_progress_bar=False)
            s=torch.mv(self.embeddings,q).cpu().numpy()
        sr=ranked(s)
        semantic_ms=(time.perf_counter()-t)*1000
        return {'BM25':(b,br,bm25_ms),'MiniLM':(s,sr,semantic_ms)}

    def search(self,query,k=5):
        outputs=self.score(query)
        return {m:[{'rank':r+1,'doc_id':int(i),'score':float(scores[i]),**self.documents[i]} for r,i in enumerate(order[:k])] for m,(scores,order,_) in outputs.items()}

def evaluate(engine,queries):
    engine.score('Warm up the retrieval pipeline')
    rows=[]
    for q in queries:
        result=engine.score(q['question'])
        row={**q,'article':engine.documents[q['gold_doc']]['title']}
        for m,(_,order,ms) in result.items():
            row[m+'_rank']=int(np.flatnonzero(order==q['gold_doc'])[0])+1
            row[m+'_top5']=[int(i) for i in order[:5]]
            row[m+'_ms']=ms
        rows.append(row)
    return rows

def summarize(rows):
    result={}
    for m in METHODS:
        ranks=np.array([r[m+'_rank'] for r in rows])
        times=np.array([r[m+'_ms'] for r in rows])
        result[m]={'questions':len(rows),'Hit@1':float(np.mean(ranks<=1)),'Hit@5':float(np.mean(ranks<=5)),
                   'MRR@10':float(np.mean(np.where(ranks<=10,1/ranks,0))),
                   'median_ms':float(np.median(times)),'p95_ms':float(np.percentile(times,95))}
    return result

def article_bootstrap(rows,n=2000,seed=730):
    """Resample articles to preserve dependence. Compare the difference in Hit@5."""
    groups={}
    for r in rows:
        groups.setdefault(r['article'],[]).append(int(r['MiniLM_rank']<=5)-int(r['BM25_rank']<=5))
    groups=[np.asarray(v) for v in groups.values()]
    rng=np.random.default_rng(seed)
    boot=[float(np.concatenate([groups[i] for i in rng.integers(0,len(groups),len(groups))]).mean()) for _ in range(n)]
    lo,hi=np.percentile(boot,[2.5,97.5])
    return {'difference':float(np.concatenate(groups).mean()),'lower_95':float(lo),'upper_95':float(hi),'articles':len(groups),'resamples':n,'seed':seed}

def provenance(engine,root):
    return {'python':platform.python_version(),'platform':platform.platform(),'processor':platform.processor(),
            'device':'cpu','torch_threads':torch.get_num_threads(),'model':MODEL,'revision':REVISION,
            'benchmark_sha256':hashlib.sha256((Path(root)/'data/benchmark.json').read_bytes()).hexdigest(),
            'model_load_seconds':engine.load_seconds,'bm25_index_seconds':engine.bm25_seconds,'embedding_index_seconds':engine.embedding_seconds,
            'embedding_dimensions':list(engine.embeddings.shape),
            'versions':{p:importlib.metadata.version(p) for p in ['torch','sentence-transformers','transformers','numpy','rank-bm25','matplotlib','pandas','nbformat','nbconvert','nbclient','ipykernel','ipywidgets']}}
