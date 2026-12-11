"""Replay actual agent actions and calculate paired retrieval metrics."""
import argparse,json,statistics
from pathlib import Path
from search import Index,replay

def load(path): return json.loads(Path(path).read_text())

def score(index, labels, actions):
    if set(labels)!=set(actions): raise ValueError('every labeled case must have a trace')
    rows={}
    for case,l in labels.items():
        opened,trail=replay(index,actions[case]); seen=set(opened)
        relevant=set(l['docs'].values()); decisive={l['docs'][k] for k in l['decisive']}
        rows[case]=dict(kind=l['kind'],decisive_hits=len(seen&decisive),decisive_expected=len(decisive),relevant_hits=len(seen&relevant),relevant_expected=len(relevant),searches=sum('query' in t for t in trail),opens=len(seen),trail=trail)
    values=list(rows.values())
    aggregate=dict(decisive_coverage=statistics.mean(x['decisive_hits']/x['decisive_expected'] for x in values), relevant_recall=statistics.mean(x['relevant_hits']/x['relevant_expected'] for x in values), complete=sum(x['decisive_hits']==x['decisive_expected'] for x in values), complete_positive=sum(x['kind']=='posit' and x['decisive_hits']==x['decisive_expected'] for x in values),searches=sum(x['searches'] for x in values),opens=sum(x['opens'] for x in values))
    aggregate['open_precision']=sum(x['relevant_hits'] for x in values)/aggregate['opens'] if aggregate['opens'] else None
    return {'aggregate':aggregate,'cases':rows}

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('traces',nargs='+'); a=p.parse_args()
    index=Index(load('corpus.json'));labels=load('labels.json'); report={Path(t).stem:score(index,labels,load(t)) for t in a.traces}
    print(json.dumps(report,indent=2))
