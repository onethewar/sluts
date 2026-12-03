#!/usr/bin/env python3
"""Typed PARSE prototype: noiseless binary polynomial reconstruction. n<=4 exact search."""
import argparse, json, itertools

def features(n,d):
    m=[i for i in range(1<<n) if i.bit_count()<=d]
    return [sum(1<<j for j,y in enumerate(m) if x&y==y) for x in range(1<<n)]
def rank(v):
    b={}
    for x in v:
        while x:
            j=x.bit_length()-1
            if j in b:x^=b[j]
            else:b[j]=x;break
    return len(b)
def solve(n,d,T):
    N=1<<n; T=set(T); A=sorted(set(range(N))-T); P=features(n,d); H=features(n,n-d-1); t=len(T)
    def r(V,S):return rank(V[i] for i in S)
    def primal(Q):return r(P,Q)==r(P,set(Q)|T)
    def dual(Q):
        U=set(A)-set(Q);return r(H,U|T)-r(H,U)==t
    def check(Q):
        p=primal(Q);h=dual(Q);assert p==h;return p
    candidates=[{'parse':'evaluation-span','action':'construct exact interpolation or nullspace obstruction'}, {'parse':'dual parity-check quotient','action':'maximize omitted points subject to rank increment'}, {'parse':'greedy pruning','action':'produce feasible upper bound only'}]
    feasible=check(A)
    # Candidate formula is selected by exact domain conditions, never fitted to the target.
    q=None; applicable=True
    if d==0:q=1 if t<N else None
    elif d==n:q=None
    elif d==n-1:q=N-1 if t==1 else None
    elif d==n-2:q=None if r(features(n,1),T)!=t else (N-t if t==n+1 else N-(1<<(n-t))-t)
    elif t==1:q=(1<<(d+1))-1
    else:applicable=False
    if applicable:candidates.append({'parse':'closed-form coding geometry','prediction':q,'action':'test against exact subset search'})
    geometric=d<=n-2 and t<=d+3 and r(features(n,1),T)==t
    if geometric:
        geo=(1<<(d+2))-t-((1<<(d+2-t)) if t<=d+2 else 0)
        candidates.append({'parse':'affine-flat dual supports','prediction':geo,'action':'attain generalized support lower bound'})
    greedy=A.copy()
    if feasible:
        for x in A:
            B=[i for i in greedy if i!=x]
            if check(B):greedy=B
    best=None;tested=0
    if feasible:
        for k in range(len(A)+1):
            for Q in itertools.combinations(A,k):
                tested+=1
                if check(Q):best=list(Q);break
            if best is not None:break
    optimum=None if best is None else len(best)
    if applicable:assert q==optimum
    if geometric:assert geo==optimum
    # Explicit decoding masks or invisible function witness.
    witness={}
    if best is not None:
        for x in sorted(T):
            for m in range(1<<len(best)):
                v=0;chosen=[]
                for j,z in enumerate(best):
                    if m>>j&1:v^=P[z];chosen.append(z)
                if v==P[x]:witness[str(x)]=chosen;break
    else:
        k=max(P).bit_length()
        for c in range(1,1<<k):
            if all((c&P[x]).bit_count()%2==0 for x in A) and any((c&P[x]).bit_count()%2 for x in T):
                witness={'invisible_coefficient_mask':c,'changed_targets':[x for x in sorted(T) if (c&P[x]).bit_count()%2]};break
    return {'n':n,'degree':d,'targets':sorted(T),'candidates':candidates,'optimum':optimum,'queries':best,'certificate':witness,'greedy_queries':greedy if feasible else None,'subset_tests':tested,'status':'exact scoped result; not autonomous arbitrary-domain discovery'}
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('n',type=int);p.add_argument('d',type=int);p.add_argument('targets',type=int,nargs='+');a=p.parse_args()
    if not 1<=a.n<=4 or not 0<=a.d<=a.n or any(x<0 or x>=1<<a.n for x in a.targets):p.error('require 1<=n<=4, 0<=d<=n, valid nonempty targets')
    print(json.dumps(solve(a.n,a.d,a.targets),indent=2))
