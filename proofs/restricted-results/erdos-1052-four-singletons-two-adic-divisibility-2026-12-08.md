# Erdős #1052: a fourth power of two is forced outside the known four-singleton examples
Founding research direction: BUGZ. AI-assisted proof and exact replay. Recorded 2026-12-08T12:00:29Z (system clock, not notarized).

**Restricted theorem.** Let n be unitary perfect, with at most four odd prime factors of exponent one. If n is neither 6, 60, 90 nor 87360, then v₂(n) is divisible by 4. Equivalently no such remaining number has 2-adic exponent 2 modulo 4. There is no bound on n, its odd prime factors, or their exponents. The [full Erdős #1052 question](https://www.erdosproblems.com/1052) asks whether only finitely many unitary perfect numbers exist, and remains open. Compare [Subbarao–Warren](https://doi.org/10.4153/CMB-1966-018-4) and the [formal source statement](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/1052.lean). Neither priority nor Lean kernel verification is claimed.

## Proof
From the [singleton-count theorem](https://github.com/onethewar/sluts/blob/23f1ff379fd64b0b4726979a1574ef17ef2cb977/proofs/restricted-results/erdos-1052-singleton-exponent-constraint-2026-12-08.md), the remaining n has precisely the odd singletons 3, 5, 7, 13 and a=v₂(n) even. Suppose a=2 mod 4. The [local budget theorem](https://github.com/onethewar/sluts/blob/fe1dcca4a3c6b20a88000bd2c3f3e7e9b5189a0c/proofs/restricted-results/erdos-1052-four-singletons-local-budgets-2026-12-08.md) forces a≥22 and exact components 11², 19², 29², 31², 41², and excludes 17².

Write the defining identity product_(p^e∥n)(p^e+1)=2n. The singleton contributions 5+1 and 13+1 use the full 3- and 7-valuations on the right. The factor 2^a+1 uses the full 5-valuation because a≡2 mod 4. Finally 31²+1=2·13·37 and 41²+1=2·29² exhaust 13 and 29. Thus no further q=p^e may have q+1 divisible by any of 3,5,7,13,29. If any listed factor overspends, there is already no solution. Every unknown odd prime exponent is at least 2, and at least 3 for 17. The singleton contribution to the abundancy product product_(p^e∥n)(1+p^(−e)) is exactly 128/65.

For each remaining odd prime through N=400000, except the five exact squares, choose the least e among 2,…,8 (start at 3 for p=17) passing the five spent-prime tests. If none pass, put e=9 without requiring it to pass. For a mandatory square choose e=2. This yields a valid upper product if we include factors for every allowed prime, including primes that may actually be absent, because every actual factor is bounded by the corresponding factor and all such factors exceed one. The power of two contributes at most 1+2^(−22). The tail is bounded by exp(1/(2N))≤2N/(2N−1): log(1+p^(−e))≤1/p², and the sum over odd integers >N is at most (1/2)∫_N^∞dx/x² by integrating the convex function over disjoint intervals of length two centered at these odd integers.

The primary code does no floating point. At scale S=10²⁴ initialize U=ceil(128S/65); multiply by a factor 1+1/q using U←U+ceil(U/q), which preserves an upper enclosure. At the end include the power-of-two and tail factors in the same way. For all five spent valuations it returns
    U = 1999996572626818803746556 < 2S.
This contradicts abundancy 2, closing both remaining classes a=2,10 mod 12 (the previous theorem already excluded a=6 mod 12). Thus 4 divides a.

## Independent check and matched ablation
The second implementation generates primes by trial division and uses a log-sum enclosure instead of multiplying. For 0≤x≤1 it bounds log(1+x) above by x−x²/2+x³/3, and bounds log(65/64) below by the four-term alternating polynomial. Values are rounded outward at the same scale using exact rational operations. It independently agrees on all 12 decisions and exponent histograms for the three chosen cutoffs and four budget sets. At N=400000 the two ablated bounds (allowing an extra 29 factor or an extra 13 factor on the numerator side) exceed the threshold, so each retained budget matters to this matched certificate.

A second tail estimator makes the same proof possible already at N=40000: e=2 tail primes must be in one of 6240 coprime residues r mod W=79170=2·3·5·7·13·29 not excluded by p²≡−1 mod 5,13,29. In each such progression, with first a>N, summing 1/p² over all progression integers is at most 1/a²+1/(Wa) by monotone integration. For the e≥3 tail use the sum over all odd integers, at most 1/(4N²). Allow overcounting between the tails. This yields exact scaled log bound 15502853619230586882323, strictly below 15504186352094014485677, the floor of the lower threshold. The short prefix uses 4,198 instead of 33,855 factor contributions, with an explicitly counted 6,240-residue tail check. This is not a timing or speed superiority claim.

Before → after: eight residual valuation classes in the inherited split → six not excluded here. The two excluded classes accounted for every surviving a=2 mod 4 case, leaving 0/2 in that branch. No new number was found and the remaining a=0 mod 4 branch is not settled. Measured primary .296 s for 12 cells and independent 1.108 s with extra wheel cells; derivation and packaging not separately timed. No prize claim, eligibility confirmation, payment, or external referee verification.

## Reproduction
Extract exact.py and audit.py, use Python 3 standard library and assertions enabled:
```
python exact.py > exact.json
python audit.py
```


### exact.py

```python
import json
from math import isqrt
from time import perf_counter
from fractions import Fraction as Q
N=400000
S=10**24
Pr=bytearray(b'\1')*(N+1);Pr[:2]=b'\0\0'
for i in range(2,isqrt(N)+1):
 if Pr[i]:Pr[i*i:N+1:i]=b'\0'*((N-i*i)//i+1)
P=[i for i in range(3,N+1,2) if Pr[i] and i not in (3,5,7,13)]
mandatory={11,19,29,31,41}
def ceiling(x,y):return (x+y-1)//y
def branch(sp,N0=N,tag=''):
 U=ceiling(128*S,65);counts={};forced={};ops=0
 for p in P:
  if p>N0:break
  if p in mandatory:e=2
  else:
   e=3 if p==17 else 2
   while e<9:
    ops+=sum(1 for _ in sp)
    if all(pow(p,e,r)!=r-1 for r in sp):break
    e+=1
  counts[e]=counts.get(e,0)+1
  if p<50:forced[p]=e
  U+=ceiling(U,p**e)
 U+=ceiling(U,2**22)
 # Bound the sum 1/n² over odd n>N0 by 1/(2*N0).
 # exp(t) <= 1/(1-t), t=1/(2*N0).
 U+=ceiling(U,2*N0-1)
 return dict(tag=tag,N=N0,U=U,scale=S,rejected=U<2*S,exponents=counts,low=forced,ops=ops)
L=[]
for n in [1999,40000,N]:
 for r in [(3,5,7,13,29),(3,5,7,13),(3,5,7,29),(3,5,7)]:
  L.append(branch(r,n,str(r)))
print(json.dumps(L,indent=2))
assert next(row for row in L if row["N"]==N and row["tag"]==str((3,5,7,13,29)))["U"] == 1999996572626818803746556
for r in L: print(r['tag'],r['N'],r['U'],r['rejected'],file=__import__('sys').stderr)
```

### audit.py

```python
from fractions import Fraction as F
from math import isqrt,gcd,prod
from collections import Counter
from functools import lru_cache
from time import perf_counter
from json import load
S=10**24
mand={11,19,29,31,41};skip={3,5,7,13}
spent=(3,5,7,13,29)
old=load(open('exact.json'))
def put(x):return (x.numerator*S+x.denominator-1)//x.denominator
def safe_upper(e,p):
 q=p**e
 return put(F(6*q*q-3*q+2,6*q**3))
def prime_prefix(n):
 P=[2]
 for k in range(3,n+1,2):
  r=isqrt(k);v=True
  for p in P:
   if p>r:break
   if k%p==0:v=False;break
  if v:P.append(k)
 return P[1:]
pts=prime_prefix(400000)
def permitted(p,e,r):
 z=1
 for _ in range(e):z=(z*p)%r
 return z+1!=r
def least(p,sp):
 if p in mand:return 2
 return next((e for e in range(3 if p==17 else 2,9) if all(permitted(p,e,r) for r in sp)),9)
threshold=S*(F(1,64)-F(1,2*64**2)+F(1,3*64**3)-F(1,4*64**4))
def run(N,sp,wheel):
 s=safe_upper(22,2)
 count=Counter()
 for p in pts:
  if p>N:break
  if p in skip:continue
  e=least(p,sp);s+=safe_upper(e,p);count[e]+=1
 if wheel:
  W=prod([2,3,5,7,13,29]);T=0;n=0
  for r in range(W):
   if gcd(r,W)!=1 or any((r*r+1)%q==0 for q in [5,13,29]):continue
   a=N+1+(r-(N+1))%W;n+=1
   T+=put(F(1,a*a))+put(F(1,W*a))
  s+=T+put(F(1,4*N*N))
 else:
  s+=put(F(1,2*N));n=0
 return s,dict(count),n
for rec in old:
 sp=tuple(map(int,rec['tag'][1:-1].split(',')));s,c,_=run(rec['N'],sp,False)
 assert c=={int(k):v for k,v in rec['exponents'].items()}
 assert (s<threshold)==rec['rejected']
print(len(old),'independent logarithmic decisions and exponent histograms agree; primes',len(pts))
for N in [1999,4000,8000,12000,16000,20000,40000,400000]:
 s,c,r=run(N,spent,True)
 if N==40000: assert s==15502853619230586882323 and s<threshold
 print(N,r,sum(c.values()),s,int(threshold),s<threshold)
```
