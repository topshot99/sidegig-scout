"""Offline lexical retrieval; title matches are weighted, not filtered by labels."""
import argparse,csv,json,math,re
from collections import Counter
from pathlib import Path
ROOT=Path(__file__).resolve().parent

def words(text): return re.findall(r'\w+',text.casefold())

class Index:
    def __init__(self,docs):
        self.docs=docs
        self.terms={k:(Counter(words(d['title'])),Counter(words(d['text']))) for k,d in docs.items()}
        self.df=Counter(w for t,b in self.terms.values() for w in t.keys()|b.keys())

    def search(self,query,n=4):
        def score(k):
            t,b=self.terms[k]
            return sum(math.log((len(self.docs)+1)/(self.df[w]+1)) * (2*t[w]/(1+t[w])+b[w]/(1+b[w])) for w in set(words(query)))
        return [k for k in sorted(self.docs,key=lambda k:(-score(k),k)) if score(k)>0][:n]

def replay(index,actions):
    found=set(); opened=set(); queries=[]; trail=[]
    for a in actions:
        if set(a)=={'search'}:
            q=a['search']; queries.append(q)
            if len(queries)>4 or len(set(queries))!=len(queries) or not q.strip(): raise ValueError('invalid search budget')
            hits=index.search(q); found.update(hits); trail.append({'query':q,'hits':hits})
        elif set(a)=={'open'}:
            k=a['open']
            if k not in found or k in opened or len(opened)>=5: raise ValueError('invalid open budget or unavailable result')
            opened.add(k); trail.append({'opened':k})
        else: raise ValueError('unknown action')
    return sorted(opened),trail

if __name__=='__main__':
    p=argparse.ArgumentParser(); p.add_argument('action',choices=['search','open']);p.add_argument('value');a=p.parse_args()
    idx=Index(json.loads((ROOT/'corpus.json').read_text()))
    if a.action=='search':
        for key in idx.search(a.value): print(key,idx.docs[key]['title'],idx.docs[key]['text'][:115],sep=' | ')
    else: print(json.dumps(idx.docs[a.value],ensure_ascii=False))
