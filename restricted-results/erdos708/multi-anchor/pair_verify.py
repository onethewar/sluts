from itertools import combinations
from math import prod,comb,isqrt
from random import Random
import json
from pathlib import Path
from sympy import primerange

def primes(lo,hi):
    return [x for x in range(lo,hi+1) if x>=2 and all(x%d for d in range(2,isqrt(x)+1))]

def parameters(P):
    P=sorted(P);r=len(P);M=prod(P[-3:]);n=comb(r,3);h=comb(r-1,2);t=(r-2)//2
    L=P[-3];U=(M+prod(P[:3])-1)//prod(P[:3]);c=M//prod(P[:2])
    return dict(r=r,n=n,M=M,h=h,t=t,L=L,U=U,margin=L-t-2*(r-2)*U,rank_lower=3*n-(r-1)*c,rank_max_saving=(r-1)*c,budget=2*n,pair_bound=3*n-comb(r,2)*t)

def balanced_weight(r,i,j):
    t=(r-2)//2
    if r%4==1 and min(j-i,r-(j-i))<=(r-1)//4:
        t+=1
    return t

def construct(P,x,balanced=False):
    q=parameters(P);M=q['M'];h=q['h'];t=q['t'];assert q['margin']>=0
    used={p:set() for p in P};B=set()
    for i,j in combinations(range(len(P)),2):
        p,s=P[i],P[j]
        t=balanced_weight(len(P),i,j) if balanced else q["t"]
        d=p*s; chosen=[]
        if t:
            for b in range((x//d+1)*d,x+M+1,d):
                if b not in used[p] and b not in used[s]:
                    chosen.append(b)
                    if len(chosen)==t:break
        assert len(chosen)==t
        used[p].update(chosen);used[s].update(chosen);B.update(chosen)
    for p in P:
        for b in range((x//p+1)*p,x+M+1,p):
            if len(used[p])==h:break
            if b not in used[p]:used[p].add(b);B.add(b)
        assert len(used[p])==h
    assert len(B)<= (3*q["n"]//2 if balanced else q["pair_bound"])
    A=[prod(C) for C in combinations(P,3)]
    assert prod(B)%prod(A)==0
    return len(B)

def main():
    rng=Random(20261203);count=0;casecount=0;max_ratio=0
    for k in range(4,13):
        for low in (100,300,1000,4000):
            P=primes(low,2*low)
            if len(P)<k:continue
            for _ in range(8):
                Q=sorted(rng.sample(P,k));q=parameters(Q)
                if q['margin']<0 or q['pair_bound']>q['budget']:continue
                casecount+=1
                for x in (0,rng.randrange(1,10**10),prod(Q)-1):
                    b=construct(Q,x);count+=1;max_ratio=max(max_ratio,b/q['n'])
    balanced_checks=0
    for r in (5,9,13,17):
        for _ in range(6):
            Q=sorted(rng.sample(primes(1000,2000),r));q=parameters(Q);assert q['margin']>=1
            for x in (0,rng.randrange(1,10**10),prod(Q)-1):
                construct(Q,x,True);balanced_checks+=1
    P=primes(4000,8000);assert P==list(primerange(4000,8001));q=parameters(P)
    assert q['rank_lower']>q['budget'] and q['margin']>=0 and q['pair_bound']<=q['budget']
    r=len(P);weights=[0]*r
    for i,j in combinations(range(r),2):
        w=balanced_weight(r,i,j);weights[i]+=w;weights[j]+=w
    assert all(v==q['h'] for v in weights) and q['margin']>=1
    q['balanced_pair_bound']=sum(weights)//2;q['balanced_margin']=q['margin']-1
    out={'balanced_direct_product_checks':balanced_checks,'small_families' :casecount,'direct_product_checks':count,'largest_actual_ratio':max_ratio,'dense_family_analytic_parameters':q,'prime_count_independent_methods_agree':True,'dense_family_explicitly_enumerated':False}
    print(json.dumps(out,indent=2));Path(__file__).with_name('pair_results.json').write_text(json.dumps(out,indent=2)+'\n')
if __name__=='__main__':main()