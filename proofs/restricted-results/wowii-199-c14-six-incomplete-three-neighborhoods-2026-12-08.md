# Six incomplete attachments with up to three core neighborhoods in the C14 branch of WOW II 199

Founding research direction: BUGZ. AI-assisted proof development and exact replay. UTC 2026-12-08T02:32:09Z.

**Restricted theorem.** Let G be a finite simple 2-connected graph with no induced tree on eight vertices, and let H=C14(1,4,7) be an induced subgraph, with edges at differences ±1, ±4, 7 modulo 14. Suppose exactly six vertices outside H have a nonempty proper neighborhood in H, and these six vertices have at most three distinct actual neighborhoods in H. Then G has a Hamilton cycle, with no bound on the order of G.

The [previous restricted result](https://github.com/onethewar/sluts/blob/ce7b5abde98d7c30e5f267c758ac38cc9be80031/proofs/restricted-results/wowii-199-c14-six-incomplete-two-neighborhoods-2026-12-08.md) handles at most two distinct actual neighborhoods; [at most five incomplete attachments](https://github.com/onethewar/sluts/blob/ecf33982b3e9bd4da68f7b32f71ac6aee6b3037d/proofs/restricted-results/wowii-199-c14-hamilton-cycle-five-incomplete-2026-12-08.md) requires no bound on that number. The [original WOW II problem](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/files/wowiiaii.pdf#page=118) asks for a Hamilton path when the maximum induced-tree order minus two is at most the vertex connectivity. This theorem covers only the indicated C14 branch, in particular its connectivity-five instances.

## From the graph to the certificate

It suffices to handle exactly three distinct actual masks A,B,C. A mask encodes the core neighborhood in bits 0,…,13. The [outer-layer structure result](https://github.com/onethewar/sluts/blob/000ce1bbdf7f7e663b0b4ca66a8df444878619de/proofs/restricted-results/wowii-199-c14-outer-layer-structure-2026-12-07.md) and its path threading reduction in the five-attachment proof yield at most six vertex-disjoint paths covering every other vertex outside H. Their endpoints are complete to H. To recall the count: thread each second-layer clique between two distinct ports, available by 2-connectivity, and take unused complete-to-H vertices as singleton paths. Merge paths along adjacent endpoints until none can merge. Seven remaining paths would give seven pairwise nonadjacent endpoints all adjacent to the same core vertex, an induced eight-star. There is no third layer.

A mask is admissible for the certificate if it is nonempty and misses the following rejection test: some seven core vertices induce a forest with exactly one vertex in the mask per component. Such a forest with the corresponding attachment would induce an eight-tree. There are 1,970 admissible masks (allowing the full core only as a harmless superdomain). Call a mask *threadable* if some six core vertices induce a tree meeting its mask in exactly one vertex. Two nonadjacent attachments with that exact mask would append two leaves to the tree, forbidden; thus all attachments with the same threadable actual mask form a clique. Replace every repeated threadable group by one clique path with both ends having that same core mask. Do not assume that the absence of a threading certificate proves nonadjacency.

After threading, a group with effective size one (a singleton or one path) uses one of the following 317 lower masks S: the 14 exact closed core neighborhoods, plus the 303 inclusion-minimal admissible masks among those not exact closed neighborhoods. An actual closed neighborhood always uses its own mask, while any other actual single mask contains a lower mask of the second kind. A group still of size at least two has a nonthreadable actual mask and uses a contained inclusion-minimal admissible **nonthreadable** lower mask, from a set T of 448. We do not infer any clique property from containment. Lower masks in different groups can coincide, but two S groups cannot have the same exact closed-neighborhood lower mask because then their actual neighborhoods would coincide.

Reorder the effective counts in descending order. The only possible positive triples are
(4,1,1), (3,2,1), (2,2,2), (3,1,1), (2,2,1), (2,1,1), (1,1,1).
Normalize the first lower mask by a core rotation or reflection (18 or 24 representatives depending on whether it comes from S or T). For equal last two effective counts sort their lower masks. Overcover with all remaining allowed lower-mask triples; no lower-mask distinctness is assumed except the exact-closed-neighborhood rule.

## Exact matching and one repair cycle

For a lower mask M, its eligible core edges are those having both endpoints in M. On each core Hamilton cycle, reserve distinct eligible edges for each effective attachment or path. Hall's condition is precisely the seven union bounds over the three group types: the cycle must supply at least the sum of the requested counts for each nonempty subset of types. This is sufficient for subcollections of individual lists because all lists within a type are identical. Splice every singleton or clique path on its assigned edge to obtain a cycle visiting the six attachments. Even when all six are spliced separately, at least eight core edges remain; place the at most six complete-port paths along distinct remaining edges.

The exact certificate checks all 13,765,286 normalized conditions. Matching covers all but the following eight, all with effective count six and thus no clique expansion needed. Entries are (first mask, second mask, third mask; effective sizes):

    2367 2343 2361 ; 4 1 1
    2367 2343 2367 ; 4 1 1
    2367 2361 2367 ; 4 1 1
    2367 2367 2367 ; 4 1 1
    2367 2367 2343 ; 3 2 1
    2367 2367 2361 ; 3 2 1
    2367 2367 2367 ; 3 2 1
    2367 2367 2367 ; 2 2 2

Number the six attachments consecutively 14 through 19 in group order. All eight cases admit the **same cycle**, already found in the two-neighborhood proof:

    0 1 14 2 12 13 9 10 6 7 3 15 4 16 5 17 8 18 11 19 0

The twelve attachment edges are valid in each of the eight lower-mask triples; no edge between attachments is required. The eight remaining edges are core edges, available for the at-most-six complete-port paths. The certificate is monotone under replacing a lower mask by its actual superset. This finishes the proof.

## Reproduction and limits

Save the next two blocks as three.cpp and audit.cpp, respectively, with assertions enabled.

    g++ -O3 -std=c++17 three.cpp -o three && ./three > three.txt
    g++ -O3 -std=c++17 audit.cpp -o audit && ./audit < three.txt

The first program generates the core cycles and uses Hall's seven inequalities. The second constructs forbidden masks by reverse generation from core forests, tests the lower sets by submask enumeration, checks each provided core cycle for simplicity and spanning, and verifies representatives through augmenting-path matching rather than the inequalities. It checks the common explicit cycle whenever the provided core cycles give no matching; no assumption of cycle-list completeness is needed for coverage. Exact replay covers 13,765,286/13,765,286 normalized conditions, not unique graphs or universal conjecture progress. The 14,003,014 cycle trials and 172,738,709 matching-edge visits cost 0.276 s and 0.665 s final wall, respectively, on the recorded host. Earlier exploratory variants and build times are retained in the private replay; theorem reasoning, source retrieval and packaging are not separately timed. No implication of an external review or prize. Next: at least four distinct actual neighborhoods.

### three.cpp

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
 long long cases=0,trials=0,failed=0;
 auto check=[&](int a,int b0,int c,int x,int y,int z){
  if ((a==b0&&type[b[a]]==2)||(a==c&&type[b[a]]==2)||(b0==c&&type[b[b0]]==2))return;
  ++cases;
  ll A=masks[a],B=masks[b0],C=masks[c],AB=A|B,AC=A|C,BC=B|C,ABC=A|B|C;
  for(ll h:cycles){
   ++trials;
   if(size(A&h)>=x&&size(B&h)>=y&&size(C&h)>=z&&size(AB&h)>=x+y&&size(AC&h)>=x+z&&size(BC&h)>=y+z&&size(ABC&h)>=x+y+z)return;
  }
  ++failed;printf("BAD %d %d %d %d %d %d\n",b[a],b[b0],b[c],x,y,z);
 };
 for(int a:U)for(int b0:S)for(int c:S)if(b0<=c)check(a,b0,c,4,1,1);
 for(int a:U)for(int b0:T)for(int c:S)check(a,b0,c,3,2,1);
 for(int a:U)for(int b0:T)for(int c:T)if(b0<=c)check(a,b0,c,2,2,2);
 for(int a:U)for(int b0:S)for(int c:S)if(b0<=c)check(a,b0,c,3,1,1);
 for(int a:U)for(int b0:T)for(int c:S)check(a,b0,c,2,2,1);
 for(int a:U)for(int b0:S)for(int c:S)if(b0<=c)check(a,b0,c,2,1,1);
 for(int a:R)for(int b0:S)for(int c:S)if(b0<=c)check(a,b0,c,1,1,1);
 fprintf(stderr,"rows %lld trials %lld failed %lld seconds %.4f\n",cases,trials,failed,sec());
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
 set<array<int,6>> residual;
 long long rows=0,trial=0,add=0;
 auto classify=[&](int a,int b,int c,int x,int y,int z){
  if((a==b&&star.count(a))||(a==c&&star.count(a))||(b==c&&star.count(b)))return;
  ++rows;
  array<U,6> mask{};for(int i=0;i<x+y+z;i++)mask[i]=M[i<x?a:i<x+y?b:c];
  bool found=false;
  for(U e:C){
   ++trial;int own[35];fill(begin(own),end(own),-1);
   auto augment=[&](auto&&f,int v,U&seen)->bool{
    U t=mask[v]&e&~seen;
    while((t&=~seen)){int j=low(t);t&=t-1;seen|=1ULL<<j;++add;
     if(own[j]<0||f(f,own[j],seen)){own[j]=v;return true;}
    }return false;
   };
   bool ok=true;for(int i=0;i<x+y+z;i++){U seen=0;if(!augment(augment,i,seen)){ok=false;break;}}
   if(ok){found=true;break;}
  }
  if(!found)residual.insert({a,b,c,x,y,z});
 };
 const vector<array<int,3>> shapes={{4,1,1},{3,2,1},{2,2,2},{3,1,1},{2,2,1},{2,1,1},{1,1,1}};
 for(auto [x,y,z]:shapes){
  long long before=rows;
  for(int a:x>1?TR:SR)for(int b:y>1?T:S)for(int c:z>1?T:S)if(y!=z||b<=c)classify(a,b,c,x,y,z);
  printf("shape %d,%d,%d rows %lld\n",x,y,z,rows-before);
 }
 const array<int,20> P={0,1,14,2,12,13,9,10,6,7,3,15,4,16,5,17,8,18,11,19};
 const set<array<int,6>> expected={
  {2367,2343,2361,4,1,1},{2367,2343,2367,4,1,1},{2367,2361,2367,4,1,1},{2367,2367,2367,4,1,1},
  {2367,2367,2343,3,2,1},{2367,2367,2361,3,2,1},{2367,2367,2367,3,2,1},{2367,2367,2367,2,2,2}
 };
 assert(residual==expected&&rows==13765286);
 for(auto [a,b,c,x,y,z]:expected){
  assert(x+y+z==6);int used=0,core=0;
  for(int i=0;i<20;i++){
   int u=P[i],v=P[(i+1)%20];assert(0<=u&&u<20&&!(used>>u&1));used|=1<<u;
   if(u>v)swap(u,v);
   if(v<14){assert(m[u]>>v&1);++core;}
   else{assert(u<14);int val=v<14+x?a:v<14+x+y?b:c;assert(val>>u&1);}
  }assert(used==(1<<20)-1&&core==8);
 }
 printf("forests7 %d trees6 %zu cycles %zu rows %lld trials %lld augment_edges %lld repaired %zu\n",forest7,T6.size(),C.size(),rows,trial,add,expected.size());
}

```
