from fractions import Fraction as F
import json, math
from pathlib import Path

def v2(x):
    assert x>0
    return (x & -x).bit_length()-1

def depth(n):
    assert n>1 and n%2
    return v2(n-(1 if n%4==1 else -1))

def odd(x):return x>>v2(x)

a=2*math.log2(3)-3
results={'favorable_pair_checks':0,'ordinary_depth_checks':0,'depth3_reset_family_checks':0,'dual_weight_checks':0,'bounds':[]}
for n in range(3,1000002,2):
    s=1 if n%4==1 else -1
    d=depth(n)
    lo=(3*n-s)//2
    hi=odd(3*n+s)
    if d==2:
        assert v2(3*n+s)==depth(lo)+1
        results['favorable_pair_checks']+=1
    elif d>=4:
        assert depth(lo)==d-1 and depth(hi)==d-2
        results['ordinary_depth_checks']+=1
    else:
        assert depth(lo)==2
        results['ordinary_depth_checks']+=1
for j in range(4,257,2):
    m=(2**j-1)//3;n=1+8*m
    assert depth(n)==3
    assert depth(odd(3*n-1))==2
    assert odd(3*n+1)==2**(j+1)-1
    assert depth(odd(3*n+1))==j+1
    results['depth3_reset_family_checks']+=1
# Construct rational weights y_j = A_j*y2 - B_j, satisfying
# y_(j-1)+y_(j-2)-2y_j=1, j>=3. Choose minimal y2 for nonnegativity.
for R in range(4,33):
    A={1:F(0),2:F(1)}; B={1:F(0),2:F(0)}
    for j in range(3,R+1):
        A[j]=(A[j-1]+A[j-2])/2
        B[j]=(B[j-1]+B[j-2]+1)/2
    y2=max(B[j]/A[j] for j in range(3,R+1))
    y={j:A[j]*y2-B[j] for j in range(1,R+1)}
    c=1+y2
    assert all(z>=0 for z in y.values())
    for j in range(3,R+1):
        assert y[j-1]+y[j-2]-2*y[j]==1
        results['dual_weight_checks']+=1
    for j in range(2,R+2):
        assert 1+2*y2-y.get(j,0)<=c*(j-1)
        results['dual_weight_checks']+=1
    results['bounds'].append({'depth_at_least':R+1,'c':str(c),'lower_frequency':max(0.,1-float(c)*a),'weights':{str(j):str(v) for j,v in y.items()}})
Path(__file__).with_name('results.json').write_text(json.dumps(results,indent=2)+'\n')
print({k:v for k,v in results.items() if k!='bounds'})
for b in results['bounds'][:8]:print(b['depth_at_least'],b['c'],100*b['lower_frequency'])