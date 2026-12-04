import random, itertools, json, math
from collections import Counter

def factors(a):
    p=2; f={}
    while p*p<=a:
        while a%p==0:f[p]=f.get(p,0)+1;a//=p
        p+=1
    if a>1:f[a]=1
    return f

def demands(A):
    c=Counter()
    for a in A:
        for p,e in factors(a).items():
            for j in range(1,e+1):c[p,j]+=1
    return c

def extend(A,I,B0):
    c=demands(A); B=set(B0); bound=len(B)
    for p in sorted({p for p,j in c}):
        t=max([0]+[v-sum(b%(p**j)==0 for b in B0) for (q,j),v in c.items() if q==p]);bound+=t
        # choose largest capped valuations, outside the original selection
        e=max(j for q,j in c if q==p)
        ranking=sorted((sum(b%p**j==0 for j in range(1,e+1)),b) for b in I if b not in B0)
        if t:B.update(b for _,b in ranking[-t:])
    assert len(B)<=bound
    assert all(sum(b%p**j==0 for b in B)>=v for (p,j),v in c.items())
    return B,bound

def matching(A,I,threshold=3):
    H=[a for a in A if len(factors(a))>=threshold]; owner={}
    def augment(a,seen):
        for b in I:
            if b%a or b in seen:continue
            seen.add(b)
            if b not in owner or augment(owner[b],seen):owner[b]=a;return True
        return False
    for a in sorted(H,key=lambda a:-len(factors(a))):augment(a,set())
    return owner

def trial(A,I,stats):
    B,bound=extend(A,I,());stats['empty_seed']+=1
    assert bound==sum(len(factors(a)) for a in A)
    if bound<=2*len(A):stats['average_omega_le_2']+=1;assert len(B)<=2*len(A)
    owner=matching(A,I); B2,bound2=extend(A,I,tuple(owner));stats['matched_seed']+=1
    assert bound2<=len(owner)+sum(len(factors(a)) for a in A if a not in owner.values())
    if len(owner)==sum(len(factors(a))>=3 for a in A):stats['all_high_omega_matched']+=1;assert len(B2)<=2*len(A)
    if bound2<bound:stats['bound_improved']+=1
    if bound2<=2*len(A)<bound:stats['new_2n_certificate']+=1
    # independently check actual product divisibility (not level counts)
    assert math.prod(B)%math.prod(A)==0 and math.prod(B2)%math.prod(A)==0
    stats['product_checks']+=2
    weighted=matching(A,I,2); B3,bound3=extend(A,I,tuple(weighted));stats['weighted_seed']+=1
    assert bound3<=len(weighted)+sum(len(factors(a)) for a in A if a not in weighted.values())
    assert math.prod(B3)%math.prod(A)==0;stats['product_checks']+=1
    if min(bound,bound2,bound3)<=2*len(A):stats['combined_2n_certificate']+=1
    if bound3<=2*len(A)<min(bound,bound2):stats['additional_2n_certificate']+=1
    if min(bound,bound2,bound3)<bound:stats['combined_improvement']+=1
    if min(bound,bound2,bound3)>2*len(A):stats['residual']+=1

if __name__=='__main__':
    rng=random.Random(708); stats=Counter()
    for M in range(2,10):
        for mask in range(1<<(M-2)):
            A=[a for a in range(2,M) if mask>>(a-2)&1]+[M]
            for start in range(1,31):trial(A,range(start,start+M),stats)
    for _ in range(1600):
        M=rng.randint(30,300); A=sorted(rng.sample(range(2,M),rng.randint(0,min(35,M-2))))+[M];s=rng.randint(1,1000000);trial(A,range(s,s+M),stats)
    for _ in range(400):
        M=rng.randint(60,400);pop=[a for a in range(2,M) if len(factors(a))>=2];A=rng.sample(pop,min(len(pop),rng.randint(4,22)))+[M];s=rng.randint(1,1000000);trial(A,range(s,s+M),stats)
    print(json.dumps(dict(stats),indent=2))