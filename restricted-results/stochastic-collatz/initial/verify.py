from fractions import Fraction
import json,time
from pathlib import Path

def odd(x): return x//(x&-x)
def succ(n): return odd(3*n-1),odd(3*n+1)
def f(n): return Fraction(1, max(1,n-1))
start=time.perf_counter(); checks=0; strict=0
for n in range(3,200002,2):
    a,b=succ(n); v=(f(a)+f(b))/2
    assert v>=f(n), n
    strict+=v>f(n);checks+=1
# Count successful paths, killing paths when they first exceed B.
B=100001; H=160; N=(B+1)//2
edges=[tuple((x-1)//2 if x<=B else N for x in succ(n)) for n in range(1,B+1,2)]
counts=[1]+[0]*N
samples={}
for t in range(1,H+1):
    counts=[counts[a]+counts[b] for a,b in edges]+[0]
    assert counts[0]==2**t
    if t in (40,80,160):
        rows=[]
        for m in (101,1001,10001,50001,100001):
            z=min(range((m+1)//2),key=counts.__getitem__)
            p=Fraction(counts[z],2**t); C=Fraction(3*m+1,4)*p
            rows.append({'threshold':m,'worst_start':2*z+1,'lower_bound_fraction':str(p),'lower_bound_decimal':float(p),'global_reciprocal_coefficient':float(C)})
        samples[t]=rows
# independent brute force of small killed chain
from functools import lru_cache
@lru_cache(None)
def brute(n,t,b):
    if n>b:return 0
    if n==1:return 2**t
    if not t:return 0
    return sum(brute(x,t-1,b) for x in succ(n))
b=101; ns=(b+1)//2; arr=[1]+[0]*ns; es=[tuple((x-1)//2 if x<=b else ns for x in succ(n)) for n in range(1,b+1,2)]; independent=0
for t in range(1,13):
    arr=[arr[a]+arr[c] for a,c in es]+[0]
    for n in range(1,b+1,2):
        assert arr[(n-1)//2]==brute(n,t,b);independent+=1
res={'inverse_potential_checks':checks,'strict_checks':strict,'cutoff':B,'horizon':H,'DP_state_updates':N*H,'independent_checks':independent,'bounds':samples,'elapsed_s':time.perf_counter()-start}
Path(__file__).with_name('results.json').write_text(json.dumps(res,indent=2)+'\n');print(json.dumps(res,indent=2))