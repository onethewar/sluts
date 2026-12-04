"""Exact finite checks of specified clone theorems; not Millennium proofs."""
from itertools import product, combinations
from collections import Counter, defaultdict
from random import Random
from math import prod, gcd, lcm
from fractions import Fraction as F
import json, sympy as sp
rng=Random(7082026)
counts=Counter()

def sat_count(n,clauses):
    factors=[]
    for c in clauses:
        scope=tuple(sorted({abs(i)-1 for i in c}))
        table={v:int(any(v[scope.index(abs(i)-1)]==(i>0) for i in c)) for v in product((0,1),repeat=len(scope))}
        factors.append((scope,table))
    width=0
    for x in range(n):
        hit=[(s,t) for s,t in factors if x in s]; factors=[(s,t) for s,t in factors if x not in s]
        s=tuple(sorted(set().union(*(set(s) for s,t in hit))-{x}));width=max(width,len(s))
        tab={}
        for v in product((0,1),repeat=len(s)):
            a=dict(zip(s,v)); z=0
            for b in (0,1):
                a[x]=b;z+=prod(t[tuple(a[i] for i in q)] for q,t in hit)
            tab[v]=z
        factors.append((s,tab))
    return prod(t[()] for s,t in factors),width
for _ in range(360):
    n=rng.randint(1,9); cs=[]
    for j in range(rng.randint(0,18)):
        cs.append(tuple((i+1)*rng.choice((-1,1)) for i in rng.sample(range(n),rng.randint(1,min(n,4)))))
    v,w=sat_count(n,cs)
    b=sum(all(any(a[abs(i)-1]==(i>0) for i in c) for c in cs) for a in product((0,1),repeat=n))
    assert v==b;counts['SAT_exact_count']+=1

for p in (5,7,11,13,17,19,23,29,31):
    for a,b in product(range(p),repeat=2):
        if (4*a**3+27*b*b)%p==0:continue
        N=1+sum((y*y-x*x*x-a*x-b)%p==0 for x,y in product(range(p),repeat=2))
        t=p+1-N;assert t*t<=4*p;counts['RH_elliptic_Hasse_checks']+=1
        # independent count using quadratic-residue multiplicities
        squares=Counter(y*y%p for y in range(p))
        assert N==1+sum(squares[(x**3+a*x+b)%p] for x in range(p));counts['RH_point_count_agreement']+=1

for _ in range(120):
    n=rng.randint(2,6); r=rng.randrange(1,n);U=sp.eye(n)
    for j in range(8):
        a,b=rng.sample(range(n),2);U[a,:]=U[a,:]+rng.choice((-2,-1,1,2))*U[b,:]
    C=U[:,:r];K=U.inv().T[:,r:];s=[rng.randint(1,4) for i in range(r)]
    A=C*sp.diag(*[v*v for v in s])*C.T
    co=A.charpoly().all_coeffs();leading=(-1)**r*co[r]
    assert A*K==sp.zeros(n,n-r) and leading==prod(v*v for v in s)*(K.T*K).det()
    minors=[abs(int(A.extract(i,j).det())) for i in combinations(range(n),r) for j in combinations(range(n),r)]
    assert gcd(*minors)==prod(v*v for v in s);counts['BSD_integral_rank_regulator_torsion']+=1

for d in product(range(1,5),repeat=4):
    a=[1]
    for k in d:
        b=[0]*(len(a)+k)
        for i,v in enumerate(a):
            for j in range(k+1):b[i+j]+=v
        a=b
    b=Counter(map(sum,product(*(range(k+1) for k in d))))
    assert a==[b[i] for i in range(sum(d)+1)] and a==a[::-1];counts['Hodge_monomial_basis']+=1

for n in range(2,17):
    for _ in range(12):
        raw=[rng.randint(1,6) for i in range(n)];raw=[raw[i]+raw[-i%n] for i in range(n)]
        mu=[F(v,2*sum(raw)) for v in raw];mu[0]+=F(1,2)
        eps=n*min(mu);assert 0<eps<=1 and sum(mu)==1
        v=[F(rng.randint(-9,9)) for i in range(n)];mean=sum(v)/n;v=[x-mean for x in v]
        w=[sum(mu[(i-j)%n]*v[j] for j in range(n)) for i in range(n)]
        assert sum(w)==0 and sum(x*x for x in w)<=(1-eps)**2*sum(x*x for x in v)
        assert sum(x*y for x,y in zip(v,w))>=0;counts['Yang_Mills_finite_convolution']+=1

y,t=sp.symbols('y t',real=True)
for k,c,nu in product(range(1,4),(-2,0,3),(1,2)):
    f=sp.exp(-nu*k*k*t)*sp.sin(k*(y-c*t))
    assert sp.simplify(sp.diff(f,t)+c*sp.diff(f,y)-nu*sp.diff(f,y,2))==0
    counts['Navier_Stokes_explicit_drift_shear']+=1

