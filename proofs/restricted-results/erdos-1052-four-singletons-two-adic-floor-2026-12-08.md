# Erdős #1052: a 2-adic floor of 20 in the four-singleton branch
Founding research direction: BUGZ. AI-assisted proof and reproducible exact arithmetic. Recorded December 8, 2026, 13:33 UTC.

**Restricted theorem.** Let n be a unitary perfect number with at most four odd primes of exponent exactly one. If n is not 6, 60, 90 or 87360, then v₂(n)≥20. If v₂(n)=20 then 17² is an exact component. This places no size limit on n, its primes or their exponents. It does not settle the [original Erdős #1052 finiteness question](https://www.erdosproblems.com/1052).

The starting inputs are the [singleton-cap theorem](https://github.com/onethewar/sluts/blob/23f1ff379fd64b0b4726979a1574ef17ef2cb977/proofs/restricted-results/erdos-1052-singleton-exponent-constraint-2026-12-08.md), the [exact square and valuation-budget theorem](https://github.com/onethewar/sluts/blob/fe1dcca4a3c6b20a88000bd2c3f3e7e9b5189a0c/proofs/restricted-results/erdos-1052-four-singletons-local-budgets-2026-12-08.md), and the [4-divisibility theorem](https://github.com/onethewar/sluts/blob/96c15eb92bef11dbd3bf7c40aeb2a4ffeb90479a/proofs/restricted-results/erdos-1052-four-singletons-two-adic-divisibility-2026-12-08.md). They give a=v₂(n)≥12, 4|a, the four odd singletons 3,5,7,13, exact 11², and exact 19² if 17² is not exact. Classical fixed-v₂ finiteness does not determine that these cells are empty; see [Subbarao–Warren, Theorem 3](https://doi.org/10.4153/CMB-1966-018-4). The quantified problem also has a [Lean statement](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/1052.lean). No Lean replay or priority claim.

## Certificate
Use the identity product(p^e+1)=2n over exact prime powers, and its normalized version product(1+p^-e)=2. The singleton factors supply the exact normalized factor 128/65. On the numerator side they consume seven powers of two, one 3 and one 7. Start each of the six cells a∈{12,16,20}, flag=whether 17² is exact, with the inherited exact components above. For these cells, factor 2^a+1 exactly, thereby imposing required odd prime exponents. At each branch, add all valuations of newly exact q+1 to the spent amounts; then:
1. If a known right-hand prime exponent is overspent, reject. Otherwise any not-yet-exact prime dividing the spent numerator is required, to at least its incoming valuation or exponent two, whichever is larger.
2. At most a−6−s remaining odd components are possible, where s is the sum of v₂(q+1) from the exact nonsingleton odd components: each unknown odd component uses at least one of the remaining twos. Reserve a slot for each required, not-yet-exact prime. If this leaves a negative number k of optional slots, reject.
3. Multiply the normalized factors from the known exact terms; if the result exceeds 2, reject. For a safe upper bound, multiply the exact factors by the largest individual factors compatible with remaining individual known valuation budgets, also respecting lower exponent requirements. For each prime p≤509 use the smallest locally possible exponent among e from the required minimum through 9, or the minimum of the remaining untested range (at least 10), permitting this value even if its valuations may be impossible. Each required prime above 509 is individually included with its lower exponent, ignoring further budgets. For the optional slots, take the k largest admissible contributions from the prefix and k extra copies of (1+1/509²), which dominate all unseen optional prime contributions. This overcounts but is a valid upper bound. If strictly below 2, reject.
4. At surviving nodes split sequentially at every nonsingleton prime p≤101 on exact permissible e=2,3,4 (respecting current lower exponent requirements and p=17 exclusions) or the residual state “p absent or exponent ≥5.” The residual may become required later; then its exponent is increased to at least five. No prime, exponent or size outside the split is discarded.

These operations cover all possibilities because each genuine solution follows a valid branch and satisfies both inequalities. The upper evaluator rounds each factor product upward at scale 10²⁰ and the corresponding lower one downward. The independent implementation uses exact rational products and a separate prime generator and valuation routine; the gate path digests agree. A residual envelope leaf does not assert it can be realized.

| 2-adic exponent | Is 17² exact? | Nodes | Residual leaves |
|---|---|---:|---:|
| 12 | no | 1 | 0 |
| 12 | yes | 5 | 0 |
| 16 | no | 12 | 0 |
| 16 | yes | 105 | 0 |
| 20 | no | 232 | 0 |
| 20 | yes | 6,905 | 228 |

Thus the two smallest exponents are impossible, and at a=20 only the exact-17² flag remains. The new result closes five of the six *fixed valuations* tested; it does not close any of the six infinite congruence families. No new number or payable result. Next: resolve the 228 envelope leaves at a=20 with exact 17², e.g. enforce the remaining required valuation spends and tighten conditional slot matching. The code runs with Python 3 standard library and asserts enabled:

```
python3 branch.py 20 > primary.jsonl
python3 independent.py
```

The two methods agreed on the decisions at all 7,260 tree nodes via per-cell trace digests. Measured wall times on this replay: 0.391 s directed arithmetic; 1.217 s independent rational check. Proof drafting, tool overhead and exploratory runs are outside these figures. Public code below supplies the complete certificate.

### branch.py

```python
from hashlib import sha256
from functools import lru_cache
from math import isqrt
import sys,json,time
N=509
SCALE=10**20
SKIP=(3,5,7,13)
P=[p for p in range(11,N+1,2) if p!=13 and all(p%d for d in range(3,isqrt(p)+1,2))]
CUT=101
@lru_cache(None)
def factor(n):
    out=[];p=2
    while p*p<=n:
        if n%p:
            p=3 if p==2 else p+2;continue
        e=0
        while n%p==0:n//=p;e+=1
        out.append((p,e));p=3 if p==2 else p+2
    if n>1:out.append((n,1))
    return tuple(out)
@lru_cache(None)
def addfactor(p,e):return factor(p**e+1)
@lru_cache(None)
def least(p,lower,bud):
    M=p**lower
    cutoff=max(10,lower)
    for e in range(lower,cutoff):
        if all((M+1)%r for r in bud):return M
        M*=p
    return M # e >= cutoff allowed with all constraints dropped
def mul(u,q):return u+(u+q-1)//q
def verify(a,flag):
    initial={11:2,(17 if flag else 19):2}
    acts=[p for p in P if p<=CUT and p not in initial]
    # q=3,5,7,13 singleton all exact; odd incoming valuations gathered here.
    pre=dict(factor(2**a+1))
    pre[3]=pre.get(3,0)+1
    pre[7]=pre.get(7,0)+1
    stats=[0,0,0,0,0];results=[];trace=sha256()
    def descend(ex,bulk,used,level):
        stats[0]+=1
        def tag(x):trace.update(repr((sorted(ex.items()),sorted(bulk),x)).encode()+b"\n")
        required={p:max(e,2) for p,e in used.items() if p not in (2,*SKIP)}
        for p,e in ex.items():required[p]=max(e,required.get(p,2))
        budgets={}
        for p,e in {**{p:1 for p in SKIP},**ex}.items():
            left=e-used.get(p,0)
            if left<0:stats[1]+=1;tag(1);return
            budgets[p]=left
        slots=a-6-used.get(2,0)-sum(p not in ex for p in required)
        if slots<0:stats[2]+=1;tag(2);return
        rbud=tuple(p**(e+1) for p,e in sorted(budgets.items()))
        u=(128*SCALE+64)//65
        u=mul(u,2**a)
        l=(128*SCALE)//65
        l+=l//2**a
        for p,e in ex.items():
            u=mul(u,p**e)
            l+=l//(p**e)
        if l>2*SCALE:stats[4]+=1;tag(4);return
        for p,e in required.items():
            if p in ex:continue
            lo=max(e,5 if p in bulk else 2,3 if p==17 and not flag else 2)
            u=mul(u,least(p,lo,rbud) if p<=N else p**lo)

        far=N*N
        candidates=[least(p,max(5 if p in bulk else 2,3 if p==17 and not flag else 2),rbud) for p in P if p not in required]
        candidates.extend([far]*slots)
        for q in sorted(candidates)[:slots]:u=mul(u,q)
        if u<2*SCALE:stats[3]+=1;tag(3);return
        if level==len(acts):
            tag(5); results.append((tuple(sorted(ex.items())),tuple(sorted(bulk)),u));return
        tag(0);p=acts[level]
        for e in range(max(required.get(p,2),3 if p==17 and not flag else 2),5):
            w=used.copy()
            for q,x in addfactor(p,e):w[q]=w.get(q,0)+x
            descend({**ex,p:e},bulk,w,level+1)
        descend(ex,bulk|{p},used,level+1)
    for p,e in initial.items():
        for q,x in addfactor(p,e):pre[q]=pre.get(q,0)+x
    descend(initial,set(),pre,0)
    return {'a':a,'17sq':flag,'stats':stats,'survivors':len(results),'first':results[:2],'digest':trace.hexdigest()}
if __name__=='__main__':
    for a in range(12,int(sys.argv[1])+1,4):
        for f in range(2):print(json.dumps(verify(a,f)),flush=True)
```

### independent.py

```python
from hashlib import sha256
from fractions import Fraction as F
from math import isqrt,prod
from functools import lru_cache
from collections import Counter
import json
B=509
end=101
sieve=bytearray(b'\1')*(B+1);sieve[:2]=b'\0\0'
for i in range(2,isqrt(B)+1):
 if sieve[i]:sieve[i*i:B+1:i]=b'\0'*((B-i*i)//i+1)
small={3,5,7,13}
plist=[p for p in range(11,B+1,2) if sieve[p] and p not in small]
def vp(n,p):
 c=0
 while n%p==0:n//=p;c+=1
 return c
@lru_cache(None)
def valu(n):
 ans=Counter()
 for p in [2]+list(range(3,isqrt(n)+1,2)):
  if p*p>n:break
  while not n%p:ans[p]+=1;n//=p
 if n>1:ans[n]+=1
 return ans
@lru_cache(None)
def max_factor(p,lo,limits):
 if p>B:return F(p**lo+1,p**lo)
 k=next((e for e in range(lo,max(lo,10)) if all(vp(p**e+1,q)<=b for q,b in limits)),max(lo,10))
 return F(p**k+1,p**k)
def run(a,flag):
 init={11:2,17 if flag else 19:2}
 picks=[p for p in plist if p<=end and p not in init]
 baseline=F(128,65)*F(2**a+1,2**a)
 count=[0,0,0,0,0];remain=[];trace=sha256()
 def visit(E,H,ix):
  count[0]+=1
  def tag(x):trace.update(repr((sorted(E.items()),sorted(H),x)).encode()+b"\n")
  supply=Counter({3:1,7:1})
  for v in [2**a+1]+[p**e+1 for p,e in E.items()]:supply.update(valu(v))
  lhs={p:1 for p in small}|E
  budgets=tuple(sorted((q,e-supply[q]) for q,e in lhs.items()))
  if any(b<0 for q,b in budgets):count[1]+=1;tag(1);return
  need=(set(supply)|set(E))-{*small,2}
  missing=need-set(E)
  k=a-6-supply[2]-len(missing)
  if k<0:count[2]+=1;tag(2);return
  prop=baseline*prod(F(p**e+1,p**e) for p,e in E.items())
  # Mirror the baseline gate precedence exactly for an apples-to-apples audit.
  if prop>2:count[4]+=1;tag(4);return
  def lower(p):
   return max(2,supply[p],5 if p in H else 2,3 if p==17 and not flag else 2)
  U=prop*prod(max_factor(p,lower(p),budgets) for p in missing)
  optional=(max_factor(p,lower(p),budgets) for p in plist if p not in need)
  top=sorted([*optional,*([F(B*B+1,B*B)]*k)],reverse=True)[:k]
  U*=prod(top)
  if U<2:count[3]+=1;tag(3);return
  if ix==len(picks):
   tag(5);remain.append((E,H));return
  tag(0);p=picks[ix]
  for e in range(lower(p),5):
   visit(E|{p:e},H,ix+1)
  visit(E,H|{p},ix+1)
 visit(init,set(),0)
 return count,len(remain),trace.hexdigest()
if __name__=='__main__':
 data=[json.loads(x) for x in open('primary.jsonl')]
 for r in data:
  got=run(r['a'],r['17sq'])
  assert got==(r['stats'],r['survivors'],r['digest']),(r,got)
 print(sum(r['stats'][0] for r in data),'tree nodes with matching node-trace digests and gate counts; exact independent arithmetic; cells:',len(data))
```
