# Four incomplete attachments in the C14 branch of WOW II #199
Founding research direction: BUGZ. AI-assisted derivation and finite certificate. 2026-12-07T21:03:17Z.

**Theorem (restricted case).** Let G be a finite simple 2-connected graph with no induced tree on eight vertices. Suppose that G contains the induced circulant H = C14(1,4,7), whose adjacency differences modulo 14 are ±1, ±4 and 7. If at most four vertices at distance one from H are not complete to H, then G has a Hamilton cycle.

The [outer-layer structure theorem](https://github.com/onethewar/sluts/blob/000ce1bbdf7f7e663b0b4ca66a8df444878619de/proofs/restricted-results/wowii-199-c14-outer-layer-structure-2026-12-07.md) says there is no third layer, and each second-layer component is a clique with its own disjoint first-layer neighbor set, complete to both H and the clique. Each such neighbor set has at least two members, by 2-connectivity. Use two distinct ports per clique and thread its vertices between the ports. Add each unused complete-to-H vertex as a singleton path. Greedy endpoint merges leave at most six paths: seven surviving paths would give seven independent endpoints, forming an induced eight-vertex star with any vertex of H. Each remaining endpoint is complete to H. These paths cover every vertex outside H except the incomplete attachments.

For at most three incomplete attachments, apply the [prior three-attachment theorem](https://github.com/onethewar/sluts/blob/2c4453227cd556eafacee77da8adaa124d9c38ac/proofs/restricted-results/wowii-199-c14-hamilton-cycle-three-incomplete-2026-12-07.md). Now suppose there are four. The core mask M of such a vertex records its neighbors in H. It is nonempty and must pass the following exact test: no seven-set of H induces a forest with exactly one vertex of M in each component. Such a forest, plus the attached vertex, would induce an eight-tree. Among 16,383 nonempty masks, 1,970 pass. Write E(M) for the core edges with both ends in M.

Keep every closed neighborhood N[v] as a separate mask type, and choose the inclusion-minimal passing masks among all passing masks *other than* these closed neighborhoods. This gives 317 templates (14 closed neighborhoods, 303 other masks). Every actual mask is either exactly a closed neighborhood or contains a template of the non-closed-neighborhood type; this distinction prevents a strict superset being mistaken for an exact star. If E(M) contains a distinct edge for each attachment along one core Hamilton cycle, insert each vertex into its assigned edge. It suffices to find those edges in the templates, since E is monotone under inclusion.

**Finite certificate.** Unless at least three of the four templates are the very same closed neighborhood, some Hamilton cycle of H contains a distinct representative edge from each of the four edge lists. The replay below proves the certificate by enumerating all 8,697 unoriented core cycles, recording extension edges for each distinct selected triple, then testing the fourth edge list against the union of compatible extension edges. Rotations and reflections allow fixing the first template in one of 18 orbit representatives, and the other three templates can be sorted. Thus the replay compresses 96,471,342 representative-ordered fourth-list conditions into 907,254 triple unions, 568 of which require individual fourth-list checks. All 568 detected failure records (including repeats under symmetry, 551 distinct template multisets in the separate JavaScript pass) have at least three copies of one exact closed neighborhood. All failure records are expected: a Hamilton cycle uses at most two edges of a star. This is not a restriction on the actual graph once those attachments can be threaded together. In isolation the blanket statement that every four-edge linear forest extends is false: 112 of 48,020 fail in the previous scoped exact run. A witness is {01,04,1–11,34}. The certificate here uses available edge lists rather than prescribing those four edges.

In the exceptional case, the actual masks of the three (or four) matching templates are exactly the closed neighborhood N[v]. They form a clique: at center 0, the six-vertex set {1,2,3,5,8,11} induces the five-edge tree with edges 1–2, 1–5, 1–8, 1–11, 2–3, and meets N[0] only in 1. Any nonadjacent pair of these attachments would attach at 1 as two leaves and induce a forbidden eight-tree; rotate for other centers. Thread the clique along any one of its star edges, and, if one attachment remains, choose a distinct edge from its list (which has at least five edges by the previous theorem). Every one or two chosen distinct edges extend to a Hamilton cycle of H by the prior three-edge certificate. Splice the at most six complete-to-H paths into distinct remaining edges of the core cycle. The resulting cycle contains every vertex of G once.

**Scope and verification.** This advances the bound from three to four incomplete attachments in this particular core branch, with unbounded total graph order. It does not settle [WOW II #199](https://www.uhd.edu/documents/academics/sciences/ind-radius-hamiltonian-pathsdec.pdf#page=29). The JavaScript pass found 907,254 triple unions in 2.145 seconds after setup. The separately implemented C++17 replay below regenerated each mask and tested the same statement in 0.326 seconds including enumeration; these are observations, not matched performance claims. Proof preparation is unmetered. No external acceptance, award, or novelty over published work is asserted.

Extract and run the C++ block with `g++ -O3 -std=c++17 verify.cpp -o verify && ./verify` (assertions enabled).

```cpp
#include <algorithm>
#include <array>
#include <cassert>
#include <chrono>
#include <cstdint>
#include <cstdio>
#include <utility>
#include <vector>
using namespace std;
constexpr int N=14,W=35,F=(1<<N)-1,L=1<<N;
constexpr uint64_t ALL=(1ULL<<W)-1;
int ad[N],p[N],eid[N][N],cyc=0;
uint64_t ex[W][W][W];
using ll=uint64_t;
template<class F> void bits(ll m,F cb){while(m){int i=__builtin_ctzll(m);m^=1ULL<<i;cb(i);}}
int size(ll a){return __builtin_popcountll(a);}
void dfs(int i,int m,int v){
 if(i<14){bits(ad[v]&~m,[&](int u){p[i]=u;dfs(i+1,m|1<<u,u);});return;}
 if(!(ad[v]&1)||p[1]>=v)return;
 ++cyc;ll E=0;for(int j=0;j<N;j++)E|=1ULL<<eid[p[j]][p[(j+1)%N]];
 bits(E,[&](int a){ll Q=E&~((1ULL<<(a+1))-1);bits(Q,[&](int b){bits(Q&~((1ULL<<(b+1))-1),[&](int c){ex[a][b][c]|=E^((1ULL<<a)|(1ULL<<b)|(1ULL<<c));});});});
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
  bool all=true;if(type[m]==1)for(int x=(m-1)&m;x;x=(x-1)&m)if(type[x]==1){all=false;break;}
  if(!all)continue;
  if(orbit(m)==m)rep.push_back(b.size());
  b.push_back(m);ll r=0;vector<int> cs;
  for(int i=0;i<W;i++)if((m>>ed[i].first&1)&&(m>>ed[i].second&1)){cs.push_back(i);r|=1ULL<<i;}
  assert(cs.size()>=5);assert((cs.size()==5)==(type[m]==2));
  masks.push_back(r);choices.push_back(cs);
 }
 printf("survive %d stars %d templates %zu reps %zu seconds %.4f\n",good,star,b.size(),rep.size(),sec());
 auto can=[&](int a,int x,int y){ll r=0;
  for(int i:choices[a])for(int j:choices[x])if(i!=j)for(int k:choices[y])if(i!=k&&j!=k){
   int l=min({i,j,k}),h=max({i,j,k});r|=ex[l][i+j+k-l-h][h];if(r==ALL)return r;}
  return r;};
 int scans=0,marked=0,nocycle=0;
 for(int a:rep)for(int x=0;x<(int)b.size();x++)for(int y=x;y<(int)b.size();y++){
  ++scans;ll r=can(a,x,y);if(r==ALL)continue;++marked;
  for(int z=y;z<(int)b.size();z++)if(!(r&masks[z])){
   ++nocycle;array<int,4> ls={a,x,y,z};bool star3=false;
   for(int i:ls)if(type[b[i]]==2&&count(ls.begin(),ls.end(),i)>=3)star3=true;
   assert(star3);
  }
 }
 assert(scans==907254 && marked==568);
 printf("scans %d exceptional prefixes %d records including symmetry %d seconds %.4f\n",scans,marked,nocycle,sec());
}
```
