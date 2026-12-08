# WOW II #199: the entire two-neighborhood branch around the C14 core
Founding research direction: BUGZ. AI-assisted proof and exact replay. Recorded 2026-12-08T11:03:02Z (system clock, not notarized).

**Restricted theorem.** Let G be a finite simple 2-connected graph containing an induced H=C14(1,4,7) and no induced eight-vertex tree. If there are at most two distinct nonempty proper neighborhoods in H among vertices of G−H, then G has a Hamilton cycle. Neither the number of vertices nor the number of incomplete attachments is bounded. The [published Graffiti.pc #199 statement, p.29](https://www.uhd.edu/documents/academics/sciences/ind-radius-hamiltonian-pathsdec.pdf#page=29) instead asks for a Hamilton path in every finite connected graph with t(G)−2≤κ(G), where t is maximum induced tree order. This proof is restricted to the stated core and neighborhood regime. See [UHD's catalogue](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html). No priority, external referee acceptance or prize is claimed.

## Proof
The at-most-one neighborhood case follows from the [common-neighborhood theorem](https://github.com/onethewar/sluts/blob/30d2b273c6ad3cd7ebc98acdc28019b1e6091ff3/proofs/restricted-results/wowii-199-c14-arbitrary-common-neighborhood-2026-12-08.md). Suppose the two actual neighborhoods are A and B. Each is admissible: if an induced forest on seven core vertices has exactly one neighbor of an attachment in each connected component, adjoining the attachment yields an induced eight-tree. Conversely admissibility is precisely absence of such a tree when testing one new attachment against the core. It is only a necessary condition on neighborhoods in the actual graph; admissibility does not imply that a whole configuration exists.

Cover the incomplete attachments by paths within their induced subgraph. Start from singletons, and merge any two paths with adjacent endpoints until no merge is possible. Endpoints on distinct resulting paths are pairwise nonadjacent. Let a, b, c denote the counts of path types AA, AB, BB, including a singleton in its same-type class. Let t_A and t_B be the largest orders of an induced core tree meeting A and B, respectively, in exactly one vertex. Let t_AB be the largest order of an induced core tree meeting each of A and B exactly once, possibly at the same vertex. It exists: if they intersect use a singleton in their intersection; if disjoint use a shortest path between the two sets. These orders are each at most six: a larger induced tree meeting one neighborhood once can be pruned to a seven-tree while keeping that neighbor.

Choose one A endpoint on every path admitting one. These representatives are independent, so grafting them onto the maximizing t_A-tree as leaves gives a larger induced tree. The same applies to B. Finally choose any one endpoint on each path and graft them onto a maximizing t_AB-tree; even if the two unique attachment vertices differ, each selected vertex is a leaf, and no pair of leaves is adjacent. We obtain simultaneously:
```
a+b ≤ 7−t_A;   b+c ≤ 7−t_B;   a+b+c ≤ 7−t_AB ≤ 6.
```
An induced tree of order at least eight would contain an induced eight-tree by leaf deletion. The possibility t_AB=1 is crucial: representatives can all attach to the same common core vertex, regardless of how A and B differ elsewhere.

Fix one core Hamilton cycle:
```
0,1,2,3,4,5,6,7,8,9,13,12,11,10,0.
```
An edge can accept type AA if its endpoints are both in A, type BB if both in B, and type AB if one endpoint can be assigned A and the other B in either orientation. The certificate below constructs the admissible masks and exact orders, and matches all 21,184,069 nonzero feasible demand triples across all 1,937,496 unordered distinct mask pairs to distinct edges of this fixed cycle. It uses augmenting paths on the individual paths; the separate primary checker uses all seven Hall inequalities for unions of the three types. Treat each copy of a type as an individual left vertex. The seven inequalities suffice, since for any chosen subset of copies one can add every remaining copy of a type already selected without increasing the union of its choices. Thus splice all the paths in distinct edges with endpoints oriented as needed, retaining at least eight core edges.

The other attachments use the [outer-layer theorem](https://github.com/onethewar/sluts/blob/000ce1bbdf7f7e663b0b4ca66a8df444878619de/proofs/restricted-results/wowii-199-c14-outer-layer-structure-2026-12-07.md). The second layer is a union of cliques with mutually disjoint port sets among vertices complete to H; 2-connectivity gives at least two ports per clique. Cover each clique through two such ports, include any remaining full ports as singletons, and merge along adjacent endpoints until none remain. There are at most six paths, as seven independent full endpoints together with any core vertex induce an eight-star. Splicing these into the retained core edges closes the claimed Hamilton cycle.

## Verification and residual
Before: unbounded attachments with one actual neighborhood; prior exactly-six attachment branch with any masks. After: unbounded attachments with two actual neighborhoods. The exact mask-pair denominator is binom(1969,2). The path counts 1…6 cover 5,812,488; 7,098,127; 5,157,887; 2,440,928; 660,156; and 14,483 cases respectively. These are abstract demands, not counts of realized graphs. Ordered relabeling of A and B merely swaps a and c. The augmenting-path program generates the masks independently by reverse forbidden-forest expansion and regenerates the core cycles solely as a control. It asserts zero fixed-cycle misses, so the proof does not rely on an exhaustive cycle census. Reproduction: save the C++ block below as audit.cpp, compile with g++ -O3 -std=c++17 audit.cpp -o audit, and run ./audit with assertions enabled and no other dependencies.

Baseline ablation with the same cycle but excluding one-vertex joint trees: 21,194,268 relaxed demand candidates including 616 left without enough spare slots under the scan cap of eight. Adding the justified constraint removes 10,199 impossible abstract demands and all 616 residuals; this is not a claim of counterexamples in the original graph. Full Hall checker and ablation each measured about .68 seconds; independent constructive check about 2.1 seconds. Full archived timing logs include builds and exploratory runs; neither proof development nor querying time was individually instrumented. No Lean kernel verification or independent external referee; the two programs are independent implementations. Next: three actual neighborhoods with one common core vertex, using analogous pair and triple leaf budgets; separately retain the general seven-incomplete-vertex branch.

```cpp
#include <bits/stdc++.h>
using namespace std;using U=uint64_t; constexpr int N=14,F=(1<<N)-1;
int nbit(int x){return __builtin_popcount((unsigned)x);}
int adj[N],ei[N][N],path[N];
vector<pair<int,int>> E;
vector<U> cycles;
void dfs(int p,int used){
 if(p==N){if(!(adj[path[N-1]]&1)||path[1]>path[N-1])return;
    U c=0;for(int j=0;j<N;j++)c|=1ULL<<ei[path[j]][path[(j+1)%N]];cycles.push_back(c);return;}
 for(int v=1;v<N;v++)if(!(used>>v&1)&&(adj[path[p-1]]>>v&1)){path[p]=v;dfs(p+1,used|(1<<v));}
}
vector<int> forest(int s){
 int d[N];iota(d,d+N,0);
 auto root=[&](int a){while(d[a]!=a)a=d[a];return a;};
 for(auto [u,v]:E)if((s>>u&1)&&(s>>v&1)){int a=root(u),b=root(v);if(a==b)return {};d[a]=b;}
 int c[N]={};for(int j=0;j<N;j++)if(s>>j&1)c[root(j)]|=1<<j;
 vector<int>ret;for(int x:c)if(x)ret.push_back(x);return ret;
}
int mark[F+1];
void exclude(const vector<int>&f,int k,int m,int outside){
 if(k==(int)f.size()){for(int s=outside;;s=(s-1)&outside){mark[s|m]=1;if(!s)break;}return;}
 for(int u=f[k];u;u&=u-1)exclude(f,k+1,m|(u&-u),outside);
}
bool match(const vector<U>& input,U cycle){
 int n=input.size(),owner[35];fill(owner,owner+35,-1);
 vector<U> r;for(U m:input){r.push_back(m&cycle);if(!r.back())return false;}
 function<bool(int,U&)> aug=[&](int i,U&seen){
   for(U z=r[i]&~seen;z;z&=z-1){
     U b=z&-z;if(seen&b)continue;seen|=b;int j=__builtin_ctzll(b);
     if(owner[j]<0||aug(owner[j],seen)){owner[j]=i;return true;}
   }return false;
 };
 for(int i=n-1;i>=0;i--){U s=0;if(!aug(i,s))return false;}return true;
}
int main(){
 for(int v=0;v<N;v++)for(int w=v+1;w<N;w++){int k=w-v;if(k==1||k==4||k==7||k==10||k==13){ei[v][w]=ei[w][v]=E.size();E.push_back({v,w});adj[v]|=1<<w;adj[w]|=1<<v;}}
 assert(E.size()==35);path[0]=0;dfs(1,1);
 sort(cycles.begin(),cycles.end());
 assert(cycles.size()==8697&&adjacent_find(cycles.begin(),cycles.end())==cycles.end());
 const int fixed[]={0,1,2,3,4,5,6,7,8,9,13,12,11,10};U preferred=0;
 for(int j=0;j<N;j++){int a=fixed[j],b=fixed[(j+1)%N];assert(adj[a]>>b&1);preferred|=1ULL<<ei[a][b];}
 auto c1=lower_bound(cycles.begin(),cycles.end(),preferred);assert(c1!=cycles.end()&&*c1==preferred);iter_swap(cycles.begin(),c1);
 vector<pair<int,int>> trees;for(int s=1;s<F;s++)if(nbit(s)<=7){auto t=forest(s);if(nbit(s)==7&&!t.empty())exclude(t,0,0,F^s);else if(t.size()==1)trees.push_back({s,nbit(s)});}
 vector<int>M;for(int m=1;m<F;m++)if(!mark[m])M.push_back(m);int n=M.size();assert(n==1969);
 vector<unsigned char> joint(n*n),cap(n);vector<U> edge(n);
 for(auto[t,k]:trees){
   vector<int> who;for(int i=0;i<n;i++)if(nbit(M[i]&t)==1){who.push_back(i);cap[i]=max((int)cap[i],k);}
   for(int i:who)for(int j:who)if(j>i){auto &x=joint[i*n+j];x=max((int)x,k);}
 }
 for(int i=0;i<n;i++){assert(cap[i]>=2&&cap[i]<=6);for(auto [a,b]:E)if((M[i]>>a&1)&&(M[i]>>b&1))edge[i]|=1ULL<<ei[a][b];}
 long long seen=0,calls=0,success=0,firstMiss=0,maxd=0;array<long long,7>hist={};
 for(int i=0;i<n;i++)for(int j=i+1;j<n;j++){
   int t=joint[i*n+j];assert(t>=1&&t<=6);++seen;
   U cross=0;for(auto[a,b]:E)if(((M[i]>>a&1)&&(M[j]>>b&1))||((M[i]>>b&1)&&(M[j]>>a&1)))cross|=1ULL<<ei[a][b];
   for(int b=0;b<=min(7-cap[i],7-cap[j]);b++)
   for(int a=0;a+b<=7-cap[i];a++)
   for(int c=0;c+b<=7-cap[j]&&a+b+c<=7-t;c++){
     int d=a+b+c;if(!d)continue;++hist[d];
     vector<U> masks(a,edge[i]);masks.insert(masks.end(),b,cross);masks.insert(masks.end(),c,edge[j]);
     bool ok=false;for(U cyc:cycles){++calls;if(match(masks,cyc)){ok=true;break;}if(cyc==preferred)++firstMiss;}
     assert(ok);++success;
   }
 }
 assert(seen==1937496&&success==21184069&&firstMiss==0);
 const array<long long,7> expected={0,5812488,7098127,5157887,2440928,660156,14483};assert(hist==expected);
 cout<<"Pairs "<<seen<<" matched "<<success<<" augmenting checks "<<calls<<" fixed misses "<<firstMiss<<"\n";
}
```
