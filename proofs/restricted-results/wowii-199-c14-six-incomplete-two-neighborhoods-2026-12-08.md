# Six incomplete attachments with at most two core neighborhoods in the C14 branch of WOW II 199

Founding research direction: BUGZ. AI-assisted proof development and certificate replay. Recorded UTC: 2026-12-08T02:03:13Z.

**Restricted theorem.** Let G be a finite simple 2-connected graph with no induced tree on eight vertices, and suppose H=C14(1,4,7) is induced in G, with edges at differences ±1, ±4, 7 modulo 14. Let an incomplete attachment be a vertex outside H that has at least one and not all neighbors in H. If there are exactly six incomplete attachments and they have at most two distinct actual neighborhoods in H, then G has a Hamilton cycle. There is no bound on the total order of G. The [previous result](https://github.com/onethewar/sluts/blob/ecf33982b3e9bd4da68f7b32f71ac6aee6b3037d/proofs/restricted-results/wowii-199-c14-hamilton-cycle-five-incomplete-2026-12-08.md) covers at most five without the new neighborhood restriction.

The [original written-on-the-wall problem](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/files/wowiiaii.pdf#page=118) asks for a Hamilton path under tree(G)−2≤κ(G). The theorem therefore covers the indicated connectivity-five branch with induced-tree order at most seven. It does not settle the general problem or the case of six incomplete attachments with three or more distinct neighborhoods.

## Reduction and clique inference

By the [outer-layer structure proof](https://github.com/onethewar/sluts/blob/000ce1bbdf7f7e663b0b4ca66a8df444878619de/proofs/restricted-results/wowii-199-c14-outer-layer-structure-2026-12-07.md), there is no third layer. Each second-layer component is a clique with its own disjoint first-layer neighbor set complete to H and to that clique. As in the five-attachment proof, use 2-connectivity to thread every second-layer clique between two of its ports. Use singleton paths for remaining complete-to-H vertices and merge paths across adjacent endpoints until no merger remains. At most six paths remain: choosing one endpoint from each of seven paths would give seven independent neighbors of a vertex of H and hence a forbidden induced eight-star. All endpoints of the paths are complete to H. It therefore suffices to find a Hamilton cycle on H and the six attachments with at least six core edges available for splicing.

An actual core mask is an integer encoding a subset of vertices of H, with vertex i encoded by bit i. For any induced forest on seven vertices of H, a mask cannot meet each of its components in exactly one vertex: adjoining the attachment would make a forbidden eight-tree. Exactly 1,970 nonempty masks survive this sufficient exclusion test. We use these full masks, not the older minimal templates. Another local test gives useful edges *between* attachments: if a six-vertex induced tree in H meets a mask A in exactly one vertex, any two attachments with actual mask A must be adjacent. Otherwise adjoining them as leaves makes an induced eight-tree. All copies of A are then a clique and may be threaded as one path along an edge whose endpoints are in A.

## Certificate

There are 100 representatives for individual surviving masks under the dihedral action. Choose the first mask A as a representative, let the second mask B range over all survivors, and use multiplicities (r,6−r), with 1≤r≤5 for distinct masks and r=6 for the same mask. This gives exactly 984,600 representative-ordered conditions (not distinct unlabelled graphs). Contract a repeated group to one path when the six-vertex tree test forces a clique. The 539,507 rows with a contraction include all copies in that path; no attachment is discarded.

For each pair of residual counts k,l, search a core Hamilton cycle having at least k eligible edges for A, at least l for B, and at least k+l in the union. These three inequalities are equivalent to a system of distinct representatives, by Hall's condition (there are only two list types). With such a cycle, reserve distinct edges and splice in the singleton attachments or clique paths. At most six edges of the core Hamilton cycle are used for these splices, leaving at least eight core edges for the complete-port paths.

This test succeeds in 984,595 conditions. The remaining five are completely repaired by the following cycles on H plus the six attachments **without requiring any edge between attachments**. In each row vertices 14,…,13+r have mask A and the others have mask B; the closing edge from the last vertex to 0 is understood.

| A | B | r | Cycle |
|---:|---:|---:|---|
| 2343 | 2367 | 1 | 0 1 14 2 12 13 9 10 6 7 3 15 4 16 5 17 8 18 11 19 |
| 2343 | 14631 | 1 | 0 1 14 2 9 10 6 7 3 4 5 15 8 16 11 17 12 18 13 19 |
| 2367 | 2343 | 5 | 0 1 14 2 12 13 9 10 6 7 3 15 4 16 5 17 8 18 11 19 |
| 2367 | 2361 | 5 | 0 1 14 2 12 13 9 10 6 7 3 15 4 16 5 17 8 18 11 19 |
| 2367 | 2367 | 6 | 0 1 14 2 12 13 9 10 6 7 3 15 4 16 5 17 8 18 11 19 |

Each cycle retains eight core edges, since it uses exactly twelve attachment-to-core edges on twenty vertices. Splice the at most six complete-port paths along distinct remaining core edges. This completes the proof, including the five cases where starting from a core Hamilton cycle and allocating separate edge slots gives no certificate.

## Reproduction, verification and residual

Save the two C++17 blocks as exact.cpp and audit.cpp; keep assertions on.

    g++ -O3 -Wall -Wextra -std=c++17 exact.cpp -o exact
    ./exact > exact.txt
    g++ -O3 -Wall -Wextra -std=c++17 audit.cpp -o audit
    ./audit < exact.txt

Primary: enumerate 8,697 core cycles, test the mask/tree conditions and derive the five exceptional rows. Independent certificate replay generates forbidden masks from each forest rather than testing one candidate at a time, independently recognizes the six-vertex trees, checks every supplied cycle for simplicity and spanning, and finds representatives by matching rather than Hall's compressed count. It needs no assumption that the supplied list contains all core cycles: if it finds no matching, it demands one of the five directly verified cycles on all twenty vertices. Both methods cover 984,600/984,600 conditions, the verifier directly certifies all five exceptional paths, and no row is left unresolved under the two-neighborhood hypothesis. This is a reproducible finite certificate, not an external review, a proof-assistant kernel certificate, or an award.

Measured final local wall: exact execution 0.020 s, audit 0.059 s, with 1,057,181 cycle/row trials and 11,968,853 augmenting-edge visits; compile times in the attached private replay. Exploratory template scan 0.049 s; alternate exceptional path discovery visited 1,832,786 memoized failed states. Retrieval, handwritten proof, and packaging were not separately timed. The runtime is not a comparison with the five-attachment task (different scope). Next: permit three distinct neighborhoods and classify where path repairs replace core-edge allocation. No ETA for the unrestricted conjecture.

### exact.cpp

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
 uint64_t cnt=0,fail=0,queries=0,collapsed=0,none=0;
 for(ll e:cycles)printf("HC %" PRIu64 "\n",e);
 for(int a:rep)for(int j=0;j<(int)b.size();j++){
  const auto A=masks[a],B=masks[j];const auto U=A|B;
  for(int r=1;r<=6;r++){
   if(a==j&&r!=6)continue;
   if(a!=j&&r==6)continue;
   ++cnt;
   int k=r,l=6-r;
   if(k>1&&clique[a])k=1;
   if(l>1&&clique[j])l=1;
   if(k+l<6)collapsed++;
   ll hit=0;
   for(ll e:cycles){++queries;
    ll x=e&A,y=e&B;
    if(size(x)<k||size(y)<l||size(e&U)<k+l)continue;
    hit=e;break;
   }
   if(!hit){++fail;printf("BAD %d %d %d %d %d %d %d\n",b[a],b[j],r,k,l,clique[a],clique[j]);}
   else if(k+l==6)++none;
  }
 }
 fprintf(stderr,"trees6 %zu cases %lu collapsed %lu no-collapse success %lu bad %lu cycle_tests %lu seconds %.4f\n",trees6.size(),cnt,collapsed,none,fail,queries,sec());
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
 struct Exception{int a,b,r;array<int,20> path;};
 const vector<Exception> X={
 {2343,2367,1,{0,1,14,2,12,13,9,10,6,7,3,15,4,16,5,17,8,18,11,19}},
 {2343,14631,1,{0,1,14,2,9,10,6,7,3,4,5,15,8,16,11,17,12,18,13,19}},
 {2367,2343,5,{0,1,14,2,12,13,9,10,6,7,3,15,4,16,5,17,8,18,11,19}},
 {2367,2361,5,{0,1,14,2,12,13,9,10,6,7,3,15,4,16,5,17,8,18,11,19}},
 {2367,2367,6,{0,1,14,2,12,13,9,10,6,7,3,15,4,16,5,17,8,18,11,19}}
 };
 set<array<int,3>> residual;
 long long rows=0,trial=0,add=0,coll=0;
 for(int a:R)for(int b:A)for(int r=1;r<=6;r++){
  if((a==b)!=(r==6))continue;
  ++rows;int k=(forced[a]&&r>1)?1:r,l=(forced[b]&&6-r>1)?1:6-r;
  coll+=(k+l<6);
  array<U,6> mask{};for(int i=0;i<k+l;i++)mask[i]=M[i<k?a:b];
  bool found=false;
  for(U e:C){
   ++trial;int own[35];fill(begin(own),end(own),-1);
   auto augment=[&](auto&&f,int v,U&seen)->bool{
    U t=mask[v]&e&~seen;
    while((t&=~seen)){int j=low(t);t&=t-1;seen|=1ULL<<j;++add;
     if(own[j]<0||f(f,own[j],seen)){own[j]=v;return true;}
    }return false;
   };
   bool ok=true;
   for(int i=0;i<k+l;i++){U seen=0;if(!augment(augment,i,seen)){ok=false;break;}}
   if(ok){found=true;break;}
  }
  if(!found)residual.insert({a,b,r});
 }
 set<array<int,3>> expected;
 for(auto x:X){
  assert(expected.insert({x.a,x.b,x.r}).second);
  int used=0,core=0;
  for(int i=0;i<20;i++){
   int u=x.path[i],v=x.path[(i+1)%20];assert(0<=u&&u<20&&!(used>>u&1));used|=1<<u;
   if(u>v)swap(u,v);
   if(v<14){assert(m[u]>>v&1);++core;}
   else {assert(u<14);int a=v<14+x.r?x.a:x.b;assert(a>>u&1);}
  }
  assert(used==(1<<20)-1&&core>=8);
 }
 assert(residual==expected);
 printf("forests7 %d trees6 %zu cycles %zu rows %lld collapse %lld trials %lld augment_edges %lld explicit_paths %zu\n",forest7,T6.size(),C.size(),rows,coll,trial,add,X.size());
}

```
