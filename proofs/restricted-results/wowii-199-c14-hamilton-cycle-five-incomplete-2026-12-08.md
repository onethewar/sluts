# Five incomplete attachments in the C14 branch of Graffiti.pc 199
Founding research direction: BUGZ. AI-assisted proof and finite certificate. UTC 2026-12-08T00:33:11Z.

**Theorem (restricted).** Let G be a finite simple 2-connected graph with no induced tree on eight vertices. Suppose G contains the induced circulant H=C14(1,4,7), with edges at differences ±1, ±4, 7 modulo 14. If at most five vertices at distance one from H are not complete to H, then G has a Hamilton cycle.

The [original conjecture (DeLaViña, Pepper and Waller, Conjecture 3)](https://www.uhd.edu/documents/academics/sciences/ind-radius-hamiltonian-pathsdec.pdf#page=29) asks for a Hamilton path whenever connectivity is at least the maximum induced-tree order minus two. Our cycle theorem covers the above subfamily, in particular its connectivity-five instances with induced-tree order at most seven. It does not prove the general conjecture or require a bound on the total graph order. The [prior proof covers at most four incomplete attachments](https://github.com/onethewar/sluts/blob/3e03a0b738099369179c88759f6635bca64cad05/proofs/restricted-results/wowii-199-c14-hamilton-cycle-four-incomplete-2026-12-07.md).

## From the outer layers to edge lists
By the [outer-layer structure result](https://github.com/onethewar/sluts/blob/000ce1bbdf7f7e663b0b4ca66a8df444878619de/proofs/restricted-results/wowii-199-c14-outer-layer-structure-2026-12-07.md), there is no third layer. Every second-layer component is a clique, with its own disjoint first-layer neighbor set complete to H and to that component. In each neighbor set two distinct ports exist by 2-connectivity; thread the clique between two ports. Add each unused complete-to-H vertex as a singleton path. Greedy merging of paths across adjacent endpoints leaves at most six paths, since seven mutually nonadjacent surviving endpoints and a vertex of H would induce an eight-star. All path endpoints remain complete to H. Thus these paths cover all outer vertices except the incomplete attachments.

It remains to handle exactly five incomplete attachments. For their nonempty core masks M, let E(M) consist of core edges having both endpoints in M. A mask is excluded if some seven core vertices induce a forest with exactly one vertex of M in each component; attaching the new vertex creates a forbidden eight-tree. There are 1,970 surviving masks. As in the four-attachment proof, use fourteen separate templates for the exact closed neighborhoods and the 303 inclusion-minimal other passing masks. An actual mask equal to a closed neighborhood always uses that exact template; every other actual mask contains one of the other templates. Any edge in the template list is available in the actual mask.

## Finite certificate and exceptional repairs
Every multiset of five templates has distinct representative edges on one core Hamilton cycle, except:
1. at least three copies of the same exact closed neighborhood;
2. five identical copies, up to the core dihedral action, of (M_*={0,1,3,4,6,7,9,10,12}).

**Certificate.** Normalize the first template to one of 18 dihedral representatives; sort the remaining four. After fixing the first three, form a table over the 35 possible fourth edges. Its entry is the union of possible fifth edges over choices of distinct representatives of the first three and Hamilton cycles accommodating the chosen edges and the fourth edge. Union the entries for edges in the fourth template; a fifth template succeeds exactly when its edge mask meets that union. The reference enumerator derives the table from 8,697 rooted unoriented Hamilton cycles. It skips prefixes containing a triple exact-star repetition (already a listed exception), and skips explicit fifth tests when the union is all 35 edges. It covers 7,717,603,736 representative-ordered fifth conditions after prefix skips; these are logical conditions, not unique multisets or individually performed tests. Of 129,390 incomplete unions, 15,694,193 fifth intersections are actually evaluated. Of their failures, 26,346 are the classified exact-star cases and exactly one is the normalized tuple ((M_*,M_*,M_*,M_*,M_*)). A separate path-contraction DP constructs the table without enumerating Hamilton cycles and obtains the identical classification: among 324,632 five-edge sets, 261,450 are linear forests and 257,992 extend; 11,823 symmetry representatives are tested.

**Exact-star repair.** Attachments with the same exact closed-neighborhood mask are pairwise adjacent: for center 0, the core tree on ({1,2,3,5,8,11}) meets the mask only at 1, and a nonadjacent attachment pair would append two leaves and induce an eight-tree. Rotate for other centers. Thread all copies of the repeated mask as one clique path, leaving at most two additional, individually reserved attachments. The [three-list certificate](https://github.com/onethewar/sluts/blob/2c4453227cd556eafacee77da8adaa124d9c38ac/proofs/restricted-results/wowii-199-c14-hamilton-cycle-three-incomplete-2026-12-07.md) applies to these at-most-three effective lists. If there are three, they cannot all be that same star, because all its copies were threaded together.

**Independent-complement repair.** The complement (I={2,5,8,11,13}) of (M_*) is independent. Every core Hamilton cycle uses ten edges crossing from I and four wholly inside (M_*). If any actual attachment mask strictly contains (M_*), take one additional core vertex (uin I) in that mask. Assign that attachment one of the cycle edges incident with u, and assign each of the other four one of the four internal edges. If all masks are exactly (M_*), the core induced star on (Icup{12}) meets the mask only at its center 12. A nonadjacent attachment pair would add two leaves and make an induced eight-star, so all five attachments form a clique. Thread this clique as a single path along any internal cycle edge.

The repairs use at most five distinct edges of a core Hamilton cycle. Splice the at most six complete-to-H paths on distinct remaining edges. Every vertex is now visited exactly once. This proves the theorem.

## Verification and reproduction
The first C++17 executable enumerates cycles and derives the unions. The second uses independent contraction DP on prescribed edges (349,987 memo states) with the same outer template checker. The small Python check below verifies both geometric repairs and agreement of the exact aggregate results. This is independent implementation of the finite extension test, not external publication review. Timed clean executions: 8.062 s cycle route, 8.002 s contraction route, 0.027 s repair check; compilation 0.950 s and 1.392 s on the local host. Exploratory native passes were approximately 4.68 s each; proof preparation, source retrieval and packaging were not separately timed. Do not interpret these as a general performance claim or prize completion. Next bounded cycle: six incomplete templates and failure structures; no ETA for the general conjecture.

Save the first block as `scan.cpp`, the second as `independent.cpp`, and the final as `repair.py`. Run with assertions enabled:

    g++ -O3 -std=c++17 scan.cpp -o scan && ./scan > scan.txt
    g++ -O3 -std=c++17 independent.cpp -o independent && ./independent > independent.txt
    python repair.py


### scan.cpp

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
  bool all=true;if(type[m]==1)for(int x=(m-1)&m;x;x=(x-1)&m)if(type[x]==1){all=false;break;}
  if(!all)continue;
  if(orbit(m)==m)rep.push_back(b.size());
  b.push_back(m);ll r=0;vector<int> cs;
  for(int i=0;i<W;i++)if((m>>ed[i].first&1)&&(m>>ed[i].second&1)){cs.push_back(i);r|=1ULL<<i;}
  assert(cs.size()>=5);assert((cs.size()==5)==(type[m]==2));
  masks.push_back(r);choices.push_back(cs);
 }
 printf("survive %d stars %d templates %zu reps %zu seconds %.4f\n",good,star,b.size(),rep.size(),sec());

 struct Triple{array<uint8_t,3> edges;array<uint64_t,W> m{};};
 vector<Triple> table;
 int ti[W][W][W];
 for(int a=0;a<W;a++)for(int x=a+1;x<W;x++)for(int y=x+1;y<W;y++){
  ti[a][x][y]=ti[a][y][x]=ti[x][a][y]=ti[x][y][a]=ti[y][a][x]=ti[y][x][a]=table.size();
  table.push_back(Triple{{uint8_t(a),uint8_t(x),uint8_t(y)}, {}});
 }
 for(ll E:cycles)bits(E,[&](int i){bits(E&~((1ULL<<(i+1))-1),[&](int j){bits(E&~((1ULL<<(j+1))-1),[&](int k){
  uint64_t tail=E^((1ULL<<i)|(1ULL<<j)|(1ULL<<k));auto& V=table[ti[i][j][k]].m;
  bits(tail,[&](int l){V[l]|=tail^(1ULL<<l);});
 });});});
 ll labels=0,skip3=0,skip4=0,open4=0,all4=0,checks5=0,stats[6]{};
 const auto K=b.size();vector<array<int,5>> bad;
 auto sortedstars=[&](const auto& ar,int k){
   for(int z:ar)if(type[b[z]]==2&&std::count(ar.begin(),ar.end(),z)>=k)return true;
   return false;
 };
 for(int a:rep)for(int x=0;x<int(K);x++)for(int y=x;y<int(K);y++){
  if(sortedstars(array{a,x,y},3)){skip3++;continue;}
  array<ll,W> Q{};
  for(int i:choices[a])for(int j:choices[x])if(i!=j)for(int k:choices[y])if(i!=k&&j!=k){
   auto &V=table[ti[i][j][k]].m;for(int l=0;l<W;l++)Q[l]|=V[l];
  }
  for(int z=y;z<int(K);z++){
   all4++;
   if(sortedstars(array{a,x,y,z},3)){skip4++;continue;}
   ll r=0;for(int l:choices[z]){r|=Q[l];if(r==ALL)break;}
   labels+=K-z;
   if(r==ALL)continue;
   open4++;
   for(int q=z;q<int(K);q++){
    checks5++;
    if(r&masks[q])continue;
    array<int,5> ls={a,x,y,z,q};
    if(sortedstars(ls,3)){stats[0]++;continue;}
    stats[1]++;if(bad.size()<5000)bad.push_back(ls);
   }
  }
 }
 printf("all4 %lu reject3 %lu reject4 %lu eligible_conditions %lu partial %lu explicit %lu known_fail %lu new_fail %lu seconds %.4f\n",
 all4,skip3,skip4,labels,open4,checks5,stats[0],stats[1],sec());
 assert(stats[1]==1 && bad.size()==1);
 for(int v:bad[0])assert(b[v]==5851);
 for(auto ls:bad){printf("BAD");for(int v:ls)printf(" %d",b[v]);printf("\n");}
}

```

### independent.cpp

```cpp
#include <algorithm>
#include <array>
#include <cassert>
#include <chrono>
#include <cstdint>
#include <cstdio>
#include <cinttypes>
#include <utility>
#include <unordered_map>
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
 assert(ed.size()==35);
 auto sec=[&](){return chrono::duration<double>(chrono::steady_clock::now()-t).count();};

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

 struct Triple{array<uint8_t,3> edges;array<uint64_t,W> m{};};
 vector<Triple> table;
 int ti[W][W][W];
 for(int a=0;a<W;a++)for(int x=a+1;x<W;x++)for(int y=x+1;y<W;y++){
  ti[a][x][y]=ti[a][y][x]=ti[x][a][y]=ti[x][y][a]=ti[y][a][x]=ti[y][x][a]=table.size();
  table.push_back(Triple{{uint8_t(a),uint8_t(x),uint8_t(y)}, {}});
 }

 // Independent path-contraction test on every symmetry class of FIVE edges,
 // no traversal or storage of core Hamilton cycles.
 array<array<int,W>,28> perm{};
 for(int t=0;t<14;t++)for(int dir:{0,1})for(int i=0;i<W;i++){
   auto[u,v]=ed[i];auto f=[&](int x){return (t+(dir?x:-x)+14)%14;};
   perm[2*t+dir][i]=eid[f(u)][f(v)];
 }
 auto canon=[&](const auto&A){
   ll m=ALL;
   for(auto&P:perm){ll q=0;for(int i:A)q|=1ULL<<P[i];m=min(m,q);}return m;
 };
 uint64_t calls=0,states=0;vector<int> memo(512*N);int run=0;
 auto solve=[&](ll em){
   calls++;int edeg[14]{},ea[14][2]{};
   bool bad=false;bits(em,[&](int e){
    auto[u,v]=ed[e];if(edeg[u]==2||edeg[v]==2){bad=true;return;}
    ea[u][edeg[u]++]=v;ea[v][edeg[v]++]=u;
   });
   if(bad)return 0;
   int left[N],right[N],parts=0,used=0;
   for(int i=0;i<N;i++)if(edeg[i]<=1&&!(used>>i&1)){
     int last=-1,current=i;
     used|=1<<i;
     while(true){
       int q=-1;for(int j=0;j<edeg[current];j++)if(ea[current][j]!=last)q=ea[current][j];
       if(q==-1)break;
       assert(!(used>>q&1));last=current;current=q;used|=1<<current;
     }
     left[parts]=i;right[parts++]=current;
   }
   if(used!=F)return 0; // a prescribed proper cycle
   assert(parts==9);
   int full=(1<<parts)-1;++run;
   auto follow=[&](auto&& self,int v,int m)->bool{
      if(m==full)return ad[v]>>left[0]&1;
      int &q=memo[m*N+v];if(q==run)return false;q=run;states++;
      int rem=full^m;
      while(rem){int k=__builtin_ctz(rem);rem^=1<<k;
       if((ad[v]>>left[k]&1)&&self(self,right[k],m|1<<k))return true;
       if(right[k]!=left[k]&&(ad[v]>>right[k]&1)&&self(self,left[k],m|1<<k))return true;
      }
      return false;
   };
   return follow(follow,right[0],1)?2:1;
 };
 unordered_map<ll,int> verdict;
 uint64_t for5=0,yes=0,raw=0;
 for(int i=0;i<W;i++)for(int j=i+1;j<W;j++)for(int k=j+1;k<W;k++)for(int l=k+1;l<W;l++)for(int m=l+1;m<W;m++){
   array<int,5>A{i,j,k,l,m};
   ll z=canon(A);auto it=verdict.find(z);if(it==verdict.end())it=verdict.emplace(z,solve(z)).first;
   raw++;int v=it->second;if(v)for5++;if(v!=2)continue;yes++;
   for(int x=0;x<5;x++)for(int y=x+1;y<5;y++){
     int a[3],n=0;for(int z=0;z<5;z++)if(z!=x&&z!=y)a[n++]=A[z];
     auto &V=table[ti[a[0]][a[1]][a[2]]].m;
     V[A[x]]|=1ULL<<A[y];V[A[y]]|=1ULL<<A[x];
   }
 }
 printf("five sets %lu forests %lu extendible %lu canonical %lu memo states %lu seconds %.4f\n",raw,for5,yes,calls,states,sec());
 ll labels=0,skip3=0,skip4=0,open4=0,all4=0,checks5=0,stats[6]{};
 const auto K=b.size();vector<array<int,5>> bad;
 auto sortedstars=[&](const auto& ar,int k){
   for(int z:ar)if(type[b[z]]==2&&std::count(ar.begin(),ar.end(),z)>=k)return true;
   return false;
 };
 for(int a:rep)for(int x=0;x<int(K);x++)for(int y=x;y<int(K);y++){
  if(sortedstars(array{a,x,y},3)){skip3++;continue;}
  array<ll,W> Q{};
  for(int i:choices[a])for(int j:choices[x])if(i!=j)for(int k:choices[y])if(i!=k&&j!=k){
   auto &V=table[ti[i][j][k]].m;for(int l=0;l<W;l++)Q[l]|=V[l];
  }
  for(int z=y;z<int(K);z++){
   all4++;
   if(sortedstars(array{a,x,y,z},3)){skip4++;continue;}
   ll r=0;for(int l:choices[z]){r|=Q[l];if(r==ALL)break;}
   labels+=K-z;
   if(r==ALL)continue;
   open4++;
   for(int q=z;q<int(K);q++){
    checks5++;
    if(r&masks[q])continue;
    array<int,5> ls={a,x,y,z,q};
    if(sortedstars(ls,3)){stats[0]++;continue;}
    stats[1]++;if(bad.size()<5000)bad.push_back(ls);
   }
  }
 }
 printf("all4 %lu reject3 %lu reject4 %lu eligible_conditions %lu partial %lu explicit %lu known_fail %lu new_fail %lu seconds %.4f\n",
 all4,skip3,skip4,labels,open4,checks5,stats[0],stats[1],sec());
 assert(stats[1]==1 && bad.size()==1);
 for(int v:bad[0])assert(b[v]==5851);
 for(auto ls:bad){printf("BAD");for(int v:ls)printf(" %d",b[v]);printf("\n");}
}

