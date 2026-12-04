import sys
sys.set_int_max_str_digits(0)
from sympy import Matrix, diag, symbols, primerange
from sympy.ntheory.modular import crt
from fractions import Fraction
from itertools import combinations, product
from math import prod
from collections import Counter
import json
from pathlib import Path
s=symbols('s'); counts=Counter()
# All nullities and all permitted vanishing orders through dimension 10.
for m in range(1,11):
 for k in range(1,m+1):
  for d in range(k,m+1):
   lengths=[d-k+1]+[1]*(k-1)
   A=diag(*([diag(*([1]*(l-1)+[0])) for l in lengths]+([Matrix.eye(m-d)] if m>d else [])))
   B=diag(*([Matrix(l,l,lambda i,j:int(j==(i+1)%l)) for l in lengths]+([Matrix.zeros(m-d)] if m>d else [])))
   assert m-A.rank()==k
   assert (A+s*B).det().expand()==(-1)**(d-k)*s**d
   counts['matrix_pencils']+=1
# Actual arithmetic witnesses: independently evaluate all p-adic valuations by division.
def vp(b,p):
 e=0
 while b%p==0:b//=p;e+=1
 return e
primes=list(primerange(1000,1200)); examples=[]
for r in [2,3,5,10,20]:
 A=primes[:r];M=max(A); offsets=list(range(M//2,M//2+r))
 for H in [1,2,r,2*r,100]:
  x,period=map(int,crt([p**(H+1) for p in A],[p**H-i for p,i in zip(A,offsets)])); x+=period
  for p,i in zip(A,offsets):
   vals=[vp(x+j,p) for j in range(1,M+1)]
   assert vals[i-1]==H and sum(vals)==H
   counts['crt_prime_rows']+=1
  B=[x+i for i in offsets]; assert prod(B)%prod(A)==0
  # Disjoint singleton supports force these coordinates, hence exact optima.
  counts['crt_instances']+=1
  examples.append({'n':r,'M':M,'H':H,'fractional':str(Fraction(r,H)),'integer':r,'capped_fractional':r,'x_digits':len(str(x))})
# Capping does not generally remove gaps. Find a small exact witness, using LP only to propose, rational arithmetic to certify.
import numpy as np
from scipy.optimize import linprog
from sympy import factorint
from random import Random
rng=Random(7081204); gap=None
for _ in range(2500):
 M=rng.randint(5,14); A=sorted(set(rng.sample(range(2,M),rng.randint(1,M-2)))|{M}); x=rng.randrange(0,100000)
 D=Counter()
 for a in A:D.update(factorint(a))
 ps=sorted(D); b=list(range(x+1,x+M+1)); V=[[min(D[p],vp(j,p)) for j in b] for p in ps]; dem=[D[p] for p in ps]
 lp=linprog(np.ones(M),A_ub=-np.array(V),b_ub=-np.array(dem),bounds=(0,1),method='highs')
 if not lp.success:continue
 y=[Fraction(float(z)).limit_denominator(10000) for z in lp.x]; lam=[Fraction(float(-z)).limit_denominator(10000) for z in lp.ineqlin.marginals]
 if not all(0<=z<=1 for z in y) or not all(z>=0 for z in lam):continue
 if not all(sum(v*z for v,z in zip(row,y))>=d for row,d in zip(V,dem)):continue
 dual=sum(l*d for l,d in zip(lam,dem))-sum(max(0,sum(l*row[i] for l,row in zip(lam,V))-1) for i in range(M))
 f=sum(y)
 if dual!=f:continue
 counts['exact_capped_lp']+=1
 K=next(k for k in range(M+1) if any(all(sum(row[i] for i in S)>=d for row,d in zip(V,dem)) for S in combinations(range(M),k)))
 counts['integer_optima']+=1
 if K > -(-f.numerator//f.denominator):
  gap={'A':A,'x':x,'primes':ps,'D':dem,'V':V,'primal':[str(z) for z in y],'dual':[str(z) for z in lam],'f':str(f),'K':K};break
assert gap is not None
# SAT generator: forced x1, all other pairs in redundant clauses. Check exact count and all primal edges.
for m in range(3,15):
 clauses=[(0,)]+[(0,i,j) for i,j in combinations(range(1,m),2)]
 edges={e for c in clauses for e in combinations(c,2)};assert len(edges)==m*(m-1)//2
 sat=sum(all(any(bits[i] for i in c) for c in clauses) for bits in product([0,1],repeat=m));assert sat==2**(m-1)
 counts['sat_width_families']+=1
 counts['sat_assignments']+=2**m
out={'counts':dict(counts),'crt_examples':examples,'capped_gap':gap}
Path(__file__).with_name('results.json').write_text(json.dumps(out,indent=2));print(json.dumps(out,indent=2))