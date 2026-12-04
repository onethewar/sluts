import itertools as it, json, math, time
from functools import lru_cache

def val(a,p):
    v=0
    while a%p==0:
        a//=p;v+=1
    return v

def primes(m):
    return [p for p in range(2,m+1) if all(p%d for d in range(2,math.isqrt(p)+1))]

def power_floor(m,p):
    k=0;q=1
    while q*p<=m:k+=1;q*=p
    return k,q

@lru_cache(None)
def profiles(m,p,d):
    k,q=power_floor(m,p)
    if d<=k:
        return tuple(tuple(min(d,val(x+i,p)) for i in range(1,m+1)) for x in range(p**d))
    out=[]
    for x in range(q):
        v=tuple(min(k,val(x+i,p)) for i in range(1,m+1))
        loc=[i for i,c in enumerate(v) if c==k]
        if len(loc)<p:out.append(v)
        else:
            assert len(loc)==p
            for i in loc:out.append(v[:i]+(k+1,)+v[i+1:])
    return tuple(out)

def demands(A):
    return [(p,sum(val(a,p) for a in A)) for p in primes(max(A)) if any(a%p==0 for a in A)]

@lru_cache(None)
def masks(m):
    return tuple(c for s in range(m+1) for c in it.combinations(range(m),s))

@lru_cache(None)
def options(m,p,d):
    out=set()
    for v in profiles(m,p,d):
        flags=sum(1<<i for i,S in enumerate(masks(m)) if sum(v[j] for j in S)>=d)
        assert flags
        out.add(flags)
    return tuple(out)

def worst(A):
    m=max(A)
    states={(1<<len(masks(m)))-1}
    for p,d in demands(A):
        states={a&b for a in states for b in options(m,p,d)}
        assert 0 not in states
    return max(len(masks(m)[(a&-a).bit_length()-1]) for a in states)

def brute(A,x):
    Q=math.prod(A);m=max(A)
    for S in masks(m):
        if math.prod(x+i+1 for i in S)%Q==0:return len(S)
    raise AssertionError

def main():
    t=time.time();c={'local_parameters':0,'local_full_residues':0,'local_minimal_profiles':0,'complete_input_sets':0,'at_most_n':0,'exactly_n':0,'profile_tuples':0,'direct_full_period_intervals':0}
    for m in range(2,31):
        for p in primes(m):
            k,q=power_floor(m,p)
            for d in range(1,sum(val(i,p) for i in range(1,m+1))+1):
                if p**d>4096:continue
                vv=profiles(m,p,d); s=set(vv); assert len(s)==len(vv)
                expected=p**d if d<=k else q+(p-1)*max(0,m-(p-1)*q)
                assert len(s)==expected
                actual={tuple(min(d,val(x+i,p)) for i in range(1,m+1)) for x in range(p**d)}
                assert s<=actual
                # Independently derive minimal profiles by componentwise comparison within same capped base phase.
                groups={}
                for v in actual:groups.setdefault(tuple(min(k,z) for z in v),[]).append(v)
                minimal={v for G in groups.values() for v in G if not any(w!=v and all(a<=b for a,b in zip(w,v)) for w in G)}
                assert minimal==s
                c['local_parameters']+=1;c['local_full_residues']+=p**d;c['local_minimal_profiles']+=len(s)
    by_m={};maxgain=(0,None); comparisons=[]
    for m in range(2,13):
        g={}
        for mask in range(1<<(m-2)):
            A=tuple(a for a in range(2,m) if mask>>(a-2)&1)+(m,)
            n=len(A);w=worst(A); assert w<=2*n
            c['at_most_n']+=int(w<=n);c['exactly_n']+=int(w==n)
            g[n]=max(g.get(n,0),w)
            N=math.prod(len(profiles(m,p,d)) for p,d in demands(A));Q=math.prod(A)
            c['profile_tuples']+=N;c['complete_input_sets']+=1
            if Q/N>maxgain[0]:maxgain=(Q/N,A)
            if Q<=1000:
                assert max(brute(A,x) for x in range(Q))==w
                c['direct_full_period_intervals']+=Q
        by_m[m]=g
    # Explicit lcm-periodicity counterexample for exact optimal cardinality.
    assert brute((2,4),0)==2 and brute((2,4),4)==1
    out={'checks':c,'maximum_cover_by_M_and_n':by_m,'max_phase_compression_factor':maxgain[0],'max_phase_compression_input':maxgain[1],'elapsed_seconds':time.time()-t}
    print(json.dumps(out,indent=2))
if __name__=='__main__':main()