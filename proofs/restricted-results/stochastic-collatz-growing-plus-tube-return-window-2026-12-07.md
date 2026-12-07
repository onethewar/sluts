# Stochastic Collatz: logarithmically growing sign-tube return window

Founding research direction: BUGZ. AI-assisted mathematical derivation and exact replay. 2026-12-07T17:03:08.887Z UTC (not notarized). Restricted result, not a solution of the sponsor problem.

Let each independent fair sign apply the odd part of 3n±1. Let B={3,5} mod 8, and start at n_L=5+2^L. Conditional on the first sign being plus, define tau as the first exit from the +1 tube v2(n-1)>=3 after that first step. Set H=floor(log2(L)/16) and K=floor(H/4). With probability tending to one, the first K ordinary positive-time returns to B exist by tau+H and each has log(size)/log(n_L) tending to rho=2 log(3)/(3 log(2))>1, uniformly across those K returns. This extends the fixed-K estimate on the first-plus branch only.

## Proof
The first step is 1+3*2^(L-2). In the tube n=1+3^t*2^k with k>=3, plus decrements k by 2 and minus by 1; both increment t by 1. Take N=L-4 and let j be the number of these independent fair decrements until their sum first reaches or exceeds N. The exit has k=2 if the sum is N and k=1 otherwise; t=j+1. The tube has no B state before exit. The weak law for the decrements gives j/L -> 2/3 in probability by comparing the sums at deterministic times bracketing 2L/3. Thus the exit log-ratio converges to rho.

For z on the unit circle let F_N(z) weight each exact hit of depth N by z^j, using its actual probability, and set F_0=1, F_-1=0. Positivity of increments gives F_N=z(F_(N-1)+F_(N-2))/2; overshoots have generating function G_N=z*F_(N-1)/2. At 1, F_N=2/3+(-1/2)^N/3. For z=e^(i theta), expand once more:
F_N=(z^2/4+z/2)F_(N-2)+(z^2/4)F_(N-3).
The sum of coefficient moduli is at most 1-(1-cos theta)/6, by the difference-of-squares estimate for |1/4+z/2|. Induction in blocks of three from |F_0|, |F_1|, |F_2|<=1 gives the bound to exponent floor(N/3) for F_N, and to exponent floor((N-1)/3) with factor 1/2 for G_N. For nontrivial m-th roots, 1-cos theta>=8/m². Fourier inversion bounds joint TV distance of (k,j mod m) to independent uniform residue and k-weights (2/3,1/3) by 2^(-N)/3 + (3m/4)(1-4/(3m²))^floor((N-1)/3). This is also the bound checked by exact replay.

Put h=floor(log2(L)/3), m=2^h. The TV error tends to zero. The exit state reduced mod 2^h is consequently asymptotic in TV to the same reduction of a fixed measure nu: mass 1/3 uniformly on each of 5,13 mod32, and mass 1/6 uniformly on each of 3,7 mod16. Indeed the powers of 3 are precisely the residues 1 or 3 mod8 in each 2-power modulus >=8, as follows from v2(3^(2^a)-1)=a+2 for a>=1 by repeated squaring. The map 1+2^k*3^t gives the four cylinders. The density of nu relative to odd Haar is bounded by 16/3.

Under odd Haar, the random signed odd-part process is stationary and ergodic: for either sign each valuation-a cylinder maps by its affine branch onto all odds with pushforward 2^-a times Haar. Thus the entire forward labels (sign, valuation) are iid with fair signs and geometric valuations of mean 2. The inverse affine branches contract 2-adically at least 1 bit each, so each state is a measurable function of the future labels, proving ergodicity. Hence under Haar (and also with initial law nu, by bounded density) the total valuation cost of H steps is at most 3H with probability tending to one and at least H/4 visits to B occur among the H positive-time positions with probability tending to one; Haar(B)=1/2. Couple the actual exit to a draw from nu agreeing mod 2^h, then reuse future independent signs. Finite-word lifting preserves valuations and B membership on the two paths because h>=3H+3 for large L. On the positive trajectory, each step changes log(size) upward by at most log 4, downward by at most valuation*log 2: 3n±1>=n for n>=1. Therefore all H post-exit logs differ from the exit log by O(H)=o(L), and every first K return, including the exit if in B, satisfies the claimed ratio. No large-L interchange for unbounded windows without this coupling.

## Consequence and next
Fixed-K lower bounds do not by themselves exclude n-dependent waits. This result gives a uniform lower bound across the specific growing window on the plus branch. For a rule whose J exceeds K with probability o(1) on the 5 tower and whose normalized potential correction has its positive minimum at 5 (as in the prior raw-occupation proof), the plus branch alone rules out drift whenever rho^alpha>2, after shifting the potential nonnegative. All powers require a matching growing-window lower bound on the first-minus branch or another argument; waits faster than log L are not covered. No general absorption, award, or independent external review.

Prior restricted baseline: https://github.com/onethewar/sluts/blob/afb805c247df2d5ef4b20670a78117d3da8ba200/proofs/restricted-results/stochastic-collatz-occupation-weighted-adaptive-tail-obstruction-2026-12-07.md
Sponsor: https://althofer.de/collatz-prizes.html
Replay: python check.py (stdlib). Direct tree 343848 visited exits, comparison 228/228 complete cases and 1292/1292 residue cells; 35/35 exact finite mass and TV bounds. Wall times in results.json exclude mathematical derivation, source retrieval and packaging. Floating display of one exact TV is not used for any check.

## Exact replay source

```python
from collections import Counter
from itertools import product
from fractions import Fraction as F
from time import perf_counter
import json, math
def direct(N,m,exit):
 out=Counter()
 paths=0
 def f(s,j):
  nonlocal paths
  if s>=N:
   paths+=1
   if s-N==exit:out[j%m]+=1<<(N-j)
  else:
   f(s+1,j+1);f(s+2,j+1)
 f(0,0)
 return out,paths
def renewal(N,m):
 a=[0]*m;b=[1]+[0]*(m-1)
 for n in range(1,N+1):
  c=[b[(j-1)%m]+2*a[(j-1)%m] for j in range(m)]
  a,b=b,c
 return b,[a[(j-1)%m] for j in range(m)]
t=perf_counter();paths=0;cases=0;cells=0
for N in range(1,20):
 for m in [1,2,3,4,8,16]:
  vals=renewal(N,m)
  for o in range(2):
   ref,n=direct(N,m,o)
   paths+=n
   assert vals[o]==[ref[j] for j in range(m)]
   cases+=1;cells+=m
a=perf_counter();max_tv=0.; checks=0
for N in [16,31,64,128,256,1024,4096]:
 for m in [2,4,8,16,32]:
  vals=renewal(N,m)
  den=1<<N
  f=F(2,3)+F(1,3)*F(-1,2)**N
  assert F(sum(vals[0]),den)==f
  assert sum(map(sum,vals))==den
  tv=sum(abs(F(v,den)-u/m) for row,u in zip(vals,[F(2,3),F(1,3)]) for v in row)/2
  bound=F(abs(F(-1,2)**N),3)+F(3*m,4)*F(3*m*m-4,3*m*m)**((N-1)//3)
  assert tv<=bound
  checks+=1
  if N==4096 and m==16: max_tv=float(tv)
print(json.dumps(dict(exact_cases=cases,exact_cells=cells,enumerated_exit_words=paths,bound_cases=checks,tv_N4096_m16=max_tv,enumeration_replay_s=a-t,bound_and_mass_s=perf_counter()-a)))
```