# Poincare control: construct sphere triangulations and check apex links.
def surface_ok(fs):
    vs=set().union(*map(set,fs));es=Counter(e for f in fs for e in combinations(sorted(f),2))
    assert all(v==2 for v in es.values())
    for v in vs:
        adj=defaultdict(set)
        for f in fs:
            if v in f:
                a,b=sorted(set(f)-{v});adj[a].add(b);adj[b].add(a)
        assert all(len(q)==2 for q in adj.values());seen=set();stack=[next(iter(adj))]
        while stack:
            u=stack.pop()
            if u not in seen:seen.add(u);stack.extend(adj[u]-seen)
        assert seen==set(adj)
    return len(vs)-len(es)+len(fs)
fs=[tuple(x) for x in combinations(range(4),3)]
for v in range(4,24):
    assert surface_ok(fs)==2
    apex=v+100;tet=[tuple(sorted(f+(apex,))) for f in fs]
    link=[tuple(x for x in f if x!=apex) for f in tet]
    assert surface_ok(link)==2;counts['Poincare_sphere_link_controls']+=1
    a,b,c=fs.pop(rng.randrange(len(fs)));fs.extend([(a,b,v),(b,c,v),(a,c,v)])
# negative control: 3x3 periodic triangulation of torus
fs=[]
for i,j in product(range(3),repeat=2):
    a=3*i+j;b=3*((i+1)%3)+j;c=3*i+(j+1)%3;d=3*((i+1)%3)+(j+1)%3
    fs.extend([(a,b,d),(a,c,d)])
assert surface_ok(fs)==0;counts['Poincare_torus_negative_control']+=1

# Erdős: synthetic valuation tokens and shared anchors.
def factors(a):return {int(p):int(e) for p,e in sp.factorint(a).items()}
def synthetic(A):
    M=max(A);D=Counter()
    for a in A:D.update(factors(a))
    E={}
    for p,v in D.items():
        e=[];i=1
        while v>0:
            q=M//i; k=0
            while q>=p:q//=p;k+=1
            assert k>0
            e.append(min(k,v));v-=e[-1];i+=1
        E[p]=e
    return D,E

def ceildiv(a,b):return -(-a//b)
def schedule(E,M):
    slots=[(p,i,e) for p,es in E.items() for i,e in enumerate(es)]
    pairs=[]
    for a,b in combinations(slots,2):
        p,i,e=a;q,j,f=b
        if p!=q and p**e*q**f<=M:pairs.append((p**e*q**f,a,b))
    used=set();out=[]
    for d,a,b in sorted(pairs,reverse=True):
        if a in used or b in used:continue
        c=sum(ceildiv(M,lcm(d,e)) for e,_,_ in out if gcd(d,e)>1)
        if M//d>=1+c:out.append((d,a,b));used.update((a,b))
    return out

def witness(A,E,W,x):
    M=max(A);B=set();assigned=defaultdict(dict)
    for d,a,b in W:
        for z in range(ceildiv(x+1,d)*d,x+M+1,d):
            if z not in assigned[a[0]] and z not in assigned[b[0]]:
                assigned[a[0]][z]=a[1];assigned[b[0]][z]=b[1];B.add(z);break
        else:raise AssertionError('anchor')
    for p,es in E.items():
        match=assigned[p];used=set(match.values())
        def aug(i,seen):
            q=p**es[i]
            for z in range(ceildiv(x+1,q)*q,x+M+1,q):
                if z in seen:continue
                seen.add(z)
                if z not in match or aug(match[z],seen):match[z]=i;return True
            return False
        for i in range(len(es)):
            if i not in used:assert aug(i,set())
        B.update(match)
    assert prod(B)%prod(A)==0 and len(B)<=sum(map(len,E.values()))-len(W)
    return len(B)

stats=Counter(); examples=[]
inputs=[[6,10,15,30]]
for _ in range(180):
    pool=rng.choice([[2,3,5,7,11],[3,5,7,11,13],[11,13,17,19,23,29]])
    A=set()
    while len(A)<rng.randint(5,12):
        A.add(prod(p**rng.randint(1,2 if p<8 else 1) for p in rng.sample(pool,rng.randint(2,min(4,len(pool))))))
    inputs.append(sorted(A))
for A in inputs:
    M=max(A);D,E=synthetic(A);W=schedule(E,M);base=sum(map(len,E.values()));new=base-len(W)
    stats['populations']+=1;stats['baseline_2n']+=base<=2*len(A);stats['hybrid_2n']+=new<=2*len(A)
    stats['baseline_bound_sum']+=base;stats['hybrid_bound_sum']+=new;stats['improved']+=bool(W)
    for x in (0,rng.randint(1,100000),rng.randint(10**6,10**7)):
        witness(A,E,W,x);counts['Erdos_direct_divisibility']+=1
    if base>2*len(A) and new<=2*len(A):examples.append(dict(A=A,E=E,anchors=[d for d,a,b in W],before=base,after=new))
print(json.dumps({'checks':counts,'erdos':stats,'rescued_examples':examples[:3]},indent=2))