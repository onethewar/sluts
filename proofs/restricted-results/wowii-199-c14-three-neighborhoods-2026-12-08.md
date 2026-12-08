# WOW II #199: the three-neighborhood branch around the C14 core
Founding research direction: BUGZ. AI-assisted proof and exact replay. Recorded 2026-12-08T14:32:30Z.

**Restricted theorem.** Let G be a finite simple 2-connected graph containing an induced H=C14(1,4,7) and no induced eight-vertex tree. If the vertices outside H with a nonempty proper neighborhood in H use at most three distinct neighborhoods, then G has a Hamilton cycle. There is no bound on the number of attachments, and the three neighborhoods need not share a vertex. The [published WOW II #199 statement](https://www.uhd.edu/documents/academics/sciences/ind-radius-hamiltonian-pathsdec.pdf#page=29) asks for a Hamilton path under the more general condition t(G)−2≤κ(G); that conjecture remains open. [Original WOW II catalogue](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/files/wowiiaii.pdf#page=118). No priority, referee acceptance, prize or Lean/kernel certification is claimed.

## Proof
Zero, one and two neighborhoods are already covered by the [at-most-two theorem](https://github.com/onethewar/sluts/blob/c8b8a6cbd026f68df8df65b30a2314406fda3666/proofs/restricted-results/wowii-199-c14-two-neighborhoods-2026-12-08.md). Suppose the three actual neighborhoods are A,B,C. Each is an admissible core mask: if it has exactly one neighbor in each component of a seven-vertex induced core forest, the forest and one vertex of that mask give a forbidden induced eight-tree. The check enumerates all 1,969 nonempty proper masks avoiding that obstruction. This condition is necessary and not assumed sufficient for realized graphs.

Cover the incomplete attachments by vertex-disjoint paths in their induced subgraph. Start from singletons and repeatedly merge two distinct paths that have adjacent endpoints. Maximality means endpoints belonging to different paths are nonadjacent. There are six endpoint types AA, AB, AC, BB, BC, CC, including a singleton in its same-label type. For a set U of one or two labels, let t_U be the largest order of an induced tree of H meeting each label in U in exactly one vertex, possibly a shared vertex. It is enough to enumerate orders one through six: if any larger tree meets each label once, adding one representative endpoint per relevant path works, and in particular a seven-tree hitting one label once would itself contradict admissibility by adding a vertex of that actual label. Pair orders always exist by a singleton in the intersection or by a shortest connection between disjoint masks.

Write b_U=7−t_U. The number of paths whose type intersects U is at most b_U: choose a matching label endpoint on each path, and insert those independent vertices as leaves on the same induced core tree. The chosen endpoint sees exactly its one selected neighbor in that tree. An induced tree of order at least eight can be trimmed by leaves to order eight. In addition, if A∩B∩C is nonempty, all paths have a representative adjacent to a single core vertex so total path count is at most six. If that intersection is empty, use the smaller of b_A+b_B+b_C and floor((b_AB+b_AC+b_BC)/2). These are valid because summing individual caps counts each path at least once and summing pair caps counts each path at least twice. **No search for a common three-label tree is needed.**

Fix the core Hamilton cycle (0,1,2,3,4,5,6,7,8,9,13,12,11,10,0). An edge accepts a path if it has endpoints in the path's two masks in either orientation. For each support J of one or more of the six path types, find the maximum feasible number of paths of those types under the leaf bounds, then compare with the number of cycle edges accepting some type of J. These 63 inequalities imply Hall's criterion for every feasible demand, including repeats of the same type. Indeed any subset of left vertices has a type support, and adding all other copies of types already in the support does not change its available edges. Thus there is a distinct edge for every path, and splicing replaces those edges. The same certificate checks that at most seven path edges are needed (the proof only needs at most eight).

To cover every unordered triple, choose a largest-cardinality mask as anchor and move its complement to the minimum integer representative under the rotations and reflections of H. The other two still have cardinalities no larger than the anchor's; they are checked in increasing mask order. Keep all ties. There are 1,270,351,544 raw unordered admissible triples, covered by 99 possible canonical anchors and 89,917,458 checked anchor-indexed triples, which may count orbit repetitions. Both implementations certify all these triples, including 77,122 tested triples without a common root. The cycle thus may be translated or reflected back in the original graph. The proof does not require enumerating every core Hamilton cycle.

Finally, by the [outer-layer theorem](https://github.com/onethewar/sluts/blob/000ce1bbdf7f7e663b0b4ca66a8df444878619de/proofs/restricted-results/wowii-199-c14-outer-layer-structure-2026-12-07.md), the remaining exterior vertices have a path cover using at most six paths whose endpoints are complete to H. The previous theorem obtains the bound by merging adjacencies between distinct path endpoints; seven independent complete endpoints plus one core vertex would be an induced eight-star. Since at least seven core edges were retained after the incomplete splices, assign one distinct retained edge to every remaining path and splice these as well. This yields a Hamilton cycle.

## Verification and costs
- Before: arbitrary multiplicity under at most two distinct actual masks. After: at most three, with or without a shared core vertex.
- Two exact implementations agree on 89,917,458/89,917,458 anchored conditions, representing 5,624,704,063 nonzero abstract multiplicity profiles, not realized graph instances. Primary counts maxima by profile enumeration; alternate computes maxima separately by optimizing only over specified support and uses right-side trapped-type Hall conditions. The alternate builds masks by expanding prohibited supersets of induced forests, generates forests by union-find, and derives the cycle-edge sets by cyclic bit shifts. The primary uses direct mask exclusion, flood-filled forests and explicit edge endpoint tests. Both start with no external data files.
- An earlier pass used exact three-label tree refinement on the no-common-root case and covered 5,624,702,729 profiles. Removing this extra search increased the verified relaxation by 1,334 profiles, still with zero misses. Final measured wall time 23.107 s primary and 22.614 s alternate; builds measured separately, exploratory timing in archive. No claimed runtime superiority or outside review.
- Next: at least four actual neighborhoods and the separate general exactly-seven-incomplete-attachment problem. No defensible ETA or prize eligibility.

To reproduce, place the two code blocks into separate files and run with assertions enabled:
```
g++ -O3 -std=c++17 sweep.cpp -o sweep && ./sweep all
g++ -O3 -std=c++17 independent.cpp -o audit && ./audit
```

### sweep.cpp

```cpp
#include <bits/stdc++.h>
using namespace std;using U=uint64_t;
constexpr int N=14,F=(1<<N)-1;
int bit(int x){return __builtin_popcount((unsigned)x);}
int adj[N];vector<pair<int,int>> edges;
int ncomp(int s){int ans=0;for(;s;){++ans;int q=s&-s;s^=q;while(q){int v=__builtin_ctz(q);q^=1<<v;int a=adj[v]&s;q|=a;s^=a;}}return ans;}
vector<int> components(int s){vector<int>x;for(;s;){int q=s&-s,m=q;s^=q;while(q){int v=__builtin_ctz(q);q^=1<<v;int a=adj[v]&s;q|=a;s^=a;m|=a;}x.push_back(m);}return x;}
struct Capa{array<unsigned char,64>need;int count=0;};
const array<int,6>T={1,3,5,2,6,4};
static int sig(array<int,8> b){int id=0;for(int i=1;i<=7;i++)id=id*10+b[i];return id;}
struct Dat {vector<int>M, cap; vector<array<vector<U>,7>> V; vector<unsigned char> J;vector<unsigned> eopt;vector<pair<int,int>> cycle;unordered_map<int,Capa> cache;};
Dat make(){
 Dat d;
 for(int i=0;i<N;i++)for(int j=i+1;j<N;j++)if(j-i==1||j-i==4||j-i==7||j-i==10||j-i==13){edges.emplace_back(i,j);adj[i]|=1<<j;adj[j]|=1<<i;}
 int fixed[]={0,1,2,3,4,5,6,7,8,9,13,12,11,10};for(int i=0;i<N;i++){int a=fixed[i],b=fixed[(i+1)%N];assert(adj[a]>>b&1);d.cycle.push_back({a,b});}
 vector<int> bad[F+1];array<vector<int>,7>trees;
 for(int s=1;s<=F;s++){
  int n=bit(s);if(n>7)continue;int ec=0;for(int v=0;v<N;v++)if(s>>v&1)ec+=bit(adj[v]&s);
  int k=ncomp(s);if(ec!=2*(n-k))continue;
  if(n==7)bad[s]=components(s);else if(k==1)trees[n].push_back(s);
 }
 for(int m=1;m<F;m++){
  bool ok=true;
  for(int s=1;s<F;s++)if(!bad[s].empty()){
   bool yes=true;for(int a:bad[s])if(bit(m&a)!=1){yes=false;break;}
   if(yes){ok=false;break;}
  }
  if(ok)d.M.push_back(m);
 }
 int n=d.M.size();assert(n==1969);
 d.V.resize(n);d.J.resize(n*n);d.cap.resize(n);d.eopt.resize(n*n);
 for(int i=0;i<n;i++){
  for(int t=1;t<=6;t++){
   auto &v=d.V[i][t];v.resize((trees[t].size()+63)/64);
   for(int j=0;j<(int)trees[t].size();j++)if(bit(d.M[i]&trees[t][j])==1){v[j/64]|=1ULL<<(j%64);d.cap[i]=7-t;}
  }
  for(int j=0;j<=i;j++){
   unsigned z=0;for(int k=0;k<N;k++){auto[a,b]=d.cycle[k];if(((d.M[i]>>a&1)&&(d.M[j]>>b&1))||((d.M[i]>>b&1)&&(d.M[j]>>a&1)))z|=1U<<k;}
   d.eopt[i*n+j]=d.eopt[j*n+i]=z;
  }
 }
 for(int i=0;i<n;i++)for(int j=0;j<i;j++){
  int k=6;for(int t=6;t>=1;t--){bool ok=false;for(int z=0;z<(int)d.V[i][t].size();z++)if(d.V[i][t][z]&d.V[j][t][z]){ok=true;break;}if(ok){k=7-t;break;}}
  d.J[i*n+j]=d.J[j*n+i]=k;
 }
 return d;
}
Capa makeCap(array<int,8>b){
 Capa c{};int vals[6]={},r[8]={},v[64]={};
 function<void(int)> dfs=[&](int j){
  if(j==6){if(!r[7])return;++c.count;
   for(int a=1;a<64;a++){int k=__builtin_ctz((unsigned)a);v[a]=v[a&(a-1)]+vals[k];c.need[a]=max((int)c.need[a],v[a]);}return;}
  for(int u=0;u<=b[7];u++){
   bool s=true;for(int i=1;i<=7;i++)if((T[j]&i)&&r[i]+u>b[i]){s=false;break;}if(!s)break;
   vals[j]=u;for(int i=1;i<=7;i++)if(T[j]&i)r[i]+=u;dfs(j+1);for(int i=1;i<=7;i++)if(T[j]&i)r[i]-=u;
  }
 };
 dfs(0);return c;
}
int compare(const Capa&cn,const array<unsigned,6>& ed){
 // Only a subset whose union has fewer edges than total capacity can fail.
 unsigned u[64]={};
 for(int s=1;s<64;s++){
  int j=__builtin_ctz((unsigned)s);u[s]=u[s&(s-1)]|ed[j];
  if(bit(u[s])<cn.need[s])return s;
 }
 return 0;
}
int main(int argc,char**argv){
 auto d=make();int n=d.M.size();bool wide=argc>=2&&string(argv[1])=="wide"; bool all=argc>=2&&string(argv[1])=="all";
 vector<int>A;
 for(int i=0;i<n;i++){int miss=F^d.M[i];if(all||(!wide&&bit(miss)==1)||(wide&&bit(miss)<=2)){
  // A canonical missing set under translations and reflection.
  int best=miss;
  for(int v=0;v<N;v++)for(int sign:{-1,1}){int z=0;for(int x=0;x<N;x++)if(miss>>x&1)z|=1<<((v+sign*x+N)%N);best=min(best,z);}
  if(miss==best)A.push_back(i);
 }}
 long long triples=0,profiles=0,passes=0,miss=0,without=0;map<int,long long> stats;
 for(int i:A){
  long long ct=0,z0=0,z1=0;
  for(int j=0;j<n;j++)if(j!=i&&(!all||bit(d.M[j])<=bit(d.M[i])))for(int k=j+1;k<n;k++)if(k!=i&&(!all||bit(d.M[k])<=bit(d.M[i]))){
   bool common=(d.M[i]&d.M[j]&d.M[k])!=0;if(!common)++without;
   ++triples;++ct;
   array<int,8>B={0,d.cap[i],d.cap[j],d.J[i*n+j],d.cap[k],d.J[i*n+k],d.J[j*n+k],6};
   const array<unsigned,6> es={d.eopt[i*n+i],d.eopt[i*n+j],d.eopt[i*n+k],d.eopt[j*n+j],d.eopt[j*n+k],d.eopt[k*n+k]};
   if(!common)B[7]=min(B[1]+B[2]+B[4],(B[3]+B[5]+B[6])/2);
   int h=sig(B);
   auto t=d.cache.find(h);if(t==d.cache.end())t=d.cache.emplace(h,makeCap(B)).first;
   int f=t->second.need[63]>8?63:compare(t->second,es);
   if(f)++z0;
   profiles+=t->second.count;
   if(f){++miss;++z1;if(miss<18)cout<<"miss "<<d.M[i]<<" "<<d.M[j]<<" "<<d.M[k]<<" set "<<f<<" total "<<B[7]<<" need "<<(int)t->second.need[f]<<"\n";}
   else ++passes;
  }
  cout<<"anchor "<<d.M[i]<<" triples "<<ct<<" coarse misses "<<z0<<" exact misses "<<z1<<"\n"<<flush;
 }
 if(all)assert(A.size()==99&&triples==89917458&&without==77122&&miss==0);
 cout<<A.size()<<" anchors, "<<triples<<" triples, "<<without<<" no-common-root triples, "<<profiles<<" candidate profiles, "<<passes<<" pass, "<<miss<<" miss, "<<d.cache.size()<<" cap signatures\n";
}
```

### independent.cpp

```cpp
#include <bits/stdc++.h>
using namespace std;using U=uint64_t;
constexpr int n=14, full=(1<<n)-1;
int pop(unsigned x){return __builtin_popcount(x);}
vector<pair<int,int>> edges;int neighbour[n],ord[n];
int rr(int m){return ((m<<1)&full)|(m>>13);}
vector<int> forest(int m){
 int P[n];iota(P,P+n,0);auto find=[&](int i){while(i!=P[i])i=P[i];return i;};
 for(auto [i,j]:edges)if(m>>i&1&&m>>j&1){int a=find(i),b=find(j);if(a==b)return {};P[a]=b;}
 int out[n]={};for(int i=0;i<n;i++)if(m>>i&1)out[find(i)]|=1<<i;
 vector<int> r;for(int x:out)if(x)r.push_back(x);return r;
}
bool forbidden[full+1];
void forbid(const vector<int>&l,int p,int s,int extra){
 if(p==(int)l.size()){for(int x=extra;;x=(x-1)&extra){forbidden[x|s]=true;if(!x)break;}return;}
 for(int x=l[p];x;x&=x-1)forbid(l,p+1,s|(x&-x),extra);
}
unsigned reorder(int m){unsigned z=0;for(int i=0;i<n;i++)z|=((m>>ord[i])&1)<<i;return z;}
int canon(int m){int a=m,b=0,L=m;for(int i=0;i<n;i++)if(m>>i&1)b|=1<<((n-i)%n);for(int i=0;i<n;i++){L=min({L,a,b});a=rr(a);b=rr(b);}return L;}
array<int,6> types={1,3,5,2,6,4};
int enc(const array<int,8>& b){int k=0,p=1;for(int z=7;z>=1;--z){k+=p*b[z];p*=10;}return k;}
struct Kernel{int total=0;array<int,64> maxSp{};};
Kernel makeKernel(array<int,8> c){
 Kernel K;
 // Feasible multiplicities are downward closed. Computing on a support alone
 // is the optimization dual to maximizing its count within a full profile.
 for(int m=1;m<64;m++){
  array<int,8>b=c;
  function<int(int)> maximum=[&](int s){
    if(!s||!b[7])return 0;
    int k=31-__builtin_clz((unsigned)s),g=types[k],lim=b[7];
    for(int z=1;z<7;z++)if(z&g)lim=min(lim,b[z]);
    int ans=0;
    for(int d=0;d<=lim;d++){
      for(int z=1;z<8;z++)if(z&g)b[z]-=d;
      ans=max(ans,d+maximum(s^(1<<k)));
      for(int z=1;z<8;z++)if(z&g)b[z]+=d;
    }
    return ans;
  };
  K.maxSp[m]=maximum(m);
 }
 int cnt[6]={};
 function<void(int,int)> count=[&](int k,int remaining){
  if(k<0){if(remaining==c[7])return;for(int z=1;z<7;z++){int v=0;for(int i=0;i<6;i++)if(types[i]&z)v+=cnt[i];if(v>c[z])return;}++K.total;return;}
  for(int d=0;d<=remaining;d++){cnt[k]=d;count(k-1,remaining-d);}
 };
 count(5,c[7]);return K;
}
bool verify(const Kernel &K,const array<unsigned,6>&opt){
 if(K.maxSp[63]>8)return false;
 // Right-side Hall condition: count demand for left types all of whose edges
 // are trapped in a specified union of options.
 unsigned unions[64]={};
 for(int s=1;s<64;s++){
  int hi=31-__builtin_clz((unsigned)s);
  unsigned z=unions[s^(1<<hi)]|opt[hi];unions[s]=z;
  int cnt=pop(z);
  if(cnt>=K.maxSp[63])continue;
  unsigned l=0;for(int i=0;i<6;i++)if(!(opt[i]&~z))l|=1<<i;
  if(K.maxSp[l]>cnt)return false;
 }
 return true;
}
int main(){
 for(int i=0;i<n;i++)for(int j=i+1;j<n;j++){int k=j-i;if(k==1||k==4||k==7||k==10||k==13){edges.push_back({i,j});neighbour[i]|=1<<j;neighbour[j]|=1<<i;}}
 int arr[]={0,1,2,3,4,5,6,7,8,9,13,12,11,10};copy(arr,arr+n,ord);for(int j=0;j<n;j++)assert(neighbour[ord[j]]>>ord[(j+1)%n]&1);
 vector<vector<int>> around(7);
 for(int s=1;s<=full;s++)if(pop(s)<=7){
  auto f=forest(s);if(f.empty())continue;
  if(pop(s)==7)forbid(f,0,0,full^s);else if(f.size()==1)around[pop(s)].push_back(s);
 }
 vector<int>M, root, cnt,bitPerm;
 for(int m=1;m<full;m++)if(!forbidden[m]){M.push_back(m);cnt.push_back(pop(m));bitPerm.push_back(reorder(m));if((full^m)==canon(full^m))root.push_back(M.size()-1);}
 int Z=M.size();assert(Z==1969);
 vector<array<vector<U>,7>> T(Z);
 vector<int> q(Z), paircap(Z*Z); vector<unsigned>C(Z*Z);
 for(int m=0;m<Z;m++){
  for(int k=1;k<=6;k++){
   T[m][k].resize((around[k].size()+63)/64);
   for(int i=0;i<(int)around[k].size();i++)if(pop(around[k][i]&M[m])==1){T[m][k][i>>6]|=1ULL<<(i&63);q[m]=7-k;}
  }
  for(int j=0;j<=m;j++){
   unsigned a=bitPerm[m],b=bitPerm[j];C[m*Z+j]=C[j*Z+m]=(a&rr(b))|(b&rr(a));
   if(j==m)continue;
   for(int k=6;k>=1;k--){
    bool f=false;for(int i=0;i<(int)T[m][k].size();i++)f|=(T[m][k][i]&T[j][k][i])!=0;
    if(f){paircap[m*Z+j]=paircap[j*Z+m]=7-k;break;}
   }
   assert(paircap[m*Z+j]);
  }
 }
 long long total=0,empty=0,hyp=0;int maxdem=0,bad=0,maxz=0;unordered_map<int,Kernel> lib;unordered_map<int,long long> counts,maxhist;
 for(int a:root){
  for(int b=0;b<Z;b++)if(b!=a&&cnt[b]<=cnt[a])for(int c=b+1;c<Z;c++)if(c!=a&&cnt[c]<=cnt[a]){
   ++total;bool rooted=M[a]&M[b]&M[c];if(!rooted)++empty;
   array<int,8> bds={0,q[a],q[b],paircap[a*Z+b],q[c],paircap[a*Z+c],paircap[b*Z+c],6};
   if(!rooted)bds[7]=min(q[a]+q[b]+q[c],(bds[3]+bds[5]+bds[6])/2);
   const array<unsigned,6> es={C[a*Z+a],C[a*Z+b],C[a*Z+c],C[b*Z+b],C[b*Z+c],C[c*Z+c]};
   auto kernel=[&]()->const Kernel&{int k=enc(bds);auto t=lib.find(k);if(t==lib.end())t=lib.emplace(k,makeKernel(bds)).first;return t->second;};
   bool ok=verify(kernel(),es);
   if(!ok){++bad;if(bad<8)cout<<"failure "<<M[a]<<" "<<M[b]<<" "<<M[c]<<"\n";}
   const auto &ki=kernel();hyp+=ki.total;int d=ki.maxSp[63];maxdem=max(maxdem,d);++maxhist[d];
  }
  if((++maxz)%25==0)cout<<"anchors through "<<maxz<<" inspected "<<total<<" misses "<<bad<<endl;
 }
 cout<<"anchors "<<root.size()<<" triples "<<total<<" without common root "<<empty<<" profiles "<<hyp<<" maximum paths "<<maxdem<<" misses "<<bad<<"\n";
 for(auto [p,h]:map<int,long long>(maxhist.begin(),maxhist.end()))cout<<p<<" capacity for "<<h<<" triples\n";
 assert(bad==0&&root.size()==99&&total==89917458&&empty==77122&&maxdem<=8);
}
```
