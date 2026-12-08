# WOW II #199: the full C14(1,4,7) induced-core branch
Founding research direction: BUGZ. AI-assisted mathematical proof and exact finite replay. 2026-12-08 UTC.

## Restricted theorem
Every finite simple 2-connected graph G containing an induced H=C14(1,4,7) and no induced eight-vertex tree has a Hamilton cycle. No exterior degree, order, number of neighborhood types, or multiplicity assumption remains. The original [Written on the Wall II #199](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/files/wowiiaii.pdf#page=118) asks for a Hamilton path under tree(G)≤κ(G)+2, including arbitrary graphs without this specified core. This is not a proof of that conjecture.

## Proof
The [outer-layer theorem](https://github.com/onethewar/sluts/blob/000ce1bbdf7f7e663b0b4ca66a8df444878619de/proofs/restricted-results/wowii-199-c14-outer-layer-structure-2026-12-07.md) gives a six-neighbor minimum whenever an outside vertex touches H. There are no third-layer vertices; each second-layer component is a clique attended by its own disjoint pool of first-layer vertices complete to the clique and to H. A pool has size at least two by 2-connectivity. Route a path through each such clique between two pool vertices; add unused first-layer vertices as singletons. Merge any distinct paths with adjacent endpoints until there are no such pairs. Choosing a nonempty endpoint from each final path yields an independent family, each with at least six core neighbors. The [six-neighbor packing theorem](https://github.com/onethewar/sluts/blob/bbea81eeb139f4b70b68be47ae406159876d91a6/proofs/restricted-results/wowii-199-c14-six-neighbor-packing-cap-2026-12-08.md) bounds the number of paths by ten.

Pick the core Hamilton cycle C=(0,1,2,3,13,12,11,7,8,9,10,6,5,4,0) from the [seven-neighbor theorem](https://github.com/onethewar/sluts/blob/ca3c7ad4b8bf9b8d30e0daf25e9086c36f71e18b/proofs/restricted-results/wowii-199-c14-minimum-seven-neighborhoods-2026-12-08.md). Each path has an eligible edge if its endpoints can attach to the two end vertices of that edge in either order. A Hall violation would supply k+1 paths all trapped in a k-edge pool, now k≤9. The exact replay below uses the following sound necessary conditions on any candidate multiset:

1. A mask cannot hit exactly once in every component of an induced seven-vertex forest. There are 1,970 admissible masks, 14 more than when the minimum was seven.
2. A connected core tree with t≤6 vertices cannot be hit exactly once by some actual endpoint on at least 8−t distinct paths: choosing one such endpoint per path would form an induced eight-tree. At most 7−t such paths are admitted.
3. For each pair or triple of distinct paths, consider a disconnected induced core forest on six or five vertices, respectively. Choose one real endpoint from each path. Any endpoint that hits a component twice cannot be part of a tree with that forest. Otherwise the induced graph is a tree exactly when its forest-component contraction is connected with one fewer edge than vertices. Exclude a pair/triple of path types if any choice witnesses such an eight-tree.
4. Within each pool, a mixed endpoint type (A,B) may be replaced by an equal type (A,A) or (B,B) only if that equal type is trapped in the same pool. This erases endpoint options and cannot create an incompatible summary, so this step preserves existence of any hypothetical Hall violation. Multiplicities are retained.

Both exhaustive replays reject every one of the 3,831 pool representatives of sizes 0 through 9, under the four actual core dihedral symmetries that preserve C. For each pool the code enumerates nondecreasing multisets with repetitions among retained types; it prunes by exhausted tree caps, incompatible pairs/triples, or a shared-cap test where each remaining candidate hits the same exhausted-or-insufficient tree. No complete multiset reaches the optional larger disconnected-forest check. The two audit kernels use different connectivity computations (intersection logic vs explicit contracted-graph BFS) but share the multiset recursion. Hence Hall gives distinct splice edges for all covered paths. Splice to obtain a spanning Hamilton cycle; if the exterior is empty, use C itself.

## Comparison and replay
Before: required every nonempty proper attachment to see ≥7 core vertices. After: no extra attachment requirement; the inherited six-neighbor minimum is automatic. The independent-family path cap is ten, not an assumption. Exact Hall records: 3,831/3,831 representative pools, including 3,774 nonempty; 596,002 short eligible types and 580,154 retained placements; 23,440,151 search calls per completed implementation. No external referee or proof assistant certification. The natural cycle still fails on the existing single-attachment seven-mask regression; it was not substituted back. The finite replay is part of the proof and is not a universal progress percentage.

Use g++ -O3 -std=c++17 replay.cpp -o replay, then run ./replay 6 2 9 -1 inclusive. Recompile with -DALT for the BFS variant and rerun the same arguments. The argument asking for ten-edge pools is not needed after the new packing theorem. Remaining: C14-free 5-connected graphs with no induced tree of order eight, and the other connectivity levels of the global conjecture. No claim of priority, prize or award.

Measured wall: BFS full replay 134.738 s; literal cap and sharp fixture 26.752 s; independent C++ cut check 0.349 s. Primary replay finished with status 0; its separate wall time was not instrumented. The obsolete exploratory 10-edge run was stopped after 120 s and is not counted as a certificate.

### replay.cpp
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
int oldnorm(int x){
 int y=0;for(int j=0;j<N;j++)if(x>>j&1)y|=1<<(13-j);
 int z=x;for(int j=0;j<N;j++){z=min(z,min(y,x));x=cyc(x);y=cyc(y);}return z;
}
vector<array<int,N>> group;
int cy[N];
int lift(int mask){int E=0;for(int i=0;i<N;i++)if(mask>>cy[i]&1)E|=1<<i;return E;}
int norm(int x){
 int best=x;for(auto g:group){
  int y=0;for(int j=0;j<N;j++)if(x>>j&1)y|=1<<g[j];best=min(best,y);
 }return best;
}
void prepare(int id){
 const int choices[3][N]={{0,1,2,3,4,5,6,7,8,9,10,11,12,13},{0,1,2,3,7,11,12,13,9,8,4,5,6,10},{0,1,2,3,13,12,11,7,8,9,10,6,5,4}};
 for(int i=0;i<N;i++)cy[i]=choices[id][i];
 int pos[N][N]={};for(int i=0;i<N;i++){int a=cy[i],b=cy[(i+1)%N];pos[a][b]=pos[b][a]=i+1;}
 for(int k=0;k<N;k++)for(int d:{1,-1}){
  array<int,N>z;bool ok=true;
  for(int i=0;i<N;i++){
   int a=(k+d*cy[i]+N)%N,b=(k+d*cy[(i+1)%N]+N)%N;
   z[i]=pos[a][b]-1;if(z[i]<0)ok=false;
  }
  if(ok)group.push_back(z);
 }
}
bool sub(const Bits&a,const Bits&b){for(int i=0;i<W;i++)if(a[i]&~b[i])return false;return true;}
bool disj(const Bits&a,const Bits&b){for(int i=0;i<W;i++)if(a[i]&b[i])return false;return true;}
int p[14];
int root(int i){while(p[i]!=i)i=p[i];return i;}
#ifndef ALT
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
#else
#include <unordered_map>
using Byte=unsigned char;
vector<vector<int>> Fc[8];
vector<int> degF[8];
vector<vector<Byte>> pat[8];
long long binSeen=0,triSeen=0,fullSeen=0,nodes=0;
unordered_map<uint64_t,bool> binmemo,trimemo;
bool bfs_tree(int goal,vector<int> masks){
 int C=size(goal),n=C+masks.size(),e=0;int adj[10]={};
 for(int j=0;j<(int)masks.size();j++){
  int s=masks[j];while(s){int i=__builtin_ctz((unsigned)s);s&=s-1;int x=C+j;adj[i]|=1<<x;adj[x]|=1<<i;e++;}
 }
 if(e!=n-1)return false;
 int seen=1,work=1;
 while(work){int v=__builtin_ctz((unsigned)work);work^=1<<v;int p=adj[v]&~seen;seen|=p;work|=p;}
 return size(seen)==n;
}
int bconn(int a,int b){
 if(a>b)swap(a,b);uint64_t k=(a<<11)|b;
 auto t=binmemo.find(k);if(t!=binmemo.end())return t->second;
 ++binSeen;bool R=false;
 for(int j=0;j<(int)Fc[6].size();j++){
  int p=pat[6][a][j],q=pat[6][b][j];if(p&&q&&(p|q)==degF[6][j]&&size(p)+size(q)==size(degF[6][j])+1&&bfs_tree(degF[6][j],{p,q})){R=true;break;}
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
  if(bfs_tree(degF[5][j],{p,q,s})){R=true;break;}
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
 int minsize=argc>1?stoi(argv[1]):7;
 int cycle=argc>2?stoi(argv[2]):2, poolcap=argc>3?stoi(argv[3]):84/minsize-1;
 int after=argc>4?stoi(argv[4]):-1;prepare(cycle);cout<<"cycle "<<cycle<<" group "<<group.size()<<" cap "<<poolcap<<"\n"<<flush;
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
 int count=0; vector<int> CM;for(int a:M)CM.push_back(lift(a));
 for(int i=0;i<(int)M.size();i++)for(int j=0;j<=i;j++){
  int e=(CM[i]&cyc(CM[j]))|(CM[j]&cyc(CM[i]));
  if(size(e)>poolcap)continue;
  Bits h;for(int k=0;k<W;k++)h[k]=V[i][k]|V[j][k];byE[e].push_back({i,j,h});count++;
 }
 array<Bits,7> rem{};for(int i=0;i<(int)trees.size();i++)rem[cap[i]][i>>6]|=1ULL<<(i&63);
 int orbit=0,nonempty=0,places=0,removed=0;
 vector<int> loops;for(int a:CM)loops.push_back(a&cyc(a));
 for(int s=0;s<=F;s++)if(s>after&&(argc>5?size(s)<=poolcap:size(s)==poolcap)&&norm(s)==s){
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

 cout<<"masks "<<M.size()<<" short endpoint types "<<count<<" orbit pools "<<orbit<<" nonempty "<<nonempty<<" placements "<<places<<" removed "<<removed<<" calls "<<nodes<<" pairs/triples/full "<<binSeen<<" "<<triSeen<<" "<<fullSeen<<"\n";
}
```
