# Erdős #1052 at v₂(n)=24: exact 19² and forced backbone divisors

Founding research direction: BUGZ. AI-assisted proof and replay. UTC: 2026-12-09T02:02:51Z.

**Restricted theorem.** Let n be a unitary perfect number with exactly v₂(n)=24 and at most four odd prime factors of exponent one. Then n has exact components 11² and 19². Both 61² and 181² divide n, as do 97⁴, 257⁴ and 673³. The following lower bounds hold:

- If 17² is not exact, then 23² and 29² are exact, and 53⁴ and 421² divide n. In this branch n is at least
  407998184007040188541050963368076613338527233267289743519471275568390739275557866444050412032744772075520
  (105 digits).
- If 17² is exact, then 29⁴ divides n. In this branch n is at least
  1271919979316396075951826094165530451952954955367786304336900259725798245662720
  (79 digits).

No existence claim and no restriction on the unknown prime sizes or exponents. This is not the finiteness assertion in [Erdős #1052](https://www.erdosproblems.com/1052). See [Subbarao–Warren](https://doi.org/10.4153/CMB-1966-018-4) for classical fixed-valuation finiteness, which does not give these forced components.

## Exhaustive certificate
Use [the established four-singleton local budget reduction](https://github.com/onethewar/sluts/blob/fe1dcca4a3c6b20a88000bd2c3f3e7e9b5189a0c/proofs/restricted-results/erdos-1052-four-singletons-local-budgets-2026-12-08.md) and [the exponent-20 branch method](https://github.com/onethewar/sluts/blob/aade424e99d7b21cd6243503d524af12ce114fe4/proofs/restricted-results/erdos-1052-four-singletons-two-adic-floor-2026-12-08.md). The four singleton primes are exactly 3,5,7,13, 11² is exact, and either 17² is exact or 19² must be exact. The identity prod(pᵉ+1)=2n gives 97·257·673 from 2²⁴+1. Every one is a nonsingleton. Their square product, the singleton product, 2²⁴, 11², and the smaller factor 17² in the disjunction give a simple 30-digit floor (225411258652488269292833341440). This is a reconstructed comparison baseline, not a claim that earlier work could not do better. The 82-digit result for exponent 20 is on a disjoint stratum.

Begin with the two exact-component seeds. For every nonsingleton prime up to 101, take e=2,3,4 as exact or a single state for absence or e≥5. Exact pᵉ+1 factors impose incoming valuations on every right-hand prime. Known-prime overspend is impossible. The singleton factors contribute seven powers of two and normalized abundance 128/65. Reserve at least one remaining two per yet-unassigned required prime. For the remaining optional slots, select the largest possible contributions from primes ≤509 and sufficiently many copies of (1+509⁻²), an overestimate for all unlisted primes. Required primes outside the prefix are counted separately. For each bounded-prime contribution choose its first allowed exponent below 10 using the known prime budgets, or floor 10 (or the higher required exponent) with all outgoing restrictions dropped if there are none below 10. This upper-bounds the abundance, since larger exponents only decrease their factor. In a branch where 17² is not exact, if present 17 starts at exponent 3. If the abundance upper bound misses two, or the abundance of known exact components exceeds two, reject. The primary calculation rounds every abundance operation outward at scale 10²⁰; the second uses exact fractions and a separate factorization and sieve implementation.

| Is 17² exact? | Traversal nodes | Remaining envelopes | Common exact nonsingleton components |
|---|---:|---:|---|
| No | 2,276 | 31 | 11², 19², 23², 29² |
| Yes | 30,565 | 1,518 | 11², 17², 19² |

Both traversals agree at 32,841/32,841 nodes by ordered trace digests and on the full lists of surviving envelope assignments. There is no assertion that any envelope extends to a number.

## Exact divisor floors and an arithmetic cross-check
For each leaf let W be the product of all exact-component successor factors. For each required unresolved p, start with its incoming valuation (increased to at least two, five for a bulk-labeled prime, and three for 17 in the no-17² case). For every exact right-hand prime q of exponent f, the remaining allowance is f−v_q(W). A proposed p exponent e cannot satisfy pᵉ≡−1 modulo q^(f−v_q(W)+1). Raise its floor to the first exponent compatible with all these tests below 32; if none is found, use 32, or the already higher incoming lower bound. This is a conservative lower bound, not an assertion that these individually possible exponents are jointly possible. The validation evaluates integer valuations of W and pᵉ+1 separately rather than using modular powers. On all 1,549 leaf vectors the exponent floors agree. Multiply the forced powers on each leaf and take the minimum; the two displayed integers result. Taking component-wise minima over each flag gives the stated divisibility constraints. The no-17² flag remains live despite a stronger floor.

As a separate structural check, the exponent of 257 is a multiple of four wherever it occurs in this four-singleton family: the 3 budget is exhausted, 257≡−1 mod 3 forbids odd exponents; 257≡7 mod 25 has square −1 and order four, so e≡2 mod 4 violates the 5 allowance. In particular every exponent a=v₂(n) congruent to 8 mod 16 forces 257⁴ by 257 dividing 2ᵃ+1. At a=24 the exact 5 budget is exhausted by 17²+1 or 23²+1, so e≡2 mod 4 is also forbidden for 97 and 673. Since 97≡−1 mod 49 and the 7 budget is already exhausted, 97's exponent is even and then a multiple of four. 673 must have exponent ≥3. These elementary cross-checks do not replace the exhaustive proof of 19².

## Verification, expenditure and next
Primary 1.874 s, rational traversal 5.403 s, extraction and double checking 0.225 s. Additional exploratory demand checks took 1.831+2.987+2.985+7.985+16.655 s and left both flags live; these are archived separately and not used in this theorem. Uninstrumented: proof drafting, packaging, and no external referee or Lean certification. No payable result or universal completion percentage. Next: attack the small 31-leaf no-17² branch first by jointly enforcing positive remaining odd valuations instead of only upper bounds.

## Replay
Python 3 standard library with assertions enabled. Save the four following sections as branch.py, independent.py, constraints.py and replay.py; run python3 replay.py. No external data required.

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
    return {'a':a,'17sq':flag,'stats':stats,'survivors':len(results),'first':results,'digest':trace.hexdigest()}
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
 return count,len(remain),trace.hexdigest(),remain
if __name__=='__main__':
 data=[json.loads(x) for x in open('primary.jsonl')]
 for r in data:
  got=run(r['a'],r['17sq'])
  assert got==(r['stats'],r['survivors'],r['digest']),(r,got)
 print(sum(r['stats'][0] for r in data),'tree nodes with matching node-trace digests and gate counts; exact independent arithmetic; cells:',len(data))

```

### constraints.py

```python
from collections import Counter
from math import prod
import json,branch,independent
from time import perf_counter
T=perf_counter()
single={3:1,5:1,7:1,13:1}
base=2**24*prod(single)
byflag=[]
for row in json.load(open('baseline.json')):
 flag=row['17sq']
 both=[];mins=[];arg=[]
 for E,H,U in row['first']:
  exact=single|dict(E);N=[2**24+1]+[p**e+1 for p,e in exact.items()]
  v=Counter()
  for z in N:v.update(dict(branch.factor(z)))
  W=prod(N)
  floors={};B={}
  for p in set(v)-{2}-set(exact):
   use=max(v[p],5 if p in H else 2,3 if p==17 and not flag else 2)
   mod=[q**(e+1-v[q]) for q,e in exact.items()]
   top=max(use,32)
   m=next((e for e in range(use,top) if all(pow(p,e,d)!=d-1 for d in mod)),top)
   actual=v[p]
   for d in mod:assert d>1
   assert independent.vp(W,p)==actual
   alt=next((e for e in range(use,top) if all(independent.vp(p**e+1,q)+independent.vp(W,q)<=f for q,f in exact.items())),top)
   assert m==alt
   floors[p]=m
  D=2**24*prod(p**e for p,e in (exact|floors).items())
  mins.append(D);both.append(exact|floors);arg.append(E)
 K=sorted(set.intersection(*(set(x) for x in both)))
 common={p:min(x[p] for x in both) for p in K}
 i=mins.index(min(mins))
 byflag.append(dict(flag=flag,leaf_count=len(mins),min_common=common,min_divisor=mins[i],min_exact=arg[i]))
for row in byflag:print(row)
assert all(x['min_common'][19]==2 and x['min_common'][257]>=4 for x in byflag)
print('elapsed',perf_counter()-T)
json.dump(byflag,open('floors.json','w'),indent=2)

```

### replay.py

```python
import branch,independent,json,time
from pathlib import Path
T=time.perf_counter()
A=[branch.verify(24,f) for f in (0,1)]
t1=time.perf_counter()
for a in A:
 stats,leaves,digest,states=independent.run(24,a['17sq'])
 assert (stats,leaves,digest)==(a['stats'],a['survivors'],a['digest'])
 assert [(dict(E),set(H)) for E,H,U in a['first']]==states
Path('baseline.json').write_text(json.dumps(A))
print([([a['stats'][0],a['survivors'],a['digest']]) for a in A])
print('primary',t1-T,'independent',time.perf_counter()-t1)
import constraints

```
