from collections import Counter, defaultdict
from functools import lru_cache
from math import lcm, prod
from itertools import combinations
from random import Random
import json
from sympy import factorint

@lru_cache(None)
def fac(d): return {int(p):int(e) for p,e in factorint(d).items()}
def ceildiv(a,b): return (a+b-1)//b

def union_max(t, hs):
    # maximum number of multiples of at least one h in t consecutive integers
    hs=sorted(set(hs)); red=[]
    if hs and lcm(*hs)>12000:return t
    for h in hs:
        if not any(h%q==0 for q in red): red.append(h)
    return union_cached(t,tuple(red))
@lru_cache(None)
def union_cached(t,hs):
    if not hs:return 0
    if hs[0]==1:return t
    P=lcm(*hs)
    if P<=12000:
        z=[int(any(i%h==0 for h in hs)) for i in range(P)]
        q,r=divmod(t,P); s=sum(z[:r]); best=s
        for i in range(1,P):
            s+=z[(i+r-1)%P]-z[i-1];best=max(best,s)
        return q*sum(z)+best
    # Monotone fallback: no more than t positions can be blocked.
    # Keeping this fallback monotone makes reverse peeling exact for
    # the chosen sufficient condition, not for the underlying problem.
    return t

def cost(d,others,M,mode):
    t=M//d
    nbr=[(e,w) for e,w in others.items() if set(fac(d))&set(fac(e))]
    old=sum(min(w,ceildiv(M,lcm(d,e))) for e,w in nbr)
    if mode=='old':return old
    cap=sum(min(w,ceildiv(t,lcm(d,e)//d)) for e,w in nbr)
    if mode=='quotient':return cap
    # Group equal intersection moduli, with the multiplicity cap aggregated.
    g=Counter()
    for e,w in nbr:g[lcm(d,e)//d]+=w
    grouped=sum(min(w,ceildiv(t,h)) for h,w in g.items())
    return min(cap,grouped,union_max(t,tuple(g)))

def peel(W,M,mode):
    R=dict(W);out=[]
    while R:
        good=[]
        for d,w in R.items():
            if M//d>=w+cost(d,{e:v for e,v in R.items() if e!=d},M,mode):good.append(d)
        if not good:return None
        d=max(good);out.append(d);del R[d]
    return list(reversed(out))

def construct(A,W,order,x):
    M=max(A);I=range(x+1,x+M+1)
    tokens=defaultdict(list)
    for a in A:
        for p,e in fac(a).items():tokens[p].append(e)
    for p in tokens:tokens[p].sort(reverse=True)
    assigned=defaultdict(dict);B=set(); count=0
    # allocate exact token exponents (the test generator uses actual components)
    for d in order:
        w=W[d]; f=fac(d)
        for b in range(ceildiv(x+1,d)*d,x+M+1,d):
            if any(b in assigned[p] for p in f):continue
            for p,e in f.items():assigned[p][b]=e
            B.add(b);w-=1;count+=1
            if not w:break
        assert w==0,(A,W,d,x)
    assert count==sum(W.values())
    # Augment a partial matching of original tokens to interval positions.
    for p,E in tokens.items():
        match={}; unused=list(range(len(E)))
        for b,e in assigned[p].items():
            j=next(j for j in unused if E[j]==e);unused.remove(j);match[b]=j
        def augment(j,seen):
            d=p**E[j]
            # Existing representatives first, then other multiples.
            for pool in (sorted(B),range(ceildiv(x+1,d)*d,x+M+1,d)):
                for b in pool:
                    if b%d or b in seen:continue
                    seen.add(b)
                    if b not in match or augment(match[b],seen):match[b]=j;return True
            return False
        for j in unused:assert augment(j,set())
        B.update(match)
        assert len(match)==len(E)
    bound=sum(map(len,tokens.values()))-sum((len(fac(d))-1)*w for d,w in W.items())
    assert len(B)<=bound
    assert prod(B)%prod(A)==0
    return len(B)

def make_schedule(A,rng):
    W=Counter()
    for a in A:
        pp=[p**e for p,e in fac(a).items()];rng.shuffle(pp)
        if len(pp)<2 or rng.random()<.30:continue
        k=rng.randint(2,len(pp));W[prod(pp[:k])]+=1
    return W

def main():
    rng=Random(7082026);results=Counter();examples=[]
    # Triangle: all pair intersections have the same modulus.
    A=[6,10,15,30]; W=Counter({6:1,10:1,15:1}); M=max(A)
    assert cost(15,{6:1,10:1},M,'old')==2
    assert cost(15,{6:1,10:1},M,'union')==1
    assert all(M//d>=w+cost(d,{e:v for e,v in W.items() if e!=d},M,'union') for d,w in W.items())
    for order in __import__('itertools').permutations(W):
        for x in range(60):construct(A,W,order,x);results['triangle_checks']+=1
    # Explicit case where the first matched token must be reassigned.
    for x in range(48):construct([4,6,8],Counter({6:1}),[6],x);results['power_control_checks']+=1
    for i in range(600):
        pool=[2,3,5,7,11] if i%2==0 else [3,5,7,11,13]
        vals=set();target=rng.randint(4,12)
        while len(vals)<target:
            ps=rng.sample(pool,rng.randint(2,3));a=prod(p**(rng.randint(1,2) if p<=5 else 1) for p in ps)
            if a<=5000:vals.add(a)
        A=sorted(vals);M=max(A);W=make_schedule(A,rng)
        results['schedules']+=1
        orders={m:peel(W,M,m) for m in ('old','quotient','union')}
        bound=sum(len(fac(a)) for a in A)-sum((len(fac(d))-1)*w for d,w in W.items())
        for m,o in orders.items():
            if o is not None:
                results[m+'_peel']+=1
                if bound<=2*len(A):results[m+'_budget']+=1
            if all(M//d>=w+cost(d,{e:v for e,v in W.items() if e!=d},M,m) for d,w in W.items()):results[m+'_any_order']+=1
        if len(W)<=6 and results['ordering_checks']<40:
            from itertools import permutations
            def valid(o,m):
                prev={}
                for d in o:
                    if M//d<W[d]+cost(d,prev,M,m):return False
                    prev[d]=W[d]
                return True
            for m in orders:
                assert (orders[m] is not None)==any(valid(o,m) for o in permutations(W))
                results['ordering_checks']+=1
        if orders['old'] is not None:assert orders['union'] is not None
        if orders['quotient'] is not None:assert orders['union'] is not None
        if orders['union'] is not None:
            if orders['old'] is None and len(examples)<3:examples.append({'A':A,'weights':dict(W),'order':orders['union']})
            bound=sum(len(fac(a)) for a in A)-sum((len(fac(d))-1)*w for d,w in W.items())
            if bound<=2*len(A):results['union_2n']+=1
            for x in (0,rng.randrange(1,10**6),rng.randrange(10**8,10**9)):
                construct(A,W,orders['union'],x);results['random_direct_checks']+=1
    # Independently check union maxima on a small exact grid.
    for t in range(1,21):
        for hs in combinations(range(2,11),3):
            P=lcm(*hs);z=max(sum(any((x+j)%h==0 for h in hs) for j in range(t)) for x in range(P))
            assert union_max(t,hs)==z;results['independent_union_checks']+=1
    print(json.dumps({'counts':dict(results),'improvement_examples':examples},indent=2))
if __name__=='__main__':main()
