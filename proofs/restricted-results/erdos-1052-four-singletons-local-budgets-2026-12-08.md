# Erdős #1052 | Local valuation budgets force additional prime squares in the four-singleton case

Founding research direction: BUGZ. AI-assisted derivation and exact internal replay. 2026-12-08T10:03:23Z.

**Restricted theorem.** Suppose a unitary perfect number n has at most four odd primes occurring to exponent one and n is not 6, 60, 90 or 87360. Write a=v₂(n). Then 11² is an exact component of n, 61 divides n, and a is not 6 modulo 12. If 17² is not an exact component, then 19² is exact and 181 divides n. If also a≡2 mod 4, then 29², 31² and 41² are all exact components, 37 and 421 divide n, and a≥22. No size bound on n or the higher powers is imposed. Neither this class nor the full [Erdős #1052 finiteness question](https://www.erdosproblems.com/1052) is resolved.

## Proof: retain the small valuation budgets when bounding the unknown tail

Use the [preceding singleton-cap theorem](https://github.com/onethewar/sluts/blob/23f1ff379fd64b0b4726979a1574ef17ef2cb977/proofs/restricted-results/erdos-1052-singleton-exponent-constraint-2026-12-08.md): the four odd singleton primes are exactly 3, 5, 7, 13, a is even and ≥12, and at least one of 11², 17² occurs. For a unitary perfect number the product of all (prime power + 1) equals 2n. The four singleton factors give abundance 128/65. On the right, the budgets of 3, 5, 7 and 13 are each one. On the left, 5+1 exhausts 3, and 13+1 exhausts 7. No extra component q can therefore have q+1 divisible by 3 or 7; q+1 also cannot be divisible by 25 or 169. Record the remaining two possible expenditures of each q as (1 if 5 divides q+1, 1 if 13 divides q+1).

For each residue r∈{0,2,4,6,8,10} of a modulo 12, use a₀=12+r to bound (1+2^{-a}). If a≡2 mod 4, then 5 divides 2^a+1 and the residual 5-budget is zero. If a≡6 mod 12, then 13 divides 2^a+1 and its residual budget is zero. Otherwise the respective capacity is at most one. This only enlarges the upper bound if 2^a+1 happens to spend more than one, in which case the number would already be impossible.

For each prime p≤1999 outside {3,5,7,13}, and for each fixed choice of which of 11²/17² are exact, take the largest factor 1+1/p^e consistent with each pair of expenditures. Nonmandatory primes may be absent (factor 1, zero expenditure). Check exponents 2 through 8 exactly, skipping exponent two when a prime square is denied in an ablation. For e≥9, the factor is at most 1+1/p⁹; allow this conservative upper amount in all four expenditure classes, even those not achievable by actual exponents. For a mandatory square, instead use its exact expenditure and factor. Multiplicative dynamic programming keeps the largest exact product in each of four total-budget cells (each capacity 0 or 1). This is an upper bound by induction over the prime list. For p>1999, ignore their expenditures and bound their combined factors by 4000/3999, using the integral of x⁻² over the intervals of length two around remaining odd numbers and e^t≤1/(1−t). Multiplication by the singleton and power-of-two factors gives an upper ceiling even if large primes would further consume scarce valuations. Every contradiction below uses exact comparison with 2, not rounded decimal thresholds.

## Exact decisions and resulting factor obligations

The accompanying certificate (two arithmetically independent optimizations) checks 18 main cells:
- 17² present without 11²: all six r rejected (including impossible budget combinations). Thus 11² is mandatory; 11²+1=2·61.
- 11² present without 17²: r=6 rejected (ceiling <1.998474), the other five cells are not rejected by this envelope. If 19² is denied in any of those five, its cell is rejected. Hence 19² is exact and 19²+1=2·181.
- Both squares present: r=2,6,10 are already incompatible with the 5 expenditure of 17²+1. The three other cells are not rejected by this envelope. All surviving branches therefore avoid a≡6 mod 12.

When a≡2 mod 4, only the 11²-present/17²-absent branch remains, with r=2 or10. Denying any one of 29²,31²,41² also contradicts the abundance ceiling in either cell. Exactness is part of every denial, so each is mandatory simultaneously. Since 29²+1=2·421, 31²+1=2·13·37, and 41²+1=2·29², the first two factors force 421 and 37; additionally the latter two exhaust the 13 and 29 budgets from those sources. Counting 11,19,29,31,41 and their forced distinct extra primes 37,61,181,421 gives at least nine higher-exponent odd components. With the existing singleton valuation sum 7, a+1≥16. Hence a≡2 mod 4 implies a≥18; excluding residue 6 modulo 12 rules out 18 and gives a≥22. This proves all claims. Surviving branches are only necessary conditions, not constructed solutions.

## Scorecard and reproducibility
Classical context: [Subbarao–Warren](https://doi.org/10.4153/CMB-1966-018-4), [Wall's fifth unitary perfect number](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/B1919CB85AE1D97A7BAD3842B6E2AFB4/S000843950006598Xa.pdf/div-class-title-the-fifth-unitary-perfect-number-div.pdf), and the [formal original statement](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/1052.lean). Prior work already uses prime-factor forcing and abundancy; this is a new verified restricted step in the BUGZ ledger, not a priority claim.
- Before → after: 12 classes compatible with the previously known congruence conditions → 8 classes not excluded, 4 newly ruled out. Of the 18 displayed cells, 10 are rejected including six already impossible from the prior 5-budget. A further 11/64 single-square ablations prove the additional necessary exact components in the surviving cells.
- Both methods agree on 82/82 exact rational digest checks (18 cells and 64 deletions). The alternate method first takes the best factor with zero expenditure for each optional prime, handles exact mandatory expenditures separately, then optimizes ratios over at most two selected primes spending the remaining budgets. It does not use the four-cell DP. The verified finite prime prefix contains 298 primes after the four singleton removals. The upper tail is analytical, not a component-size or integer cutoff.
- Run python primary.py >final.json; python audit.py (standard library). Measured 0.982 s primary and 0.349 s independent optimizer; exploratory original two scripts measured 0.158 s for the main-only experiment and an additional pre-digest trial (unmetered in this report). Reasoning, retrieval, review and packaging uninstrumented. No Lean certification, new unitary perfect number, prize eligibility or payment established.
- Next: exploit the new spent 13/29 and outstanding forced prime quotas, and use the congruence-dependent factors of 2^a+1 to reduce the eight residual classes further. No defensible ETA for full finiteness.

### primary.py

```python
from fractions import Fraction as Q
from math import isqrt
from itertools import product
import json
from hashlib import sha256
def tag(x):return sha256((str(x.numerator)+"/"+str(x.denominator)).encode()).hexdigest()
def primes_to(n):
 a=[True]*(n+1);a[:2]=[False,False]
 for i in range(2,isqrt(n)+1):
  if a[i]:
   for j in range(i*i,n+1,i):a[j]=False
 return [i for i in range(3,n+1,2) if a[i]]
base=Q(128,65)
N=1999
p_list=[p for p in primes_to(N) if p not in (3,5,7,13)]
tail=Q(2*(N+1),2*(N+1)-1)
def raw(q):
 if (q+1)%3==0 or (q+1)%7==0 or (q+1)%25==0 or (q+1)%169==0:return None
 return (int((q+1)%5==0),int((q+1)%13==0))
def options(p,bits,denied=None):
 active={11:bits[0],17:bits[1]}.get(p)
 if active:
  return {raw(p*p):Q(p*p+1,p*p)}
 d={(0,0):Q(1)}
 for e in range(3 if active is False or p==denied else 2,9):
  q=p**e;r=raw(q)
  if r is not None:d[r]=max(d.get(r,Q(0)),Q(q+1,q))
 # Round every unseen high-exponent class outward, including impossible classes.
 # This only enlarges a maximum and dominates all e>=9.
 q=p**9
 for r in product(range(2),repeat=2):d[r]=max(d.get(r,Q(0)),Q(q+1,q))
 return d
def go(bits,denied=None):
 d={(0,0):Q(1)};ops=0
 for p in p_list:
  nxt={}
  for (a,b),v in d.items():
   for (x,y),f in options(p,bits,denied).items():
    r=(a+x,b+y)
    if max(r)<=1:nxt[r]=max(nxt.get(r,Q(0)),v*f);ops+=1
  d=nxt
 return d,ops
rows=[];force=[]
for bits in [(True,False),(False,True),(True,True)]:
 D,ops=go(bits)
 for residue in (0,2,4,6,8,10):
  a=12+residue
  budget=(int(residue%4!=2),int(residue!=6))
  valid={r:v for r,v in D.items() if r[0]<=budget[0] and r[1]<=budget[1]}
  ub=(max(valid.values(),default=Q(0))*tail*base*(1+Q(1,2**a)))
  rows.append(dict(bits=bits,a=a,mod=residue,budget=budget,max=float(ub),digest=tag(ub),reject=ub<2,states=len(valid),ops=ops))
 for p in [q for q in p_list if 17<q<=47]:
  D,ops=go(bits,p)
  for residue in (0,2,4,6,8,10):
   old=next(t for t in rows if t['bits']==bits and t['mod']==residue)
   if old['reject']:continue
   a=old['a'];bd=old['budget']
   y=max((v for r,v in D.items() if r[0]<=bd[0] and r[1]<=bd[1]),default=Q(0))*tail*base*(1+Q(1,2**a))
   force.append(dict(bits=bits,mod=residue,p=p,forced=y<2,max=float(y),digest=tag(y),ops=ops))
print(json.dumps({'primes':len(p_list),'rows':rows,'force':force},indent=2))
```

### audit.py

```python
from fractions import Fraction as Q
from math import prod,isqrt
from hashlib import sha256
from itertools import product
from functools import lru_cache
import json
N=1999
p_list=[p for p in range(3,N+1,2) if all(p%d for d in range(3,isqrt(p)+1,2)) and p not in (3,5,7,13)]
L=json.load(open('final.json'));assert len(p_list)==L['primes']
@lru_cache(None)
def option(p,missing):
 t={r:Q(p**9+1,p**9) for r in product(range(2),repeat=2)}
 for e in range(8,2+missing-1,-1):
  if any(pow(p,e,m)==m-1 for m in (3,7,25,169)):continue
  r=(pow(p,e,5)==4,pow(p,e,13)==12);q=p**e
  t[r]=Q(q+1,q)
 return t
def upper(row):
 b5,b13=row['budget'];m=Q(1);w5=[];w13=[];wB=[]
 p_off=row.get('p')
 for p in p_list:
  if (p==11 and row['bits'][0]) or (p==17 and row['bits'][1]):
   q=p*p;assert all((q+1)%m0 for m0 in (3,7,25,169))
   b5-=int((q+1)%5==0);b13-=int((q+1)%13==0);m*=Q(q+1,q)
   continue
  missing=int((p==11 or p==17 or p==p_off))
  T=option(p,missing)
  g=T[0,0];m*=g
  w5.append((T[1,0]/g,p));w13.append((T[0,1]/g,p));wB.append(T[1,1]/g)
 if b5<0 or b13<0:return Q(0)
 u=Q(1)
 A=sorted(w5,reverse=True)[:2];B=sorted(w13,reverse=True)[:2]
 if b5:u=max(u,A[0][0])
 if b13:u=max(u,B[0][0])
 if b5 and b13:u=max(u,max(wB),max(x*y for x,p in A for y,q in B if p!=q))
 return m*u*Q(4000,3999)*Q(128,65)*(1+Q(1,2**row['a']))
A=L['rows'];extra=L['force']
for r in A:assert r['a']==12+r['mod']
for r in extra:
 b=next(q for q in A if q['bits']==r['bits'] and q['mod']==r['mod'])
 r.update(a=b['a'],budget=b['budget'])
for r in A+extra:
 x=upper(r);dg=sha256((str(x.numerator)+"/"+str(x.denominator)).encode()).hexdigest()
 assert dg==r['digest'] and (x<2)==r.get('reject',r.get('forced'))
print(len(A),'main branches checked,',len(extra),'single-square ablations checked; all exact rational digests agree')
```
