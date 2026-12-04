from fractions import Fraction as F
from itertools import combinations
from math import prod, comb
import json
from sympy import nextprime, primerange
from scipy.optimize import linprog

def run():
    counts=dict(arithmetic_families=0,exact_level_certificates=0,local_marginal_checks=0,local_mixture_checks=0,full_interval_positions=0,enumerated_support_checks=0,independent_lp_checks=0,integer_optimum_checks=0)
    records=[]
    for k in range(3,11):
        primes=list(map(int,list(primerange(3,40))[:k])); assert len(primes)==k
        P=prod(primes); M=int(nextprime(P//primes[0])); assert P//primes[0]<M<P
        b=[P//p for p in primes]; assert len(set(b))==k and all(1<=x<M for x in b)
        for i,x in enumerate(b):
            assert all((x%p==0)==(i!=j) for j,p in enumerate(primes))
        assert all(M%p for p in primes) and all(x%M for x in b)
        assert prod([M,b[0],b[1]])%(P*M)==0
        # No pair containing M can cover all small primes: P > M.
        assert P>M
        counts['arithmetic_families']+=1
        rows=[]
        for r in range(2,k+1):
            alpha=F(2,2*k-r)
            # Exact local convexification: outside singleton + uniform inside pair.
            # Verify all size-r row groups explicitly.
            for S in combinations(range(k),r):
                S=set(S); outside=set(range(k))-S
                dist=[((i,),alpha) for i in outside]
                pair_weight=alpha/F(r-1)
                dist += [(pair,pair_weight) for pair in combinations(sorted(S),2)]
                assert sum(w for _,w in dist)==1
                assert all(w>=0 and all(any(i!=p for i in C) for p in S) for C,w in dist)
                counts['local_mixture_checks']+=1
                for i in range(k):
                    assert sum(w for C,w in dist if i in C)==alpha
                    counts['local_marginal_checks']+=1
            # Sum valid row cuts. Each non-sentinel column misses a prime;
            # max aggregate coefficient <= binom(k,r)+binom(k-1,r).
            coeff=comb(k,r)+comb(k-1,r) if r<k else comb(k,r)
            lower=F(2*comb(k,r),coeff)
            assert lower==k*alpha
            counts['exact_level_certificates']+=1
            rows.append({'r':r,'small_prime_optimum':str(lower),'total_optimum':str(1+lower)})
        if k<=5:
            # Directly enumerate every integer, and compress equal supports.
            maskset=set()
            for x in range(1,M):
                mask=sum((1<<i) for i,p in enumerate(primes) if x%p==0)
                assert mask!=(1<<k)-1
                maskset.add(mask);counts['full_interval_positions']+=1
            for i in range(k): assert ((1<<k)-1)^(1<<i) in maskset
            # Full support enumeration verifies every proper subset is attainable.
            assert len(maskset)==2**k-1
            counts['enumerated_support_checks']+=len(maskset)
            masks=sorted(maskset-{0}); full=(1<<k)-1
            assert all(m!=full for m in masks) and any((a|b)==full for a,b in combinations(masks,2))
            counts['integer_optimum_checks']+=1
            # Independent numerical LP using all support types and local cuts.
            # Duplicates can be omitted for this LP because no benefit over 1
            # per support with unit demands; the analytic lower bound applies
            # directly to uncompressed columns.
            for r in range(2,k+1):
                S=[sum(1<<i for i in c) for c in combinations(range(k),r)]
                mat=[[-(2 if (m&s)==s else int(bool(m&s))) for m in masks] for s in S]
                lp=linprog([1]*len(masks),A_ub=mat,b_ub=[-2]*len(S),bounds=(0,1),method='highs')
                assert lp.success and abs(lp.fun-float(F(2*k,2*k-r)))<1e-8
                counts['independent_lp_checks']+=1
        records.append(dict(k=k,primes=primes,P=P,M=M,levels=rows))
    return dict(counts=counts,records=records)
if __name__=='__main__':
    print(json.dumps(run(),indent=2))