from collections import Counter
from fractions import Fraction as F
from itertools import product, combinations
from random import Random
from math import prod
import json
import numpy as np
import sympy as s
from scipy.optimize import linprog
rng=Random(7081204)
C=Counter(); gaps=[]; improvements=Counter()
def truth(clauses,b):
    return all(any(b[abs(l)-1]==(l>0) for l in cl) for cl in clauses)
# Condition a cutset of k variables, then solve a chain by a 2-state DP.
for _ in range(80):
    k=rng.randint(0,3); m=rng.randint(2,7); n=k+m; clauses=[]
    for j in range(m-1):
        for z in range(rng.randint(1,4)):
            vs=[k+j+1,k+j+2]
            if k and rng.randrange(2):vs.append(rng.randint(1,k))
            clauses.append(tuple(v*rng.choice([-1,1]) for v in vs))
    count=0
    for u in product([0,1],repeat=k):
        dp=[1,1]
        for j in range(m-1):
            relevant=[cl for cl in clauses if max(map(abs,cl))==k+j+2]
            dp=[sum(dp[a] for a in (0,1) if truth(relevant,u+(0,)*j+(a,b))) for b in (0,1)]
        count+=sum(dp)
    brute=sum(truth(clauses,b) for b in product([0,1],repeat=n))
    assert count==brute;C['sat_cutset']+=1
# Parsimonious occurrence splitting.
for _ in range(40):
    clauses=[tuple(v*rng.choice([-1,1]) for v in rng.sample(range(1,5),rng.randint(1,3))) for j in range(4)]
    uses={v:[] for v in range(1,5)}; new=[]; t=0
    for cl in clauses:
        cc=[]
        for l in cl:
            t+=1;uses[abs(l)].append(t);cc.append(t if l>0 else -t)
        new.append(tuple(cc))
    for slots in uses.values():
        if len(slots)>1:new.extend((-a,b) for a,b in zip(slots,slots[1:]+slots[:1]))
    if any(not x for x in uses.values()):continue # unused variables need free copies, handled in proof
    assert max(Counter(abs(l) for cl in new for l in cl).values())<=3
    assert sum(truth(clauses,b) for b in product([0,1],repeat=4))==sum(truth(new,b) for b in product([0,1],repeat=t));C['sat_occurrence']+=1
# Nonsymmetric integral pencil identity; compute det at m+1 points independently.
z=s.symbols('z')
def unimod(m):
    X=s.eye(m)
    for j in range(8):
        a,b=rng.sample(range(m),2)
        X[a,:]=X[a,:]+rng.choice([-2,-1,1,2])*X[b,:]
    if rng.randrange(2):X[0,:]=-X[0,:]
    return X
for _ in range(100):
    m=rng.randint(2,5);r=rng.randrange(m+1);k=m-r;P=unimod(m);Q=unimod(m)
    vals=[rng.randint(1,5) for i in range(r)];D=s.diag(*(vals+[0]*k));A=P.inv()*D*Q.inv()
    B=s.Matrix(m,m,[rng.randint(-3,3) for i in range(m*m)])
    U=Q[:,r:];V=P.T[:,r:]
    coeff=s.interpolate([(i,(A+i*B).det()) for i in range(m+1)],z).expand()
    target=P.det()*Q.det()*prod(vals)*(V.T*B*U).det()
    assert coeff.coeff(z,k)==target and all(coeff.coeff(z,i)==0 for i in range(k));C['bsd_pencil']+=1
    if target==0:C['bsd_degenerate']+=1
# Exact Yang--Mills clone: finite interacting spin model, rational heat-bath.
for n in range(2,6):
  for b in (1,2,3,4):
    states=list(product([0,1],repeat=n))
    def prob(x,i):
        nei=[j for j in (i-1,i+1) if 0<=j<n]
        w=[b**sum(x[j]==v for j in nei) for v in (0,1)]
        return F(w[1],sum(w))
    def weight(x):return b**sum(x[i]==x[i+1] for i in range(n-1))
    influence=[[F(0) for j in range(n)] for i in range(n)]
    for x in states:
      for j in range(n):
        y=x[:j]+(1-x[j],)+x[j+1:]
        for i in range(n):
            if i!=j:influence[i][j]=max(influence[i][j],abs(prob(x,i)-prob(y,i)))
        a=prob(x,j);c=prob(y,j)
        assert a==c
        assert weight(x)*(a if y[j] else 1-a)==weight(y)*(c if x[j] else 1-c);C['heatbath_balance']+=1
    alpha=max(sum(influence[i][j] for i in range(n)) for j in range(n))
    for x in states:
      for j in range(n):
        y=x[:j]+(1-x[j],)+x[j+1:]
        exp=F(n-1,n)+sum(abs(prob(x,i)-prob(y,i)) for i in range(n) if i!=j)/n
        assert exp<=1-(1-alpha)/n;C['heatbath_coupling']+=1
    C['heatbath_models']+=1;C['heatbath_positive_bound']+=alpha<1
