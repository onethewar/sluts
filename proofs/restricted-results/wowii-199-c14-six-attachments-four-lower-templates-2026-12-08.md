# Four lower templates yield Hamilton cycles in the C14 branch of WOW II #199

Founding research direction: BUGZ. AI-assisted proof and exact replay. 2026-12-08 06:30 UTC cycle.

**Restricted theorem.** Let G be a finite simple 2-connected graph without an induced eight-vertex tree, and let H be an induced C14(1,4,7). Suppose precisely six vertices outside H have nonempty proper neighborhoods in H. Let S be the 317 lower templates defined in the earlier [two-template theorem](https://github.com/onethewar/sluts/blob/51d67678f51054d27efedeaaf5cf4620b5d71292/proofs/restricted-results/wowii-199-c14-six-distinct-two-lower-templates-2026-12-08.md). If the six neighborhoods admit lower templates using exactly four different members of S, with the closed-neighborhood restriction (only use a closed-neighborhood template for that exact neighborhood, and do not repeat such a template), then G has a Hamilton cycle of unbounded total order. No actual-distinctness assumption is needed beyond those conditions. In particular the six-distinct branch now covers at most four lower templates, by combining with the preceding [three-template case](https://github.com/onethewar/sluts/blob/26d0698b2c30bb0185b476ce5d4c1ca53a64fe37/proofs/restricted-results/wowii-199-c14-six-attachments-three-lower-templates-2026-12-08.md) and the two-template theorem. This is not unrestricted [WOW II #199](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/files/wowiiaii.pdf#page=118).

## Algebraic reduction of the matching work
Use the earlier [outer-layer path construction](https://github.com/onethewar/sluts/blob/c6942f6d5846245534d77c8e02c5c1b5d0c5adcf/proofs/restricted-results/wowii-199-c14-six-incomplete-five-neighborhoods-2026-12-08.md#reduction). It supplies at most six disjoint paths whose endpoints are complete to H, covering vertices outside H and the six incomplete attachments. Thus it suffices to produce a cycle through H and those six attachments leaving six H-edges. Every certificate here leaves eight.

The possible multiplicities of the four distinct lower masks are (3,1,1,1) and (2,2,1,1). Anchor a repeated mask by a dihedral symmetry, giving 17 non-closed-neighborhood representatives. In the first profile the three other masks are a sorted triple of different choices excluding the repeated mask, giving 17*binom(316,3)=88,557,420 conditions. In the second choose a different non-closed-neighborhood repeated mask in 302 ways, then the sorted distinct singleton pair in binom(315,2) ways, giving 253,901,970. This covers the cases with possible redundant dihedral descriptions; it does not count unique graphs.

On a fixed Hamilton cycle in H, an attachment may replace any edge whose endpoints both lie in its mask. Process the first three lower masks as five left slots with fixed demands x,y,1. Hall's test for the seven nonempty subsets of the three groups is necessary and sufficient for a prefix matching, as repeated copies have identical neighborhoods. An edge is available for the fourth mask if and only if deleting it leaves the prefix matchable. Deletion can fail precisely when the edge belongs to a tight neighborhood union, since deletion decreases each union size by at most one. Thus the complement of the union of tight sets is the pool of releasable edges. Match the last mask by checking whether its edge pool meets this set. Within each prefix a bitset of all allowed final masks is intersected with the miss set on each core Hamilton cycle. Empty intersection certifies the entire suffix. On the first 32 cycles, miss bitsets are precomputed for all 14-bit edge masks; on the remaining cycles the checker tests only outstanding choices.

An independent implementation obtains the same releasable edges from alternating paths: start with any prefix matching, mark unused edges, and whenever a marked edge is eligible for a left slot, mark that slot's assigned edge. A symmetric difference with any other matching omitting a proposed edge proves necessity of reachability; reversing the resulting alternating path proves sufficiency. The audit also constructs candidate masks independently by enumerating the exclusions from seven-vertex induced forests, and validates the supplied 8,697 core cycles. Neither method needs an assertion of completeness of that list for the positive result.

There are zero residual masks in either method. Splice all six attachment vertices on the six distinct core edges, then insert the outer paths on other core edges. This proves the restricted theorem.

## Verification, cost, and bounds
Before→after for this slice: previously uncovered → 342,459,390/342,459,390 normalized conditions with an exact certificate. 2,452,811 prefixes; 6,675,420 early visits; 51,166 fallback prefixes with 387,392 visits. Primary wall .135 s and alternative .338 s in this single local run; 2,048 direct matching-control cases cover both demand types, using 5,011 cycle visits and a third independently reconstructed template list and denominator. See measured timing files for compilation and this direct replay. Source retrieval and packaging unmeasured. Logical suffix counts are not individually executed iterations. No external replication, award or prize claim. Next: five lower templates; one repeated template and four distinct singleton templates requires scalable suffix batching or a core symmetry transfer. No credible cycle count for a full conjecture proof.

## Reproduce
Extract the four blocks to four files, then run with assertions enabled (GCC/Clang C++17, Python 3):
    g++ -O3 -std=c++17 four.cpp -o four && ./four > primary.txt
    g++ -O3 -std=c++17 audit.cpp -o audit && ./audit < primary.txt > audit.txt
    python verify.py

### four.cpp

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
 auto free=[](ll p,ll q,ll r,ll e,int x,int y)->ll{
  ll U[]={p,q,r,p|q,p|r,q|r,p|q|r};
  int D[]={x,y,1,x+y,x+1,y+1,x+y+1};
  ll block=0;for(int i=0;i<7;i++){int n=size(U[i]);if(n<D[i])return 0;if(n==D[i])block|=U[i];}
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
 auto free=[](U p,U q,U r,U e,int x,int y)->U{
  U A[5],used[5]={};int cursor=0;
  for(int i=0;i<x;i++) A[cursor++]=p;
  for(int i=0;i<y;i++) A[cursor++]=q;
  A[cursor++]=r;assert(cursor==5);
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
 long long prefixes[2]{}, total[2]{},fast[2]{},fall[2]{},slow[2]{},bad[2]{};
 auto main=[&](int a,int b,int c,int i,int x,int y,int mode){
  if(a==b||a==c||b==c)return;
  if(y==2&&isStar(b))return;
  B T=tail[i+1];
  for(int q:{a,b}){int k=at[q];T[k/64]&=~(1ULL<<(k%64));}
  int sum=0;for(U v:T)sum+=count(v);
  if(!sum)return;
  ++prefixes[mode];total[mode]+=sum;
  for(int k=0;k<FAST;k++){
   ++fast[mode];U X=free(cm[k][a],cm[k][b],cm[k][c],full14,x,y);if(!X)continue;
   const B& Z=miss[k][X];U z=0;for(int g=0;g<5;g++){T[g]&=Z[g];z|=T[g];}
   if(!z)return;
  }
  ++fall[mode];
  for(int k=FAST;k<(int)C.size();k++){
   U e=C[k];++slow[mode];U X=free(e&M[a],e&M[b],e&M[c],e,x,y);if(!X)continue;
   U z=0;
   for(int g=0;g<5;g++){for(U b=T[g];b;b&=b-1){int k=__builtin_ctzll(b);if(M[s[64*g+k]]&X)T[g]&=~(1ULL<<k);}z|=T[g];}
   if(!z)return;
  }
  for(int g=0;g<5;g++)for(U z=T[g];z;z&=z-1){
   ++bad[mode];printf("BAD %d %d %d %d %d %d\n",a,b,c,s[64*g+__builtin_ctzll(z)],x,y);
  }
 };
 for(int mode:{0,1})for(int a:r)
  for(int i=0;i<(int)s.size();i++)for(int j=(mode==0?i+1:0);j<(int)s.size();j++)
   main(a,s[i],s[j],j,3-mode,1+mode,mode);
 for(int i:{0,1})fprintf(stderr,"mode %d prefixes %lld conditions %lld fast %lld fallback %lld slow %lld bad %lld\n",i,prefixes[i],total[i],fast[i],fall[i],slow[i],bad[i]);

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
assert (17*comb(316,3),17*302*comb(315,2))==(88557420,253901970)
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
for k in range(2048):
 a=rng.choice(R)
 if k%2==0:
  b,c,d=sorted(rng.sample([u for u in S if u!=a],3))
  P=[a,a,a,b,c,d]
 else:
  b=rng.choice([u for u in S if u!=a and u not in stars])
  c,d=sorted(rng.sample([u for u in S if u not in (a,b)],2))
  P=[a,a,b,b,c,d]
 for h in C:
  stats['visits']+=1
  if match([M[u]&h for u in P]):break
 else:raise AssertionError(P)
 stats[k%2]+=1
assert 'BAD ' not in Path('primary.txt').read_text() and not Path('audit.txt').read_text()
print('denominators verified; direct DFS controls:',dict(stats))

```
