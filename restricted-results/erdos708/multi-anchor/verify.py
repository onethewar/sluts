from itertools import combinations
from functools import lru_cache
from collections import Counter
from math import prod
from random import Random
import json
from pathlib import Path
from sympy import factorint

@lru_cache(None)
def factors(a): return {int(p):int(e) for p,e in factorint(a).items()}

def plan(A):
    M=max(A); n=len(A)
    P=sorted(set().union(*(factors(a) for a in A)))
    E=[[e for e in sorted((factors(a).get(p,0) for a in A),reverse=True) if e] for p in P]
    r=list(map(len,E)); s=len(P)
    # Exact subset DP for small prime support only.
    assert s<=12
    @lru_cache(None)
    def block(mask):
        ids=[i for i in range(s) if mask>>i&1]; t=0; ds=[]
        for j in range(1,max(r[i] for i in ids)+1):
            d=prod(P[i]**E[i][j-1] for i in ids if j<=r[i])
            if j*d>M: break
            ds.append(d);t=j
        return t+sum(max(0,r[i]-t) for i in ids),tuple(ds)
    @lru_cache(None)
    def dp(mask):
        if not mask:return 0,()
        bit=mask&-mask; sub=mask; best=(10**12,())
        while sub:
            if sub&bit:
                c,_=block(sub);v,rest=dp(mask^sub)
                if c+v<best[0]:best=(c+v,(sub,)+rest)
            sub=(sub-1)&mask
        return best
    cost,parts=dp((1<<s)-1)
    # Best single ranked block plus prime singles; older modulus anchor is a different test.
    base=sum(r)
    single=min(base,*(block(m)[0]+sum(r[i] for i in range(s) if not (m>>i&1)) for m in range(1,1<<s)))
    return P,E,cost,[(m,block(m)[1]) for m in parts],base,single

def construct(A,x,pl):
    P,E,cost,parts,*_=pl; M=max(A); B=set()
    def multiple(d,used):
        for b in range((x//d+1)*d,x+M+1,d):
            if b not in used:return b
        raise AssertionError((A,x,d,used))
    for mask,ds in parts:
        chosen=[]
        for d in ds:chosen.append(multiple(d,set(chosen)))
        B.update(chosen)
        for i,p in enumerate(P):
            if not(mask>>i&1):continue
            used=set(chosen[:len(E[i])]);t=min(len(ds),len(E[i]))
            for e in E[i][t:]:used.add(multiple(p**e,used))
            B.update(used)
    assert len(B)<=cost and prod(B)%prod(A)==0
    return len(B)

def anchor_baseline(A):
    # Exact inherited one-modulus bound, with prime-only fallback.
    M=max(A);n=len(A); F=[factors(a) for a in A]; base=sum(map(len,F));best=base
    P=set().union(*F)
    # Every modulus can be stripped of extraneous prime factors for an upper estimate,
    # but residue admissibility can change, so enumerate all moduli exactly.
    for m in range(1,M+1):
        fm=factors(m)
        c=n+sum(sum(e>fm.get(p,0) for p,e in f.items()) for f in F)
        if c>=best:continue
        if max(Counter(a%m for a in A).values())<=M//m:best=c
    return best

def run():
    rng=Random(70820261203); rows=[];checks=0
    # Fixed prime pool, deliberately choose input sets rich in common factors.
    pools=[(2,3,5,7,11,13),(5,7,11,13,17,19),(11,13,17,19,23,29),(29,31,37,41,43,47)]
    cases=[]
    for P in pools:
        for k in (2,3,4):
            full=list(map(prod,combinations(P,k)))
            cases.append(tuple(full))
            for _ in range(30):cases.append(tuple(sorted(rng.sample(full,rng.randint(2,len(full))))))
    cases=list(dict.fromkeys(cases))
    failures=[]
    for A in cases:
        pl=plan(A); P,E,cost,parts,base,single=pl;n=len(A);counts=[]
        for x in [0,rng.randrange(1,10**8),prod(P)-1]:
            counts.append(construct(A,x,pl));checks+=1
        rows.append(dict(n=n,M=max(A),base=base,single=single,multi=cost,max_actual=max(counts)))
        if cost>2*n:failures.append((A,cost))
    hard=tuple(sorted(map(prod,combinations((11,13,17,19,23,29),3))))
    pl=plan(hard);hard_old=anchor_baseline(hard);hard_counts=[construct(hard,x,pl) for x in [0,1,1234567,prod(pl[0])-1]];checks+=4
    # Exhaustive small sets with at most five prime factors across the input.
    small=0
    for n in range(1,10):
        for A in combinations(range(2,11),n):
            pl=plan(A);construct(A,rng.randrange(1000000),pl);checks+=1;small+=1
    results={'rich_distinct_inputs':len(rows),'prime_only_pass':sum(r['base']<=2*r['n'] for r in rows),'single_ranked_block_pass':sum(r['single']<=2*r['n'] for r in rows),'multi_ranked_blocks_pass':sum(r['multi']<=2*r['n'] for r in rows),'direct_product_checks':checks,'small_inputs':small,'hard':{'A':hard,'n':len(hard),'M':max(hard),'old_single_modulus_bound':hard_old,'prime_only_bound':sum(len(factors(a)) for a in hard),'multi_bound':plan(hard)[2],'blocks':[[[p for i,p in enumerate(plan(hard)[0]) if mask>>i&1],ds] for mask,ds in plan(hard)[3]],'actual_sizes':hard_counts},'first_ranked_failure':failures[0] if failures else None}
    print(json.dumps(results,indent=2));Path(__file__).with_name('results.json').write_text(json.dumps(results,indent=2)+'\n')
if __name__=='__main__':run()