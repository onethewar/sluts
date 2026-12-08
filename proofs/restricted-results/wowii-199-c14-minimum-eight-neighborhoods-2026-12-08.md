# WOW II #199: unbounded attachment types with eight core neighbors
Founding research direction: BUGZ. AI-assisted proof and exact replay. Recorded 2026-12-08T18:03:34Z.

## Restricted theorem

Let G be a finite simple 2-connected graph containing an induced copy H=C14(1,4,7), and assume G has no induced eight-vertex tree. If every exterior vertex with a nonempty proper neighborhood in H has at least eight neighbors in H, then G has a Hamilton cycle. No bound is imposed on the exterior order, the number of actual mask types, or their multiplicities. This lowers the [earlier threshold of nine](https://github.com/onethewar/sluts/blob/89decc9dda2261e687e41f31109ab3d004a24338/proofs/restricted-results/wowii-199-c14-minimum-nine-neighborhoods-2026-12-08.md). It does not settle [the original #199](https://www.uhd.edu/documents/academics/sciences/ind-radius-hamiltonian-pathsdec.pdf#page=29).

## 1. Joint cover and inherited constraints

The [outer-layer lemma](https://github.com/onethewar/sluts/blob/000ce1bbdf7f7e663b0b4ca66a8df444878619de/proofs/restricted-results/wowii-199-c14-outer-layer-structure-2026-12-07.md) gives no third layer, and each second-layer clique has its own disjoint set of first-layer neighbors complete to the clique and H, numbering at least two by 2-connectivity. Choose a path through each clique between two such neighbors, and all unused first-layer vertices as singleton paths. Repeatedly merge any distinct paths with adjacent endpoints. All final interpath endpoints are nonadjacent, and all endpoints have at least eight core neighbors. A chosen endpoint per path is independent, so the induced eight-star restriction at each core vertex gives at most floor(14·6/8)=10 paths jointly.

Each endpoint mask must avoid hitting every component exactly once in any induced seven-vertex core forest: otherwise its endpoint and that forest form an eight-tree. In addition, for a core tree T of order t≤6, at most 7−t paths can have an endpoint meeting T exactly once. Otherwise taking one qualifying endpoint per path yields an induced tree of order at least eight, which can be trimmed.

## 2. New two- and three-path constraints

Take any disconnected induced core forest F of size six or five, and respectively two or three distinct outside paths. From each of these paths select just one of its actual endpoints. Those endpoints are independent. If a selected endpoint hits two vertices in the same component of F then a cycle results and these choices do not witness a tree. Otherwise encode its incident components as a nonempty bitset. The graph induced on F and the chosen endpoints is a tree exactly when the bipartite contracted graph (component nodes on one side, selected endpoints on the other) is connected and has |components|+|endpoints|−1 edges. This is exact because contracting each component of an induced forest preserves connectivity and the difference between edges and vertices. For two endpoints, when the bitsets cover all components, this requires intersection exactly one. For three, check the sum of the three bit counts and require that at least two of their three pairwise intersections are nonempty; this makes the graph on endpoints connected, hence the bipartite graph connected as well. If any endpoint choices pass, these path types cannot coexist. These are necessary constraints even when it is not possible to reconstruct the rest of the outside graph from their masks.

These tests are precisely the missing mechanism from the nine-neighbor replay. They detect the earlier spurious pack at pool 263 using the five core vertices 0,3,4,6,12 and three endpoints from different paths. No condition on two endpoints of the same actual path is used.

## 3. Exact Hall certificate for the eight-neighbor stratum

Take the natural Hamilton cycle of H. Each outside path has as its allowed splice edges those edges fitting the two endpoint masks in either order. If Hall fails, there is a pool S of at most nine eligible edges and |S|+1 paths all of whose eligible edges lie in S. As rotations and reflections of the cycle preserve H and all checks, it suffices to test 615 representative pools of sizes 0 through 9. Include all unordered pairs of permitted endpoint masks, including repeats for singleton or same-mask paths. Use the tree caps and forbidden pairs/triples from Sections 1–2. A valid type may be repeated until some constraint forbids it.

The only type reduction is role-preserving: if a mixed type (A,B) is trapped in S and the equal type (A,A) also has all its eligible edges in S, one may replace that occurrence of (A,B) by (A,A) when testing infeasibility. This keeps one original endpoint and discards the other option. It cannot create a forbidden pair/triple or an extra hit in a connected-tree cap, since any offending choice after replacement could have used the corresponding A endpoint before. The same holds for (B,B). This argument is specific to a fixed pool, and no auxiliary representability restriction is added.

The code enumerates all nondecreasing multisets of size |S|+1 over the retained types, pruning an addition if a tree cap is exhausted or any new pair/triple is forbidden. A common-tree bound on all remaining choices is an optional safe prune. All 615/615 pools are ruled out, including all nine-edge pools, with 587 nonempty. There are 1,912 admissible masks and 471,688 short-pool endpoint types before assigning types to pools. Of 254,062 candidate placements, 205,503 reduce to a single endpoint label in that pool, leaving 48,559. No candidate full pack survives the pair/triple constraints, so the code's optional larger-forest check is never used. Match each path to a distinct edge by Hall's theorem and splice it in; this gives a Hamilton cycle.

## Reproduction and scope

The code below is the exact primary checker. Save the first block as connector.cpp, the second as forest.hpp. Run g++ -O3 -std=c++17 connector.cpp -o verify && ./verify 8. The Library replay also includes a separate direct bipartite graph connectivity implementation for the contracted two- and three-path tests, run with the same outer search. Primary audit 19.176 s wall; alternate audit 21.050 s wall; builds 1.669 and 1.220 s respectively. The two replays are not an independent outside review. The finite exhaustive step is part of the proof, not an estimate. The eight-neighbor result covers all merged cover sizes permitted by the incidence bound, not merely ≤7. The next obstruction is the seven-neighbor stratum or arbitrary mixtures with lower-size masks. No priority, prize, submission, or referee acceptance is claimed.

### connector.cpp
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
#ifndef ALT
#include "forest.hpp"
#else
#include "forest-alt.hpp"
#endif
vector<int> witness;
bool seek(int need,const vector<Rec>&h,vector<int>&list,const array<Bits,7>&r,vector<int>&path){
 ++nodes;
 if(!need){if(fullbad(path,h))return false;witness=path;return true;}
 if(list.empty())return false;
 Bits common=h[list[0]].h;
 for(int j:list)for(int b=0;b<W;b++)common[b]&=h[j].h[b];
 for(int k=0;k<need&&k<7;k++)if(!disj(common,r[k]))return false;
 for(int at=0;at<(int)list.size();at++){
  int id=list[at];const auto&x=h[id].h;
  assert(disj(x,r[0]));
  array<Bits,7> next;
  for(int i=0;i<W;i++)for(int k=0;k<=6;k++)next[k][i]=(r[k][i]&~x[i])|(k==6?0:r[k+1][i]&x[i]);
  vector<int>L;for(int j=at;j<(int)list.size();j++){
   int b=list[j];if(!disj(h[b].h,next[0])||badd(h[id],h[b]))continue;
   bool good=true;for(int a:path)if(tadd(h[id],h[b],h[a])){good=false;break;}
   if(good)L.push_back(b);
  }
  path.push_back(id);if(seek(need-1,h,L,next,path))return true;path.pop_back();
 }
 return false;
}
int main(int argc,char**argv){
 int minsize=argc>1?stoi(argv[1]):8;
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
  if(k<=6){vector<int> g;for(int v:C)if(v)g.push_back(v);if(g.size()>1)Fc[k].push_back(g);}
  if(k==7)bad.push_back(C);
  else if(find(C.begin(),C.end(),s)!=C.end()){trees.push_back(s);cap.push_back(7-k);}
 }
 assert(trees.size()==1827&&bad.size()==210&&(int)trees.size()<=W*64);
 vector<int>M;vector<Bits> V;
 for(int a=1;a<=F;a++)if(size(a)>=minsize){
  bool valid=true;
  for(const auto&C:bad){int found=0;
   for(int x:C)if(x&&size(x&a)!=1){found=1;break;}
   if(!found){valid=false;break;}
  }
  if(!valid)continue;
  M.push_back(a);Bits z{};for(int t=0;t<(int)trees.size();t++)if(size(a&trees[t])==1)z[t>>6]|=1ULL<<(t&63);
  V.push_back(z);
 }
 for(int k=1;k<=6;k++){
  for(const auto&g:Fc[k])degF[k].push_back((1<<g.size())-1);
  for(int a:M){vector<Byte> v;for(const auto&g:Fc[k]){
   int h=0;bool good=true;for(int j=0;j<(int)g.size();j++){int z=size(a&g[j]);if(z>1){good=false;break;}if(z)h|=1<<j;}
   v.push_back(good?h:0);
  }pat[k].push_back(move(v));}
 }
 vector<Rec> byE[F+1];
 int count=0;
 for(int i=0;i<(int)M.size();i++)for(int j=0;j<=i;j++){
  int e=(M[i]&cyc(M[j]))|(M[j]&cyc(M[i]));
  if(size(e)>=84/minsize)continue;
  Bits h;for(int k=0;k<W;k++)h[k]=V[i][k]|V[j][k];byE[e].push_back({i,j,h});count++;
 }
 array<Bits,7> rem{};for(int i=0;i<(int)trees.size();i++)rem[cap[i]][i>>6]|=1ULL<<(i&63);
 int orbit=0,nonempty=0,places=0,removed=0;
 vector<int> loops;for(int a:M)loops.push_back(a&cyc(a));
 for(int s=0;s<=F;s++)if(size(s)<84/minsize&&norm(s)==s){
  orbit++;vector<Rec> h;
  for(int z=s;;z=(z-1)&s){for(const auto&b:byE[z]){if(b.a!=b.b&&((loops[b.a]&~s)==0||(loops[b.b]&~s)==0)){removed++;continue;}h.push_back(b);}if(!z)break;}
  if(h.empty())continue;nonempty++;places+=h.size();
  vector<int>L,path;for(int i=0;i<(int)h.size();i++)L.push_back(i);
  if(seek(size(s)+1,h,L,rem,path)){
   cout<<"FAILED pool "<<s<<" at orbit "<<orbit<<": ";for(int i:witness)cout<<M[h[i].a]<<","<<M[h[i].b]<<" ";
   cout<<"\n";return 1;
  }
  if(orbit%25==0||s==263)cout<<"progress pool "<<s<<" orbit "<<orbit<<" nonempty "<<nonempty<<" types "<<h.size()<<" nodes "<<nodes<<" pair/triple/full "<<binSeen<<" "<<triSeen<<" "<<fullSeen<<"\n"<<flush;
 }
 if(minsize==8)assert(M.size()==1912&&count==471688&&orbit==615&&nonempty==587&&places==48559&&removed==205503&&fullSeen==0);
 cout<<"masks "<<M.size()<<" short endpoint types "<<count<<" orbit pools "<<orbit<<" nonempty "<<nonempty<<" placements "<<places<<" removed "<<removed<<" calls "<<nodes<<" pairs/triples/full "<<binSeen<<" "<<triSeen<<" "<<fullSeen<<"\n";
}
```

### forest.hpp
```cpp
#include <unordered_map>
using Byte=unsigned char;
vector<vector<int>> Fc[8];
vector<int> degF[8];
vector<vector<Byte>> pat[8];
long long binSeen=0,triSeen=0,fullSeen=0,nodes=0;
unordered_map<uint64_t,bool> binmemo,trimemo;
int bconn(int a,int b){
 if(a>b)swap(a,b);uint64_t k=(a<<11)|b;
 auto t=binmemo.find(k);if(t!=binmemo.end())return t->second;
 ++binSeen;bool R=false;
 for(int j=0;j<(int)Fc[6].size();j++){
  int p=pat[6][a][j],q=pat[6][b][j];if(p&&q&&(p|q)==degF[6][j]&&size(p&q)==1){R=true;break;}
 }
 binmemo[k]=R;return R;
}
bool tconn(int a,int b,int c){
 if(a>b)swap(a,b);if(b>c)swap(b,c);if(a>b)swap(a,b);
 uint64_t k=((uint64_t)a<<22)|((uint64_t)b<<11)|c;
 auto t=trimemo.find(k);if(t!=trimemo.end())return t->second;
 ++triSeen;bool R=false;
 for(int j=0;j<(int)Fc[5].size();j++){
  int p=pat[5][a][j],q=pat[5][b][j],s=pat[5][c][j];if(!p||!q||!s||(p|q|s)!=degF[5][j])continue;
  if(size(p)+size(q)+size(s)!=size(degF[5][j])+2)continue;
  if(int((p&q)!=0)+int((p&s)!=0)+int((q&s)!=0)>=2){R=true;break;}
 }
 trimemo[k]=R;return R;
}
bool badd(const Rec&a,const Rec&b){return bconn(a.a,b.a)||bconn(a.a,b.b)||bconn(a.b,b.a)||bconn(a.b,b.b);}
bool tadd(const Rec&a,const Rec&b,const Rec&c){
 for(int i:{a.a,a.b})for(int j:{b.a,b.b})for(int k:{c.a,c.b})if(tconn(i,j,k))return true;
 return false;
}
bool fullbad(const vector<int>&path,const vector<Rec>&H){
 ++fullSeen;
 int l=path.size();
 for(int s=1;s<(1<<l);s++){
  int j=size(s);if(j<4||j>7)continue;
  vector<int> ids;for(int k=0;k<l;k++)if(s>>k&1)ids.push_back(path[k]);
  int t=8-j;
  for(int q=0;q<(int)Fc[t].size();q++){
   int goal=degF[t][q],sum=size(goal)+j-1;
   for(int m=0;m<(1<<j);m++){
    int p[8],count=0,seen=0;
    for(int k=0;k<j;k++){
     const auto&h=H[ids[k]];int z=(m>>k&1)?h.a:h.b;
     p[k]=pat[t][z][q];if(!p[k]){count=-100;break;}
     count+=size(p[k]);seen|=p[k];
    }
    if(seen!=goal||count!=sum)continue;
    int reach=p[0],last=0;
    while(last!=reach){last=reach;for(int k=1;k<j;k++)if(p[k]&reach)reach|=p[k];}
    if(reach==goal)return true;
   }
  }
 }
 return false;
}
```
