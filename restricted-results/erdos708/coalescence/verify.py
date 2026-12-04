import math, random, json, collections
from pathlib import Path
from itertools import combinations

def factors(a):
    z=[]; p=2
    while p*p<=a:
        if a%p==0:
            q=1
            while a%p==0: a//=p; q*=p
            z.append((p,q))
        p+=1
    if a>1:z.append((a,a))
    return z

def certificate(A,L,mode='conflict',choice='largest',reverse=False):
    M=max(A); n=len(A); F=collections.defaultdict(list); R=[]
    for a in A:
        fs=factors(a)
        p,q=(max(fs,key=lambda x:x[1]) if choice=='largest' else max(fs,key=lambda x:x[0]))
        F[p].append(q)
        v=a//q
        if v>1:R.append((v,[r for r,s in fs if r!=p]))
    def multiples(d):
        return range((-L)%d,M,d)
    used={}
    for p,qs in F.items():
        S=set()
        for q in sorted(qs,reverse=True):
            it=multiples(q)
            x=next((x for x in (reversed(it) if reverse else it) if x not in S),None)
            assert x is not None
            S.add(x)
        used[p]=S
    B=set().union(*used.values())
    if mode=='disjoint' and any(M//v<len(B)+i for i,(v,ps) in enumerate(sorted(R,reverse=True),1)):return None
    adj=[]
    for v,ps in R:
        forbid=B if mode=='disjoint' else set().union(*(used.get(p,set()) for p in ps))
        adj.append([x for x in multiples(v) if x not in forbid])
    owner={}
    def augment(i,seen):
        for x in adj[i]:
            if x in seen:continue
            seen.add(x)
            if x not in owner or augment(owner[x],seen):owner[x]=i;return True
        return False
    for i in sorted(range(len(R)),key=lambda i:len(adj[i])):
        if not augment(i,set()):return None
    B.update(owner)
    assert len(B)<=2*n
    assert math.prod(L+x for x in B)%math.prod(A)==0
    return B

def run():
    rng=random.Random(708); cases=[]
    for i in range(3000):
        M0=rng.randint(40,600); n=rng.randint(2,min(65,M0-1)); pop=list(range(2,M0+1));
        if i%3==0: pop=sorted(pop,key=lambda a:len(factors(a)),reverse=True)[:max(n,M0//4)]
        A=sorted(rng.sample(pop,n)); M=max(A)
        L=rng.randint(1,10**8) if i%2 else math.lcm(*A)-rng.randrange(M)
        if L<=0:L+=math.lcm(*A)
        cases.append(('mixed',A,L))
    for k in [3,4,5]:
        for P in [[2,3,5,7,11,13,17],[11,13,17,19,23,29],[17,19,23,29,31,37]]:
            A=sorted(math.prod(t) for t in combinations(P,k)); M=max(A)
            if M>5000000:continue
            for j in range(12):cases.append(('aligned',A,math.prod(P)-rng.randrange(M)))
    for i in range(2000):
        M=rng.randint(60,750); n=rng.randint(max(2,M//5),min(150,(M-1)//2)); pool=sorted(range(2,M),key=lambda a:len(factors(a)),reverse=True)[:max(n-1,M//3)]; A=sorted(rng.sample(pool,n-1)+[M]); L=rng.randint(1,10**8) if i%2 else math.lcm(*A)-rng.randrange(M); cases.append(('dense_nontrivial',A,L))
    stats=collections.defaultdict(collections.Counter); failures=[]
    for label,A,L in cases:
        n=len(A); M=max(A); C=stats[label]; C['instances']+=1
        C['prime_only']+=sum(len(factors(a)) for a in A)<=2*n
        C['trivial']+=M<=2*n
        b=certificate(A,L,'disjoint'); C['disjoint_rank']+=b is not None
        best=certificate(A,L); C['conflict']+=best is not None
        if best is None:
            for choice,rev in [('largest',True),('prime',False),('prime',True)]:
                best=certificate(A,L,choice=choice,reverse=rev)
                if best is not None:break
        C['portfolio']+=best is not None
        if best is None and M<=2*n:
            best=set(range(M)); assert math.prod(L+x for x in best)%math.prod(A)==0
        C['portfolio_plus_full_interval']+=best is not None
        C['direct_checks']+=int(b is not None)+int(best is not None)
        if best is not None:C['chosen_sum']+=len(best)
        elif len(failures)<10:failures.append(dict(A=A,L=L))
    out={'stats':{k:dict(v) for k,v in stats.items()},'failures':failures}
    print(json.dumps(out,indent=2));Path(__file__).with_name('results.json').write_text(json.dumps(out,indent=2)+'\n')
if __name__=='__main__':run()