```

### repair.py

```python
from itertools import combinations
from pathlib import Path
N=14
E={(u,v) for u,v in combinations(range(N),2) if ((v-u)%N) in {1,4,7,10,13}}
adj=lambda u,v:tuple(sorted((u,v))) in E
def tree(A):
 es=[(u,v) for u,v in E if u in A and v in A]
 if len(es)!=len(A)-1:return False
 reached={min(A)}
 for _ in A:
  for u,v in es:
   if (u in reached)!=(v in reached):reached.update([u,v])
 return reached==A
M={j for j in range(N) if 5851>>j&1}
I=set(range(N))-M
assert len(I)==5 and not any(adj(u,v) for u,v in combinations(I,2))
assert 12 in M and all(adj(12,u) for u in I)
assert tree(I|{12})
for i in range(N):
 S={(i+d)%N for d in (-4,-1,0,1,4,7)}
 U={(i+d)%N for d in (1,2,3,5,8,11)}
 assert tree(U) and len(S&U)==1
main=Path('scan.txt').read_text().splitlines()
ind=Path('independent.txt').read_text().splitlines()
assert [s for s in main if s.startswith('BAD')]==[s for s in ind if s.startswith('BAD')]==['BAD 5851 5851 5851 5851 5851']
assert [s.split(' seconds ')[0] for s in main if s.startswith('all4')]==[s.split(' seconds ')[0] for s in ind if s.startswith('all4')]
print('14/14 closed-star repair controls; independent-complement repair verified; full results agree')
```
