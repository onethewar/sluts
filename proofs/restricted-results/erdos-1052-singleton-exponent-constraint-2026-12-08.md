# Erdős #1052 | Classification with three exponent-one odd primes and constraints with four
Founding research direction: BUGZ. AI-assisted derivation and exact internal replay. 2026-12-08T09:35:10Z.

**Restricted theorem.** The only unitary perfect numbers with at most three odd prime factors occurring to exponent exactly one are 6, 60 and 90, with no bound on their size, remaining prime powers or support. If a unitary perfect integer has at most four exponent-one odd prime factors, then it equals one of 6, 60, 90, 87360, or all the following hold:
1. Its four exponent-one odd primes are exactly 3, 5, 7 and 13.
2. Its 2-adic exponent a is even and at least 12.
3. At least one of 11² or 17² occurs as an exact prime-power component. In the former case 61 divides the number; in the latter, 29 divides it and a is divisible by 4.

The [original problem](https://www.erdosproblems.com/1052), as also recorded in the [Formal Conjectures statement](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/1052.lean), asks whether **all** unitary perfect numbers form a finite set. These statements do not settle that problem or classify the entire four-singleton case. No Lean certification or prize claim is made.

## Transfer: replace the unknown higher-exponent part by a rational Euler envelope

A positive integer is unitary perfect precisely when the full unitary divisor sum equals 2n; the summand n itself distinguishes this from the proper-divisor definition. Every unitary divisor chooses either all or none of each prime-power component, so the sum is multiplicative with factor (1+p^e). An odd unitary perfect number must have just one prime component by the 2-adic valuation of the sum, but (1+p^e=2p^e) is impossible. Also a pure power 2 cannot be unitary perfect. Write (n = 2^a × ∏ⱼ qⱼ) with (a≥1), (q_j=p_j^{e_j}) over distinct odd primes, and let S be the set of odd primes with exponent one. The equation becomes
    2 = (1+2^(−a)) ∏(1+1/q_j),
    a+1 = ∑ v₂(q_j+1), hence k≤a+1.

Write (B = ∏_{p odd}(1 + p⁻²)) and (C(S) = ∏_{p∈S} p(p+1)/(p²+1)). Then the odd-component product is at most (BC(S)). The correction (p(p+1)/(p²+1)) decreases for real (p≥3): its derivative has the sign of (-p²+2p+1). Thus small singleton primes give the largest increases. If (P_L) is the product over odd primes up to the odd integer L, the tail over remaining odd numbers has sum of inverse squares less than (1/(2(L+1))): integrate (1/x²) over each interval of width two centered at an odd integer at least (L+2). Using (1+x≤e^x) and (e^t≤1/(1-t)) gives a rational upper bound (B<P_L·2(L+1)/(2(L+1)−1)). Our exact certificate uses L=19 and L=1999.

## Three or fewer singleton primes

For (|S|≤3), (B<5/4) from L=19. The worst correction is (C(3,5,7)). For (a≥5) the whole abundance is bounded above by ((33/32)(5/4)C(3,5,7)=2079/1040<2). For (a=4), there are at most five odd components. The bound is maximized by filling available slots with the smallest distinct odd primes and the three exponent-one places with the smallest three among them. This follows by replacing primes with smaller ones and by the monotone correction for swapping exponent assignments; fewer slots or singleton positions can only lower the upper bound. Thus an upper bound is ((17/16)(4/3)(6/5)(8/7)(122/121)(170/169)<2).

For the remaining cases order the odd prime powers by size.
- (a=1). With one component (q=3). With two, ((q−3)(r−3)=12); positive even factors yield only (q,r=5,9).
- (a=2). One component would be (5/3). For two, ((3q−5)(3r−5)=40), forcing the even pair 4,10 and hence (q,r=3,5). For three components, the 2-adic valuation forces each to be 1 mod 4, so (q,r,s≥5,9,13) respectively, giving an odd product below (8/5).
- (a=3). At most two components give a product ≤8/5. Four must all be 1 mod 4, giving at most the product at (5,9,13,17), below (16/9). With three, the first two must be 3 and 5, since lower tuples (5,7,9) and (3,7,9) already give product below (16/9). Exact equality then requires a third component 9, sharing a prime with 3, impossible.

Direct multiplication verifies 6, 60 and 90. This proves the first claim independently of any numerical scan.

## Four singleton primes: isolate the residual

For (a≤7) the accompanying finite arithmetic audit enumerates all possibilities via the same exact product relation, with *no search cutoff on n*. At a node with remaining required abundance r>1 and s remaining components, the next increasing odd component q must satisfy ((1+1/q)^s≥r), which gives a finite complete cutoff; for the last component equality determines q. Check distinct underlying primes, (|S|≤4), and 2-adic balance. The only solutions are the four displayed. This low-a recovery is in the range of classical small-valuation work.

For (a≥8), use the tighter L=1999 bound. Unless 3,5,7 are all present in S, the correction is at most (C(3,5,11,13)). If all three are present, 11 cannot be another singleton because 5+1 and 11+1 would supply two factors of 3, exceeding exponent one at 3. If the remaining singleton is not 13, the ceiling is (C(3,5,7,17)), also allowing the case of fewer than four singletons. In either ceiling the total product is strictly below 2 (exact rational audit; upper bound about 1.997692 even at a=8). Hence (S = {3,5,7,13}).

The factor 5+1 exhausts the exponent-one budget of 3, so (3∤2^a+1), forcing even (a). If (a=8), 257 from (2^8+1) is mandatory and its exponent is ≥2. The four singleton terms consume (v₂(4)+v₂(6)+v₂(8)+v₂(14)=7), leaving room for at most two further odd components. The other could contribute at most (1+11^{−2}). With the mandatory (1+257^{−2}) upper factor this case is below 2. If (a=10), the factor (2^{10}+1=5²·41) contradicts exponent one at 5. Thus (a) is even and ≥12.

If neither 11² nor 17² occurs, the correction to the global ceiling is the product, for 11 and 17, of ((1+p^{−3})/(1+p^{−2})), since either prime is absent or has exponent at least three. Even at (a=12) the resulting upper bound is below 2 (about 1.997931). Here absence causes no issue because the corresponding actual factor is 1. Hence one exact square is present. The factors (11²+1=2·61) and (17²+1=2·5·29) force the listed prime divisors. In the second case, 5 is already supplied by 17²+1; therefore (5∤2^a+1) and with a even this gives (a ≡ 0 mod 4).

## Scorecard and reproducibility
Primary prior art: [Subbarao–Warren, 1966](https://doi.org/10.4153/CMB-1966-018-4) for the product equation, valuation method and low cases, [Wall's fifth unitary perfect number](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/B1919CB85AE1D97A7BAD3842B6E2AFB4/S000843950006598Xa.pdf/div-class-title-the-fifth-unitary-perfect-number-div.pdf), and [Subbarao's infinity formulation](https://www.math.ualberta.ca/~subbarao/documents/1970Infinity.pdf). Known numbers are not new discoveries; no priority claim for the restricted theorem. The internal historical bounded-support and Lucas/Pratt work was preserved; this is a separate exponent-count result without a component size bound. Proof and separate exact search agree. Four-singleton small-a audit covers 35 valuation/support roots, 192 nodes and 230 candidate odd component checks. The three-singleton control independently covered 14 roots, 40 nodes and 28 candidates. Run python certify.py (standard library). Timed final replay 0.045 s; preliminary variants are logged, reasoning, verification and packaging overhead not instrumented. No payout, submission, or universal finiteness proof. Decisive next step: force additional prime-power obligations from the residual 11²/17² cases and compare those branch-specific abundancy upper bounds.

### Exact Python certificate

```python
from fractions import Fraction as F
from math import prod,isqrt
primes=(3,5,7,11,13,17,19)
prefix=prod(F(p*p+1,p*p) for p in primes)
B=prefix*F(40,39)               # odd tail supported at 21+, sum <= 1/40
corrections=prod(F(p*(p+1),p*p+1) for p in (3,5,7))
assert B<F(5,4)
assert F(33,32)*F(5,4)*corrections==F(2079,1040)<2
assert F(17,16)*prod(F(p+1,p) for p in (3,5,7))*prod(F(p*p+1,p*p) for p in (11,13))<2
assert prod(F(x+1,x) for x in (5,9,13))<F(8,5)
assert prod(F(x+1,x) for x in (5,9,13,17))<F(16,9)
assert max(prod(F(x+1,x) for x in v) for v in ((5,7,9),(3,7,9)))<F(16,9)

# Separate exact enumeration of all low-a cases; no cutoff on n.
# Each branch considers only next q with (1+1/q)^slots >= target.
def primepower(n):
 if n<3 or n%2==0:return None
 p=next((p for p in range(3,isqrt(n)+1,2) if n%p==0),n)
 e=0
 while n%p==0:n//=p;e+=1
 return (p,e) if n==1 else None
nodes=0; checks=0; found=[]
def go(a,r,left,qs,ps,k,bits,cap):
 global nodes,checks
 nodes+=1
 if left==0:
  if r==1 and bits==a+1:found.append((a,*qs))
  return
 if r<=1 or k>cap or bits+left>a+1:return
 if left==1:
  u=1/(r-1)
  if u.denominator!=1:return
  q=u.numerator
  if q<(qs[-1]+2 if qs else 3):return
  it=[q]
 else:
  def nums():
   q=qs[-1]+2 if qs else 3
   while F(q+1,q)**left>=r:
    yield q;q+=2
  it=nums()
 for q in it:
  xy=primepower(q);checks+=1
  if xy is None:continue
  p,e=xy
  if p in ps:continue
  if k+(e==1)>cap:continue
  b2=((q+1)&-(q+1)).bit_length()-1
  go(a,r/F(q+1,q),left-1,qs+(q,),ps|{p},k+(e==1),bits+b2,cap)
for a in range(1,5):
 for left in range(1,a+2):go(a,F(2**(a+1),2**a+1),left,(),set(),0,0,3)
assert sorted((1<<a)*prod(q) for a,*q in found)==[6,60,90]
print('rational odd-square product bound',B,'low-a roots',14,'nodes',nodes,'candidate odd components checked',checks,'results',found)

# Separate enumeration for the fourth singleton, and rational tail controls.
def primes_to(n):
 a=[True]*(n+1);a[:2]=[False,False]
 for i in range(2,isqrt(n)+1):
  if a[i]:
   for j in range(i*i,n+1,i):a[j]=False
 return [i for i in range(3,n+1,2) if a[i]]
B2=prod(F(p*p+1,p*p) for p in primes_to(1999))*F(4000,3999)
C=lambda v:prod(F(p*(p+1),p*p+1) for p in v)
upper=F(257,256)*B2*max(C((3,5,7,17)),C((3,5,11,13)))
assert upper<2
nodes=checks=0;found=[]
for a in range(1,8):
 for left in range(1,a+2):go(a,F(2**(a+1),2**a+1),left,(),set(),0,0,4)
assert sorted((1<<a)*prod(q) for a,*q in found)==[6,60,90,87360]
print('four-singleton low-a roots 35, nodes',nodes,'odd candidates checked',checks,'results',found,'unlisted-support upper bound <',float(upper))
s4=prod(F(p+1,p) for p in (3,5,7,13))
assert F(257,256)*s4*F(122,121)*F(257**2+1,257**2)<2
assert (2**10+1)%25==0
repair=prod(F(p**3+1,p**3)/F(p*p+1,p*p) for p in (11,17))
upper2=F(4097,4096)*B2*C((3,5,7,13))*repair
assert upper2<2
assert 11**2+1==2*61 and 17**2+1==2*5*29
print('a=8 mandatory-prime bound',float(F(257,256)*s4*F(122,121)*F(257**2+1,257**2)),'large-a bound without 11^2 or 17^2',float(upper2))
```
