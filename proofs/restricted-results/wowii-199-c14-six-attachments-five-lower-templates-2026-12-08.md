# Five lower templates yield Hamilton cycles in the C14 branch of WOW II #199

Founding research direction: BUGZ. AI-assisted proof and exact replay. December 8, 2026, 07:00 UTC cycle.

**Restricted theorem.** Let G be a finite simple 2-connected graph without an induced eight-vertex tree and with an induced H=C14(1,4,7). Suppose exactly six vertices outside H have nonempty proper neighborhoods in H. Let S be the lower-template family from the [two-template proof](https://github.com/onethewar/sluts/blob/51d67678f51054d27efedeaaf5cf4620b5d71292/proofs/restricted-results/wowii-199-c14-six-distinct-two-lower-templates-2026-12-08.md). If five distinct templates from S suffice for the six neighborhoods (an exact closed-neighborhood template may be used only for the same actual neighborhood and cannot be repeated), then G has a Hamilton cycle. No bound on total order and no actual-distinctness assumption beyond that template rule. Combined with the earlier cases, the six-distinct branch is proved whenever at most five lower templates suffice. Six actual neighborhoods are not the same as six lower templates. The unrestricted [WOW II #199](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/files/wowiiaii.pdf#page=118) remains open.

The earlier [five-actual-neighborhood theorem](https://github.com/onethewar/sluts/blob/c6942f6d5846245534d77c8e02c5c1b5d0c5adcf/proofs/restricted-results/wowii-199-c14-six-incomplete-five-neighborhoods-2026-12-08.md) is different: it assumes actual repetition, not repetition of a lower template. The present theorem also allows six distinct actual neighborhoods supported on five lower templates.

## Proof and exact coverage
By the earlier outer-layer reduction all vertices outside H and the six incomplete attachments are covered by at most six disjoint paths with endpoints complete to H. A cycle through H and the six attachments that retains six H-edges suffices.

Use a dihedral symmetry to anchor the repeated lower template among 17 nonstar representatives. Choose the four other templates from the remaining 316 possibilities and sort them. This covers 17*binom(316,4)=6,929,618,115 normalized conditions. The mask construction, independently reproduced in both programs, uses the 14 exact closed neighborhoods and 303 minimal admissible nonstar masks. A mask is inadmissible when it meets each component of an induced seven-vertex core forest exactly once, since adding its attachment creates an induced eight-tree.

Starting from any Hamilton cycle of H, assign each attachment a distinct eligible core edge (both endpoints are in the template). Use the [four-template batching proof](https://github.com/onethewar/sluts/blob/fba47cd004455759d438bc074417f7c50f76d641/proofs/restricted-results/wowii-199-c14-six-attachments-four-lower-templates-2026-12-08.md) with prefix demands 2,1,1,1. The prefix is matched if and only if each of its fifteen nonempty type unions meets the summed demand. When the prefix matches, a core edge is available to the final attachment precisely when it is outside every tight Hall union. Indeed deleting one edge reduces any union by at most one, and causes failure exactly if a union containing it was tight. A bitset intersects the outstanding final-template choices with the misses on each core cycle. Once empty, every suffix has a certificate. Four singleton templates are distinct; the suffix starts beyond the third singleton and excludes the anchor. General containment only adds edge choices to these checked assignments.

A separate audit uses augmented matching and marks releasable matched edges by alternating paths from unused core edges. The symmetric-difference characterization of alternative matchings proves this is identical to leaving an edge unavailable or available by Hall's inequalities. It independently rebuilds the masks by reverse forest exclusions and validates the supplied 8,697 core cycles; completeness of that cycle list is unnecessary for a positive result. Both implementations leave zero residuals. The core cycle with six splices leaves eight actual H-edges, enough for the complete-endpoint paths. Therefore G is Hamiltonian.

## Scorecard
Previously unclosed five-template slice → 6,929,618,115/6,929,618,115 normalized logical conditions covered. They are not distinct graphs or individually executed check loops. Both methods use 87,716,685 nonempty prefixes, 165,742,505 fast visits, and 42,042 further visits on 262 fallback prefixes. A third direct matching DFS independently reconstructs S, the orbit representatives and denominator, and audits 4,096 sample tuples separately from the bitset batching.
Measured wall: primary 1.905 s and alternate 4.257 s; see timing logs for compilation and direct matching replay. Reasoning, publication and packaging unmeasured. No external acceptance, prize submission or payment. Next: all six lower templates distinct; consider checking two final templates jointly before expanding per-prefix obligations. No defensible ETA for the full conjecture.

## Reproduce
Save the named blocks; use C++17 and Python 3 with assertions enabled:
    g++ -O3 -std=c++17 five.cpp -o five && ./five > primary.txt
    g++ -O3 -std=c++17 audit.cpp -o audit && ./audit < primary.txt > audit.txt
    python verify.py

### five.cpp

```cpp
#include <algorithm>
#include <array>
#include <cassert>
#include <chrono>
#include <cstdint>
#include <cstdio>
#include <cinttypes>
#include <utility>
#include <vector>
using namespace std;
constexpr int N=14,W=35,F=(1<<N)-1,L=1<<N;
constexpr uint64_t ALL=(1ULL<<W)-1;
int ad[N],p[N],eid[N][N],cyc=0;
uint64_t ex[W][W][W][W];
vector<uint64_t> cycles;
using ll=uint64_t;
template<class F> void bits(ll m,F cb){while(m){int i=__builtin_ctzll(m);m^=1ULL<<i;cb(i);}}
int size(ll a){return __builtin_popcountll(a);}
void dfs(int i,int m,int v){
 if(i<14){bits(ad[v]&~m,[&](int u){p[i]=u;dfs(i+1,m|1<<u,u);});return;}
 if(!(ad[v]&1)||p[1]>=v)return;
 ++cyc;ll E=0;for(int j=0;j<N;j++)E|=1ULL<<eid[p[j]][p[(j+1)%N]];
 cycles.push_back(E);
}
int orbit(int m){
 int r=m;
 for(int t=0;t<N;t++)for(int d : {-1,1}){int m1=0;bits(m,[&](int j){m1|=1<<((t+d*j+N)%N);});r=min(r,m1);}
 return r;
}
int main(){
 auto t=chrono::steady_clock::now();
 vector<pair<int,int>> ed;
 for(int i=0;i<N;i++)for(int j=i+1;j<N;j++){
  int d=j-i;if(d==1||d==4||d==7||d==10||d==13){ad[i]|=1<<j;ad[j]|=1<<i;eid[i][j]=eid[j][i]=ed.size();ed.emplace_back(i,j);}
 }
 assert(ed.size()==35);dfs(1,1,0);assert(cyc==8697);
 auto sec=[&](){return chrono::duration<double>(chrono::steady_clock::now()-t).count();};
 printf("cycles %d seconds %.4f\n",cyc,sec());
 vector<vector<int>> forests;
 for(int m=1;m<=F;m++)if(size(m)==7){
  int count=0;bits(m,[&](int i){count+=size(ad[i]&m);});
  vector<int> vs;for(int rem=m;rem;){int c=rem&-rem,q=c;while(q){int a=__builtin_ctz(q);q^=1<<a;int u=ad[a]&rem&~c;c|=u;q|=u;}rem^=c;vs.push_back(c);}
  if(count==2*(7-int(vs.size())))forests.push_back(vs);
 }
 array<int,L> type{};int good=0,star=0;
 for(int m=1;m<=F;m++){
  bool reject=false;
  for(auto const& cs:forests){bool yes=true;for(int c:cs)if(size(m&c)!=1){yes=false;break;}if(yes){reject=true;break;}}
  if(!reject){type[m]=1;++good;}
 }
 for(int i=0;i<N;i++){int m=ad[i]|1<<i;assert(type[m]==1);type[m]=2;++star;}
 vector<int> b,rep;vector<ll> masks;vector<vector<int>> choices;
 for(int m=1;m<=F;m++)if(type[m]){
  if(orbit(m)==m)rep.push_back(b.size());
  b.push_back(m);ll r=0;vector<int> cs;
  for(int i=0;i<W;i++)if((m>>ed[i].first&1)&&(m>>ed[i].second&1)){cs.push_back(i);r|=1ULL<<i;}
  masks.push_back(r);choices.push_back(cs);
 }
 printf("survive %d stars %d templates %zu reps %zu seconds %.4f\n",good,star,b.size(),rep.size(),sec());

 vector<int> trees6;
 for(int m=1;m<=F;m++)if(size(m)==6){
  int s=0;bits(m,[&](int i){s+=size(ad[i]&m);});if(s!=10)continue;
  int c=m&-m,q=c;while(q){int a=__builtin_ctz(q);q^=1<<a;int u=ad[a]&m&~c;c|=u;q|=u;}
  if(c==m)trees6.push_back(m);
 }
 vector<int> clique(b.size());
 for(int i=0;i<(int)b.size();i++)for(int m:trees6)if(size(m&b[i])==1){clique[i]=m;break;}
 vector<int> S,T,R,TR;
 for(int i=0;i<(int)b.size();i++){
  bool s=true,t=!clique[i];
  for(int j=0;j<i;j++)if((b[j]&b[i])==b[j]){if(type[b[i]]!=2&&type[b[j]]!=2)s=false;if(!clique[j])t=false;}
  if(s){S.push_back(i);if(orbit(b[i])==b[i])R.push_back(i);}
  if(t){T.push_back(i);if(orbit(b[i])==b[i])TR.push_back(i);}
 }
 fprintf(stderr,"single %zu repeated %zu single rep %zu repeated rep %zu\n",S.size(),T.size(),R.size(),TR.size());
 for(ll e:cycles)printf("HC %" PRIu64 "\n",e);


 vector<int> s,r;array<bool,L> starMask{};array<ll,L> M{};
 for(int i:S)s.push_back(b[i]);for(int i:R)if(type[b[i]]!=2)r.push_back(b[i]);
 for(size_t i=0;i<b.size();i++){starMask[b[i]]=type[b[i]]==2;M[b[i]]=masks[i];}
 auto isStar=[&](int a){return starMask[a];};
 auto& C=cycles;

 auto free=[](ll p,ll q,ll r,ll s,ll e)->ll{
  ll U[]={p,q,r,s,p|q,p|r,p|s,q|r,q|s,r|s,p|q|r,p|q|s,p|r|s,q|r|s,p|q|r|s};
  int D[]={2,1,1,1,3,3,3,2,2,2,4,4,4,3,5};
  ll block=0;for(int i=0;i<15;i++){int n=size(U[i]);if(n<D[i])return 0;if(n==D[i])block|=U[i];}
  return e&~block;
 };
 using U=ll;
 constexpr int n=14;
#include "batch.inc"
}

```

### audit.cpp

```cpp
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <cstdio>
#include <iostream>
#include <map>
#include <set>
#include <vector>
using namespace std;
using U=uint64_t;
constexpr int n=14,full=(1<<n)-1;
int pc(U x){return __builtin_popcountll(x);}
int low(U x){return __builtin_ctzll(x);}
int main(){
 vector<pair<int,int>> ed;int m[n]{};
 for(int v=0;v<n;v++)for(int w=v+1;w<n;w++)if(w-v==1||w-v==4||w-v==7||w-v==10||w-v==13){
  ed.push_back({v,w});m[v]|=1<<w;m[w]|=1<<v;
 }
 // Reverse the inherited mask test: enumerate forbidden masks from each
 // core forest, instead of checking every core forest against every mask.
 array<bool,1<<n> forbidden{};vector<int> T6;int forest7=0;
 for(int q=1;q<=full;q++)if(pc(q)==6||pc(q)==7){
  int own[n];for(int i=0;i<n;i++)own[i]=i;
  auto root=[&](int x){while(x!=own[x])x=own[x];return x;};
  bool forest=true;
  for(auto [x,y]:ed)if((q>>x&1)&&(q>>y&1)){
   int a=root(x),b=root(y);if(a==b){forest=false;break;}own[a]=b;
  }
  if(!forest)continue;
  int co[n]{};for(int i=0;i<n;i++)if(q>>i&1)co[root(i)]|=1<<i;
  vector<int> C;for(int z:co)if(z)C.push_back(z);
  if(pc(q)==6){if(C.size()==1)T6.push_back(q);continue;}
  ++forest7;
  auto all=[&](auto&& f,int k,int choice)->void{
   if(k==(int)C.size()){
    int other=full^q;for(int v=other;;v=(v-1)&other){forbidden[v|choice]=true;if(!v)break;}
    return;
   }
   for(int c=C[k];c;c&=c-1)f(f,k+1,choice|(c&-c));
  };
  all(all,0,0);
 }
 vector<int> A,R;U M[1<<n]{};array<int,1<<n> forced{};
 auto least=[](int a){int r=a;
  for(int sign:{-1,1})for(int t=0;t<n;t++){
   int b=0;for(int i=0;i<n;i++)if(a>>i&1)b|=1<<((t+sign*i+n)%n);
   r=min(r,b);
  }return r;
 };
 for(int a=1;a<=full;a++)if(!forbidden[a]){
  A.push_back(a);if(least(a)==a)R.push_back(a);
  for(int t:T6)if(pc(a&t)==1){forced[a]=t;break;}
  for(int e=0;e<(int)ed.size();e++){auto[u,v]=ed[e];if((a>>u&1)&&(a>>v&1))M[a]|=1ULL<<e;}
 }
 assert(A.size()==1970&&R.size()==100&&T6.size()==518);
 for(int x:A)assert(M[x]);
 vector<U> C;set<U> unique;string s0;
 while(cin>>s0){if(s0!="HC"){getline(cin,s0);continue;}U e;cin>>e;
  assert(pc(e)==14&&unique.insert(e).second);int d[n]{},ad[n]{};
  for(U f=e;f;f&=f-1){auto[u,v]=ed.at(low(f));++d[u];++d[v];ad[u]|=1<<v;ad[v]|=1<<u;}
  int hit=1;for(int i=0;i<n;i++)for(int u=0;u<n;u++)if(hit>>u&1)hit|=ad[u];
  assert(hit==full);for(int r:d)assert(r==2);
  C.push_back(e);
 }
 map<int,int> star;for(int i=0;i<n;i++)star[m[i]|1<<i]=1;
 vector<int> S,T,SR,TR;
 // Independently determine minimum masks using direct proper-submask
 // enumeration instead of comparing all previously sorted allowed masks.
 for(int a:A){
  bool rep=least(a)==a,s=true,t=!forced[a];
  for(int b=(a-1)&a;b;b=(b-1)&a)if(!forbidden[b]){
   if(!star.count(a)&&!star.count(b))s=false;
   if(!forced[b])t=false;
  }
  if(s){S.push_back(a);if(rep)SR.push_back(a);}
  if(t){T.push_back(a);if(rep)TR.push_back(a);}
 }
 assert(S.size()==317&&T.size()==448&&SR.size()==18&&TR.size()==24);


 assert(C.size()==8697);

 vector<int> s=S,r;for(int a:SR)if(!star.count(a))r.push_back(a);
 auto isStar=[&](int a){return star.count(a)>0;};

 auto free=[](U p,U q,U r,U s,U e)->U{
  U A[5]={p,p,q,r,s},used[5]={};int cursor=5;
  auto push=[&](auto&& self,int i,U &seen)->bool{
   for(U s;;){s=A[i]&~seen;if(!s)return false;U k=s&-s;seen|=k;
    int j=0;while(j<5&&used[j]!=k)++j;
    if(j==5||self(self,j,seen)){used[i]=k;return true;}
   }
  };
  U reached=e;for(int i=0;i<5;i++){U z=0;if(!push(push,i,z))return 0;}
  for(U k:used)reached&=~k;
  for(bool changed=true;changed;){changed=false;for(int i=0;i<5;i++)if((A[i]&reached)&&!(used[i]&reached)){reached|=used[i];changed=true;}}
  return reached;
 };
#include "batch.inc"
}

```

### batch.inc

```cpp
 assert(s.size()==317&&r.size()==17);
 constexpr int FAST=32, full14=(1<<14)-1;
 using B=array<U,5>;
 auto count=[](U x){return __builtin_popcountll(x);};
 B universe{};for(int i=0;i<(int)s.size();i++)universe[i/64]|=1ULL<<(i%64);
 vector<B> tail(s.size()+1);
 for(int i=(int)s.size()-1;i>=0;i--){tail[i]=tail[i+1];tail[i][i/64]|=1ULL<<(i%64);}
 array<int,1<<14> at;at.fill(-1);for(int i=0;i<(int)s.size();i++)at[s[i]]=i;
 vector<vector<B>> miss(FAST,vector<B>(1<<14));
 vector<vector<int>> cm(FAST,vector<int>(1<<14));
 for(int k=0;k<FAST;k++){
  U h=C[k];vector<U> E;while(h){E.push_back(h&-h);h&=h-1;}assert(E.size()==14);
  B member[14]{};
  for(int i=0;i<(int)s.size();i++)for(int j=0;j<14;j++)if(M[s[i]]&E[j]){
   cm[k][s[i]]|=1<<j;member[j][i/64]|=1ULL<<(i%64);
  }
  miss[k][0]=universe;
  for(int j=1;j<=full14;j++){
   int b=__builtin_ctz(j);for(int g=0;g<5;g++)miss[k][j][g]=miss[k][j&(j-1)][g]&~member[b][g];
  }
 }

 long long prefixes=0,total=0,fast=0,fall=0,slow=0,bad=0;
 for(int a:r)for(int i=0;i<(int)s.size();i++)for(int j=i+1;j<(int)s.size();j++)for(int k=j+1;k<(int)s.size()-1;k++){
  int b=s[i],c=s[j],d=s[k];if(a==b||a==c||a==d)continue;
  B T=tail[k+1];int qa=at[a];T[qa/64]&=~(1ULL<<(qa%64));
  int sum=(int)s.size()-k-1-(qa>k);if(!sum)continue;
  ++prefixes;total+=sum;bool live=true;
  for(int k=0;k<FAST;k++){
   ++fast;U X=free(cm[k][a],cm[k][b],cm[k][c],cm[k][d],full14);if(!X)continue;
   const B& Z=miss[k][X];U z=0;for(int g=0;g<5;g++){T[g]&=Z[g];z|=T[g];}
   if(!z){live=false;break;}
  }
  if(!live)continue;
  ++fall;
  for(int k=FAST;k<(int)C.size();k++){
   U e=C[k];++slow;U X=free(e&M[a],e&M[b],e&M[c],e&M[d],e);if(!X)continue;
   U z=0;for(int g=0;g<5;g++){for(U b=T[g];b;b&=b-1){int k=__builtin_ctzll(b);if(M[s[64*g+k]]&X)T[g]&=~(1ULL<<k);}z|=T[g];}
   if(!z)break;
  }
  for(int g=0;g<5;g++)for(U z=T[g];z;z&=z-1){
   ++bad;printf("BAD %d %d %d %d %d\n",a,b,c,d,s[64*g+__builtin_ctzll(z)]);
  }
 }
 fprintf(stderr,"prefixes %lld conditions %lld fast %lld fallback %lld slow %lld bad %lld\n",prefixes,total,fast,fall,slow,bad);

```

### verify.py

```python
from itertools import combinations,product
from pathlib import Path
from math import comb
from random import Random
from collections import Counter
G=set(range(14));Q=(1<<14)-1
E=[(i,j) for i,j in combinations(range(14),2) if j-i in {1,4,7,10,13}]
A=[{w for w in G if tuple(sorted((v,w))) in E} for v in G]
stars={sum(1<<v for v in A[u]|{u}) for u in G}
F=set()
for V in map(set,combinations(G,7)):
 m=sum(1<<x for x in V); n=sum(len(A[u]&V) for u in V)//2
 L=[];T=set(V)
 while T:
  r=T.pop();co=[r]
  for x in co:
   s=A[x]&T;T-=s;co.extend(s)
  L.append(co)
 if n!=7-len(L):continue
 tail=Q^m
 outside=[];z=tail
 while True:
  outside.append(z)
  if not z:break
  z=(z-1)&tail
 for X in product(*L):
  w=sum(1<<t for t in X)
  F.update(w|q for q in outside)
allowed=set(range(1,Q+1))-F
S=[]
for m in sorted(allowed):
 if m in stars:S.append(m);continue
 z=(m-1)&m
 while z:
  if z in allowed-stars:break
  z=(z-1)&m
 if not z:S.append(m)
def least(m):
 return min(sum(1<<((sign*i+t)%14) for i in G if m>>i&1) for sign in (-1,1) for t in G)
R=[m for m in S if m not in stars and least(m)==m]
assert len(S)==317 and len(R)==17
assert 17*comb(316,4)==6929618115
C=[int(l.split()[1]) for l in Path('primary.txt').read_text().splitlines() if l.startswith('HC ')]
assert len(C)==8697 and len(set(C))==len(C)
M={u:sum(1<<i for i,(x,y) in enumerate(E) if ((u>>x)&(u>>y)&1)) for u in S}
def match(L):
 if not L:return True
 L=sorted(L,key=int.bit_count)
 m,*R=L
 while m:
  w=m&-m;m^=w
  if match([u&~w for u in R]):return True
 return False
rng=Random(121)
stats=Counter()
for k in range(4096):
 a=rng.choice(R)
 b,c,d,e=sorted(rng.sample([u for u in S if u!=a],4))
 P=[a,a,b,c,d,e]
 for h in C:
  stats['visits']+=1
  if match([M[u]&h for u in P]):break
 else:raise AssertionError(P)
 stats['pass']+=1
assert 'BAD ' not in Path('primary.txt').read_text() and not Path('audit.txt').read_text()
print('denominator verified; direct DFS controls:',dict(stats))

```
