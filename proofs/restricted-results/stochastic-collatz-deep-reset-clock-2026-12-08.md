# Sharp modular clock bound on deep sign switches in stochastic Collatz
Founding research direction: BUGZ. AI-assisted proof and exact replay: ChatGPT.
Recorded 2026-12-08T10:32:50Z (UTC system clock, not notarized).

**Source and scope.** [Althöfer Prize 0](https://althofer.de/collatz-prizes.html) asks whether independently choosing each sign with probability 1/2 and replacing a positive odd integer x by the odd part of 3x ± 1 reaches 1 almost surely for every start. The €300 reward is for the first complete proof by the sponsor's deadline, not this theorem. The [prior exact sign-tube exit law](https://github.com/onethewar/sluts/blob/45d002b8f3e7ec33115877d35e2be9404564ed3f/proofs/restricted-results/stochastic-collatz-sign-tube-exit-law-2026-12-05.md) gives the clock and the exit overshoot but no arithmetic bound on the next depth in that theorem. Compare the [public trailing-ones question](https://mathoverflow.net/questions/518291/bit-cost-of-sustaining-trailing-one-runs-in-the-stochastic-3n%C2%B11-map) for the local problem. No literature priority or external verification is claimed.

## Statement
Fix s=±1, odd u≥1, K≥3, and start at x=s+2^K u. Stop at the first remaining depth r≤2 relative to s. Define D=0 on the exact exit r=2 and as the opposing-sign depth on the overshoot r=1. For H≥4, put M=2^(H−3). Define
```
p_K(t) = 2^(−t) binom(t−1,K−2−t)  (outside admissible range: 0),
b_K = sum_t p_K(t),
m_K = max_t p_K(t).
```
Then
```
max over odd u≥1 of P(D≥H)
 = max over a mod M of sum_{t≡a mod M} p_K(t)
 ≤ b_K/M + m_K
 ≤ b_K 2^(3−H) + 1/sqrt(K−1).
```
The exact maximum is unchanged if x must be the weak child of a positive integer n in the boundary classes 3 or 5 modulo 8. The peak term m_K is of order K^(−1/2) as K tends to infinity and is necessary uniformly over arbitrary depths H and cores u. Moreover, writing U=log₂ u,
```
E[D] ≤ 4 + (2 + K log₂ 3 + U) / sqrt(K−1).
```
In particular, uniformly over cores, E[D]/log₂ x is O(K^(−1/2)). A deeply entered tube cannot, in expectation, immediately pass a comparable depth to its opposing tube. This is not a result for the entire boundary-return kernel or for the cumulative effect of repeated shallow switches.

## Proof
For a state s+2^r v with odd v and r≥3, the two signs give odd children s+3·2^(r−1)v and s+3·2^(r−2)v (the numerator valuations are respectively 1 and 2). Therefore the clock counts independent fair decrements 1 and 2 to threshold K−2. Overshoot has final decrement 2 and prefix decrement sum K−3; at exit time t this prefix has exactly K−2−t decrements of length 2. This proves p_K(t). On that overshoot the actual landing integer is y=s+2·3^t u. Therefore D=v₂(y+s)=1+v₂(3^t u+s). This is finite since t≥1 and u≥1.

For H≥4, D≥H is equivalent to 3^t≡−s/u modulo 2^(H−1). The multiplicative order of 3 modulo 2^m, m≥3, is 2^(m−2). Indeed for j≥1 the valuation of 3^(2^j)−1 is j+2, starting with 9−1=8 and doubling by factoring a difference of squares (the plus factor has valuation 1). Odd exponents give valuation 1. Thus the eligible times form either a single residue class modulo M or the empty set. Conversely any class a is forced by choosing u≡−s·3^(−a) mod 2^(H−1). To require a boundary parent also impose s+2^(K+1)u≡0 mod 3. CRT gives positive odd u, and n=(s+2^(K+1)u)/3 satisfies n≡3s mod 8. Its weak branch is indeed (3n+s)/2=x. This proves the exact supremum and its attainment in the stated restricted family.

For l=t−1 and L=K−3, p_K(l+1)=2^(−l−1) binom(l,L−l). Across successive nonzero terms the ratio is
```
(l+1)(L−l) / [2(2l−L+1)(2l−L+2)].
```
On l≥L/2 the numerator decreases and the positive denominator increases. Consequently each positive superlevel set of p_K is an interval. An interval of N integers has at most N/M+1 members in a given congruence class; integrating this inequality over all superlevel heights proves b_K/M+m_K.

The peak bound follows from the central binomial bound binom(l,floor(l/2))/2^l ≤ sqrt(2/(l+1)). For l=2h the ratio is the product over j=1..h of (1−1/(2j)), bounded above by (h+1)^(−1/2) using log(1−z)≤−z and the harmonic sum bound; for l=2h+1 the ratio is no larger than for 2h. Multiplying by 1/2 and using l≥(K−3)/2 proves m_K≤1/sqrt(K−1). For large K, l nearest to 2L/3 gives L−l within a bounded integer distance of l/2, so Stirling's formula gives a lower bound of order K^(−1/2). Taking M greater than the length of the time window makes the exact maximum m_K, verifying necessity.

Finally D≤2+K log₂ 3+U, since |3^t u+s|≤2·3^t u and t≤K. Sum the tail inequality over integer H≥4 only up to that cap, use sum of 2^(3−H)=1 and b_K≤1, and bound the three omitted tails by 3. Since log₂ x≥K+U−1, division gives the stated uniform asymptotic. It controls one immediate reset, not repeated switches or recurrence of the original chain.

## Verification and cost
Dependency: Python 3 standard library. The executable checks the closed form against an exact iterative prefix chain; compares the modular class identity with raw integer trajectories (no affine evolution in that checker); verifies the finite unimodality and class-mass inequalities. These are secondary finite checks of the unbounded proof. No model inference, prize result or external replication is implied.


```text
clock K 254/254, nonzero time masses 16256/16256; unimodal 254/254; modulus bounds 3810/3810; 0.390590s
raw positive integer cases=242, terminal path multiplicity=5104, re-entry congruence comparisons=2420/2420; 0.180791s
```

```python
from math import comb
from collections import Counter, defaultdict
from time import perf_counter
def law(K):
    L=K-3
    return {l+1:comb(l,L-l) << (K-l-1) for l in range((L+1)//2,L+1)}
def prefix(K):
    w={K:1}; out={}
    for t in range(1,K):
        n=defaultdict(int)
        for r,v in w.items():
            for d in [1,2]:
                if r-d>2: n[r-d]+=v
                elif r-d==1: out[t]=out.get(t,0)+(v<<(K-t))
        w=n
    return out
def step(x,e):
    y=3*x+e
    while y%2==0:y//=2
    return y
def va(x):return (x&-x).bit_length()-1
def affine_direct(x,s):
    from collections import deque
    Q=deque([(x,0)]); out=Counter()
    while Q:
        y,t=Q.popleft()
        r=va(y-s)
        if r<=2:
            if r==1:
                out[t,va(y+s)]+=1
        else:
            for e in [1,-1]: Q.append((step(y,e),t+1))
    return out
t=perf_counter()
n=0; modes=0; cases=0
for K in range(3,257):
    w=law(K); assert w==prefix(K); n+=len(w)
    vals=list(w.values()); j=vals.index(max(vals))
    assert vals[:j+1]==sorted(vals[:j+1]) and vals[j:]==sorted(vals[j:],reverse=True);modes+=1
    for H in range(4,19):
        M=1<<(H-3); a=Counter()
        for k,q in w.items():a[k%M]+=q
        assert M*max(a.values())<=sum(vals)+M*max(vals)
        cases+=1
print(f'clock K 254/254, nonzero time masses {n}/{n}; unimodal {modes}/{modes}; modulus bounds {cases}/{cases}; {perf_counter()-t:.6f}s')
t=perf_counter()
n=0; tests=0
for K in range(3,14):
    w=law(K)
    for s in [1,-1]:
        for u in [1,3,5,7,9,109,225,367,1031,8193,2**130+1]:
            d=affine_direct(s+(u<<K),s)
            a=Counter({(k,1+va(3**k*u+s)):v>>(K-k) for k,v in w.items()})
            assert d==a; n+=sum(a.values())
            for H in range(4,14):
                M=1<<(H-3); P=2*M*2
                k0=[j for j in range(M) if (pow(3,j,P)*u+s)%P==0]
                assert len(k0)<=1
                assert sum(c<<(K-k) for (k,r),c in d.items() if r>=H)==sum(v for k,v in w.items() if k0 and k%M==k0[0])
                tests+=1
print(f'raw positive integer cases={11*2*11}, terminal path multiplicity={n}, re-entry congruence comparisons={tests}/{tests}; {perf_counter()-t:.6f}s')
```
