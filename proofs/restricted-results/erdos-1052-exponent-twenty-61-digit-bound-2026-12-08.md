# Erdős #1052 at 2-adic exponent twenty: a 61-digit lower bound
Founding research direction: BUGZ. AI-assisted proof and exact replay. 2026-12-08 UTC.

Let n be unitary perfect, have at most four exact odd singleton components, and satisfy v₂(n)=20. Then
  n ≥ 3524788504439619688522900018997327975447726031556514713436160.
This strengthens the [previous 53-digit bound](https://github.com/onethewar/sluts/blob/63649802604f67a0e52fc36a811bcdc6ae0426d3/proofs/restricted-results/erdos-1052-exponent-twenty-two-backbones-2026-12-08.md); it neither exhibits a unitary perfect number in the stratum nor resolves the [general finiteness question](https://www.erdosproblems.com/1052). The only scope is the stated v₂ and singleton assumption. Classical context: [Subbarao and Warren](https://doi.org/10.4153/CMB-1966-018-4) on unitary perfect numbers.

## Inherited exact leaf reduction
The previous proof splits the exponent-twenty cell into 228 necessary leaves, each containing an exact list E, and bulk labels H that may be absent or must appear with exponent at least five. All 2,3,5,7,13 exponents remain exact (20,1,1,1,1), and all remaining odd primes ≤101 occur either in E or H. Every leaf contains exact 11². The earlier lower divisor of each leaf is reconstructed by combining known incoming prime valuations and the odd-exponent prohibition for residue −1 modulo 3, as established in the previous proof.

## Refine lower divisors using outgoing valuation headroom
For a leaf, multiply the exact component-plus-one factors, including 4,6,8,14 and 2^20+1. For every exact target prime r, including 2 with budget 21 from 2n, let h_r be its remaining valuation headroom. Each unresolved prime power p^e cannot contribute more than h_r, so r^(h_r+1) does not divide p^e+1. Starting from its previous lower exponent for every mandatory prime p, raise that exponent to the first satisfying the necessary modular conditions; a loop limited at 128 uses 128 as a lower bound rather than asserting feasibility at 128. Two exact implementations are used: one advances modular residues; the other computes powers and divides the full exact known product to recover its spent valuations. This raises individual divisors on 173/228 leaves while leaving the branchwise minimum divisor D unchanged.

## Exact small-multiplier exclusion
Put M=(103·107)^2. If n<D M for its leaf, then at most one prime outside the refined required set can occur. Every omitted odd prime at most 101 lies in H, is at least 17, and costs at least 17^5>107²; others are at least 103 and distinct, so the product of any two omitted components is at least (103·107)^2. Thus a candidate below D M comprises exact components, exponent increases on the mandatory unresolved primes, and either no optional prime or a single p^e<M. Generate all optional prime powers under M by the sieve to sqrt(M−1), using exponent ≥5 for bulk p ≤101 and ≥2 otherwise. The code's fixed exponent cap 29 is exhaustive since even 3^30>M. This uses no upper bound on the primes/exponents of n outside this tested interval.

For each choice, enumerate all upward exponent increments whose multiplier stays below M, allowing even inadmissible parities or secondary valuation violations (safe overcoverage). Then reject unless the exact identity product(p^e+1)=2n holds. The first enumerator carries descending integer budget quotients and compares literal products. The second reverses exponent order, carries multiplicative cost, and compares exact rational unitary abundance to 2. Both exclude all 514,601 leaf/configuration records: 361,032 in the 31² branch and 153,569 in the 41² branch. These are records, not necessarily distinct integers across leaves. Consequently n≥D M in each leaf. Taking the branch minima gives
* 31² branch: 9157862462001363040338681201396847713455030953523461312695285841920.
* 41² branch: 3524788504439619688522900018997327975447726031556514713436160.

Before→after: 53→61 digits at the overall floor, a factor 121,462,441. Exact independent arithmetic, not external refereeing. Measured .094 s divisor refinement and 7.959 s matched enumeration; generation and packaging are unmetered. Next: valuations separating the remaining ≥2 optional-prime possibilities, or analyze v₂≥24. No prize, expenditure, or submission claim. The private cycle replay also preserves the intermediate one-new-prime exclusion threshold and the inherited source files.

### Reproduction
Use the inherited branch and independent verifier in the previous proof. With those and their two leaf outputs next to the following files, run: python3 refine.py && python3 one.py.

### refine.py
```python
import extract, branch, independent
from collections import Counter
from math import prod
from fractions import Fraction
import json,time
T=time.perf_counter()
base=extract.base
def spent_A(E):
 c=Counter()
 for v in [4,6,8,14,2**20+1]+[p**e+1 for p,e in E]:
  c.update(dict(branch.factor(v)))
 return c
def refine(leaves,alt):
 new={}
 for i,(E,H,U) in enumerate(leaves):
  model,old=extract.raw_divisor(E,H)
  known={2:21,3:1,5:1,7:1,13:1,**dict(E)}
  F=[4,6,8,14,2**20+1]+[p**e+1 for p,e in E]
  if alt:
   allprod=prod(F); V={p:independent.vp(allprod,p) for p in known}
  else:V=spent_A(E)
  lim=[p**(e+1-V[p]) for p,e in known.items()]
  # Exponent schedules for unknown required components, and independent
  # outgoing constraints into the fixed (already exact) prime budgets.
  eA={}
  for p,L in model.items():
   if p in known:eA[p]=L;continue
   if alt:
    for e in range(L,128):
     z=p**e+1
     if all(z%d for d in lim):break
    else:e=128
   else:
    residues=[pow(p,L,d) for d in lim]
    for e in range(L,128):
     if all(z!=(d-1) for z,d in zip(residues,lim)):break
     residues=[z*p%d for z,d in zip(residues,lim)]
    else:e=128
   eA[p]=e
  n=base*prod(p**e for p,e in eA.items())
  # Test a product budget: each fixed required component's first exponent
  # dominates its unitary abundance. Any unlisted component has p > 101
  # or p in bulk and exponent >=5, and contributes (1+1/p^e).
  if alt:
   ar=Fraction(128,65)*Fraction(2**20+1,2**20)
   for p,e in eA.items():ar*=Fraction(p**e+1,p**e)
  else:
   ar=Fraction(128,65)*Fraction(2**20+1,2**20)*Fraction(prod(p**e+1 for p,e in eA.items()),prod(p**e for p,e in eA.items()))
  # To reach 2 each unknown component supplies at least its prime power cost.
  # All unlisted p^e <= a proposed threshold are checked by a separate inventory.
  new[i]=(old,n,sorted(eA.items()),str(ar))
 return new
A=refine(extract.leaves,False);B=refine([(e,h,0) for e,h in extract.other],True);assert A==B
out=[]
for b in (31,41):
 R=[v for j,v in A.items() if dict(extract.leaves[j][0]).get(b)==2]
 print(b,'leaves',len(R),'strict gains',sum(o<n for o,n,e,a in R),'before',min(o for o,n,e,a in R),'after',min(n for o,n,e,a in R))
 out.append((b,min(n for o,n,e,a in R)))
print('total comparisons',len(A),'strict gains',sum(o<n for o,n,e,a in A.values()),'time',time.perf_counter()-T)
open('refined.json','w').write(json.dumps(A)+'\n')
```

### one.py
```python
import json,time
from math import prod,isqrt
from fractions import Fraction
import extract
T=time.perf_counter()
L=json.load(open('refined.json'))
known0={2:20,3:1,5:1,7:1,13:1}
# For each leaf if any optional prime occurs, it costs >=103^2:
# every odd prime <=101 outside the exact list or known singletons is bulk.
# All are >=17, since 11 is exact, and 17^5 > 103^2.
M=(103*107)**2
def primes(N):
 a=bytearray(b"\x01")*(N+1);a[:2]=b"\x00"*2
 for j in range(2,isqrt(N)+1):
  if a[j]:a[j*j::j]=b"\x00"*(((N-j*j)//j)+1)
 return [i for i in range(2,N+1) if a[i]]
P=primes(isqrt(M-1))
stats={}
for i,(E,H,U) in enumerate(extract.leaves):
 old,n,Enew,ar=L[str(i)]
 fixed={**known0,**dict(E)}
 opt=sorted((p,e) for p,e in Enew if p not in fixed)
 # n/d equals an integer product of upward prime-power increments.
 # If n/D<M, at most one omitted prime is possible.
 # Therefore enumerate every coordinate subject to the integer factor limit.
 scans=[0,0]; sol=[]
 known_primes=set(fixed)|{p for p,e in opt}
 extras=sorted({p**e for p in P if p not in known_primes for e in range(5 if p<=101 else 2,30) if p**e<M})
 assert all(p in H for p in P if p<=101 and p not in known_primes)
 def primary(k,budget,F,R):
  if k==len(opt):
   scans[0]+=1
   if prod(v+1 for v in F)==2*prod(F):sol.append(R)
   return
  p,e=opt[k];g=1
  while g<=budget:
   primary(k+1,budget//g,F+[p**e*g],R+[g]);g*=p
 F=[p**e for p,e in fixed.items()]
 assert n==prod(F)*prod(p**e for p,e in opt)
 primary(0,M-1,F,[])
 for w in extras:primary(0,(M-1)//w,F+[w],[])
 # Independent exact rational enumeration with coordinate order reversed
 # and comparison in abundance space. Check all candidates including odd
 # exponents and any that violate earlier outgoing budgets (safe overcoverage).
 def alt(j,C,A):
  if j<0:
   scans[1]+=1
   assert A!=2
   return
  p,e=opt[j];R=p**e
  while R//p**e * C<M:
   alt(j-1,R//p**e*C,A*Fraction(R+1,R))
   R*=p
 seed=Fraction(prod(q+1 for q in F),prod(F))
 alt(len(opt)-1,1,seed)
 for w in extras:alt(len(opt)-1,w,seed*Fraction(w+1,w))
 assert not sol and scans[0]==scans[1]
 b=31 if fixed.get(31)==2 else 41
 stats.setdefault(b,[]).append((n*M,scans[0],len(opt)))
for b,R in stats.items():
 print('branch',b,'leaves',len(R),'fully excluded candidates',sum(t for _,t,_ in R),'after',min(n for n,t,k in R))
print('exact matched candidates',sum(t for R in stats.values() for n,t,k in R),'seconds',time.perf_counter()-T)
```
