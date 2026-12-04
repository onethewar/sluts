from math import gcd,lcm,prod
from collections import Counter,defaultdict
from random import Random
from functools import lru_cache
from itertools import combinations
import json
from sympy import factorint

@lru_cache(None)
def fac(a):return {int(p):int(e) for p,e in factorint(a).items()}
def cd(a,b):return (a+b-1)//b
def layers(M,p):
    q=p
    while q<=M:yield q;q*=p
@lru_cache(None)
def data(A):
    E=defaultdict(list)
    for a in A:
        for p,e in fac(a).items():E[p].append(e)
    return max(A),E

def union_low(M,ds):
    ds=sorted(set(ds));ds=[d for i,d in enumerate(ds) if not any(d%e==0 for e in ds[:i])]
    if not ds:return 0
    return max(max(M//d for d in ds),sum(M//d for d in ds)-sum(cd(M,lcm(d,e)) for d,e in combinations(ds,2)))
def cert(A,ds=()):
    M,E=data(A);s=sum(cd(M,d) for d in ds);rank=agg=s;rep={}
    for p,es in E.items():
        qs=list(layers(M,p));N=[M//q for q in qs];L=[union_low(M,[lcm(d,q) for d in ds]) for q in qs]
        rank+=max([0]+[sum(e>=j for e in es)-L[j-1] for j in range(1,max(es)+1)])
        D=sum(es);lo,hi=0,len(es)
        assert sum(min(n,l+hi) for n,l in zip(N,L))>=D
        while lo<hi:
            t=(lo+hi)//2
            if sum(min(n,l+t) for n,l in zip(N,L))>=D:hi=t
            else:lo=t+1
        agg+=lo;rep[p]=lo
    assert agg<=rank
    return rank,agg,rep

def witness(A,ds,rep,x):
    M=max(A);B=set()
    for d in ds:B.update(range(cd(x+1,d)*d,x+M+1,d))
    seed=B.copy()
    for p,t in rep.items():
        if not t:continue
        chosen=set();q=p
        while q*p<=x+M:q*=p
        while q>=1 and len(chosen)<t:
            for b in range(cd(x+1,q)*q,x+M+1,q):
                if b not in seed and b not in chosen:chosen.add(b)
                if len(chosen)==t:break
            q//=p
        assert len(chosen)==t
        B.update(chosen)
    assert len(B)<=sum(cd(M,d) for d in ds)+sum(rep.values())
    assert prod(B)%prod(A)==0,(A,ds,x)
    return B

def candidates(A):
    M=max(A);n=len(A);ds=set()
    for a in A:
        pp=[p**e for p,e in fac(a).items()]
        for k in range(1,len(pp)+1):
            for S in combinations(pp,k):
                d=prod(S)
                if cd(M,d)<=2*n:ds.add(d)
    singles=sorted(((cert(A,(d,))[:2],d) for d in ds),key=lambda z:(z[0][1],z[0][0],z[1]))
    return [()]+[(d,) for _,d in singles]+[(d,e) for (_,d),(_,e) in combinations(singles[:8],2) if cd(M,d)+cd(M,e)<=2*n]
def optimize(A):
    vals=[(ds,*cert(A,ds)) for ds in candidates(A)]
    rank=min(t[1] for t in vals);ds,_,ag,rep=min(vals,key=lambda t:(t[2],len(t[0]),t[0]))
    return rank,ag,ds,rep

def split_certificate(A):
    # At most one split per original number, minimizing the largest composite piece.
    anchors=[];tokens=[];M=max(A)
    for a in A:
        qs=[p**e for p,e in fac(a).items()];k=len(qs)
        if k<=2:tokens.extend(qs);continue
        options=[]
        for j in range(1,k):
            for s in combinations(qs[1:],j-1):
                U=(qs[0],)+s;V=tuple(q for q in qs if q not in U)
                ds=[prod(T) for T in (U,V) if len(T)>1];ts=[T[0] for T in (U,V) if len(T)==1]
                options.append((max(ds,default=0),sum(ds),ds,ts))
        _,_,ds,ts=min(options);anchors.extend(ds);tokens.extend(ts)
    anchors.sort(reverse=True)
    return all(j*d<=M for j,d in enumerate(anchors,1)),anchors,tokens

def split_witness(A,anchors,tokens,x):
    M=max(A);B=set();occ=defaultdict(set)
    for d in anchors:
        b=next(b for b in range(cd(x+1,d)*d,x+M+1,d) if b not in B);B.add(b)
        for p in fac(d):occ[p].add(b)
    # extend partial matching via nested ranks: retain original anchor positions,
    # add at most number of remaining tokens at p, choosing largest unused valuations.
    M,E=data(A)
    for p,es in E.items():
        t=len(es)-len(occ[p]);chosen=set();q=p
        while q*p<=x+M:q*=p
        while q>=1 and len(chosen)<t:
            for b in range(cd(x+1,q)*q,x+M+1,q):
                if b not in occ[p] and b not in chosen:chosen.add(b)
                if len(chosen)==t:break
            q//=p
        B.update(chosen)
    assert len(B)<=len(anchors)+len(tokens)<=2*len(A)
    assert prod(B)%prod(A)==0
    return B

def main():
    rng=Random(7081204);C=Counter();families=defaultdict(Counter);examples=[]
    pools=[[2,3,5,7,11,13,17,19],[11,13,17,19,23,29,31,37],[2,3,5,7,11,13,17,19,23,29,31]]
    for i in range(180):
        fam=i%3;pool=pools[fam];n=rng.randint(6,16);A=set();k=rng.randint(4,min(7,len(pool)-2));common=rng.sample(pool,k-2) if fam==2 else []
        while len(A)<n:
            ps=common+rng.sample([p for p in pool if p not in common],k-len(common))
            A.add(prod(p**(rng.randint(1,3) if p<=7 else 1) for p in ps))
        A=tuple(sorted(A));M,E=data(A);R=sum(map(len,E.values()));base=cert(A)[1]
        rank,ag,ds,rep=optimize(A);c=gcd(*A);Q=tuple(a//c for a in A if a//c>1)
        lb,lds,lrep=ag,ds,rep
        if c>1:
            _,qbound,lds,lrep=optimize(Q);lb=max(n,qbound)
        best=min(ag,lb);ok,anchors,tokens=split_certificate(A)
        for bucket in (C,families[str(fam)]):
            bucket['populations']+=1
            for label,val in [('prime_tokens',R),('aggregate_no_seed',base),('rank_seed',rank),('aggregate_seed',ag),('gcd_lift',best)]:
                bucket[label+'_2n']+=val<=2*n;bucket[label+'_sum']+=val
            bucket['strict_aggregate_vs_rank']+=ag<rank;bucket['strict_gcd_lift']+=best<ag
            bucket['one_split_2n']+=ok;bucket['combined_2n']+=ok or best<=2*n
            bucket['cube_threshold']+=M>= (sum(1 if len(fac(a))==3 else 2 if len(fac(a))>=4 else 0 for a in A))**3
        for x in (0,rng.randrange(1,10**9),rng.randrange(10**10,10**12)):
            witness(A,ds,rep,x);C['aggregate_witnesses']+=1
            if c>1:
                y=x//c;B=witness(Q,lds,lrep,y)
                for b in range(y+1,y+M//c+1):
                    if len(B)>=n:break
                    B.add(b)
                assert n<=len(B)<=lb and all(x<c*b<=x+M for b in B) and prod(c*b for b in B)%prod(A)==0
                C['lift_witnesses']+=1
            if ok:split_witness(A,anchors,tokens,x);C['split_witnesses']+=1
        if (ag<rank or best<ag or not ok) and len(examples)<20:examples.append(dict(A=A,n=n,M=M,R=R,base=base,rank=rank,aggregate=ag,lift=best,seed=ds,gcd=c,one_split=ok))
    for M in range(2,15):
        for d in range(2,M+1):
            for x in range(2*M):
                I=list(range(x+1,x+M+1));S=[b for b in I if b%d==0]
                for p in (2,3,5,7,11,13):
                    if p>M:continue
                    def v(b):
                        e=0
                        while b%p==0:b//=p;e+=1
                        return e
                    outside=sorted((v(b) for b in I if b not in S),reverse=True)
                    for t in range(min(4,len(outside))+1):
                        lhs=sum(v(b) for b in S)+sum(outside[:t]);rhs=sum(min(sum(b%q==0 for b in I),sum(b%q==0 for b in S)+t) for q in layers(x+M,p));assert lhs==rhs;C['exact_layer_identity']+=1
    print(json.dumps(dict(counts=C,families=families,examples=examples),indent=2))
if __name__=='__main__':main()