# Navier--Stokes invariant-subspace algebra, no numerical PDE solver.
x,y,z=s.symbols('x y z');coords=(x,y,z)
for _ in range(20):
    psi=sum(rng.randint(-3,3)*x**i*y**j for i in range(3) for j in range(3));w=sum(rng.randint(-3,3)*x**i*y**j for i in range(3) for j in range(3))
    u=[s.diff(psi,y),-s.diff(psi,x),w]
    assert s.expand(sum(s.diff(u[i],coords[i]) for i in range(3)))==0
    for f in u:
        assert s.expand(sum(u[i]*s.diff(f,coords[i]) for i in range(3))-u[0]*s.diff(f,x)-u[1]*s.diff(f,y))==0
    C['ns_algebra']+=1
# Poincare genus-one gluing: reduce meridian column (p,q) to (0, +/-1).
for p in range(-12,13):
  for q in (-1,1):
    for r in range(-4,5):
      for t in range(-4,5):
        G=s.Matrix([[p,r],[q,t]])
        if abs(G.det())!=1:continue
        H=s.Matrix([[1,-p*q],[0,1]])*G
        assert H[:,0]==s.Matrix([0,q]) and abs(H.det())==1;C['genus_one_matrix']+=1
# Erdos LP: exact rational primal/dual checks and restricted rounding.
def val(a,p):
    t=0
    while a%p==0:a//=p;t+=1
    return t
for trial in range(220):
    M=rng.randint(5,15) if trial<140 else rng.randint(16,80)
    A=sorted(rng.sample(range(2,M),rng.randint(1,min(8,M-2)))+[M]);n=len(A);x0=rng.randint(0,20000)
    ps=sorted(s.factorint(prod(A)));D=[val(prod(A),p) for p in ps];V=[[min(d,val(x0+j,p)) for j in range(1,M+1)] for p,d in zip(ps,D)]
    lp=linprog(np.ones(M),A_ub=-np.array(V),b_ub=-np.array(D),bounds=(0,1),method='highs')
    assert lp.success
    v=[F(float(a)).limit_denominator(10**6) for a in lp.x];lam=[F(-float(a)).limit_denominator(10**6) for a in lp.ineqlin.marginals]
    assert all(0<=a<=1 for a in v) and all(a>=0 for a in lam)
    assert all(sum(a*b for a,b in zip(row,v))>=d for row,d in zip(V,D))
    scores=[sum(lam[i]*V[i][j] for i in range(len(ps))) for j in range(M)]
    dual=sum(a*b for a,b in zip(lam,D))-sum(max(F(0),a-1) for a in scores)
    assert sum(v)==dual;C['lp_exact_primal_dual']+=1
    whole=[j for j,a in enumerate(v) if a==1]; frac=[j for j,a in enumerate(v) if 0<a<1];rounded=whole+frac
    assert len(frac)<=len(ps) and all(sum(row[j] for j in rounded)>=d for row,d in zip(V,D))
    assert len(rounded)<=int(sum(v).__ceil__())+len(ps)-1
    best=None
    for k in range(len(frac)+1):
        for S in combinations(frac,k):
            T=whole+list(S)
            if all(sum(row[j] for j in T)>=d for row,d in zip(V,D)):
                best=T;break
        if best is not None:break
    assert best is not None and prod(x0+j+1 for j in best)%prod(A)==0
    C['lp_integer_witness']+=1; C['lp_rounded_budget']+=len(rounded)<=2*n; C['lp_repaired_budget']+=len(best)<=2*n
    improvements['round_all_total']+=len(rounded);improvements['fractional_subset_total']+=len(best);improvements['strict_improvement']+=len(best)<len(rounded)
    if M<=15:
        opt=next(k for k in range(M+1) if any(all(sum(row[j] for j in T)>=d for row,d in zip(V,D)) for T in combinations(range(M),k)))
        assert dual<=opt<=len(best);C['lp_exact_integer_comparison']+=1
        if dual<opt:
            C['lp_integrality_gap']+=1
            if opt>dual.__ceil__():
                C['lp_gap_above_ceiling']+=1
                if not improvements.get('gap_above_ceiling_example'):
                    improvements['gap_above_ceiling_example']={'A':A,'offset':x0,'fractional':str(dual),'integer':opt}
            if len(gaps)<5:gaps.append({'A':A,'offset':x0,'fractional':str(dual),'integer':opt,'x':{str(x0+j+1):str(a) for j,a in enumerate(v) if a},'lambda':{str(p):str(a) for p,a in zip(ps,lam)}})
print(json.dumps({'counts':dict(C),'rounding':dict(improvements),'gap_examples':gaps},indent=2))