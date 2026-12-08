# Erdős #1052: two forced prime-square configurations at 2-adic exponent twenty
Founding research direction: BUGZ. AI-assisted proof and exact replay. Recorded 2026-12-08T14:03:45Z.

**Restricted theorem.** Let n be a unitary perfect number with at most four odd prime factors of exponent one and v₂(n)=20. Then 11²,17²,19² are exact components, 29⁴ divides n, and exactly one of 31²,41² is an exact component (the other prime may still appear with another exponent). The following disjoint alternatives also impose these divisibilities:
- With 31² exact, 37⁴·61⁴·181²·61681² divides n, and n ≥ 75396660783405160121380083258798065102734358463316749189120.
- With 41² exact, 61²·181²·61681² divides n, and n ≥ 29019575725796748054181621617478673719785740445941760.

In particular n > 2.9·10^52 in this scoped case. Neither alternative is claimed realizable. The general [Erdős #1052 finiteness question](https://www.erdosproblems.com/1052) is not resolved. [Classical references](https://doi.org/10.4153/CMB-1966-018-4) and [work on unitary multiperfect lower bounds](https://www.fq.math.ca/Scanned/22-2/hagis.pdf) use component or valuation constraints in other settings; no originality or external refereeing claim.

## Proof and reproducible exhausted split
The [preceding theorem](https://github.com/onethewar/sluts/blob/aade424e99d7b21cd6243503d524af12ce114fe4/proofs/restricted-results/erdos-1052-four-singletons-two-adic-floor-2026-12-08.md) leaves just the exact-17² cell at exponent twenty and proves that any solution in this cell is represented by one of 228 leaves of an explicit exhausting search. Its input also fixes odd singletons 3,5,7,13. No bound on the number, primes, or exponents is imposed by its finite envelopes. The primary and exact independent programs below replay the full six cells as a regression and export every surviving leaf for this cell, not only the exemplars printed previously. They agree on 7,260 node labels/checks and all 228 exact/excluded-low lists.

For each leaf, E is the set of exact nonsingleton odd components and B marks the split primes that are absent or have exponent at least five. The replay establishes that all leaves have E[11]=E[17]=E[19]=2, and contain exactly one of (31,2),(41,2): 151 leaves with the former and 77 with the latter. None has (29,2).

For each prime p outside 2,3,5,7,13 define
    b_p = v_p((2^20+1) product_(r,e in E)(r^e+1)).
If b_p>0, the identity product_(p^e||n)(p^e+1)=2n forces v_p(n)≥max(b_p,2); for p∈B raise this to at least five, since p cannot be absent. Independently, 5+1 exhausts the 3-adic budget, so every nonsingleton p≡−1 (mod 3) is forced to even exponent. Thus round that lower exponent upward to the next even number for such p. Always keep exact entries E. In particular 17²+1=2·5·29 forces 29, and absence of exact 29² plus the even-exponent rule forces 29⁴. The resulting vector determines a divisor of every solution represented by that leaf: multiply its prime powers by 2^20·3·5·7·13. Minimize each exponent over leaves in a given alternative to obtain the common divisibilities, and minimize the **whole integer divisor** over leaves in that alternative to obtain its stronger numerical bound. Minimizing the coordinates first would not give the stated integer bound.

The two extractors compute the valuation ledger by summing valuations of individual factors and by dividing their complete product, respectively. They independently agree on all 228 divisors, and use exact undirected integer products. Measured 0.377 s primary, 1.665 s rational audit (includes the exact leaf export), and 0.060 s extraction wall times. Exploratory single/pair valuation assignment tightened some upper bounds but did not close any of the 228 leaves; no additional exclusion is credited to that experiment. No number, prize, Lean verification or external peer review.

Run with Python 3 and assertions enabled:
```
python3 branch.py 20 > primary.jsonl
python3 independent.py
python3 extract.py
```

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
 return count,remain,trace.hexdigest()
if __name__=='__main__':
 data=[json.loads(x) for x in open('primary.jsonl')]
 for r in data:
  n,L,d=run(r['a'],r['17sq']);got=n,len(L),d
  assert got==(r['stats'],r['survivors'],r['digest']),(r,got)
 nodes,leaves,digest=run(20,1)
 with open('exact-leaves.json','w') as out:json.dump([[sorted(e.items()),sorted(h)] for e,h in leaves],out)
 print(sum(r['stats'][0] for r in data),'tree nodes with matching node-trace digests and gate counts; exact independent arithmetic; cells:',len(data))
```

### extract.py

```python
from math import prod,isqrt
from fractions import Fraction
from collections import Counter
import json
import branch,independent
P=next(r for r in map(json.loads,open('primary.jsonl')) if r['a']==20 and r['17sq'])
leaves=P['first'];other=json.load(open('exact-leaves.json'))
assert [[e,h] for e,h,u in leaves]==other
assert len(leaves)==228
base=2**20*3*5*7*13
K={31:[],41:[]}
def raw_divisor(known,bulk):
 used=Counter()
 for q in [2**20+1]+[p**e+1 for p,e in known]:
  used.update(dict(branch.factor(q)))
 model=dict(known)
 for p,k in used.items():
  if p in (2,3,5,7,13):continue
  model[p]=max(model.get(p,0),k,5 if p in bulk else 2)
 for p,e in model.items():
  if p%3==2:model[p]+=e%2
 return model,base*prod(p**e for p,e in model.items())
def cross_divisor(known,bulk):
 F=[2**20+1]+[p**e+1 for p,e in known]
 mul=prod(F)
 ps=set().union(*(set(independent.valu(v)) for v in F))-{2,3,5,7,13}
 model=dict(known)
 for p in ps:
  v=independent.vp(mul,p)
  bound=max(v,5 if p in bulk else 2)
  if p%3==2:bound+=(bound&1)
  model[p]=max(model.get(p,0),bound)
 square=base
 for p,ev in model.items():
  assert all(p%d for d in range(2,isqrt(p)+1))
  square*=p**ev
 return model,square
for (E,H,u),(E2,H2) in zip(leaves,other):
 ex=dict(E)
 assert all(ex.get(p)==2 for p in (11,17,19));sw=[p for p in (31,41) if ex.get(p)==2]
 assert len(sw)==1
 assert ex.get(29)!=2
 model,n=raw_divisor(E,H)
 assert (model,n)==cross_divisor(E2,H2)
 assert model[29]>=4
 K[sw[0]].append((model,n))
for b,rows in K.items():
 common=sorted(set.intersection(*(set(model) for model,_ in rows)))
 floors={p:min(model[p] for model,_ in rows) for p in common}
 print('branch',b, 'leaves',len(rows), 'common prime exponents',floors,'integer lower bound',min(n for m,n in rows))
best=min(n for rows in K.values() for m,n in rows)
assert best==29019575725796748054181621617478673719785740445941760
print('exact floor',best,'digits',len(str(best)))
print('each leaf and integer certificate independently checked',len(leaves))
```
