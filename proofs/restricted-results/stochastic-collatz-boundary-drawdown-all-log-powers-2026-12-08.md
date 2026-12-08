# Polynomially small drawdown in the true stochastic Collatz boundary return
Founding research direction: BUGZ. AI-assisted proof and exact replay. Recorded 2026-12-08T16:01:45Z.

## Statement

Consider the [Althöfer fair-sign prize process](https://althofer.de/collatz-prizes.html): from odd x>1 choose the odd part of 3x±1 independently and fairly, and absorb at 1. Let B be the positive integers congruent to 3 or 5 modulo 8. From x outside B and x>1, stop at σ, the next visit to B or to 1. Then, with q=991/1000,

    E[q^(−σ) sqrt(x/X_σ)] ≤ 1.
    P(min_{0≤j≤σ} X_j ≤ z) ≤ sqrt(z/x),  0<z≤x.

From n∈B let τ⁺ be the first positive return to B or absorption. For every a>0, α>0 and V(n)=a(log₂ n)^α+o((log₂ n)^α) on B, with V(1) finite, one has E[V(X_(τ⁺))]>V(n) at infinitely many n. Thus none of these unweighted leading terms yields eventual nonpositive drift, even if its lower-order correction varies arithmetically. This is a restricted result about that return kernel. It does not settle absorption or claim a prize.

## Proof: inverse-half-power supermartingale

For x outside B write x≡s mod 8, s=±1. Then x≥7 and the two actual next values are (3x−s)/2 and (3x+s)/4, since the corresponding numerators have exact valuations 1 and 2. Let a=s/x, so a∈[−1/7,1/9]. The expected one-step multiplier on x^(−1/2) is

    h(a) = (sqrt(2/(3−a)) + 2/sqrt(3+a))/2.

The summands are convex in a. At the left endpoint upper bounds for the summands (listing the 2/sqrt term first) are 11833/10000 and 7978/10000; at the right endpoint they are 1134/1000 and 833/1000. All compare by squaring rationals; both sums are below 2q. Hence q^(−min(t,σ)) X_min(t,σ)^(−1/2) is a nonnegative supermartingale. The true first exit σ is almost surely finite: outside B each tube ends in at most its initial depth steps and starts another tube with conditional probability ≤1/2; see the [true boundary-return theorem](https://github.com/onethewar/sluts/blob/345d22162a04c25ddab059115fb72a7b801f6a29/proofs/restricted-results/stochastic-collatz-positive-boundary-return-drift-2026-12-08.md). Fatou gives the stated exponential-time-weighted inequality. For the minimum inequality, stop also upon first dropping to ≤z, and apply bounded optional stopping then Fatou; on that event the stopped value is at least z^(−1/2). The same argument works conditional on any tube start. It bounds all later tubes jointly, without imposing any fixed time horizon or independent depth assumption.

## Proof: growth with high probability on a deep entry

For odd L≥161, put u=2^L−1 and n=(8u+1)/3. Divisibility follows from 2^L≡−1 mod 3, and n≡3 mod 8. The minus child is u and the plus child is 4u+1≡5 mod 8. The latter is an immediate return and log₂(4u+1)/log₂ n→1.

Starting at u the first minus tube has initial depth L. Under the two fair signs the depth decreases by independent increments 1 or 2, stopping at R=1 or 2. This follows directly by substituting x=−1+2^K·3^j into the two raw transitions until K≤2. If T is its exit time, X_T+1=3^T·2^R. Grow an independent notional sequence of decrements after exit so sums at deterministic times are well-defined. With t=ceil(13L/20)−1, early exit T≤t requires total decrement at least L−2 by t. Its mean is 3t/2; the excess L−2−3t/2 is at least L/80 for L≥160 since t<13L/20. Hoeffding for t variables of range width one gives

    P(T<13L/20) ≤ exp(−2(L/80)^2/t) ≤ exp(−L/2080).

On T≥13L/20, the exit state is ≥3^T≥2^(247L/240), using 3^12>2^19. If already in B, nothing remains to prove; otherwise apply the minimum bound to the remainder, conditionally on the exit state. The probability that the final boundary return is below 2^(101L/100), conditional on not taking the immediate plus-child return, is at most

    exp(−L/2080) + 2^(−23L/2400).

In particular the power-growth lower bound holds with probability tending to one on that branch. Earlier drift estimates only gave progress in the mean of log₂ X and did not bound the loss after the first exit in this way.

## Proof: all positive logarithmic powers

For V(y)=a(log₂ y)^α+o((log₂ y)^α), V is bounded below on B∪{1}, and V(y)≥(a−ε)(log₂ y)^α for all large y. Conditional on the deep branch, the high-probability return above 2^(101L/100) gives asymptotic lower ratio at least (101/100)^α to a(log₂ n)^α after ε↓0. The complementary probability costs at most a fixed lower bound. The immediate branch has ratio tending to one. Combining the branches gives liminf E[V(X_(τ⁺))]/V(n) ≥ [1+(101/100)^α]/2>1. This lower bound is valid also if the positive expectation diverges; no integrability of high powers is assumed. Boundary starts outside this sequence, genuinely arithmetic leading coefficients, and different return surfaces are not settled.

## Comparison and reproducibility

- Baseline: [C138 true-return drift](https://github.com/onethewar/sluts/blob/345d22162a04c25ddab059115fb72a7b801f6a29/proofs/restricted-results/stochastic-collatz-positive-boundary-return-drift-2026-12-08.md), α=1. C140 gives α>0 and a path-minimum estimate for every tube start. The ingredients are standard convexity, optional stopping and [Hoeffding's bounded-sum inequality](https://doi.org/10.1080/01621459.1963.10500830). No claim of priority over published mathematics and no external audit.
- Residual: construct an arithmetic-state leading term or another return surface with a genuine nonpositive-drift certificate. The sponsor's €300 Prize 0 is for a complete result on almost-sure arrival at 1. This is not that result.

Run the following Python 3 exact checker (standard library only). It independently evaluates raw odd transitions, enumerates finite drawdowns by exact integer mass, and compares the early-exit DP to a binomial count. Finite controls are not the proof.

```python
from fractions import Fraction as F
from math import isqrt, comb
from collections import Counter
from time import perf_counter
import json
start=perf_counter()
q=F(991,1000)
for a,p,r in [(F(-1,7),F(11833,10000),F(7978,10000)),(F(1,9),F(1134,1000),F(833,1000))]:
    assert p*p*(3+a)>4 and r*r*(3-a)>2 and p+r<2*q

def step(x,s):
    y=3*x+s
    return y//(y&-y)

def sqrt_upper(a,b,S=10**6):
    return F(isqrt(a*S*S//b)+1,S)

local=0
for x in range(3,65536,2):
    if x%8 in [1,7]:
        y,z=step(x,-1),step(x,1)
        assert (sqrt_upper(x,y)+sqrt_upper(x,z))/2 < q
        local+=1
early=0
for L in range(161,514,2):
    t=(13*L+19)//20-1
    # Raw depth counts exactly equal binomial count of twos.
    distribution=Counter({0:1})
    for _ in range(t):
        nxt=Counter()
        for k,v in distribution.items():
            nxt[k+1]+=v
            nxt[k+2]+=v
        distribution=nxt
    count=sum(v for k,v in distribution.items() if k>=L-2)
    c2=sum(comb(t,k) for k in range(max(0,L-2-t),t+1))
    assert count==c2
    # (1-z/64)^64 <= exp(-z); proves exact numerical control with no float logs.
    z=F(L,2080)
    assert F(count,2**t) <= (1-z/64)**64
    assert 3**12>2**19
    u=(1<<L)-1;n=(8*u+1)//3
    assert n%8==3 and step(n,-1)==u and step(n,1)==4*u+1 and (4*u+1)%8==5
    early+=1
draw=0; trajectories=0
for x in range(7,330,2):
    if x%8 not in [1,7]: continue
    for d in (2,4,8):
        live=Counter({x:1})
        hit=0
        for t in range(1,13):
            hit*=2
            nxt=Counter()
            for k,w in live.items():
                for s in (-1,1):
                    y=step(k,s)
                    trajectories+=1
                    if d*y<=x: hit+=w
                    elif y>1 and y%8 not in (3,5): nxt[y]+=w
            live=nxt
        assert hit*hit*d <= 2**24
        draw+=1
print(json.dumps(dict(local_exact=local,tube_concentration_exact=early,drawdown_cases=draw,
  raw_merged_transition_evaluations=trajectories,elapsed_seconds=perf_counter()-start),indent=2))
```
