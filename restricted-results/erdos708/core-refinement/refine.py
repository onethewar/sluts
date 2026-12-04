from verify import P, peel_core, witness, hall_cert
from collections import Counter
from itertools import combinations, count
from heapq import heappush, heappop
from functools import lru_cache
from math import prod
from random import Random
import json

def key(W):return tuple(sorted((d,w) for d,w in W.items() if w))
def saving(W):return sum((len(P.fac(d))-1)*w for d,w in W.items())
@lru_cache(None)
def splits(d):
    q=[p**e for p,e in P.fac(d).items()];out=[]
    for k in range(1,len(q)):
        for u in combinations(q[1:],k-1):
            a=q[0]*prod(u);b=d//a
            out.append(tuple(v for v in (a,b) if len(P.fac(v))>1))
    return tuple(set(out))

def optimal(W,M,mode):
    # Pure-peeling optimum over deletion (mode D) or binary refinements (mode S).
    # Priority is negative retained savings, so first accepted state is optimal.
    q=[];serial=count();seen={key(W)};heappush(q,(-saving(W),next(serial),key(W)));visited=0
    while q:
        neg,_,state=heappop(q);R=dict(state);visited+=1
        core,order=peel_core(R,M)
        if not core:return R,order,visited
        for d in core:
            for children in (splits(d) if mode=='S' else ((),)):
                T=Counter(R);T[d]-=1
                for c in children:T[c]+=1
                k=key(T)
                if k in seen:continue
                seen.add(k);heappush(q,(-saving(dict(k)),next(serial),k))
    raise AssertionError('empty schedule must peel')

def main():
    rng=Random(7082026);C=Counter();examples=[]
    for i in range(600):
        pool=[2,3,5,7,11] if i%2==0 else [3,5,7,11,13]
        vals=set();target=rng.randint(4,12)
        while len(vals)<target:
            ps=rng.sample(pool,rng.randint(2,3));a=prod(p**(rng.randint(1,2) if p<=5 else 1) for p in ps)
            if a<=5000:vals.add(a)
        A=sorted(vals);M=max(A);W=P.make_schedule(A,rng);R=sum(len(P.fac(a)) for a in A)
        C['schedules']+=1;core,order=peel_core(W,M)
        if not core:
            starts=(0,rng.randrange(1,10**6),rng.randrange(10**8,10**9))
            C['baseline_peel']+=1;C['baseline_2n']+=R-saving(W)<=2*len(A)
        else:starts=(0,1234567,987654321)
        D,do,dv=optimal(W,M,'D');S,so,sv=optimal(W,M,'S')
        assert saving(S)>=saving(D)
        C['deletion_states']+=dv;C['split_states']+=sv
        C['deletion_2n']+=R-saving(D)<=2*len(A);C['split_2n']+=R-saving(S)<=2*len(A)
        C['split_strictly_better']+=saving(S)>saving(D)
        C['split_restored_from_failure']+=bool(core) and R-saving(S)<=2*len(A)
        C['lost_savings_deletion']+=saving(W)-saving(D);C['lost_savings_split']+=saving(W)-saving(S)
        for x in starts:witness(A,S,{},so,x);C['direct']+=1
        if saving(S)>saving(D):examples.append(dict(A=A,W=dict(W),D=D,S=S,order=so,orig_saving=saving(W),del_saving=saving(D),split_saving=saving(S),R=R))
    print(json.dumps(dict(counts=C,examples=examples),indent=2))
if __name__=='__main__':main()