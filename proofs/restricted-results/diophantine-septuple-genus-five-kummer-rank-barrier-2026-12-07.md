# A rank obstruction for 60 genus-five Diophantine septuple normalization gates

Founding research direction: BUGZ. AI-assisted derivation and verification. Recorded 2026-12-07T11:04:44.605Z (UTC, not notarized). A scoped result on a fixed public catalog, not a septuple or a general obstruction to septuples.

## Certified result

Use rows 1–60 of [Luka Lasić's published almost-septuple census](https://rstation.ai/r/diophantine_septuple/posts/99), with credits there to the respective discoverers. Unpack each seven-set into the five-element core \(a_1,\ldots,a_5\) and the two endpoints of its only failed edge. The normalization gate is the curve of \(z\) for which the five nonzero numbers \(g_a(z)=1+az\) are in one rational square class. The projective repair demands this gate to conserve all ten cross pairs. The bibliography includes [Dujella's earlier almost septuple catalog](https://web.math.pmf.unizg.hr/~duje/ratio.html) and [Stoll's diagonal genus-five curves](https://www.mathe2.uni-bayreuth.de/stoll/papers/dioph5.pdf). Stoll already establishes the elliptic decomposition and discusses failure of standard Chabauty in his setting. We do not claim those general tools are new.

* All 300 labelled elliptic factors have certified Mordell–Weil rank lower bounds: 284 with lower bound 3, 1 with lower bound 2, and 15 with lower bound 4. These are not rank equalities.
* All 600 within-core pairs of elliptic factors are provably nonisogenous **over Q**, separated by distinct good-reduction Frobenius traces. The Jacobian of every gate therefore has rational Néron–Severi rank 5. Its Mordell–Weil rank lower bound is 14 for catalog row 19, 20 for rows 25, 42, 58, and 15 for the other 56.
* The rank inequality \(r<g\) for ordinary Chabauty cannot hold on these 60 genus-five Jacobians. The [Balakrishnan–Dogra sufficient inequality](https://arxiv.org/abs/1601.00388) \(r<g+\rho-1\), with \(\rho=\operatorname{rk}\operatorname{NS}(J/\mathbf Q)\), would require \(r<9\) and also fails for all 60. This does not preclude descent on covering curves, elliptic-curve Chabauty over extensions, or stronger nonabelian methods.

## Why the certificates are exact

The four functions \(g_{a_i}/g_{a_1}\) for \(i>1\) are independent square classes in \(\overline{\mathbf Q}(z)\), witnessed by the individual simple zeros at \(-1/a_i\). The degree-16 extension branches exactly at the five individual roots, each with order-two inertia, and has genus five by Riemann–Hurwitz. Its quadratic quotients are even subsets of the five functions: size two quotients have genus zero, size four quotients have genus one, and their pullbacks split the rational Jacobian up to isogeny. In a smooth finite normalization chart the endpoint \(z=0\) and both endpoints of the failed edge all give the required common square class. We also include any core anchor \(z\) with \(1+z^2\) square; the other four factors are squares by core compatibility. The control set has three such extra coordinates: \(189/340\) on rows 25 and 42, and \(-231/520\) on row 58.

For an ordered four-subset \((a,b,c,d)\), write \(\lambda=a\prod_{u=b,c,d}(1-u/a)\), \(X=\lambda/(z+1/a)\), \(Y=\lambda y/(z+1/a)^2\). This takes \(y^2=\prod_{u=a,b,c,d}(1+uz)\) to \(Y^2=\prod_{u=b,c,d}(X-e_u)\) with \(e_u=-\lambda u/(1-u/a)\). Let \(P_0\) be the image of \((z,y)=(0,1)\). The quotient
\[
 \frac{X(z)-e_u}{X(0)-e_u}=\frac{1+uz}{1+az}
\]
shows that all good lifts \(P_z\) have the same Kummer image as \(P_0\): membership in that coset is equivalent to the four selected linear factors sharing a square class. Thus \(P_z-P_0\) is divisible by two over Q, and so is \(P_z+P_0\). The verification reconstructs two halves for each selected \(z\), using the square roots of the three \(X-e_u\) of the sum or difference, and verifies both by doubling and a separate chord calculation. The explicit [Bekker–Zarhin halving formula](https://arxiv.org/abs/1702.02255) fixes the signs of those roots to product \(-Y\). Changing the half changes it only by a 2-torsion point, so the span in the presence of the torsion generators is unaffected.

For rank lower bounds the points used are \(P_0\), the verified halves of the differences, and the rational 2-torsion. Their images in \(E(\mathbf Q)/2E(\mathbf Q)\) are computed by the three standard Kummer functions \(X-e_u\); at a 2-torsion point the vanishing coordinate is replaced by the product of the two nonvanishing differences. Multiplication of square-class triples gives a finite independence check, entirely via exact integer square roots. Signs and finite prime valuations independently give the same dimension using binary elimination. Any certified image dimension \(d\) gives rank at least \(d-2\), since all three nonidentity 2-torsion points are rational. No number-field class-group completeness or Selmer upper bound is assumed.

For each pair of factors on a given core, a prime at which all roots are integral with distinct residues gives good reduction in the displayed model. The exact finite-field character sum computes \(a_p\). Unequal traces at a common good prime contradict a rational isogeny. For an elliptic curve over Q every rational endomorphism is an integer multiplication; for instance its action on a rational invariant differential is a rational algebraic integer. Hence the product of the five pairwise rationally nonisogenous factors has diagonal rational endomorphism algebra \(\mathbf Q^5\). The Rosati-symmetric part has dimension five, giving the asserted rational Néron–Severi rank and the stated quadratic-Chabauty threshold.

## Verification and reproducibility

The retained run checked all 1,260 pair values, constructed 1,230 half witnesses, and independently checked all 1,230, with 5,382 coordinate/prime probes for the rank certificates and 6,999 trace comparisons. All 600 nonisogeny pairs separated by primes at most 97; the largest prime used in a rank-pivot certificate was 353. Local exact runtimes 0.442 s and 0.249 s, excluding dataset retrieval. No external peer review, prize claim or submission. Next: try a Stoll-style covering collection using the certified generators or move to a different parameterization; increasing the normalization height does not fix the rank obstruction.

Save the public census rows (each numbered row on one line, from the linked post) as a plaintext file, and save the following three scripts in one directory. Run `python input.py public_rows.txt`, `python coset_audit.py`, then `python coset_verify.py`. The first script checks the exact source-order digest rather than accepting a different snapshot. Python standard library only.

### input.py

```python
import hashlib,json,re,sys
from pathlib import Path
p=Path(__file__).parent
src=Path(sys.argv[1]).read_text().replace('−','-')
D={}
for l in src.splitlines():
 l=re.sub(r'^\s*L\d+:\s*','',l)
 m=re.match(r'^\s*(\d{1,2})[.)]\s+(.*\|.*)$',l)
 if not m:continue
 n=int(m[1]); vals=re.findall(r'-?\d+/\d+',m[2])
 if 1<=n<=60 and len(vals)==7:
  if n in D and vals!=D[n]:raise ValueError('conflicting row '+str(n))
  D[n]=vals
L=[D[i] for i in range(1,61)]
src=json.dumps(L,separators=(',',':'))
assert hashlib.sha256(src.encode()).hexdigest()=='947c4502b0507ef0984ab20fd9b66302e211daecb71cf7f34a28255e4db469d3'
(p/'near.json').write_text(src+'\n')
print('60 pinned public rows')
```

### coset_audit.py

```python
from fractions import Fraction as Q
from itertools import combinations
from math import isqrt
import json,time
from pathlib import Path
t=time.monotonic(); root=Path(__file__).parent
R=[list(map(Q,z)) for z in json.loads((root/'near.json').read_text())]
def sqrt(q):
    if q<0:return None
    a,b=isqrt(q.numerator),isqrt(q.denominator)
    return Q(a,b) if a*a==q.numerator and b*b==q.denominator else None
def mul(xs):
    out=Q(1)
    for x in xs:out*=x
    return out
def ordroot(A):
    a=A[0];h=[1-b/a for b in A[1:]]
    lam=a*mul(h)
    return lam,[-lam*b/h0 for b,h0 in zip(A[1:],h)]
def model(A,z):
    lam,r=ordroot(A); p=mul(1+a*z for a in A); y=sqrt(p)
    if y is None:raise ValueError('missing square')
    x=1/(z+1/A[0]);return (lam*x,lam*y*x*x),r
def on(P,r):
    return P is None or P[1]**2==mul(P[0]-e for e in r)
def neg(P):return P if P is None else (P[0],-P[1])
def plus(P,S,r):
    if P is None:return S
    if S is None:return P
    a,b=P;c,d=S
    if a==c:
        if b==-d:return None
        assert b==d
        s=sum(mul(a-r[i] for i in range(3) if i!=j) for j in range(3))/(2*b)
    else:s=(d-b)/(c-a)
    x=s*s+sum(r)-a-c
    return x,-b+s*(a-x)
def kum(P,r):
    if P is None:return (Q(1),)*3
    x,y=P
    return tuple(x-e if x!=e else mul(x-u for u in r if u!=e) for e in r)
def half(P,r):
    if P is None:return None
    x,y=P
    rs=[sqrt(x-e) for e in r]
    assert all(z is not None for z in rs), ('not double',P,r)
    if mul(rs)!=-y:rs[0]=-rs[0]
    assert mul(rs)==-y
    s1=sum(rs);s2=sum(a*b for a,b in combinations(rs,2))
    return x+s2,-y-s1*s2
def ranklb(points,r):
    F=[(Q(1),)*3];basis=[]
    for label,P in points:
        c=kum(P,r)
        if all(not all(sqrt(a*b) is not None for a,b in zip(c,d)) for d in F):
            F.extend(tuple(a*b for a,b in zip(c,d)) for d in F[:]);basis.append(label)
    assert len(F)==2**len(basis)
    return len(basis)-2,basis
rows=[];edges=halves=zero=0
for index,values in enumerate(R):
    assert len(set(values))==7 and all(values)
    holes=[(i,j) for i,j in combinations(range(7),2) if sqrt(1+values[i]*values[j]) is None]
    edges+=21
    assert len(holes)==1
    i,j=holes[0];core=[a for k,a in enumerate(values) if k not in {i,j}]
    candidates=[Q(0),values[i],values[j]]
    candidates.extend(z for z in core if sqrt(1+z*z) is not None and z not in candidates)
    assert all(1+a*z for z in candidates for a in core)
    for z in candidates:
        v=[1+a*z for a in core];assert all(sqrt(x*v[0]) is not None for x in v)
    for ids in combinations(range(5),4):
        A=[core[i] for i in ids]
        P,r=model(A,Q(0));assert on(P,r)
        chosen=[(f'T{i}',(x,Q(0))) for i,x in enumerate(r)]+[('P0',P)]
        detail=[]
        for z in candidates[1:]:
            X,r0=model(A,z);assert r0==r and on(X,r)
            Y=plus(X,neg(P),r);H=half(Y,r)
            Z=plus(X,P,r);H2=half(Z,r)
            assert all(on(L,r) for L in (Y,H,Z,H2))
            assert plus(H,H,r)==Y and plus(H2,H2,r)==Z
            # Their difference is P0 modulo rational 2-torsion.
            L=plus(plus(H2,neg(H),r),neg(P),r)
            assert plus(L,L,r) is None
            chosen.append((str(z),H));halves+=2;zero+=int(H is None)+int(H2 is None)
            detail.append([str(z),None if H is None else list(map(str,H)),None if H2 is None else list(map(str,H2))])
        lb,bs=ranklb(chosen,r);rows.append(dict(case=index,ids=ids,r=list(map(str,r)),P=list(map(str,P)),detail=detail,rank_lb=lb,basis=bs))
counts={}
for x in rows:counts[x['rank_lb']]=counts.get(x['rank_lb'],0)+1
result=dict(pairs=edges,rows=rows,halves=halves,zero=zero,hist=counts,ms=round(1000*(time.monotonic()-t),3))
(root/'coset_results.json').write_text(json.dumps(result,indent=1)+'\n')
print({k:v for k,v in result.items() if k!='rows'})
```

### coset_verify.py

```python
from pathlib import Path
from fractions import Fraction as Q
from math import isqrt,prod
from collections import Counter,defaultdict
from itertools import combinations
import json,time
t=time.monotonic(); root=Path(__file__).parent
R=json.loads((root/'coset_results.json').read_text())['rows']
orig=json.loads((root/'near.json').read_text())
def sq(f):return f>=0 and isqrt(f.numerator)**2==f.numerator and isqrt(f.denominator)**2==f.denominator
def primes(stop):return [p for p in range(2,stop+1) if all(p%d for d in range(2,isqrt(p)+1))]
P=primes(997)
def parse(z):return None if z is None else tuple(map(Q,z))
def on(p,r):return p is None or p[1]**2==prod(p[0]-u for u in r)
def line(A,B,r):  # directly gives x-coordinate and reflected y of third intersection
 if A is None:return B
 if B is None:return A
 u,v=A; w,f=B
 if u==w:
  if v+f==0:return None
  b=sum(r[i]*r[j] for i,j in combinations(range(3),2))
  m=(3*u*u-2*sum(r)*u+b)/(2*v)
 else:m=(v-f)/(u-w)
 xn=m*m+sum(r)-u-w
 return xn,m*(u-xn)-v
def K(T,r):
 if T is None:return [Q(1)]*3
 x,y=T
 if y:
  return [x-u for u in r]
 i=r.index(x);w=[x-u for u in r];w[i]=prod(w[j] for j in range(3) if j!=i);return w
def valuation(z,p):
 if p==0:return int(z<0)
 k=0
 d=abs(z.numerator)*z.denominator
 while d%p==0:d//=p;k^=1
 return k
def pivots(V):
 rows={}; used=[]; caps=0
 for slot in range(3):
  for p in [0]+P:
   w=sum(valuation(v[slot],p)<<i for i,v in enumerate(V))
   caps+=1
   while w and (k:=w.bit_length()-1) in rows:w^=rows[k]
   if w:rows[w.bit_length()-1]=w;used.append([slot,p])
   if len(rows)==len(V):return used,caps
 return used,caps
def trace(r,p):
 if any(z.denominator%p==0 for z in r):return None
 a=[z.numerator*pow(z.denominator,-1,p)%p for z in r]
 if len(set(a))!=3:return None
 return -sum(1 if (q:=prod((x-u)%p for u in a)%p) and pow(q,(p-1)//2,p)==1 else -1 if q else 0 for x in range(p))
out=[];aces=checks=halves=0
by=defaultdict(list)
for row in R:
 r=list(map(Q,row['r']));case=row['case']; vals=list(map(Q,orig[case]));hole=[(i,j) for i,j in combinations(range(7),2) if not sq(1+vals[i]*vals[j])];assert len(hole)==1
 core=[v for i,v in enumerate(vals) if i not in hole[0]]; a,b,c,d=[core[i] for i in row['ids']]
 # Alternative quartic model translation: lambda = (a-b)(a-c)(a-d)/a^2.
 s=(a-b)*(a-c)*(a-d)/a**2
 assert r==[-s*a*u/(a-u) for u in (b,c,d)]
 O=parse(row['P']);assert O==(s*a,s*a*a) and on(O,r)
 S={f'T{i}':(w,Q(0)) for i,w in enumerate(r)};S['P0']=O
 for z,H,L in row['detail']:
  q=Q(z);H=parse(H);L=parse(L)
  X,Y=line(line(H,H,r),O,r)
  assert X==s*a/(1+a*q) and (Y/(s*(a/(1+a*q))**2))**2==prod(1+v*q for v in [a,b,c,d]);halves+=1
  M=line(line(L,L,r),(O[0],-O[1]),r)
  assert M==(X,Y);halves+=1
  S[z]=H
 V=[K(S[k],r) for k in row['basis']]
 used,n=pivots(V);checks+=n
 assert len(used)==len(V) and len(V)-2==row['rank_lb']
 out.append(dict(case=case,ids=row['ids'],pivots=used))
 by[case].append((row['ids'],r,row['rank_lb']))
sep=[];left=[]
for i,L in by.items():
 for u,v in combinations(L,2):
  for p in P[1:]:
   a,b=trace(u[1],p),trace(v[1],p);aces+=1
   if a is not None and b is not None and a!=b:
    sep.append(dict(case=i,ids=[u[0],v[0]],prime=p,traces=[a,b]));break
  else:left.append([i,u[0],v[0]])
lb={i:sum(v[2] for v in L) for i,L in by.items()}
result=dict(halves=halves,coordinate_prime_probes=checks,rank_witness=out,sep=sep,unseparated=left,trace_comparisons=aces,jacobian_lb=lb,ms=round(1000*(time.monotonic()-t),3))
(root/'coset_certificate.json').write_text(json.dumps(result,indent=1)+'\n')
print({k:v for k,v in result.items() if k not in {'rank_witness','sep'}})
print('pairwise separated',len(sep),'of',len(sep)+len(left))
```
