from fractions import Fraction as F
from math import prod,gcd,isqrt
from functools import lru_cache
from bisect import bisect_left,bisect_right
from pathlib import Path
import sympy as sp,json,time
# Independent implementation, no imports from production search. Distinct base powers, exact rational bounds.
L=3000000
s=bytearray(b'\1')*(L+1);s[0]=s[1]=0
for i in range(2,isqrt(L)+1):
 if s[i]:s[i*i::i]=b'\0'*((L-i*i)//i+1)
P={}
for p in range(2,L+1):
 if s[p]:
  v=p
  while v<=L:P[v]=p;v*=p
A=sorted(P)
@lru_cache(maxsize=200000)
def fact(n):
 assert n<2**64
 f={int(p):int(e) for p,e in sp.factorint(n).items()}
 assert prod(p**e for p,e in f.items())==n and all(sp.isprime(p) for p in f)
 return f

def find(k):
 count=0;sol=[];st=time.perf_counter()
 def walk(R,roots,last,t,qs):
  nonlocal count
  count+=1
  if R<=1:return
  if t==1:
   z=1/(R-1)
   if z.denominator==1 and z>last:
    q=z.numerator;p=P.get(q)
    if q>L:
     f=fact(q);p=next(iter(f)) if len(f)==1 else None
    if p is not None and p not in roots:sol.append(qs+[q])
   return
  req=fact(R.denominator).copy()
  if set(req)&roots:return
  if 2 not in roots:
   # All selected components are odd; each remaining odd component contributes at least one factor of 2.
   selected_v2=sum(((q+1)&-(q+1)).bit_length()-1 for q in qs)
   req[2]=max(1,selected_v2+t-2,req.get(2,0))
  elif R.numerator%(2**t):return
  if len(req)>t:return
  def powers(p,e,x):
   q=p**e
   while q<x:q*=p
   return q
  def possible(x):
   ms=[powers(p,e,x) for p,e in req.items()]+[x]*(t-len(req))
   return R.denominator*prod(q+1 for q in ms)>=R.numerator*prod(ms)
  lo=last+1
  if not possible(lo):return
  hi=2*lo
  while possible(hi):hi*=2
  a=lo
  while hi-a>1:
   x=(a+hi)//2
   if possible(x):a=x
   else:hi=x
  if len(req)==t:
   opts=[]
   for p,e in req.items():
    q=powers(p,e,lo)
    while q<=a:opts.append((q,p));q*=p
  else:
   assert a<=L,('catalog insufficient',qs,a)
   opts=[(q,P[q]) for q in A[bisect_left(A,lo):bisect_right(A,a)]]
  for q,p in opts:
   if p not in roots and q>=p**req.get(p,0):walk(R*F(q,q+1),roots|{p},q,t-1,qs+[q])
 walk(F(2),set(),1,k,[])
 return {'k':k,'nodes':count,'solutions':sorted(prod(qs) for qs in sol),'seconds':time.perf_counter()-st}
r=[find(k) for k in (9,10)];assert all(not a['solutions'] for a in r)
Path(__file__).with_name('dynamic_results.json').write_text(json.dumps(r,indent=2));print(r)
