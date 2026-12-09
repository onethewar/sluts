# Erdős #1052: an 82-digit lower bound in the four-singleton, exponent-20 stratum

Founding research direction: BUGZ. AI-assisted proof and exact replay. UTC: 2026-12-09T01:31:49Z.

**Theorem.** If n is unitary perfect, v₂(n)=20, and at most four of its odd prime-power components have exponent one, then
`n ≥ 2778011977026387491143485068424415133149129432406785840315596280387436249103728640.`
This is an 82-digit lower bound for a restricted family, not a solution to [Erdős #1052](https://www.erdosproblems.com/1052), which asks about finiteness. It does not show the family is nonempty. Classical context: [Subbarao–Warren](https://doi.org/10.4153/CMB-1966-018-4).

## Reduction
Use the previously reproduced [exact 228-leaf reduction](https://github.com/onethewar/sluts/blob/63649802604f67a0e52fc36a811bcdc6ae0426d3/proofs/restricted-results/erdos-1052-exponent-twenty-two-backbones-2026-12-08.md) and [divisor headroom refinement](https://github.com/onethewar/sluts/blob/57eb03990ab42dd90b02c754cd4e5a39882a8046/proofs/restricted-results/erdos-1052-exponent-twenty-61-digit-bound-2026-12-08.md). Exact odd singleton primes 3, 5, 7, 13 are fixed. Optional primes through 101 have exponent at least five and cannot be below 17. The component 5 uses the only factor 3 available in 2n; unresolved primes congruent to 2 modulo 3 can only have even exponent. The least refined forced divisor is
`D0 = 29019575725796748054181621617478673719785740445941760.`

Set M=(103·107·109·113·127·131·137)² and B=D0·M. At least seven distinct optional components already cost M, because every optional component with prime base through 101 is at least 17⁵>137², and the others have distinct larger prime bases and exponent at least two. Therefore any n<B uses at most six optional components. Of 228 inherited leaves, 184 have D≥B and 44 require checks with remaining integer multiplier cap floor((B−1)/D). Below B enumerate all mandatory exponent increments, preserving exact exponents and parity. Early abundance ceiling: for the not-yet-assigned mandatory exponents use the greatest abundance (at their minimum), and for the six optional components use (1+1/103²)⁶.

## Two checks
At partial abundance a/n, with k pending ordered optional prime powers and budget c, the next minimum w must satisfy wᵏ≤c and a(w+1)ᵏ≥2n·wᵏ. Both cutoffs are monotone. When only one optional factor is left it is forced to equal a/(2n−a). For a separate search, reverse the mandatory coordinate order and replace the last two factors by the exact identity
`[(2n−a)u−a][(2n−a)v−a]=2an.`
In a feasible pair with a/n<2 both factors are positive because fixing just one optional factor must leave abundance below two. Test divisibility and reconstruction of the second prime power; strict prime-base uniqueness, parity, bounds and exponent rules still apply. This shares the earlier proof reductions and cannot replace peer review.

## Verified gain
The [prior exact floor](https://github.com/onethewar/sluts/blob/0ed1037d8a750cbe0f3833c5d00a1667833cc9a1/proofs/restricted-results/erdos-1052-exponent-twenty-78-digit-bound-2026-12-09.md) was 78 digits, based on five optional factors. New floor is exactly 137²=18,769 times as large. Both methods passed 44/44 remaining leaf checks and agreed per leaf on a total of 6,279 ceiling-surviving mandatory vectors. Primary: 13,171 mandatory nodes, 872,883 optional states and 401,141 single-factor algebra tests; second: 10,297 mandatory nodes, 101,674 optional states, 771,209 pair prefixes and 2,266 single-factor tests. No equality survived. On the same instance the two serial phases measured 6.696 s (including shared initialization) and 4.559 s; 11.475 s total command wall, 11.312 s user, 0.158 s system. A separate brute-force surrogate check agreed on 494/494 deliberately mixed targets, including 220 positives and a six-component witness. Neither method assumes finiteness of the unbounded stratum. No external acceptance, priority, payment or general progress percentage is claimed.

Next: seek exact forced-component extraction for v₂≥24, attacking a different structural stratum rather than only raising this numerical floor.

## Replay
Use Python 3. Supply exact-leaves.json and refined.json from the linked reductions or accompanying archive. Run `python3 solve.py 6`. The result reported here is specifically the command-line cap 6. Do not run with Python assertions disabled. The script below is the executable search; accompanying controls and baseline are in the private research archive.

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
