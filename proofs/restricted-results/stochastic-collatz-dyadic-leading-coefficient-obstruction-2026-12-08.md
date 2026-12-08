# Finite dyadic leading coefficients cannot repair the stochastic Collatz boundary-return drift
Founding research direction: BUGZ. AI-assisted proof and exact replay. Recorded 2026-12-08T16:30:53Z.

## Statement

Consider [Althöfer’s fair-sign process](https://althofer.de/collatz-prizes.html), with independent fair choices of the odd part of 3x±1 and absorption at 1. Let B={x≡3,5 mod 8} and let τ be the first positive visit to B or first hit of 1 when starting from B. Fix k≥3 and α>0. Suppose V(1) is finite and, on B,

    V(x) = c_(x mod 2^k) (log₂ x)^α + o((log₂ x)^α),

where the coefficients on B are nonnegative and not all zero, and V is bounded below (automatic when all coefficients are positive). Then E[V(X_τ)]>V(x) for infinitely many starts x∈B. The o-term may depend on arbitrary arithmetic data; it just has to vanish relative to the leading scale. Since the number of residue classes is finite, classwise o also gives uniform o. Positive expectation may be infinite. No full absorption claim.

## 1. General transfer principle using the path-minimum bound

Use [C140](https://github.com/onethewar/sluts/blob/9a6ff73a89aaf6af6140e279f7321842278d7656/proofs/restricted-results/stochastic-collatz-boundary-drawdown-all-log-powers-2026-12-08.md): from y outside B and y>1 the chance of reaching at most z before or at first B/1 is at most sqrt(z/y). Consider any progression of starts x∈B in coefficient class a, tending to infinity, on which both first odd-part valuations are fixed. Their two children are then ≥C x for some C>0 and all sufficiently large x. If a child itself is in B its return size already has this bound. If outside, use C140. For each fixed 0<θ<1,

    P(X_τ < x^θ) = O(x^(-(1−θ)/2)).

The assumed lower bound on V controls all outcomes below x^θ, whose probability tends to zero. No upper bound or moment integrability is needed.

Let m=min c_a. If m>0 then on X_τ≥x^θ and for large x, V(X_τ)≥(m−ε)(θ log₂ x)^α. If m=0 and V is bounded below, the same asymptotic lower baseline 0 is automatic. Moreover, if a specified finite sequence of actual fair sign choices gives the first boundary return at y∈b with y∼λx, λ>0, that event has a fixed probability p>0 and V(y)/(log₂ x)^α→c_b. Therefore

    liminf E[V(X_τ)]/(log₂ x)^α ≥ (1−p)m+p c_b.

Take θ→1 and ε→0 after the x limit. The lower limit exceeds m when c_a=m<c_b. In an eventually nonpositive-drift potential, membership in the minimal-coefficient set must transfer along any such exact progression of first-return itineraries.

## 2. Every dyadic boundary residue is reachable by compatible weak steps

Define W on odd integers by W(x)=(3x+s)/2 with the unique s∈{−1,1} making 3x+s≡2 mod 4. This is an actual possible step of the fair process. For any r≥2, x and x+2^r t make the same sign choice and their images differ by 3·2^(r−1)t. Thus for fixed x≡a mod 2^k,

    W^(k−1)(a+2^k t)=W^(k−1)(a)+2·3^(k−1)t.

As t runs through residues modulo 2^(k−1), the right side runs through all odd residues modulo 2^k. Given any two B residues a,b, choose a t carrying a to b. Then all intermediate residues modulo 8, including which weak steps return to B, remain unchanged on adding multiples of 2^(2k−1) to the start: each of k−1 steps reduces that modulus exponent by one, and it remains at least k≥3. All exact intermediate coefficients modulo 2^k remain unchanged, for the same reason. Choose any positive base start in this progression and refine its progression modulus further so that at each of finitely many intermediate points 3x_j±1 has the same valuation as at the base start. These integers are nonzero, so sufficiently many low bits determine all the valuations. Each weak orbit point is affine in the initial start, with positive slope, and travels monotonically to infinity as the progression lifts grow. Partition the weak path at consecutive B visits. Each segment is an exact first-return itinerary of fixed length and positive probability when started at its own progression of boundary states.

If coefficients are not all equal, take a minimal a and a nonminimal b and choose this path. The first consecutive B visit leaving the minimal set contradicts Section 1. If coefficients are all equal, their common value is positive and the [C140 constant-leading-coefficient obstruction](https://github.com/onethewar/sluts/blob/9a6ff73a89aaf6af6140e279f7321842278d7656/proofs/restricted-results/stochastic-collatz-boundary-drawdown-all-log-powers-2026-12-08.md) applies. In both cases the violation occurs on an unbounded family, not a single finite-size counterexample.

## Scope and comparison

The theorem concerns strictly positive coefficients, or nonnegative coefficients with V bounded below. It rules out all fixed dyadic precisions k, not merely the finite tested k. It does not assert a result for unbounded arithmetic dependence, a different return set, or potential functions that are unbounded below on zero-coefficient classes. It uses a direct weak-branch shift calculation and the prior path-minimum bound. No independent review or mathematical priority is claimed. Sponsor status: €300 for first complete absorption proof; not claimed.

Exact Python 3 replay (standard library) compares inverse-formula routes with brute-force weak-map lifts. The proof, not the finite sweep, covers unbounded k.

```python
import json,time
start=time.perf_counter()
def W(x):
    s=1 if (3*x+1)%4==2 else -1
    return (3*x+s)//2
pairs=0;visits=0;lifts=0
for k in range(3,10):
    A=[a for a in range(1,2**k,2) if a%8 in (3,5)]
    inv=pow(3**(k-1),-1,2**(k-1))
    for a in A:
        y=a
        for _ in range(k-1): y=W(y)
        for b in A:
            t=(((b-y)//2)*inv)%(2**(k-1))
            x=a+(t<<k)
            u=x+(1<<(2*k-1))
            assert x%2**k==a
            for j in range(k):
                assert u-x==3**j*2**(2*k-1-j)
                assert u%8==x%8
                visits+=int(x%8 in (3,5))
                if j<k-1:
                    x,u=W(x),W(u)
                else:
                    assert x%2**k==u%2**k==b
            pairs+=1
# Direct brute-force rotation of residues, no inverse formula: a full permutation for each a.
for k in range(3,9):
    for a in range(1,2**k,2):
        out=set()
        for t in range(2**(k-1)):
            x=a+t*2**k
            for _ in range(k-1): x=W(x)
            out.add(x%2**k);lifts+=1
        assert len(out)==2**(k-1)
print(json.dumps(dict(boundary_pairs=pairs,weak_path_boundary_visits=visits,
                     exhaustive_lifts=lifts,elapsed_seconds=time.perf_counter()-start),indent=2))
```
