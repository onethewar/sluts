# Character quotients of the row-28 Diophantine extension curve
Founding research direction: BUGZ. AI-assisted proof and exact replay. Recorded 2026-12-08T11:34:09Z (UTC system clock, not notarized).

**Scope.** Fix the five-member core of [Lasić's row 28](https://rstation.ai/r/diophantine_septuple/posts/99), in order: −57/676, 2009/4563, 32/27, 25181/5292, 127008/11881. A complete answer to the [original problem](https://rstation.ai/problems/diophantine_septuple) would exhibit seven distinct nonzero rational numbers with all 21 off-diagonal products plus one rational squares, or prove nonexistence. This paper does neither. Related global methods: [Dujella et al., rational sextuples](https://arxiv.org/abs/1507.00569) and [Stoll, split descent](https://www.impan.pl/en/publishing-house/journals-and-series/acta-arithmetica/all/98/3/83397/implementing-2-descent-for-jacobians-of-hyperelliptic-curves).

## Results
The genus-17 extension curve, imposing all five conditions individually, has Jacobian Q-isogenous to the product of the Jacobians of the 16 positive genus character quotients, namely ten cubic elliptic curves, five quartic elliptic curves, and one quintic genus-two curve. For the quartic product quotients, ranks lie in intervals 1234: [5,6], 1235: [6,7], 1245: [4,4], 1345: [5,5], 2345: [4,5]. The genus-two quotient has Jacobian rank at least 1, and over the algebraic closure has no degree-two map to a genus-one curve. In consequence the genus-17 curve has Jacobian rank at least **72**, building on [the ten audited cubic factors](https://github.com/onethewar/sluts/blob/f77b46840a343ab6ac86a9500b07bfef169606bd/proofs/restricted-results/row28-septuple-three-condition-projection-ranks-2026-12-08.md) of total rank ≥47. Quartic contribution ≥24 and quintic ≥1. Four-condition genus-five curve rank lower bounds in the same lexicographic order are 24,25,22,24,23. Rank is not a rational-point count.

## Proof
Let c_i denote the core values and f_i=1+c_i z. Multiquadratic squareclasses are independent by valuations at the five separate zeros. The curve whose function field adjoins all five square roots has genus 17 by Riemann–Hurwitz: the five finite zeros and infinity each have inertia of order two. Each nontrivial character I of the simultaneous sign group gives a double-cover quotient y²=product_(i∈I) f_i. Its pullback on differentials is nonzero on the quotient space and sits entirely in the character I. The genera for |I|=3,4,5 sum to 10+5+2=17, so these pullbacks span. The corresponding map of Jacobians to the product is a surjective homomorphism of equal-dimensional abelian varieties, hence an isogeny over Q. The same argument in the four-condition variant has four cubic characters and one quartic, total genus five.

For a quartic choose a=c_i as first member, and b among the other three. Put r=−1/a, u=1/(z−r), v=y u², K=a·product_b(1+br). Then v²=a·product_b((1+br)u+b), and X=K u,Y=K v give a monic split cubic with roots −Kb/(1+br). The code clears denominators by a square scaling of X and its compatible cube scaling of Y. Bound the rank with the split elliptic Kummer map: x−e in the three coordinates, with complementary difference products at roots. The dimension of the rational image minus two is the rank. For each lower certificate the code checks actual rational points on the cubic and 140 exact doubling identities; row reduction on rational squareclasses then proves the lower bound. Seeds alone yielded rank ≥4 on each quartic; newly found product-quotient points and their combinations improved the rank floor by four in sum. A point on a product quotient need not obey each square condition.

For the upper certificates the global support is −1 and primes dividing root differences, after translating and removing common square factors. This follows outside the support by comparing valuations of the three differences and using the square-product identity. The required local classes retain valuation parity and quadratic residue sign at odd primes, and unit mod 8 at 2, plus real signs. The primary residue walk covers negative valuations and all integral classes up to enough depth for at most one coordinate to remain unresolved, then allows all compatible unresolved classes. The audit independently uses closest root plus p-adic depth and unit, repeats elimination, and agrees exactly on the constraint set. These are safe upper bounds without a Tate–Shafarevich finiteness assumption. The attached verification also independently checks 121 recorded finite elliptic points.

For the genus-two quotient set C=product_i c_i, X=Cz, Y=C² y, and e_i=−C/c_i, giving Y²=product_i(X−e_i). The split hyperelliptic Kummer map on divisor classes, as in Stoll, sends [P−∞] to the five x(P)−e_i squareclasses with the derivative substitution at roots. The Weierstrass classes supply dimension four. Adding the point above z=0 gives dimension five, proving the lower bound 1. For the geometric degree-two obstruction, any degree-two elliptic map supplies an involution other than the hyperelliptic involution and thus a nontrivial projective symmetry of the six branch points. Any possible projective symmetry is determined by the images of three rational branch points, so it is defined over Q even if tested over the algebraic closure. The exact cross-ratio check tests all 720 branch permutations and finds only the identity. An independent check tests all 15 fixed-point-free involution permutations by the determinant of the trace-zero Möbius system; none lift to a projective symmetry. This does not rule out higher-degree elliptic maps or all isogeny decompositions.

## Recorded experiment and residual
Reduced box |numerator(z)|≤5000, 1≤denominator≤5000: modular sieve retains 892,037 of the product-curve obligations from 50,005,000 scanned index pairs, including 30,401,831 primitive pairs; actual modular table visits 191,686,265. Exact arithmetic gives 34 product-curve abscissas counting occurrences across six quotients. All 34 pass direct rational checks; 13 small-box points exactly reproduced with no sieve. No compatible new extension or eligible prize result. Numerical work: prelim failed optional Boost build .031 s, replaced by standard C++ and Python exact integers; main scan and final positive-certificate replay timings are recorded in the archival logs. Note that the scan generates points; the rank proof does not need a claim of exhaustiveness. Internal independent arithmetic implementations, no external refereeing or priority. Next: a quadratic cover with linked local classes or a full split genus-two descent, not classical rank-less-than-genus Chabauty on the genus-17 curve.

## Reproduce the certificates
Copy each named code block to a file in one directory. Install Python 3 and SymPy if not already available. Run:
```
python quartic.py > lower.json
python upper.py > upper.json
python audit.py
python genus2.py
```
The published subset contains all certificate inputs and does not need to re-run the height scan. The embedded arbitrary-precision arithmetic uses Fraction and standard integer operations except prime factorization in SymPy.

### points.json

```json
[["0", "-27/32", "-57/676", "-4563/2009"], ["0", "-3/4", "-27/32", "676/57", "-186/823", "-459/1112", "-507/1894", "816/2537", "2427/2539", "2009/4563"], ["0", "32/27", "676/57", "780/1421", "-4563/2009"], ["0", "-27/32", "676/57", "-1116/637", "-901/1043", "-4563/2009"], ["0", "-27/32", "676/57", "-4563/2009", "-2808/3319"], ["0", "-27/32", "676/57", "-4563/2009"]]

```

### base.py

```py
from fractions import Fraction as F
from itertools import combinations,product
from math import isqrt,prod,lcm
from sympy import factorint
import json
core=tuple(map(F,['-57/676','2009/4563','32/27','25181/5292','127008/11881']))
ext=tuple(map(F,['0','4181/5292','69207/33124']))
def sqrt(x):
 if x<0:return None
 a,b=isqrt(x.numerator),isqrt(x.denominator)
 return F(a,b) if a*a==x.numerator and b*b==x.denominator else None
def curve(indices):
 A=[core[i] for i in indices];e=[-prod(A)/a for a in A]
 L=lcm(*(a.denominator for a in e));S=L*L
 return [int(a*S) for a in e],prod(A)*S,S,L
def add(P,Q,e):
 if P is None:return Q
 if Q is None:return P
 x,y=P;z,w=Q
 if x==z and y==-w:return None
 a=-sum(e)
 b=sum(i*j for i,j in combinations(e,2))
 m=(3*x*x+2*a*x+b)/(2*y) if x==z else (w-y)/(z-x)
 xx=m*m-a-x-z
 return (xx,m*(x-xx)-y)
def halves(P,e):
 if P is None:return []
 x,y=P
 D=[sqrt(x-r) for r in e]
 if None in D:return []
 R=set()
 for c in product([-1,1],repeat=3):
  a,b,d=[s*t for s,t in zip(c,D)]
  if a*b*d!=-y:continue
  h=a*b+a*d+b*d
  Q=x+h,-y-(a+b+d)*h
  assert on(Q,e) and add(Q,Q,e)==P
  R.add(Q)
 assert len(R)==4
 return sorted(R)
def on(P,e):return P is None or P[1]**2==prod(P[0]-u for u in e)
def kummer(P,e):
 if P is None:return [F(1),F(1),F(1)]
 x,y=P
 return [x-u if x!=u else F(prod(u-v for v in e if v!=u)) for u in e]
def bits(P,e):
 return frozenset((i,int(p)) for i,x in enumerate(kummer(P,e)[:2]) for p,n in factorint(x.numerator*x.denominator).items() if n%2)
def rank(B):
 piv={}
 for b in B:
  b=set(b)
  while b:
   k=max(b)
   if k in piv:b^=piv[k]
   else:piv[k]=b;break
 return len(piv)
def solve(ind):
 e,A,S,L=curve(ind); c=[core[i] for i in ind]
 P0=(F(0),A*L)
 assert on(P0,e)
 values=tuple(core[i] for i in range(5) if i not in ind)+ext
 pts=([(None,0)]+[((F(x),F(0)),0) for x in e]+[(P0,0)])
 tests=0
 for z in values:
  roots=[sqrt(1+b*z) for b in c];assert None not in roots
  P=(A*z,A*L*prod(roots));assert on(P,e)
  pts.append((P,0))
  Q=add(P,(P0[0],-P0[1]),e)
  if Q is not None:
   H=halves(Q,e);assert len(H)==4;tests+=4
   pts.extend((x,1) for x in H)
 pts=list(dict(pts).items())
 data=[bits(P,e) for P,d in pts]
 return dict(indices=ind,roots=e,points=[None if P is None else list(map(str,P)) for P,d in pts],dim=rank(data),lower=rank(data)-2,halving_tests=tests)
if __name__=='__main__':
 T=[solve(ind) for ind in combinations(range(5),3)]
 print(json.dumps(T,indent=2))
 for r in T: print(r['indices'],r['lower'],r['dim'],r['halving_tests'],file=__import__('sys').stderr)

```

### quartic.py

```py
from base import *
def model(ind):
 a,b,c,d=[core[i] for i in ind]; B=[b,c,d]
 r=-1/a; K=a*prod(1+b*r for b in B)
 E=[-K*b/(1+b*r) for b in B]; L=lcm(*(v.denominator for v in E))
 return r,K,L,[int(v*L**2) for v in E]
def makeclass(P,e,sup):
 data=[]
 for j,v in enumerate(kummer(P,e)[:2]):
  if v<0:data.append((j,-1))
  t=abs(v.numerator*v.denominator)
  for p in sup:
   if p<=1:continue
   b=0
   while t%p==0:t//=p;b^=1
   if b:data.append((j,p))
  assert isqrt(t)**2==t
 return frozenset(data)
def bits(P,e):return makeclass(P,e,factorint(abs(prod(a-b for a,b in combinations(e,2)))))
def solve(ind):
 r,K,L,E=model(ind)
 C=[core[i] for i in ind]
 def fromz(z):
  Y=prod(sqrt(1+a*z) for a in C)
  u=1/(z-r)
  return K*u*L**2,K*Y*u**2*L**3
 P0=fromz(F(0))
 pts=[None]+[(F(x),F(0)) for x in E]+[P0]
 vals=tuple(core[i] for i in range(5) if i not in ind)+ext
 ct=0
 for z in vals:
  P=fromz(z); Q=add(P,(P0[0],-P0[1]),E)
  assert on(P,E)
  pts.append(P)
  if Q is not None:
   H=halves(Q,E);assert len(H)==4;pts+=H;ct+=4
 lead=sqrt(prod(C))
 if lead is not None:
  pts.extend([(F(0),K*lead*L**3),(F(0),-K*lead*L**3)])
 scanned=json.load(open('points.json'))[next(i for i in range(5) if i not in ind)]
 for z0 in map(F,scanned):
  if z0==r:continue
  y=sqrt(prod(1+a*z0 for a in C));assert y is not None
  u=1/(z0-r);P=(K*u*L**2,K*y*u**2*L**3);assert on(P,E)
  pts.append(P)
 pts=list(dict.fromkeys(pts));assert all(on(P,E) for P in pts)
 sup=factorint(abs(prod(a-b for a,b in combinations(E,2))))
 basis={}; extra=[]
 for P in pts:
  if P is None:continue
  v=set(makeclass(P,E,sup));Q=P
  while v:
   k=max(v)
   if k not in basis:basis[k]=(v,Q);break
   w,R=basis[k];v^=w;Q=add(Q,(R[0],-R[1]),E)
  if not v and Q is not None and all(Q[0]!=r for r in E):
   H=halves(Q,E);assert len(H)==4;ct+=4;extra+=H
 pts=list(dict.fromkeys(pts+extra))
 data=[makeclass(P,E,sup) for P in pts]
 return dict(indices=ind,roots=E,points=[None if x is None else list(map(str,x)) for x in pts],lower=rank(data)-2,halves=ct,parameters=[str(r),str(K),str(L)])
if __name__=='__main__':
 T=[solve(ind) for ind in combinations(range(5),4)]
 print(json.dumps(T,indent=2))
 for r in T:
  E=r['roots']
  from math import gcd
  g=gcd(*(x-E[0] for x in E))
  S=prod(int(p)**(n//2*2) for p,n in factorint(g).items())
  E=[(x-E[0])//S for x in E]
  print(r['indices'],r['lower'],r['halves'],factorint(abs(prod(a-b for a,b in combinations(E,2)))),file=__import__('sys').stderr)

```

### upper.py

```py
from quartic import *
from math import gcd
from pathlib import Path
from collections import defaultdict
def val(n,p):
 c=0
 assert n
 while n%p==0:n//=p;c+=1
 return c,n
def loc(x,p):
 n,u=val(x,p)
 return ((n%2)<<2)+{1:0,3:3,5:1,7:2}[u%8] if p==2 else ((n%2)<<1)+int(pow(u%p,(p-1)//2,p)==p-1)
def local_space(e,p):
 choices=set([0]);dot=3 if p==2 else 2; width=1<<dot
 def place(lists):
  for a,b,c in product(*lists):
   if a^b^c==0:choices.add(a|(b<<dot))
 for r in e:
  z=[r-s if r!=s else prod(r-k for k in e if k!=r) for s in e]
  place([[loc(a,p)] for a in z])
 q=8 if p==2 else p
 for h in range(1,5):
  for t in range(1,q):
   if t%p:
    v=(h%2)<<(dot-1)
    place([[loc(t-p**h*x,p)^v] for x in e])
 # Residue tree, truncated after unequal roots can no longer share an
 # unresolved coordinate. Enumerate attainable units for that one coordinate.
 a=3 if p==2 else 1
 K=max(val(x-y,p)[0] for x,y in combinations(e,2))+a
 count=0
 def walk(x,k,n):
  nonlocal count
  count+=1
  L=[]
  for y in e:
   if (x-y)%n==0:L.append(None);continue
   t,_=val(x-y,p)
   L.append([loc(x-y,p)] if k-t>=a else None)
  if None not in L:place(L);return
  if k>=K:
   assert L.count(None)<=1
   for i,l in enumerate(L):
    if l is not None:continue
    d=x-e[i]
    if d%n==0:L[i]=list(range(width));continue
    t,u=val(d,p)
    L[i]=sorted({loc(w*p**t,p) for w in range(1,q) if w%p and (w-u)%p**(k-t)==0})
   place(L);return
  for s in range(p):walk(x+s*n,k+1,n*p)
 for x in range(p):walk(x,1,p)
 return choices,dot,count
def rref(A):
 P={}
 for a in A:
  while a:
   p=a.bit_length()-1
   if p in P:a^=P[p]
   else:P[p]=a;break
 return P
def span(A):
 s={0}
 for a in A:s|={b^a for b in s}
 return s
def solve(d):
 e=d['roots'];g=gcd(*(x-e[0] for x in e));S=prod(int(p)**(k//2*2) for p,k in factorint(g).items())
 assert isqrt(S)**2==S
 e=[(x-e[0])//S for x in e]
 bad=sorted(map(int,factorint(abs(prod(a-b for a,b in combinations(e,2))))))
 support=[-1]+bad
 n=len(support)
 equations=set();details=[]
 for p in [-1]+bad:
  if p==-1:
   V={0}
   r=sorted(e); Y=F(r[0]+r[1],2)
   V.add(int(Y<e[0])|(int(Y<e[1])<<1))
   k=1; cnt=0
   B=[int(x<0) for x in support]
  else:
   V,k,cnt=local_space(e,p)
   B=[loc(x,p) for x in support]
  S0=span(rref(V).values())
  assert V<=S0
  X=B+[x<<k for x in B]
  for f in range(1,1<<(2*k)):
   if not any((f&t).bit_count()%2 for t in S0):
    equations.add(sum(((f&t).bit_count()%2)<<i for i,t in enumerate(X)))
  details.append((p,len(V),len(S0),cnt))
 rankeq=len(rref(equations))
 # Check every actual rational point against the assembled constraints.
 E=d['roots']
 for s in d['points']:
  P=tuple(map(F,s)) if s is not None else None
  x=bits(P,E)
  mask=sum(1<<(i*n+support.index(p)) for i,p in x)
  assert not any((mask&f).bit_count()%2 for f in equations)
 upper=2*n-rankeq-2
 assert upper>=d['lower']
 return dict(indices=d['indices'],lower=d['lower'],upper=upper,roots=e,support=support,equations=sorted(equations),details=details)
if __name__=='__main__':
 D=[solve(r) for r in json.load(open('lower.json'))]
 for r in D: print(r['indices'],r['lower'],r['upper'],sum(x[-1] for x in r['details']),file=__import__('sys').stderr)
 print(json.dumps(D,indent=2))

```

### audit.py

```py
from itertools import combinations
from fractions import Fraction as Q
from math import prod,isqrt
import json
def trial(n):
 n=abs(n);p=2;D={}
 while p*p<=n:
  while n%p==0:D[p]=D.get(p,0)+1;n//=p
  p+=1
 if n>1:D[n]=1
 return D
def echelon(rows,n):
 A=[[(x>>i)&1 for i in range(n)] for x in rows]
 r=0
 for j in range(n):
  f=next((k for k in range(r,len(A)) if A[k][j]),None)
  if f is None:continue
  A[f],A[r]=A[r],A[f]
  for k in range(r+1,len(A)):
   if A[k][j]:A[k]=[a^b for a,b in zip(A[k],A[r])]
  r+=1
 return r
count=0;ps=0
for A,B in zip(json.load(open('lower.json')),json.load(open('upper.json'))):
 assert A['indices']==B['indices']
 e=B['roots'];d=A['roots'];S=(d[1]-d[0])//e[1]
 assert S>0 and isqrt(S)**2==S and all(d[i]-d[0]==S*e[i] for i in range(3))
 primes=sorted(trial(prod(x-y for x,y in combinations(e,2))))
 support=[-1]+primes
 assert support==B['support']
 n=len(support)
 def attrs(x,i):
  if x==e[i]:return Q(prod(x-y for y in e if y!=x))
  return x-e[i]
 matrix=[]
 for P in A['points']:
  if P is None:continue
  x,y=map(Q,P)
  xx,yy=(x-d[0])/S,y/isqrt(S)**3
  assert yy**2==prod(xx-r for r in e)
  v=0
  for j in range(2):
   a=attrs(xx,j)
   s=set()
   z=abs(a.numerator*a.denominator)
   for p in primes:
    parity=0
    while z%p==0:z//=p;parity^=1
    if parity:s.add(p)
   assert isqrt(z)**2==z
   if a<0:s.add(-1)
   for p in s:v|=1<<(j*n+support.index(p))
  matrix.append(v);ps+=1
 assert echelon(matrix,2*n)-2==B['lower']
 rows=set()
 for p,expected,span,ignored in B['details']:
  units=1 if p==-1 else 8 if p==2 else p
  k=1 if p==-1 else 3 if p==2 else 2
  qr=set((x*x)%units for x in range(1,units)) if p>2 else None
  def v(x):
   m=0
   while x%p==0:x//=p;m+=1
   return m,x
  def cls(x):
   if p==-1:return int(x<0)
   b,r=v(x)
   if p==2:
    # Evaluate two independent origin-free characters of the odd unit.
    return ((b%2)<<2)+int(r%8 in (3,5))+2*int(r%4==3)
   return 2*(b%2)+int(r%p not in qr)
  C={0}
  def absorb(vals,w=0):
   a,b,c=[cls(x)^w for x in vals]
   if not a^b^c:C.add(a+(b<<k))
  for r in e:absorb([attrs(Q(r),i) for i in range(3)])
  if p!=-1:
   # Avoid the recursive disk search. A closest root gives an explicit
   # representative for each valuation distance and unit class.
   close=max(v(r-s)[0] for r,s in combinations(e,2))
   us=[u for u in range(1,units) if u%p]
   for x in range(units):
    if all((x-r)%p for r in e):absorb([x-r for r in e])
   for t in range(1,close+(3 if p==2 else 1)+3):
    P=p**t
    for r in e:
     for u in us:
      x=r+P*u
      if x not in e:absorb([x-z for z in e])
   for t in (1,2,3,4):
    for u in us:absorb([u-p**t*z for z in e],(t%2)<<(k-1))
  assert len(C)<=expected and (1<<echelon(C,2*k))==span, (B["indices"],p,C,expected,span)
  count+=1
  local=[cls(q) for q in support]
  mapcols=local+[v<<k for v in local]
  for f in range(1,1<<(2*k)):
   if all((f&v).bit_count()%2==0 for v in C):
    bits=[i for i,x in enumerate(mapcols) if (f&x).bit_count()%2]
    rows.add(sum(1<<i for i in bits))
 assert rows==set(B['equations'])
 assert 2*n-echelon(rows,2*n)-2==B['upper']
 print(B['indices'],B['lower'],B['upper'],'verified')
print('local checks',count,'distinct listed point checks',ps)

```

### genus2.py

```py
from base import *
from itertools import permutations
from math import gcd
from pathlib import Path
def dt(a,b):return a[0]*b[1]-a[1]*b[0]
def cross(a,b,c,x):return dt(x,b)*dt(c,a),dt(x,a)*dt(c,b)
def matchings(a):
 if not a:yield [];return
 for v in a[1:]:
  for p in matchings([t for t in a[1:] if t!=v]):
   yield [(a[0],v)]+p
z=[(1,0)]+[(p.numerator,p.denominator) for p in [-1/c for c in core]]
auto=[]
for p in permutations(z):
 if all(dt(cross(*z[:3],a),cross(*p[:3],b))==0 for a,b in zip(z[3:],p[3:])):auto.append(p)
assert len(auto)==1
m=0
for P in matchings(z):
 R=[[x*v+y*u,y*v,-x*u] for ((x,y),(u,v)) in P]
 de=sum(R[0][i]*(R[1][(i+1)%3]*R[2][(i+2)%3]-R[1][(i+2)%3]*R[2][(i+1)%3]) for i in range(3))
 assert de!=0;m+=1
assert m==15
C=prod(core);E=[-C/c for c in core]
def k(x):
 return compose(x)
def compose(x):
 a=[]
 for i,e in enumerate(E):
  v=x-e if x!=e else prod(e-f for f in E if e!=f)
  a.extend((i,int(p)) for p,n in factorint(v.numerator*v.denominator).items() if n%2)
 return frozenset(a)
bits0=[k(x) for x in E];assert rank(bits0)==4
points=list(dict.fromkeys(list(map(F,json.load(open('points.json'))[5]))+list(ext)))
claims=[]
for z0 in points:
 p=C*z0;Y=sqrt(prod(p-e for e in E));assert Y is not None
 bits0.append(k(p));claims.append([str(z0),str(p),str(Y)])
print(json.dumps(dict(automorphisms=len(auto),permutations=720,bielliptic_matchings_excluded=m,roots=list(map(str,E)),points=claims,quotient_rank_lower=rank(bits0)-4),indent=2))

```

