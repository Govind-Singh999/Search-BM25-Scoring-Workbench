"""Rank a small fictional document collection with reproducible BM25 lexical relevance scores."""
import argparse, json, math, re, sys
from pathlib import Path
from collections import Counter, defaultdict


def require(ok, message='invalid input'):
    if not ok: raise ValueError(message)


def ident(s):
    require(isinstance(s,str) and 0 < len(s) <= 128 and bool(re.fullmatch(r'[A-Za-z0-9_.:-]+',s)), 'invalid identifier')
    return s


def integer(n,low=0,high=10**9):
    require(type(n) is int and low<=n<=high, 'invalid integer')
    return n


def number(n,low=-10**9,high=10**9):
    require(type(n) in (float,int) and low<=n<=high, 'invalid number')
    return n


def rows(x,limit=10000):
    require(isinstance(x,list) and len(x)<=limit, 'invalid list')
    return x


def fields(x, keys):
    require(isinstance(x,dict) and set(x)==set(keys.split()), 'invalid fields')
    return x

def analyze(p):
    fields(p,'documents query k1 b'); k1=number(p['k1'],0.01,10); b=number(p['b'],0,1)
    def tokens(s):
        require(isinstance(s,str) and len(s)<=100000,'invalid text'); return re.findall(r'\w+',s.casefold())
    query=set(tokens(p['query'])); docs={}; df=Counter()
    for d in rows(p['documents'],2000):
        fields(d,'id text'); k=ident(d['id']); require(k not in docs,'duplicate id'); tf=Counter(tokens(d['text'])); docs[k]=tf; df.update(tf.keys())
    n=len(docs); avg=sum(sum(tf.values()) for tf in docs.values())/n if n else 0; scores=[]
    for k,tf in docs.items():
        score=0.0; length=sum(tf.values())
        for term in sorted(query):
            f=tf[term]
            if f:
                idf=math.log1p((n-df[term]+.5)/(df[term]+.5)); score+=idf*f*(k1+1)/(f+k1*(1-b+b*length/avg))
        scores.append({'id':k,'score':round(score,10)})
    return {'ranked':sorted(scores,key=lambda e:(-e['score'],e['id'])),'average_document_length':avg}

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('input',type=Path)
    args=parser.parse_args()
    try:
        require(args.input.is_file(),'regular file required')
        with args.input.open('rb') as stream: data=stream.read(2_000_001)
        require(len(data)<=2_000_000,'input too large')
        print(json.dumps(analyze(json.loads(data)),indent=2,allow_nan=False))
    except (OSError,ValueError,TypeError,KeyError,OverflowError,RecursionError):
        parser.exit(2,'Invalid input\n')

if __name__=='__main__': main()
