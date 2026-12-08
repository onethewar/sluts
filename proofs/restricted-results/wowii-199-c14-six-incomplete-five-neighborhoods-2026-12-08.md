# Six incomplete attachments with up to five core neighborhoods in the C14 branch of WOW II 199

Founding research direction: BUGZ. AI-assisted proof and exact replay. UTC 2026-12-08T03:31:56Z.

**Restricted theorem.** Let G be a finite simple 2-connected graph with no induced tree on eight vertices and an induced circulant H=C14(1,4,7), with edges at differences ±1, ±4, 7 modulo 14. Suppose exactly six vertices outside H have nonempty proper neighborhoods in H, and they have at most five distinct actual neighborhoods there. Then G has a Hamilton cycle, with no bound on total order.

The [four-neighborhood proof](https://github.com/onethewar/sluts/blob/6a686702e6ccba3b7886f1a3d554692f37830a7e/proofs/restricted-results/wowii-199-c14-six-incomplete-four-neighborhoods-2026-12-08.md) covers at most four. The [original WOW II #199](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/files/wowiiaii.pdf#page=118) asks for a Hamilton path under tree(G)−2≤κ(G). We prove only the indicated C14 branch, not six distinct neighborhoods or the unrestricted conjecture.

## Reduction
Use the [outer-layer path construction](https://github.com/onethewar/sluts/blob/000ce1bbdf7f7e663b0b4ca66a8df444878619de/proofs/restricted-results/wowii-199-c14-outer-layer-structure-2026-12-07.md) as applied in the four-neighborhood proof: all vertices other than the core and six incomplete attachments are covered by at most six paths whose endpoints are complete to H. Thus it is enough to construct a cycle on the core and the six attachments that retains at least six core edges.

It remains to handle exactly five actual neighborhoods, so one is repeated twice and the others are singletons. Keep the previous proof's two mask classes: S contains the 14 exact closed neighborhoods and the 303 minimal admissible non-closed-neighborhood masks, with the rule that only an actual closed neighborhood is represented by an exact one. T contains the 448 inclusion-minimal admissible masks without a six-tree meeting the mask in exactly one vertex. Admissibility excludes a seven-core-vertex forest when every component has exactly one neighbor of the attachment, which would create an induced eight-tree. If the repeated actual mask meets a six-core-vertex induced tree at exactly one vertex, the two attachments are adjacent (otherwise append two leaves). Treat them as a path and lower that group to a mask in S. Otherwise keep both attachments and lower the repeated group to a mask in T. All singleton groups lower to S. This containment step only restricts eligible edge choices. Distinct actual masks may have equal lower masks except for exact closed-neighborhood masks.

Anchor the first lower group by a dihedral representative (24 for the repeated T group or 18 when it was threaded into one S group). Sort the four remaining singleton groups. The two effective profiles are (2,1,1,1,1) and (1,1,1,1,1). There are 10,273,343,256 and 7,699,702,434 normalized conditions, respectively, after excluding repeated exact-closed-neighborhood lower masks. Conditions are not unique graphs.

## Batched matching certificate
For a fixed core Hamilton cycle, an attachment or thread can use any edge with both endpoints in its lower mask. Fix the first four groups. Their replicated edge lists have a matching precisely when every union of types has at least its summed demand (Hall's theorem). If the prefix is matchable, a core cycle edge can be left unused **if and only if** it belongs to no tight union, where tight means union size equals demand. Indeed deleting the edge breaks Hall exactly when it removes an element of a tight union. Consequently every possible final S list that meets the unused-edge pool can be certified at once. The program unions this coverage over core Hamilton cycles, with the first 32 cycles evaluated in a precomputed bitset form. It counts logical final conditions in bulk rather than simulating an independent search for each.

The audit computes the same unused pool via a distinct route. Starting from an augmenting-path matching for the prefix, mark all unmatched right vertices. If an already marked edge is allowed for some left vertex, its matched edge may be released, so mark that edge. Closure gives precisely the releasable edges by the alternating-path characterization, or by taking the symmetric difference with any matching that omits a proposed edge. The audit independently generates forbidden masks from forests, derives S/T by submask enumeration and confirms all supplied core cycles are valid. When a condition is covered, it splices each of the six attachments or clique threads along distinct core edges of the chosen cycle; at least eight core edges remain for the complete-port paths.

## Repair of all five exceptions
With entries (five masks; first multiplicity), the common residual list is:

    2367 2343 2361 2367 2367 ; 2
    2367 2343 2367 2367 2367 ; 2
    2367 2361 2367 2367 2367 ; 2
    2367 2367 2367 2367 2367 ; 2
    5851 5851 5851 5851 5851 ; 1

In the first four rows the six attachments have labels 14 through 19 in group order; the first group receives two labels. Use the earlier cycle
0 1 14 2 12 13 9 10 6 7 3 15 4 16 5 17 8 18 11 19 0,
swapping labels 16 and 17 in the first two rows only. The checker verifies every edge, no attachment-to-attachment edges, and eight retained core edges.

For the fifth row, all five effective masks contain M=5851. Its complement I={2,5,8,11,13} is independent. Every core Hamilton cycle therefore has ten edges crossing I and four edges internal to M. Five different actual neighborhoods cannot all equal M, so one strictly contains M and includes some vertex of I. Splice that attachment or already-threaded path along a core-cycle edge at the added vertex of I; the other endpoint is in M. Splice the four remaining groups on the four internal edges. All six attachments are included and nine core edges remain. We never assume that the five lower masks are the five distinct actual masks. This completes all cases and hence the theorem.

## Reproduce and limits
Save the three blocks as five.cpp, audit.cpp and repair.py respectively. Keep assertions enabled.

    g++ -O3 -mpopcnt -std=c++17 five.cpp -o five
    { time ./five > five.txt; } 2> five.time
    g++ -O3 -mpopcnt -std=c++17 audit.cpp -o audit
    { time ./audit < five.txt > audit.txt; } 2> audit.time
    python repair.py

Omit -mpopcnt on machines without that instruction. Replay covered
17,973,045,690/17,973,045,690 logical conditions, with 224,863,329
prefixes, 282,798,403 fast prefix/cycle visits and 130,537 remaining
prefix/cycle visits from 12,639 prefixes that reached fallback.
Primary wall 4.975 s, independent wall 13.743 s, repair check
0.165 s, compile 1.041+1.697 s. This is not a CPU-matched
speedup comparison against the separate four-neighborhood task.
Source retrieval, proof reasoning and packaging were not separately
measured. No external review or prize claim. Next: the six-distinct
case, where a second level of batching may avoid billions of
individual prefixes. No ETA for the unrestricted conjecture.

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
 vector<int> S,T,R,U;
 for(int i=0;i<(int)b.size();i++){
  bool s=true,t=!clique[i];
  for(int j=0;j<i;j++)if((b[j]&b[i])==b[j]){if(type[b[i]]!=2&&type[b[j]]!=2)s=false;if(!clique[j])t=false;}
  if(s){S.push_back(i);if(orbit(b[i])==b[i])R.push_back(i);}
  if(t){T.push_back(i);if(orbit(b[i])==b[i])U.push_back(i);}
 }
 fprintf(stderr,"single %zu repeated %zu single rep %zu repeated rep %zu\n",S.size(),T.size(),R.size(),U.size());
 for(ll e:cycles)printf("HC %" PRIu64 "\n",e);
 constexpr int K=5;
 using Bit=array<ll,K>;
 vector<int> IX(b.size(),-1);for(int i=0;i<(int)S.size();i++)IX[S[i]]=i;
 Bit all{};for(int i=0;i<(int)S.size();i++)all[i/64]|=1ULL<<(i%64);
 auto erase=[&](Bit& V,int a){if(type[b[a]]==2){int i=IX[a];assert(i>=0);V[i/64]&=~(1ULL<<(i%64));}};
 vector<Bit> tails(S.size());
 for(int i=(int)S.size()-1;i>=0;i--){if(i+1<(int)S.size())tails[i]=tails[i+1];tails[i][i/64]|=1ULL<<(i%64);}
 struct Core{vector<Bit> miss;vector<int> mask;};
 vector<Core> dense;const int fast=32;
 for(int u=0;u<fast;u++){
  Core k; k.mask.resize(b.size());int i=0;vector<int> core;
  bits(cycles[u],[&](int x){core.push_back(x);});
  assert(core.size()==14);
  Bit E[14]{};
  for(i=0;i<(int)b.size();i++)for(int j=0;j<14;j++)if(masks[i]>>core[j]&1)k.mask[i]|=1<<j;
  for(i=0;i<(int)S.size();i++)for(int j=0;j<14;j++)if(k.mask[S[i]]>>j&1)E[j][i/64]|=1ULL<<(i%64);
  k.miss.resize(1<<14);k.miss[0]=all;
  for(int j=1;j<(1<<14);j++){int a=__builtin_ctz(j),p=j&(j-1);for(int g=0;g<K;g++)k.miss[j][g]=k.miss[p][g]&~E[a][g];}
  dense.push_back(move(k));
 }
 auto count=[&](const Bit& R){int z=0;for(auto x:R)z+=size(x);return z;};
 auto possible=[&](auto p,auto q,auto r,auto s,int w,bool &ok){
  using W=decltype(p);W tight=0;
  W U[]={p,q,r,s,p|q,p|r,p|s,q|r,q|s,r|s,p|q|r,p|q|s,p|r|s,q|r|s,p|q|r|s};
  int C[]={w,1,1,1,w+1,w+1,w+1,2,2,2,w+2,w+2,w+2,3,w+3};
  for(int i=0;i<15;i++){int n=size(U[i]);if(n<C[i]){ok=false;return W(0);}if(n==C[i])tight|=U[i];}
  ok=true;return tight;
 };
 long long npre[2]{},nall[2]{},attempt[2]{},fall[2]{},slow[2]{},bad[2]{};
 auto run=[&](int a,int b0,int c,int d,int di,int w,int id){
  if((a==b0&&type[b[a]]==2)||(a==c&&type[b[a]]==2)||(a==d&&type[b[a]]==2)||(b0==c&&type[b[b0]]==2)||(b0==d&&type[b[b0]]==2)||(c==d&&type[b[c]]==2))return;
  Bit need=tails[di];erase(need,a);erase(need,b0);erase(need,c);erase(need,d);
  npre[id]++;nall[id]+=count(need);
  for(const auto& k:dense){
   ++attempt[id];bool ok;int t=possible(k.mask[a],k.mask[b0],k.mask[c],k.mask[d],w,ok);if(!ok)continue;
   const Bit& miss=k.miss[((1<<14)-1)^t];ll left=0;
   for(int g=0;g<K;g++){need[g]&=miss[g];left|=need[g];}
   if(!left)return;
  }
  ++fall[id];ll A=masks[a],B=masks[b0],C=masks[c],D=masks[d];
  for(int j=fast;j<(int)cycles.size();j++){
   ll h=cycles[j];bool ok;auto t=possible(A&h,B&h,C&h,D&h,w,ok);++slow[id];if(!ok)continue;
   ll free=h&~t,left=0;
   for(int g=0;g<K;g++){ll v=need[g];bits(v,[&](int i){if(free&masks[S[64*g+i]])need[g]&=~(1ULL<<i);});left|=need[g];}
   if(!left)return;
  }
  for(int g=0;g<K;g++)bits(need[g],[&](int i){++bad[id];printf("BAD %d %d %d %d %d %d\n",b[a],b[b0],b[c],b[d],b[S[64*g+i]],w);});
 };
 for(int id:{0,1}){
 for(int a:id==0?U:R)for(int i=0;i<(int)S.size();i++)for(int j=i;j<(int)S.size();j++)for(int k=j;k<(int)S.size();k++)run(a,S[i],S[j],S[k],k,2-id,id);
 fprintf(stderr,"shape %d prefixes %lld conditions %lld fast %lld fallback %lld slow %lld bad %lld seconds %.4f\n",id,npre[id],nall[id],attempt[id],fall[id],slow[id],bad[id],sec());
 }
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
 vector<U> C;set<U> unique;string s;
 while(cin>>s){if(s!="HC"){getline(cin,s);continue;}U e;cin>>e;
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
 using BSet=array<U,5>; // one bit per single-group lower mask
 array<int,1<<n> at;at.fill(-1);for(int i=0;i<(int)S.size();i++)at[S[i]]=i;
 BSet all{};vector<BSet> head(S.size());
 for(int i=(int)S.size()-1;i>=0;i--){all[i>>6]|=1ULL<<(i&63);head[i]=all;}
 vector<array<BSet,1<<14>> absent(32);vector<vector<unsigned>> cm(32,vector<unsigned>(1<<n));
 for(int k=0;k<32;k++){
  U h=C[k];vector<int> E;
  for(U f=h;f;f&=f-1)E.push_back(low(f));
  BSet em[14]{};
  for(int a:A)for(int z=0;z<14;z++)if(M[a]>>E[z]&1)cm[k][a]|=1<<z;
  for(int i=0;i<(int)S.size();i++)for(int z=0;z<14;z++)if(cm[k][S[i]]>>z&1)em[z][i>>6]|=1ULL<<(i&63);
  absent[k][0]=all;
  // Instead of enumerating unions, use a divide-by-two recurrence.
  for(int i=1;i<1<<14;i++){
   unsigned z=31-__builtin_clz(i);for(int j=0;j<5;j++)absent[k][i][j]=absent[k][i^(1<<z)][j]&~em[z][j];
  }
 }
 auto reach=[&](U p,U q,U r,U s,U edges,int w)->U{
  int k=w+3;
  U A[5]={p,w==2?p:q,w==2?q:r,w==2?r:s,w==2?s:0},assigned[5]{};
  // Deterministic augmenting paths. 14 right vertices are encoded as
  // bits of the input cycle (sparse globally or dense in the fast table).
  auto augment=[&](auto&& f,int v,U&seen)->bool{
   U pool=A[v]&~seen;
   while((pool&=~seen)){U b=pool&-pool;pool^=b;seen|=b;
    int j=0;while(j<k&&assigned[j]!=b)++j;
    if(j==k||f(f,j,seen)){assigned[v]=b;return true;}
   }return false;
  };
  for(int v=0;v<k;v++){U seen=0;if(!augment(augment,v,seen))return 0;}
  U F=edges;for(int v=0;v<k;v++)F^=assigned[v];
  for(;;){
   U prev=F;
   for(int v=0;v<k;v++)if(A[v]&F)F|=assigned[v];
   if(F==prev)return F;
  }
 };
 array<long long,2> conditions{},prefixes{},fast_calls{},fallback{},slow_calls{};
 set<array<int,6>> repair;
 auto run=[&](int a,int b,int c,int d,int w,int id){
  int group[4]={a,b,c,d};for(int i=0;i<4;i++)for(int j=0;j<i;j++)if(group[i]==group[j]&&star.count(group[i]))return;
  BSet possible=head[at[d]];
  for(int e:group)if(star.count(e)){int z=at[e];assert(z>=0);possible[z>>6]&=~(1ULL<<(z&63));}
  ++prefixes[id];for(U z:possible)conditions[id]+=pc(z);
  for(int k=0;k<32;k++){
   auto const&t=cm[k];++fast_calls[id];
   U free=reach(t[a],t[b],t[c],t[d],(1<<14)-1,w);
   if(!free)continue;
   U left=0;for(int j=0;j<5;j++){possible[j]&=absent[k][free][j];left|=possible[j];}
   if(!left)return;
  }
  ++fallback[id];
  for(int k=32;k<(int)C.size();k++){
   U e=C[k];++slow_calls[id];U free=reach(M[a]&e,M[b]&e,M[c]&e,M[d]&e,e,w);
   if(!free)continue;
   U left=0;for(int z=0;z<5;z++){
    for(U r=possible[z];r;r&=r-1)if(free&M[S[64*z+low(r)]])possible[z]&=~(1ULL<<low(r));
    left|=possible[z];
   }if(!left)return;
  }
  for(int z=0;z<5;z++)for(U r=possible[z];r;r&=r-1)repair.insert({a,b,c,d,S[64*z+low(r)],w});
 };
 for(int id=0;id<2;id++)for(int a:id==0?TR:SR)for(size_t i=0;i<S.size();i++)for(size_t j=i;j<S.size();j++)for(size_t k=j;k<S.size();k++)run(a,S[i],S[j],S[k],2-id,id);
 const array<int,20> P={0,1,14,2,12,13,9,10,6,7,3,15,4,16,5,17,8,18,11,19};
 for(auto [a,b,c,d,e,w]:repair){
  printf("BAD %d %d %d %d %d %d\n",a,b,c,d,e,w);
  if(w!=2)continue;
  array<int,6> mask={a,a,b,c,d,e};
  array<int,6> order={14,15,16,17,18,19};
  bool found=false;
  do{
   bool yes=true;int core=0,seen=0;
   for(int i=0;i<20;i++){
    int x=P[i],y=P[(i+1)%20];if(x>=14)x=order[x-14];if(y>=14)y=order[y-14];
    assert(!(seen>>x&1));seen|=1<<x;
    if(x>y)swap(x,y);
    if(y<14){assert(m[x]>>y&1);++core;}
    else if(x>=14||!(mask[y-14]>>x&1))yes=false;
   }
   assert(seen==(1<<20)-1&&core==8);
   if(yes){found=true;printf("REPAIR");for(int x:order)printf(" %d",x);puts("");break;}
  }while(next_permutation(order.begin(),order.end()));
  if(!found)puts("UNRESOLVED");
 }
 for(int i=0;i<2;i++)fprintf(stderr,"shape %d prefixes %lld conditions %lld fast %lld fallback %lld slow %lld\n",i,prefixes[i],conditions[i],fast_calls[i],fallback[i],slow_calls[i]);
 fprintf(stderr,"forests7 %d trees6 %zu cycles %zu residual %zu\n",forest7,T6.size(),C.size(),repair.size());
}

```

### repair.py

```python
from pathlib import Path
from itertools import combinations
N=14
E={(x,y) for x,y in combinations(range(N),2) if y-x in {1,4,7,10,13}}
F=(1<<N)-1
def raw(f):return sorted(x for x in Path(f).read_text().splitlines() if x.startswith("BAD "))
assert raw('five.txt')==raw('audit.txt')
assert 'UNRESOLVED' not in Path('audit.txt').read_text()
I={i for i in range(14) if (F^5851)>>i&1}
assert I=={2,5,8,11,13}
assert not any(u in I and v in I for u,v in E)
cycles=[int(l.split()[1]) for l in Path('five.txt').read_text().splitlines() if l.startswith('HC ')]
L=sorted(E)
for x in cycles:
 assert sum(1 for k,(u,v) in enumerate(L) if x>>k&1 and u not in I and v not in I)==4
 for v in I:
  assert sum(1 for k,(u,w) in enumerate(L) if x>>k&1 and v in (u,w))==2
assert len(cycles)==8697
print('Exact residual list agreement; 8697/8697 independent-complement replacement checks.')
for i,n in enumerate((10273343256,7699702434)):
 for f in ('five.time','audit.time'):
  line=next(k for k in Path(f).read_text().splitlines() if k.startswith(f'shape {i} '))
  assert int(line.split()[5])==n
assert len(raw('five.txt'))==5

```
