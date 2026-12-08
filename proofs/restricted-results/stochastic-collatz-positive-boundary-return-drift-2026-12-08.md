# Positive logarithmic drift in the true boundary return of stochastic Collatz
Founding research direction: BUGZ. AI-assisted proof and exact replay. Recorded 2026-12-08T15:02 UTC.

**Statement and relevance.** In [Althöfer's fair-sign Prize 0 process](https://althofer.de/collatz-prizes.html), let X at each step move from positive odd x to the odd part of 3x+1 or 3x−1 with independent probability one half. Put B={x≡3 or 5 mod 8}. From x∈B let τ⁺ be the first positive return to B, or first hit of 1 if that happens sooner; stop at 1. The expected first-return time is O(log x), uniformly. Nevertheless, for infinitely many boundary starts the expected logarithm **increases by a positive constant times log x**. In particular a boundary-return Lyapunov function of the form a·log x+o(log x), a>0, cannot have nonpositive drift at every sufficiently large boundary start. This concerns the actual first-return kernel, not a fixed horizon or an artificial truncated return. It does not resolve almost-sure absorption, and no prize is claimed.

## 1. True boundary return and integrability
Use the [sign-tube exit law](https://github.com/onethewar/sluts/blob/45d002b8f3e7ec33115877d35e2be9404564ed3f/proofs/restricted-results/stochastic-collatz-sign-tube-exit-law-2026-12-05.md). Each x>1 outside B has form s+2^K u, s∈{−1,+1}, u odd positive, K≥3. Until the first remaining depth R≤2 the two fair signs decrement depth independently by 1 or 2, and the state after t steps is s+2^R·3^t u. If R=2, the end state is in B. If R=1, it is in B or in a new tube of opposite sign. The overshoot probability from K is 1/3+(1/6)(−1/2)^(K−3) and at most 1/2; the expression follows from averaging the two predecessor depths with starting values 1/2 at K=3 and 1/4 at K=4.

Write V(x)=log₂(x+1), c=log₂3<2. Each tube takes at most K−2 steps, bounded by V(x). Its output y satisfies V(y)≤cV(x): if R≤2 and t≤K−R, set λ=3^t/2^(K−R)≤(3/2)^K. Then y+1=s+1+λ(x−s)≤max(1,λ)(x+1), and K≤V(x). The i-th subsequent tube exists with probability at most 2^(−i), and on that event its start potential is at most c^iV(x). Thus starting in a tube the expected number of steps to B is at most V(x)/(1−c/2). At x in B one initial step lands either in B, at 1 or in a tube, with new integer ≤2x, giving the same O(log x) bound for τ⁺.

Each raw step before a tube exits has absolute logarithmic change less than one and positive conditional mean: its expected change is ½ log₂(9−x^(-2))−3/2>0 for x≥3. Continued tubes obey the same property until B. The finite expectation of the raw number of steps and the unit increment bound justify stopped submartingale comparison by truncation and dominated convergence. Thus the expected log on eventual boundary arrival is at least the expected log at the first tube exit, even if that exit immediately starts an opposing tube.

## 2. Explicit boundary sequence with positive drift
For odd L≥3 let u=2^L−1 and n=(8u+1)/3, an integer with n≡3 mod 8. Its minus child is u, deep in the minus tube of initial depth L; its plus child is 4u+1, which is already in B. For the minus child let T be the first tube's exit time and R its terminal depth. Then X_T+1=3^T·2^R. The fair depth decrements have mean 3/2 and T is bounded. Therefore 3E[T]/2=L−E[R]≥L−2. If δ=log₂3−3/2, we have
    E[log₂(X_T+1)]−log₂(u+1) = δ E[T] ≥ 2δ(L−2)/3.
Also X_T≥5, so using log₂ X_T in place of log₂(X_T+1) reduces the lower bound by no more than log₂(6/5). The initial average log of the two children minus log₂ n is at least log₂(2/3), because n≤3u and 4u+1≥4u. Half the initial choices give the minus tube, and subsequent tubes cannot decrease its mean log before return. Hence
    E[log₂ X_(τ⁺)]−log₂ n ≥ δ(L−2)/3 − log₂(3/2) − ½log₂(6/5).
The lower bound is strictly positive for every odd L≥29 by integer-power comparison. Its coefficient against log₂ n tends to the lower-bound slope δ/3≈0.02832. A matching order upper bound O(log n) follows from the expected-return estimate (or bounded raw increments after the initial branch). This does not identify the exact drift asymptotic.

For any g(y)=o(log y) on B, extended by any finite value at 1, one has |g(y)|≤ε log₂ y+C_ε. The proved return-time bound gives E log₂ X_(τ⁺)=O(log n); consequently E[g(X_(τ⁺))]−g(n)=o(log n) along the explicit sequence, by letting ε→0. Therefore a·log₂ x+g(x) is not a global eventual nonpositive-drift potential for this true boundary kernel. This obstruction does not rule out residue-dependent leading coefficients or a different regeneration surface.

## Verification
The accompanying exact checker verifies raw integer trajectories independently of the affine formula for the first tube, checks rational overshoot laws and validates strict positivity by comparing integer powers. The theorem is not restricted to those finite checks. [Previous deep-switch estimate](https://github.com/onethewar/sluts/blob/e232547d73a3d225c053321d30bcdc30a8d337ee/proofs/restricted-results/stochastic-collatz-deep-reset-clock-2026-12-08.md) bounded one next depth, not this total return or this positive drift. The sponsor lists €300 for the first complete proof by the deadline; this obstruction is not a submission-ready solution. No payment, outside review, or novelty claim.

The next obligation is to build and test a potential or weighted regeneration whose leading term genuinely depends on arithmetic state, rather than fitting o(log x) corrections to this falsified boundary potential.

### verify.py

```python
from fractions import Fraction as F
from collections import Counter,defaultdict
from math import log2
def v2(n):return (n&-n).bit_length()-1
def step(n,s):
 y=3*n+s;return y>>v2(y)
def overshoot(K):
 # Finite path recursion by depth; this generator does not use integer Collatz.
 w=[F(1,2),F(1,4)]
 for k in range(5,K+1):w.append((w[-1]+w[-2])/2)
 return w
w=overshoot(258)
for K,p in enumerate(w,3):
 assert p==F(1,3)+F(1,6)*F(-1,2)**(K-3) and p<=F(1,2)
nwords=0;checks=0
for L in range(3,18):
 u=(1<<L)-1
 # Raw integers and fair signs; aggregate only when a same (integer,time) repeats.
 cur={u:1};T=Counter();S=Counter()
 for t in range(1,L):
  nxt=defaultdict(int)
  for x,m in cur.items():
   for sg in [-1,1]:
    y=step(x,sg); r=v2(y+1)
    assert y>=5 and y+1==(3**t)<<r
    if r<=2:T[t,r]+=m
    else:nxt[y]+=m
  cur=nxt
  if not cur:break
 mass=sum(F(m,1<<t) for (t,r),m in T.items())
 et=sum(F(m*t,1<<t) for (t,r),m in T.items())
 er=sum(F(m*r,1<<t) for (t,r),m in T.items())
 assert mass==1 and F(3,2)*et==L-er and F(2*(L-2),3)<=et<=F(2*(L-1),3)
 assert sum(F(m,1<<t) for (t,r),m in T.items() if r==1)==w[L-3]
 nwords+=sum(T.values());checks+=len(T)
for L in range(3,514,2):
 u=(1<<L)-1;n=(8*u+1)//3
 assert n%8==3 and step(n,-1)==u and step(n,1)==4*u+1 and step(n,1)%8==5
for L in range(29,514,2):
 assert 3**(2*(L-2))*2**6*5**3 > 2**(3*(L-2))*3**6*6**3
print(len(w),'exact overshoot probabilities,',checks,'raw exit (time,depth) atoms,',nwords,'terminal words')
print('256/256 parent constructions, 243/243 exact positive lower-bound signs; first certified L=29')
print('linear lower coefficient', (log2(3)-1.5)/3,'uniform expected tube-time factor',1/(1-log2(3)/2))
```
