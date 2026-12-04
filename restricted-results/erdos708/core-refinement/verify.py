import prior as P
from collections import Counter
from itertools import combinations
from math import lcm, gcd, prod
from functools import lru_cache
from random import Random
import numpy as np
import json

@lru_cache(None)
def union_min(M,ds):
    # exact when small enough, otherwise rigorous lower bound
    red=tuple(d for i,d in enumerate(ds) if not any(d%e==0 for e in ds[:i]))
    period=lcm(*red)
    lower=max(M//d for d in red)
    lower=max(lower,sum(M//d for d in red)-sum(P.ceildiv(M,lcm(a,b)) for a,b in combinations(red,2)))
    if period>200000:return lower,False
    x=np.arange(period,dtype=np.int64); z=np.zeros(period,dtype=np.int64)
    for d in red:z |= (x%d==0)
    q,r=divmod(M,period)
    if not r:return int(q*z.sum()),True
    c=np.concatenate(([0],np.cumsum(np.concatenate((z,z[:r])))))
    return int(q*z.sum()+np.min(c[r:r+period]-c[:period])),True

def peel_core(W,M):
    R=dict(W);order=[]
    while R:
        good=[d for d,w in R.items() if M//d>=w+P.cost(d,{e:v for e,v in R.items() if e!=d},M,'union')]
        if not good:break
        d=max(good);order.append(d);del R[d]
    return R, list(reversed(order))

def components(W):
    left=set(W);out=[]
    while left:
        C={min(left)};left-=C
        while True:
            new={d for d in left if any(gcd(d,e)>1 for e in C)}
            if not new:break
            C|=new;left-=new
        out.append(tuple(sorted(C)))
    return out

def hall_cert(core,M):
    checks=0
    for C in components(core):
        for k in range(1,len(C)+1):
            for ds in combinations(C,k):
                b,exact=union_min(M,ds);checks+=1
                if b<sum(core[d] for d in ds):return False,checks
    return True,checks

def witness(A,W,core,order,x):
    M=max(A);assign={}; used={}; allB=set()
    for C in components(core):
        slots=[d for d in C for _ in range(core[d])];match={}
        def aug(j,seen):
            d=slots[j]
            for b in range(P.ceildiv(x+1,d)*d,x+M+1,d):
                if b in seen:continue
                seen.add(b)
                if b not in match or aug(match[b],seen):match[b]=j;return True
            return False
        for j in range(len(slots)):assert aug(j,set())
        for b,j in match.items():
            for p,e in P.fac(slots[j]).items():
                assert b not in used.setdefault(p,{})
                used[p][b]=e
            allB.add(b)
    for d in order:
        count=0
        for b in range(P.ceildiv(x+1,d)*d,x+M+1,d):
            if any(b in used.get(p,{}) for p in P.fac(d)):continue
            for p,e in P.fac(d).items():used.setdefault(p,{})[b]=e
            allB.add(b);count+=1
            if count==W[d]:break
        assert count==W[d]
    tok={}
    for a in A:
        for p,e in P.fac(a).items():tok.setdefault(p,[]).append(e)
    for p,E in tok.items():
        match={};unused=list(range(len(E)))
        for b,e in used.get(p,{}).items():
            j=next(j for j in unused if E[j]==e);unused.remove(j);match[b]=j
        def aug(j,seen):
            d=p**E[j]
            for b in range(P.ceildiv(x+1,d)*d,x+M+1,d):
                if b in seen:continue
                seen.add(b)
                if b not in match or aug(match[b],seen):match[b]=j;return True
            return False
        for j in unused:assert aug(j,set())
        allB.update(match)
    bound=sum(len(P.fac(a)) for a in A)-sum((len(P.fac(d))-1)*w for d,w in W.items())
    assert len(allB)<=bound and prod(allB)%prod(A)==0
    return len(allB)

def main():
    rng=Random(7082026);counts=Counter();examples=[]
    for i in range(600):
        pool=[2,3,5,7,11] if i%2==0 else [3,5,7,11,13]
        vals=set();target=rng.randint(4,12)
        while len(vals)<target:
            ps=rng.sample(pool,rng.randint(2,3));a=prod(p**(rng.randint(1,2) if p<=5 else 1) for p in ps)
            if a<=5000:vals.add(a)
        A=sorted(vals);M=max(A);W=P.make_schedule(A,rng);counts['schedules']+=1
        core,order=peel_core(W,M)
        bound=sum(len(P.fac(a)) for a in A)-sum((len(P.fac(d))-1)*w for d,w in W.items())
        # Match historical generator's random-number consumption exactly.
        if not core:
            counts['prior']+=1;counts['prior_2n']+=bound<=2*len(A)
            starts=(0,rng.randrange(1,10**6),rng.randrange(10**8,10**9))
        else: starts=(0,1234567,987654321)
        ok,c=hall_cert(core,M);counts['hall_subsets']+=c
        if ok:
            counts['new']+=1;counts['new_2n']+=bound<=2*len(A)
            for x in starts:witness(A,W,core,order,x);counts['direct']+=1
            if core:examples.append(dict(A=A,W=dict(W),core=core,order=order,bound=bound))
    # independent exact union-min controls (direct enumeration)
    for M in range(2,20):
        for ds in combinations(range(2,9),3):
            b,exact=union_min(M,ds);assert exact
            assert b==min(sum(any(i%d==0 for d in ds) for i in range(x+1,x+M+1)) for x in range(lcm(*ds)))
            counts['union_controls']+=1
    print(json.dumps(dict(counts=counts,examples=examples),indent=2))
if __name__=='__main__':main()
