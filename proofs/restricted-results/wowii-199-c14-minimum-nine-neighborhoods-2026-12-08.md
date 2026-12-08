# WOW II #199: an unbounded attachment theorem with nine core neighbors
Founding research direction: BUGZ. AI-assisted proof and exact replay. Recorded 2026-12-08T17:31:58Z.

## Restricted theorem

Let G be a finite simple 2-connected graph with no induced eight-vertex tree, containing an induced H=C14(1,4,7). Suppose that every exterior vertex with a nonempty proper neighborhood in H has at least nine neighbors in H. Then G has a Hamilton cycle. There is no bound on the number of distinct attachment types, multiplicity, or exterior order. This lowers the [previous dense threshold of ten](https://github.com/onethewar/sluts/blob/0bf59859e2ec20ab5a4cf5f249f67aef7d9b0bc7/proofs/restricted-results/wowii-199-c14-unbounded-dense-neighborhoods-2026-12-08.md) by one; the [original #199](https://www.uhd.edu/documents/academics/sciences/ind-radius-hamiltonian-pathsdec.pdf#page=29) remains open.

## 1. Joint path cover and constraints
By the [previous outer-layer result](https://github.com/onethewar/sluts/blob/000ce1bbdf7f7e663b0b4ca66a8df444878619de/proofs/restricted-results/wowii-199-c14-outer-layer-structure-2026-12-07.md), the second layer is a disjoint union of cliques, each with a disjoint set of first-layer neighbors complete to both that clique and H; each set has size at least two by connectivity. There is no third layer. For each clique take a path through the clique between two such neighbors. Add all still unused first-layer vertices as singleton paths. Every endpoint now has at least nine neighbors in H. Repeatedly join any two distinct paths at adjacent endpoints. The final collection is vertex-disjoint and all endpoints of different paths are nonadjacent. In particular a single chosen endpoint from each path is independent. The induced-eight-star restriction gives at most six selected endpoints adjacent to any one H vertex, so with nine incidences per selected endpoint there are at most floor(84/9)=9 paths in all, including those traversing the second layer. There is no reserved-edge cost for a separate complete cover.

For each endpoint mask A, a seven-vertex induced core forest whose components are all hit exactly once by A would give a forbidden tree upon adding the endpoint. Thus exclude each such mask. The code finds 1,639 masks of size at least nine, including the full mask, using all 210 such forests (counting forests as core subsets). For each induced H-tree T of size t≤6, a path is said to hit this test if at least one of its endpoint masks meets T exactly once. No more than 7−t paths can hit this test: choose a qualifying endpoint per distinct path and attach its unique edge to T. The chosen endpoints are independent so this is an induced tree, and if necessary trim leaves down to size eight. The check enumerates all 1,827 core trees of orders one through six. A singleton path repeats its mask in the endpoint pair.

## 2. Exact Hall certificate
Use the natural cyclic order of H. A path accepts a cycle edge if the edge endpoints fit both path masks in either orientation. For any failed Hall test, a collection of paths would have an eligible edge union S of size at most eight, and more than |S| paths. Take exactly |S|+1 of those paths. Their allowed type pairs all have eligible edge sets contained in S and their counts satisfy every tree cap. Conversely only nonexistence of these relaxed packs is needed, not that a pack would be realized by a graph.

For each edge pool S of size at most eight, collect every unordered mask pair whose eligible edges are contained in S, including repeated masks. It suffices to check the 536 canonical pools under rotations and reflections of the natural cycle, symmetries of the core preserving the entire test. If one retained type hits a subset of the core-tree tests of another type in the same pool, one can omit the latter from the search: a pack using it maps to a pack using the weaker type instead. There are no upper limits on multiplicities except the tree constraints; no restrictions are added by this substitution. Exhaustively try ordered multiset choices (with repetition) of |S|+1 retained types while decrementing every hit capacity; forbid any choice hitting a saturated constraint. The optional common-constraint prune is exact: if every remaining type hits the same constraint of residual cap below the number still needed, the branch cannot finish.

Two exact implementations agree: 536/536 pools pass, 382 nonempty, 21,935 trapped type placements, 6,036 retained minima, and zero relaxed packs. The second code computes induced forests by union-find rather than flood fill, derives eligible edges by cyclic shifts instead of literal endpoints, computes minima with incremental dominance rather than sorting, and uses capacity-bit planes instead of integer decrement arrays. The finite check is an essential part of this restricted theorem, not a sampling approximation or an external audit. By Hall match all paths to distinct edges; splice each. This is the required Hamilton cycle.

## 3. Falsifier of the current relaxation at threshold eight
Do not infer the theorem at threshold eight. There, the first known packed obstruction is edge pool 263, with mask pairs (5295,5295), (5463,5463), (10926,10926), (11094,11094), (510,15879). Five paths share only four available edges under the relaxation, even after all current core-tree caps. But these five types cannot coexist in the actual graph: number the four equal-mask representatives 14,15,16,17, and the last pair representatives 18,19 in the displayed order. The subset {0,3,4,6,12,16,17,19} induces an eight-tree on the core plus three independent endpoints from different paths. This is a direct certificate, independently checked below (insensitive to 18–19 adjacency), not a counterexample to Hamiltonicity or to the nine-neighbor theorem. The core part of this eight-tree is disconnected, explaining why the tree-only caps missed it. Next: add disconnected-forest connector constraints selectively to the unresolved eight-neighbor stratum.

## Replay
C++17 compiler, no external data or libraries. Extract the two blocks below as pack.cpp and contrast.cpp. Run g++ -O3 -std=c++17 pack.cpp -o pack && ./pack 9 and g++ -O3 -std=c++17 contrast.cpp -o contrast && ./contrast. Actual audit times 4.23 s and 0.38 s (builds 1.22 s and 0.68 s). Planning and reading unmetered; no priority, referee acceptance or prize claim.

### Primary checker
```cpp
#include <algorithm>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <numeric>
#include <vector>
using namespace std;
constexpr int n=14,F=(1<<n)-1;
int bit(int x){return __builtin_popcount((unsigned)x);}
int nb[n];
vector<int> comps(int s){
 vector<int> out;
 while(s){int p=s&-s,v=p;s^=p;while(p){int x=__builtin_ctz((unsigned)p);p^=1<<x;int q=nb[x]&s;s^=q;p|=q;v|=q;}out.push_back(v);}
 return out;
}
struct Type{int a,b; vector<int> hits;};
uint64_t calls=0;
int mt[3]={}, cut[9]={};
bool dfs(const vector<vector<int>>& hits,const vector<int>& live,vector<int>&rem,int need,vector<int>&w){
 calls++;
 if(!need)return true;
 int hc=hits[0].size();(void)hc;
 if(live.empty())return false;
 for(int tree=0;tree<(int)rem.size();tree++){
  if(rem[tree]>=need)continue;
  bool all=true;
  for(int k:live)if(!binary_search(hits[k].begin(),hits[k].end(),tree)){all=false;break;}
  if(all)return false;
 }
 for(int i=0;i<(int)live.size();i++){
  int k=live[i];
  for(int t:hits[k])--rem[t];
  bool ok=true;for(int t:hits[k])ok&=rem[t]>=0;
  if(ok){
   vector<int> next;
   for(int j=i;j<(int)live.size();j++){
     bool pass=true;for(int t:hits[live[j]])if(rem[t]==0){pass=false;break;}
     if(pass)next.push_back(live[j]);
   }
   w.push_back(k);
   if(dfs(hits,next,rem,need-1,w))return true;
   w.pop_back();
  }
  for(int t:hits[k])++rem[t];
 }
 return false;
}
int elig(int a,int b){int e=0;for(int i=0;i<n;i++){int x=1<<i,y=1<<((i+1)%n);if(((a&x)&&(b&y))||((a&y)&&(b&x)))e|=x;}return e;}
int canonical(int s){
 int best=s;
 for(int j=0;j<n;j++)for(int di:{1,-1}){
  int u=0;for(int i=0;i<n;i++)if(s>>i&1)u|=1<<((n+j+di*i)%n);
  best=min(best,u);
 }
 return best;
}
int main(int argc,char**argv){
 int minsize=argc>1?stoi(argv[1]):9;
 for(int i=0;i<n;i++)for(int d:{1,4,7,10,13})nb[i]|=1<<((i+d)%n);
 vector<int>T,cap;vector<vector<int>> forests;
 for(int s=1;s<=F;s++){
  int q=bit(s);if(q>7)continue;
  const auto C=comps(s);int deg=0;
  for(int i=0;i<n;i++)if(s>>i&1)deg+=bit(nb[i]&s);
  if(deg!=2*(q-(int)C.size()))continue;
  if(q==7)forests.push_back(C);
  else if(C.size()==1){T.push_back(s);cap.push_back(7-q);}
 }
 vector<int>M;
 for(int s=1;s<=F;s++)if(bit(s)>=minsize){
  bool good=true;
  for(const auto&C:forests){bool bad=true;for(int v:C)if(bit(s&v)!=1){bad=false;break;}if(bad){good=false;break;}}
  if(good)M.push_back(s);
 }
 vector<Type> buckets[F+1];
 unsigned same=0,diff=0;
 const int totalMax=84/minsize;
 for(int a:M)for(int b:M){
  if(b<a)continue;int e=elig(a,b);
  if(bit(e)>=totalMax)continue;
  vector<int> h;
  for(int j=0;j<(int)T.size();j++)if(bit(a&T[j])==1||bit(b&T[j])==1)h.push_back(j);
  buckets[e].push_back({a,b,move(h)});
  (a==b?same:diff)++;
 }
 int pools=0,occupied=0,maxlive=0,fail=0;
 long long candidates=0,dom=0;
 for(int S=0;S<=F;S++){
  int need=bit(S)+1;
  if(need>totalMax||canonical(S)!=S)continue;
  ++pools;
  vector<const Type*> types;
  for(int sub=S;;sub=(sub-1)&S){
   for(const auto&t:buckets[sub])types.push_back(&t);
   if(!sub)break;
  }
  if(types.empty())continue;
  ++occupied;candidates+=types.size();
  sort(types.begin(),types.end(),[](auto a,auto b){if(a->hits.size()!=b->hits.size())return a->hits.size()<b->hits.size();return a->hits<b->hits;});
  vector<vector<int>> h;vector<const Type*> who;
  for(const auto*t:types){
   bool redundant=false;
   for(const auto&f:h)if(includes(t->hits.begin(),t->hits.end(),f.begin(),f.end())){redundant=true;break;}
   if(!redundant){h.push_back(t->hits);who.push_back(t);}else dom++;
  }
  maxlive=max(maxlive,(int)h.size());
  vector<int> live(h.size()),w,supply=cap;
  iota(live.begin(),live.end(),0);
  if(dfs(h,live,supply,need,w)){
   ++fail;cout<<"MISS pool "<<S<<": ";for(int k:w)cout<<who[k]->a<<","<<who[k]->b<<" ";cout<<"\n";
   if(fail==20)break;
  }
 }
 cout<<"minsize "<<minsize<<" masks "<<M.size()<<" forests "<<forests.size()<<" trees "<<T.size()<<" short same "<<same<<" mixed "<<diff
 <<" pools "<<pools<<" occupied "<<occupied<<" candidate placements "<<candidates<<" dominated "<<dom<<" maxlive "<<maxlive<<" calls "<<calls<<" fails "<<fail<<"\n";
 return fail!=0;
}
```

### Independent implementation
```cpp
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <iostream>
#include <vector>
using namespace std;
using U=uint64_t;
const int N=14,F=(1<<N)-1,W=29;
using Bits=array<U,W>;
struct Rec{int a,b;Bits h;};
vector<int> forest[8];
int size(int x){return __builtin_popcount((unsigned)x);}
int cyc(int x){return (x>>1)|((x&1)<<13);}
int norm(int x){
 int y=0;for(int j=0;j<N;j++)if(x>>j&1)y|=1<<(13-j);
 int z=x;for(int j=0;j<N;j++){z=min(z,min(y,x));x=cyc(x);y=cyc(y);}return z;
}
bool sub(const Bits&a,const Bits&b){for(int i=0;i<W;i++)if(a[i]&~b[i])return false;return true;}
bool disj(const Bits&a,const Bits&b){for(int i=0;i<W;i++)if(a[i]&b[i])return false;return true;}
int p[14];
int root(int i){while(p[i]!=i)i=p[i];return i;}
uint64_t calls=0;
bool seek(int need,const vector<Bits>&h,vector<int>&list,const array<Bits,7>&r){
 ++calls;
 if(!need)return true;
 if(list.empty())return false;
 Bits common=h[list[0]];
 for(int j:list)for(int b=0;b<W;b++)common[b]&=h[j][b];
 for(int k=0;k<need&&k<7;k++)if(!disj(common,r[k]))return false;
 for(int at=0;at<(int)list.size();at++){
  const Bits&x=h[list[at]];
  assert(disj(x,r[0]));
  array<Bits,7> next;
  for(int i=0;i<W;i++)for(int k=0;k<=6;k++)next[k][i]=(r[k][i]&~x[i])|(k==6?0:r[k+1][i]&x[i]);
  vector<int>L;for(int j=at;j<(int)list.size();j++)if(disj(h[list[j]],next[0]))L.push_back(list[j]);
  if(seek(need-1,h,L,next))return true;
 }
 return false;
}
int main(){
 vector<array<int,N>> bad;vector<int> trees,cap;
 for(int s=1;s<=F;s++){
  int k=size(s);if(k>7)continue;
  for(int i=0;i<N;i++)p[i]=i;bool cycle=false;
  for(int i=0;i<N;i++)if(s>>i&1)for(int j=i+1;j<N;j++)if(s>>j&1){
   int d=j-i;if(d!=1&&d!=4&&d!=7&&d!=10&&d!=13)continue;
   int a=root(i),b=root(j);
   if(a==b)cycle=true;else p[a]=b;
  }
  if(cycle)continue;
  array<int,N> C{};for(int i=0;i<N;i++)if(s>>i&1)C[root(i)]|=1<<i;
  if(k==7)bad.push_back(C);
  else if(find(C.begin(),C.end(),s)!=C.end()){trees.push_back(s);cap.push_back(7-k);}
 }
 assert(trees.size()==1827&&bad.size()==210&&(int)trees.size()<=W*64);
 vector<int>M;vector<Bits> V;
 for(int a=1;a<=F;a++)if(size(a)>=9){
  bool valid=true;
  for(const auto&C:bad){int found=0;
   for(int x:C)if(x&&size(x&a)!=1){found=1;break;}
   if(!found){valid=false;break;}
  }
  if(!valid)continue;
  M.push_back(a);Bits z{};for(int t=0;t<(int)trees.size();t++)if(size(a&trees[t])==1)z[t>>6]|=1ULL<<(t&63);
  V.push_back(z);
 }
 vector<Bits> byE[F+1];
 int count=0;
 for(int i=0;i<(int)M.size();i++)for(int j=0;j<=i;j++){
  int e=(M[i]&cyc(M[j]))|(M[j]&cyc(M[i]));
  if(size(e)>8)continue;
  Bits h;for(int k=0;k<W;k++)h[k]=V[i][k]|V[j][k];byE[e].push_back(h);count++;
 }
 array<Bits,7> rem{};for(int i=0;i<(int)trees.size();i++)rem[cap[i]][i>>6]|=1ULL<<(i&63);
 int orbit=0,weighted=0,nonempty=0,places=0,kept=0;
 for(int s=0;s<=F;s++)if(size(s)<=8&&norm(s)==s){
  orbit++;
  vector<Bits> h;
  for(int z=s;;z=(z-1)&s){
   for(const Bits&b:byE[z]){
    places++;
    bool found=false;
    for(const Bits&d:h)if(sub(d,b)){found=true;break;}
    if(!found){h.erase(remove_if(h.begin(),h.end(),[&b](const Bits&d){return sub(b,d);}),h.end());h.push_back(b);}
   }
   if(!z)break;
  }
  if(h.empty())continue;nonempty++;kept+=h.size();
  vector<int>L;for(int i=0;i<(int)h.size();i++)L.push_back(i);
  if(seek(size(s)+1,h,L,rem)){cerr<<"FAILED pool "<<s<<"\n";return 1;}
 }
 assert(M.size()==1639&&orbit==536&&nonempty==382&&places==21935&&kept==6036&&count==96887);
 cout<<"independent replay masks "<<M.size()<<" short endpoint types "<<count<<" orbit pools "<<orbit<<" nonempty "<<nonempty<<" placements "<<places<<" retained "<<kept<<" calls "<<calls<<"\n";
}
```

### Threshold-eight obstruction replay (Python 3)
```python
from itertools import combinations
m=[5295,5463,10926,11094,510,15879]
for mixededge in (False,True):
 a=[set() for _ in range(20)]
 def edge(i,j):a[i].add(j);a[j].add(i)
 for i in range(14):
  for j in range(i+1,14):
   if (j-i)%14 in (1,4,7,10,13):edge(i,j)
 for k,s in enumerate(m,14):
  for i in range(14):
   if s>>i&1:edge(k,i)
 if mixededge:edge(18,19)
 total=0
 for V in combinations(range(20),8):
  S=set(V)
  if sum(len(a[x]&S) for x in V)!=14:continue
  seen={V[0]};todo=[V[0]]
  for i in todo:
   for j in (a[i]&S)-seen:seen.add(j);todo.append(j)
  if len(seen)==8:
   total+=1
   if total==1:print(mixededge,V)
 print('count',mixededge,total)
```
