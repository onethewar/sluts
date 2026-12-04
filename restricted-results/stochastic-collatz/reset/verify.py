from fractions import Fraction
from math import comb
from collections import defaultdict
import json

def odd(n):
    return n//(n&-n)
def depth(n):
    assert n>1 and n%2
    s=1 if n%4==1 else -1
    z=n-s
    return (z&-z).bit_length()-1

def law(d):
    h=d-3; out={}
    for t in range((h+1)//2,h+1):
        for S in (h,h+1):
            c=0
            for k in (1,2):
                j=S-k-(t-1)
                if S-k<h and 0<=j<=t-1:
                    c+=comb(t-1,j)
            if c: out[t,S]=Fraction(c,2**t)
    assert sum(out.values())==1
    return out

def brute(n):
    out=defaultdict(Fraction); d=depth(n)
    def rec(x,t,w):
        if depth(x)<=3:
            out[t,d-depth(x)]+=w; return
        rec(odd(3*x-1),t+1,w/2)
        rec(odd(3*x+1),t+1,w/2)
    rec(n,0,Fraction(1));return dict(out)
checks=0
for d in range(4,16):
    for s in (-1,1):
        for m in (1,3,11):
            assert brute(s+2**d*m)==law(d)
            checks+=1
rows=[]
for d in (12,32,64,128,256,512,1024,2048):
    L=law(d)
    grow=sum(w for (t,S),w in L.items() if 3**t>2**S)
    double=sum(w for (t,S),w in L.items() if 3**t>=2**(S+1))
    mean=sum(t*w for (t,S),w in L.items())
    assert sum(S*w for (t,S),w in L.items())==Fraction(3,2)*mean
    rows.append(dict(depth=d, growth_probability=float(grow),double_probability=float(double),expected_steps=float(mean),growth_exact=str(grow),double_exact=str(double)))
reset_checks=0
for j in range(4,257,2):
    m=(2**j-1)//3; n=1+8*m; r=odd(3*n+1); y=odd(3*n-1)
    assert depth(n)==3 and r==2**(j+1)-1 and y==2*r-1
    assert odd(3*y+1)==odd(3*r-1)
    assert depth(odd(3*r-1))==j-1
    reset_checks+=1
result=dict(brute_force_law_agreements=checks,probability_normalization_and_wald_checks=len(rows),reset_identity_checks=reset_checks,rows=rows)
with open(__file__.replace('verify.py','results.json'),'w') as f:json.dump(result,f,indent=2)
print(json.dumps({**result,'rows':[{k:v for k,v in row.items() if not k.endswith('_exact')} for row in rows]},indent=2))
