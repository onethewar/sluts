# Erdős #1052 at v₂(n)=20: a 78-digit lower bound using exact optional-component closure

Founding research direction: BUGZ. AI-assisted proof and exact replay. UTC: 2026-12-09T01:03:52Z.

**Theorem.** If n is unitary perfect, (v_2(n)=20), and at most four odd prime powers in n have exponent one, then
`n ≥ 148010654644700702815466197902094684487672728030624212281719659032843318722560.`
This is a 78-digit floor, strengthening the previous 61-digit bound on the same stratum by an exact factor of 41,991,357,625,649,041. It does not establish any solution in the stratum or finiteness in [Erdős #1052](https://www.erdosproblems.com/1052). Classical context: [Subbarao–Warren](https://doi.org/10.4153/CMB-1966-018-4).

## 1. Recover exact leaves and charge their own divisor
Use [the 228-leaf reduction](https://github.com/onethewar/sluts/blob/63649802604f67a0e52fc36a811bcdc6ae0426d3/proofs/restricted-results/erdos-1052-exponent-twenty-two-backbones-2026-12-08.md) and [its independent headroom refinement](https://github.com/onethewar/sluts/blob/57eb03990ab42dd90b02c754cd4e5a39882a8046/proofs/restricted-results/erdos-1052-exponent-twenty-61-digit-bound-2026-12-08.md). These provide for each leaf exact components E, mandatory lower exponents, and optional bulk labels through prime 101. All four odd singleton primes 3,5,7,13 are fixed. No additional component at a prime at most 101 can occur at exponent below five unless it is already exact or mandatory on that leaf. The fixed component 5 contributes 5+1 and exhausts the 3-adic budget of 2n, so every optional or unresolved (pequiv-1pmod3) exponent must be even. The least refined whole divisor among the leaves is
`D0 = 29019575725796748054181621617478673719785740445941760.`

Let (M=(103cdot107cdot109cdot113cdot127cdot131)^2) and (B=D_0 M). To exclude n<B, a leaf with divisor (Dge B) is impossible. There are 30 other leaves. If that leaf contains six distinct optional prime-power components, their product is at least M: every optional prime through 101 costs at least (17^5>131²), while the other optional components have distinct prime bases at least 103 and exponent at least two. Since mandatory components only increase the product relative to D, at most five optional components occur below B. Use the leaf-specific multiplier budget (lfloor(B-1)/D
floor), not the global M for each leaf.

## 2. Enumerate without a Cartesian product of optional prime powers
Enumerate mandatory exponent increments within this multiplier budget, respecting the necessary parity stated above and keeping exact powers unchanged. For a partially enumerated mandatory assignment, let its abundance be the ratio (A/N=prod (p^e+1)/p^e) over its assigned components. The largest remaining mandatory abundance is attained by setting every unresolved component to its lower exponent. Each optional prime power is at least (103²), so even five such factors contribute at most ((1+1/103²)^5). Reject a partial branch if the product of these two ceilings and the current abundance is strictly below two. This is a ceiling only, not a sufficient feasibility condition.

For a complete mandatory assignment below B, let c be the remaining multiplicative budget and again write its abundance as a/n (not necessarily reduced). The no-optional case is checked directly. If (age2n) and an extra factor is demanded, it cannot give equality. Otherwise, if exactly (kge2) optional factors remain, order their numerical prime powers increasingly and let w be the next. Then both
`w^k≤c,qquad a(w+1)^k≥2n w^k`
are necessary. The predicate becomes harder as w increases, so the search can stop at the first failure; p-base collisions and forbidden parities are pruned separately. For a nonterminal w, the condition (w≤sqrt{M-1}) is automatic, so trial generation only needs primes at most the integer fourth root of (M-1). Terminal exact prime powers are tested by integer nth roots and primality of the root by trial division over the same sieve. If one optional factor remains its value is forced:
`w=a/(2n-a).`
Reject if this is not an admissible integer prime power inside the budget. Thus this step does not enumerate loosely bounded optional pairs.

## 3. Second exact method and result
For separate verification reverse the mandatory coordinate order. When two optional factors u,v remain at abundance a/n<2, put (delta=2n-a). The equation is equivalent to
`(delta u-a)(delta v-a)=2an.`
For each possible smaller u satisfying the product and abundance ceilings, test whether (delta u-a) is a positive divisor of (2an); divide and then test the recovered v exactly. This is different from deriving a single terminal abundance ratio after each prefix. It shares the independently justified sieve, leaf reduction and upper-ceiling rules; it is not an outside audit.

The two traversals checked the same 2,575 surviving mandatory vectors, after ceiling pruning. The first executed 75,392 optional recursion states and 33,309 terminal algebra tests; the second 15,957 states, 59,435 exact two-factor prefixes, and 847 single-term tests. No equality survived. Thus n≥B. The baseline and the new calculation exclude intervals, not a fixed percentage of the unbounded finiteness problem; no new unitary perfect number or prize claim. The private artifact has the full exact data, inheritance and zero/five-factor positive controls. Code below has no dependencies beyond Python 3 and the two mathematical JSON files from the previous proof replay (exact-leaves.json and refined.json). The finite control separately compares against brute force on all 438 surrogate target abundances, including 164 positives.

Next: retain the adaptive cutoff and search the next arity on this same stratum or transfer the forced-component argument to (v_2(n)ge24). Exact reference: C151 lower bound factor and deck inputs are preserved; no external referee or scientific priority claim.

## Replay

Place the two inputs generated by the linked prior proof alongside this script, then run `python3 solve.py 5`. This proof only asserts the reported cap, not any higher command-line choice.

```python
import json,math,bisect,sys
from math import prod,isqrt
from fractions import Fraction
from collections import Counter
from pathlib import Path
from time import perf_counter
T=perf_counter()
leaf=json.loads(Path('exact-leaves.json').read_text())
ref=json.loads(Path('refined.json').read_text())
md=min(z[1] for z in ref.values())
RMAX=int(sys.argv[1]) if len(sys.argv)>1 else 3
allp=(103,107,109,113,127,131,137,139,149,151)
assert 2<=RMAX<=9
scale_primes=allp[:RMAX+1]
assert 17**5>scale_primes[-1]**2
M=prod(scale_primes)**2
LIMIT=md*M
known0={2:20,3:1,5:1,7:1,13:1}
PMAX=isqrt(isqrt(M-1))
sieve=bytearray(b'\1')*(PMAX+1)
sieve[:2]=b'\0\0'
for j in range(2,isqrt(PMAX)+1):
 if sieve[j]:sieve[j*j::j]=b'\0'*(((PMAX-j*j)//j)+1)
P=[i for i,v in enumerate(sieve) if v]
V=[]
for p in P:
 if p<17:continue
 e=5 if p<=101 else 2
 while p**e<=isqrt(M-1):
  if p%3!=2 or e%2==0:V.append((p**e,p))
  e+=1
V.sort()
def opts(fixed):
 return [q for q in V if q[1] not in fixed]
def root(n,e):
 a,b=1,1<<((n.bit_length()+e-1)//e)
 while a+1<b:
  z=(a+b)//2
  if z**e<=n:a=z
  else:b=z
 return b if b**e<=n else a
def terminal_power(v,fixed,seq,positive):
 if not v or v<=positive:return False
 for e in range(2,v.bit_length()):
  p=root(v,e)
  if p**e!=v or p<17 or p in fixed or p in seq or (p<=101 and e<5) or (p%3==2 and e%2):continue
  if all(p%q for q in P if q*q<=p):return True
 return False
def vault(v):
 # A necessary bound for a mandatory exponent schedule.
 return 1 if v%3!=2 else 2
def run(alt):
 stats=Counter(); dist={}
 for i,(E,H) in enumerate(leaf):
  old,D,model,_=ref[str(i)]
  cap=(LIMIT-1)//D
  if cap<1:continue
  fixed={**known0,**dict(E)}
  X=[(p,e) for p,e in model if p not in fixed]
  F=list(fixed.items())
  A=prod(p**e+1 for p,e in F)
  N=prod(p**e for p,e in F)
  known={**fixed,**dict(X)}
  assert D==N*prod(p**e for p,e in X)
  assert all(p in H for p in P if 11<=p<=101 and p not in known)
  O=opts(known); powers=[w for w,p in O]
  lb=103**2
  L=Counter()
  def term(a,n,c,k,last,seq):
   L['optional_nodes']+=1
   d=2*n-a
   if d==0:
    assert k!=0,('solution with no additional component',i)
    return
   if d<0 or k==0:return
   # The remaining smallest component has value w and every other
   # component has at least as large a value. Up to k raised locally.
   size0=max(last+1,lb)
   if a*(size0+1)**k < 2*n*size0**k:return
   if k==1:
    L['single_tests']+=1
    y,dv=divmod(a,d)
    assert dv or y>c or y<lb or not terminal_power(y,known,seq,last)
    return
   if k==2 and alt:
    for row in range(bisect.bisect_right(powers,last),len(O)):
     u,p=O[row]
     if u*u>c or a*(u+1)**2<2*n*u*u:break
     if p in seq:continue
     L['pair_prefixes']+=1
     U=d*u-a
     if U<=0:continue
     q,r=divmod(2*a*n,U)
     if r:continue
     y,rr=divmod(q+a,d)
     assert rr or y>c//u or y<=u or not terminal_power(y,known,(*seq,p),u)
     L['factor_matches']+=1
    return
   j=bisect.bisect_right(powers,last)
   for rr in range(j,len(O)):
    w,p0=O[rr]
    if w**k>c or a*(w+1)**k<2*n*w**k:break
    if p0 in seq:continue
    term(a*(w+1),n*w,c//w,k-1,w,(*seq,p0))
  if alt:X.reverse()
  suffix=[Fraction(1)]*(len(X)+1)
  for j in range(len(X)-1,-1,-1):
   w=X[j][0]**X[j][1];suffix[j]=suffix[j+1]*Fraction(w+1,w)
  def dfs(j,A0,N0,c):
   L['mandatory_nodes']+=1
   # Geometric abundance ceilings ignore correlations and may overcover.
   S=suffix[j]
   if A0*S.numerator*(lb+1)**RMAX<2*N0*S.denominator*lb**RMAX:return
   if j==len(X):
    L['mandatory_leaves']+=1
    assert A0!=2*N0,('solution',i)
    if A0<2*N0:
     for k in range(1,RMAX+1):term(A0,N0,c,k,0,())
    return
   p,e=X[j];g=1;p0=p**e;step=p**vault(p)
   while g<=c:
    w=p0*g; dfs(j+1,A0*(w+1),N0*w,c//g);g*=step
  # The lower exponent has even parity where mod 3 forces it or round
  # up only for traversal (bound D already remains valid).
  assert all(p%3!=2 or e%2==0 for p,e in X)
  dfs(0,A,N,cap)
  stats.update(L);dist[str(i)]=dict(L)
 return dict(stats),dist
if __name__=='__main__':
 A,A1=run(False);t1=perf_counter()
 B,B1=run(True);t2=perf_counter()
 assert A['mandatory_leaves']==B['mandatory_leaves'] and len(A1)==len(B1)
 data=dict(floor=LIMIT,scale=M,scale_primes=scale_primes,rmax=RMAX,leaves=len(A1),primary=A,independent=B,primary_time=t1-T,independent_time=t2-t1, per_leaf=[A1,B1])
 Path(f'results-k{RMAX}.json').write_text(json.dumps(data,indent=2)+'\n')
 print({k:v for k,v in data.items() if k!='per_leaf'})
```
