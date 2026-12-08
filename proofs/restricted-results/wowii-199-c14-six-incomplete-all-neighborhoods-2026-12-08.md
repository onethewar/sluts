# The full six-incomplete-vertex branch of WOW II #199 for the C14 core

Founding research direction: BUGZ. AI-assisted proof and exact finite audit. Recorded at 2026-12-08T07:33:41Z.

**Restricted theorem.** Let G be a finite simple 2-connected graph with no induced eight-vertex tree and containing the induced circulant H=C14(1,4,7). If exactly six vertices outside H have nonempty proper neighborhoods in H, then G has a Hamilton cycle. There is no bound on the total number of vertices, and no neighborhood multiplicity assumption. This is a restricted strengthening of the Hamilton-path conclusion in [WOW II #199, catalogue p.118](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/files/wowiiaii.pdf#page=118); the [published conjecture formulation](https://www.uhd.edu/documents/academics/sciences/ind-radius-hamiltonian-pathsdec.pdf#page=29) asks for a Hamilton path under tree(G)−2≤κ(G). The unrestricted conjecture is not resolved.

## Proof
The [previous actual-neighborhood theorem and outer-path reduction](https://github.com/onethewar/sluts/blob/c6942f6d5846245534d77c8e02c5c1b5d0c5adcf/proofs/restricted-results/wowii-199-c14-six-incomplete-five-neighborhoods-2026-12-08.md) cover at most five distinct actual neighborhoods and show that the other vertices can be covered by at most six disjoint paths with endpoints complete to H. A cycle through H and the six incomplete vertices that retains six edges of H is therefore enough: splice each path into a different retained edge.

For six distinct actual neighborhoods, choose one lower template for each. As in the [template construction](https://github.com/onethewar/sluts/blob/51d67678f51054d27efedeaaf5cf4620b5d71292/proofs/restricted-results/wowii-199-c14-six-distinct-two-lower-templates-2026-12-08.md), the 317 lower templates comprise 14 exact closed neighborhoods and 303 minimal admissible non-closed masks. Here admissibility forbids exactly one selected neighbor in each component of any induced seven-vertex core forest: such a forest and its attachment would be an induced eight-tree. If an actual neighborhood is a closed neighborhood, use exactly that template; otherwise it is admissible and contains a minimal admissible non-closed mask. Exact closed templates cannot repeat because the six actual neighborhoods in this case are distinct. The [existing at-most-five-template proof](https://github.com/onethewar/sluts/blob/c77bdca0e752ecdd11749078fe63c2b84cb39500/proofs/restricted-results/wowii-199-c14-six-attachments-five-lower-templates-2026-12-08.md) covers every choice using at most five lower masks. The remaining case has six distinct lower masks.

For any dihedral orbit of masks write min(M) for its smallest integer mask. Anchor one of the six whose orbit representative is smallest and move it to that representative a by a symmetry of H. The other five must have orbit representative at least a. Enumerate them in increasing mask order, distinct from a. Continue to include all ties. Thus checking sum_a binom(number of eligible nonanchor masks,5)=79,586,400,457 canonical conditions covers all cases in the naive 18*binom(316,5)=457,843,945,104 anchor-indexed test. Neither denominator counts unique graphs.

Assign each lower mask to an edge of a core Hamilton cycle with both endpoints in that mask, and demand six distinct edges. The following exact search checks all canonical conditions. Fix the anchor and the three lowest nonanchor masks. On any core Hamilton cycle choose an actual matching of those four masks. Of the 14 edges, ten remain. For each of the two final masks compute its eligible subset of these ten edges. The pair extends this fixed matching if both subsets are nonempty, except when both equal the same singleton. This two-element Hall test is exact for the fixed prefix matching. Represent valid final masks as bitsets; remove from each row every pair certified by such a matching on any scanned core cycle. If every candidate is nonempty and every singleton pool contains at most one candidate, one fixed matching certifies the whole suffix batch. In remaining rows, independently test all surviving pairs against core cycles by matching all six masks. The primary program uses explicit prefix assignments and augmenting-path fallback. The alternate program generates masks by reverse forest exclusions, checks each supplied cycle for connectedness and degree two, changes prefix matching via reverse-order augmentation, and applies all Hall subsets to any final pair survivors. Both require zero unverified conditions. Therefore all six attachments can be spliced into distinct core edges, leaving eight retained core edges. This is more than the six required for the outer paths. The proof is positive and does not rely on the supplied cycle list being exhaustive.

## Reproducibility
Save the named source blocks, retaining C++ assertions. The audit reads the primary standard output. Send diagnostics to standard error or to the log. Python 3 is standard library only.
```
g++ -O3 -std=c++17 -DSTART=0 -DSTEP=1 six.cpp -o canon
./canon > canon.out 2> canon.log
g++ -O3 -std=c++17 -DSTART=0 -DSTEP=1 audit.cpp -o audit
./audit < canon.out > audit.out 2> audit.log
python verify.py
```

## Scorecard
- Six distinct lower templates: previously unclosed → 79,586,400,457/79,586,400,457 canonical conditions verified, with zero residuals. This closes the entire named six-attachment C14 branch when combined with the cited earlier cases.
- Primary: 23,224,737 nonempty prefixes, 112,525,160 fast prefix/cycle visits, 6,035,390 fallback prefixes, 52,333,915 residual pair obligations, 53,523,477 fallback cycle visits. Alternate: 23,224,737 prefixes, 112,023,526 fast prefix/cycle visits, 5,974,263 fallback prefixes, 58,741,136 residual pair obligations, 59,929,434 fallback cycle visits.
- Direct DFS control: 4,096/4,096 independent matching audit samples, 4,480 core-cycle visits; independently reconstructed the denominator and template set.
- Same first anchor (25,435,774,728 conditions; exact fallback in both): the weaker rule requiring at least two free choices per final mask left 1,313,785,374 fallback pairs. Allowing singleton choices when legally distinct left 20,518,918, a 98.44% reduction. This is a matched-denominator operation comparison, not a controlled speed benchmark. These initial runs stopped after partial multi-anchor runs; first-anchor elapsed 64.215 s and 10.656 s. Last completed checkpoints 128.229 s and 52.342 s, respectively; work in the interrupted final partial anchors was not measured. Failed build attempts are preserved in the private reproduction archive.
- Full primary elapsed 38.483 s, alternate 58.861 s, direct check 1.972 s. Compiles primary 1.247 s and alternate 1.866 s. Reasoning, tool overhead and packaging not instrumented. Internal reproduction is not independent external acceptance. No prize claim, submission or payment.
- Next: seven incomplete attachments, where seven direct splices leave exactly seven core edges. The unrestricted conjecture and eventual proof ETA remain open.

### six.cpp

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
 vector<int> S,T,R,TR;
 for(int i=0;i<(int)b.size();i++){
  bool s=true,t=!clique[i];
  for(int j=0;j<i;j++)if((b[j]&b[i])==b[j]){if(type[b[i]]!=2&&type[b[j]]!=2)s=false;if(!clique[j])t=false;}
  if(s){S.push_back(i);if(orbit(b[i])==b[i])R.push_back(i);}
  if(t){T.push_back(i);if(orbit(b[i])==b[i])TR.push_back(i);}
 }
 fprintf(stderr,"single %zu repeated %zu single rep %zu repeated rep %zu\n",S.size(),T.size(),R.size(),TR.size());
 for(ll e:cycles)printf("HC %" PRIu64 "\n",e);


 vector<int> s,r;array<bool,L> starMask{};array<ll,L> M{};
 for(int i:S)s.push_back(b[i]);for(int i:R)r.push_back(b[i]);
 for(size_t i=0;i<b.size();i++){starMask[b[i]]=type[b[i]]==2;M[b[i]]=masks[i];}
 auto isStar=[&](int a){return starMask[a];};
 auto& C=cycles;

 auto free=[](ll p,ll q,ll r,ll s,ll e)->ll{
  ll U[]={p,q,r,s,p|q,p|r,p|s,q|r,q|s,r|s,p|q|r,p|q|s,p|r|s,q|r|s,p|q|r|s};
  int D[]={2,1,1,1,3,3,3,2,2,2,4,4,4,3,5};
  ll block=0;for(int i=0;i<15;i++){int n=size(U[i]);if(n<D[i])return 0;if(n==D[i])block|=U[i];}
  return e&~block;
 };
 using U=ll;
 constexpr int n=14;
#include "batch.inc"
}
```

### batch.inc

```cpp
 assert(s.size()==317&&r.size()==18);
 constexpr int FAST=48, full14=(1<<14)-1,Q=317;
 using B=array<U,5>;
 int at[L];fill(at,at+L,-1);
 for(int i=0;i<Q;i++)at[s[i]]=i;
 vector<B> tail(Q+1);for(int i=Q-1;i>=0;i--){tail[i]=tail[i+1];tail[i][i/64]|=1ULL<<(i%64);}
 vector<vector<B>> pairgood(FAST,vector<B>(1<<14));
 vector<array<int,Q>> cm(FAST);
 vector<vector<B>> nonempty(FAST,vector<B>(1<<14));
 vector<vector<int>> dup(FAST,vector<int>(1<<14,-1));
 vector<array<vector<B>,14>> singleton(FAST);
 int key[1<<14]={},keys=0;for(int j=0;j<=full14;j++)if(__builtin_popcount(j)==10)key[j]=keys++;
 for(int k=0;k<FAST;k++){
  U h=C[k];vector<U> E;while(h){E.push_back(h&-h);h&=h-1;}assert(E.size()==14);
  for(int i=0;i<Q;i++)for(int j=0;j<14;j++)if(M[s[i]]&E[j])cm[k][i]|=1<<j;
  for(int j=0;j<=full14;j++)if(__builtin_popcount(j)==10){int last[14];fill(last,last+14,-1);
   for(int i=0;i<Q;i++){int z=cm[k][i]&j;if(z)nonempty[k][j][i/64]|=1ULL<<(i%64);
    if(z&&(z&(z-1))==0){int u=__builtin_ctz(z);dup[k][j]=max(dup[k][j],last[u]);last[u]=i;}
   }
  }
  for(int b=0;b<14;b++){singleton[k][b].resize(keys);
   for(int j=0;j<=full14;j++)if(__builtin_popcount(j)==10&&(j>>b&1))for(int i=0;i<Q;i++)if((cm[k][i]&j)==1<<b)singleton[k][b][key[j]][i/64]|=1ULL<<(i%64);
  }
 }
 auto extend=[](U e,const array<U,6>& m)->bool{
  array<int,W> own;own.fill(-1);
  for(int i=0;i<6;i++){
   U seen=0;
   auto aug=[&](auto&& self,int v)->bool{
    for(U z=m[v]&e&~seen;z;z&=z-1){
     int b=__builtin_ctzll(z);if((seen>>b)&1)continue;seen|=1ULL<<b;
     if(own[b]<0||self(self,own[b])){own[b]=v;return true;}
    }
    return false;
   };
   if(!aug(aug,i))return false;
  }
  return true;
 };
 long long pref=0,total=0,fast=0,fall=0,slow=0,bad=0,rem=0,whole=0;
 vector<int> o(Q);for(int i=0;i<Q;i++)o[i]=orbit(s[i]);
 for(int av:r){int a=at[av];B allowed{};int suff[Q+1]={};for(int i=Q-1;i>=0;i--){bool yes=i!=a&&o[i]>=av;if(yes)allowed[i/64]|=1ULL<<(i%64);suff[i]=suff[i+1]+yes;}
  for(int b=0;b<Q-4;b++)if(b!=a&&o[b]>=av)for(int c=b+1;c<Q-3;c++)if(c!=a&&o[c]>=av)for(int d=c+1;d<Q-2;d++){
   if(a==d||o[d]<av)continue;
   int n=suff[d+1];if(n<2)continue;
   pref++;total+=n*(n-1)/2;
   B T=tail[d+1];for(int g=0;g<5;g++)T[g]&=allowed[g];
   int used=0;B cover[FAST];int lefts[FAST],ids[FAST];
   bool complete=false;
   for(int k=START;k>=0&&k<FAST;k+=STEP){
    ++fast;
    int a0=cm[k][a],b0=cm[k][b],c0=cm[k][c],d0=cm[k][d];
#ifndef EXACT
    int left=0;
    for(int x=a0;x&&!left;x&=x-1)for(int y=b0&~(x&-x);y&&!left;y&=y-1){
     int xy=(x&-x)|(y&-y);int z=c0&~xy;
     for(;z&&!left;z&=z-1){int w=d0&~(xy|(z&-z));if(w)left=full14&~(xy|(z&-z)|(w&-w));}
    }
    if(!left)continue;
    B G=nonempty[k][left];
#else
    int m[4]={a0,b0,c0,d0};int U4[16]={},block=0;bool ok=true;
    for(int v=1;v<16;v++){
      U4[v]=U4[v&(v-1)]|m[__builtin_ctz(v)];int sl=__builtin_popcount(U4[v])-__builtin_popcount(v);
      if(sl<0){ok=false;break;}
    }
    if(!ok)continue;
    // A final mask with >=2 outside every zero-slack union suffices in a pair of such masks.
    // At slack 1, require >=1 outside. At larger slack the pair adds no obligation.
    B G=T;
    for(int v=0;v<16;v++){
      int sl=__builtin_popcount(U4[v])-__builtin_popcount(v);
      if(sl==0){for(int g=0;g<5;g++)G[g]&=pairgood[k][full14&~U4[v]][g];}
      else if(sl==1){for(int g=0;g<5;g++)for(U z=G[g];z;z&=z-1)if(!(cm[k][64*g+__builtin_ctzll(z)]&~U4[v]))G[g]&=~(z&-z);}
    }
#endif
    U non=0,miss=0;for(int g=0;g<5;g++){G[g]&=T[g];non|=G[g];miss|=T[g]&~G[g];}
    if(!miss&&dup[k][left]<=d){complete=true;++whole;break;}
    if(non){cover[used]=G;lefts[used]=left;ids[used++]=k;}
    if(used>=12)break;
   }
   if(complete)continue;
   ++fall;

   for(int e=d+1;e<Q-1;e++)if(e!=a&&o[e]>=av){
    B pair=T;
    for(int j=0;j<used;j++)if(cover[j][e/64]>>(e%64)&1){
      int z=cm[ids[j]][e]&lefts[j];
      if(z&(z-1)){for(int g=e/64;g<5;g++)pair[g]&=~cover[j][g];}
      else {const B& same=singleton[ids[j]][__builtin_ctz(z)][key[lefts[j]]];
            for(int g=e/64;g<5;g++)pair[g]&=~(cover[j][g]&~same[g]);}
    }
    for(int g=e/64;g<5;g++){
     U z=pair[g];if(g==e/64){int bit=e%64;z&=bit==63?0:~((1ULL<<(bit+1))-1);}
     for(;z;z&=z-1){
      int f=g*64+__builtin_ctzll(z);++rem;
      array<U,6> m={M[av],M[s[b]],M[s[c]],M[s[d]],M[s[e]],M[s[f]]};bool ok=false;
      for(int k=0;k<(int)C.size();k++){++slow;if(extend(C[k],m)){ok=true;break;}}
      if(!ok){++bad;printf("BAD %d %d %d %d %d %d\n",av,s[b],s[c],s[d],s[e],s[f]);}
     }
    }
   }
  }
  fprintf(stderr,"anchor %d prefixes %lld conditions %lld whole %lld fast %lld fallback %lld pairs %lld slow %lld bad %lld sec %.3f\n",av,pref,total,whole,fast,fall,rem,slow,bad,sec());
 }

```

### audit.cpp

```cpp
#include <chrono>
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
 auto t=chrono::steady_clock::now(); auto sec=[&](){return chrono::duration<double>(chrono::steady_clock::now()-t).count();};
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
 for(int x:A)assert(M[x]);
 vector<U> C;set<U> unique;string s0;
 while(cin>>s0){if(s0!="HC"){getline(cin,s0);continue;}U e;cin>>e;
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


 assert(C.size()==8697);


 int L=1<<14;constexpr int W=35;vector<int> s=S,r=SR;auto orbit=least;
#include "audit.inc"
}
```

### audit.inc

```cpp
 assert(s.size()==317&&r.size()==18);
 constexpr int FAST=48, full14=(1<<14)-1,Q=317;
 using B=array<U,5>;
 vector<int> at(L,-1);
 for(int i=0;i<Q;i++)at[s[i]]=i;
 vector<B> tail(Q+1);for(int i=Q-1;i>=0;i--){tail[i]=tail[i+1];tail[i][i/64]|=1ULL<<(i%64);}
 vector<vector<B>> pairgood(FAST,vector<B>(1<<14));
 vector<array<int,Q>> cm(FAST);
 vector<vector<B>> nonempty(FAST,vector<B>(1<<14));
 vector<vector<int>> dup(FAST,vector<int>(1<<14,-1));
 vector<array<vector<B>,14>> singleton(FAST);
 int key[1<<14]={},keys=0;for(int j=0;j<=full14;j++)if(__builtin_popcount(j)==10)key[j]=keys++;
 for(int k=0;k<FAST;k++){
  U h=C[k];vector<U> E;while(h){E.push_back(h&-h);h&=h-1;}assert(E.size()==14);
  for(int i=0;i<Q;i++)for(int j=0;j<14;j++)if(M[s[i]]&E[j])cm[k][i]|=1<<j;
  for(int j=0;j<=full14;j++)if(__builtin_popcount(j)==10){int last[14];fill(last,last+14,-1);
   for(int i=0;i<Q;i++){int z=cm[k][i]&j;if(z)nonempty[k][j][i/64]|=1ULL<<(i%64);
    if(z&&(z&(z-1))==0){int u=__builtin_ctz(z);dup[k][j]=max(dup[k][j],last[u]);last[u]=i;}
   }
  }
  for(int b=0;b<14;b++){singleton[k][b].resize(keys);
   for(int j=0;j<=full14;j++)if(__builtin_popcount(j)==10&&(j>>b&1))for(int i=0;i<Q;i++)if((cm[k][i]&j)==1<<b)singleton[k][b][key[j]][i/64]|=1ULL<<(i%64);
  }
 }
 auto extend=[](U e,const array<U,6>& m)->bool{
  U un[64]{};
  for(int i=1;i<64;i++){
    un[i]=un[i&(i-1)] | (m[__builtin_ctz(i)]&e);
    if(__builtin_popcountll(un[i])<__builtin_popcount(i))return false;
  }
  return true;
 };
 long long pref=0,total=0,fast=0,fall=0,slow=0,bad=0,rem=0,whole=0;
 vector<int> o(Q);for(int i=0;i<Q;i++)o[i]=orbit(s[i]);
 for(int av:r){int a=at[av];B allowed{};int suff[Q+1]={};for(int i=Q-1;i>=0;i--){bool yes=i!=a&&o[i]>=av;if(yes)allowed[i/64]|=1ULL<<(i%64);suff[i]=suff[i+1]+yes;}
  for(int b=0;b<Q-4;b++)if(b!=a&&o[b]>=av)for(int c=b+1;c<Q-3;c++)if(c!=a&&o[c]>=av)for(int d=c+1;d<Q-2;d++){
   if(a==d||o[d]<av)continue;
   int n=suff[d+1];if(n<2)continue;
   pref++;total+=n*(n-1)/2;
   B T=tail[d+1];for(int g=0;g<5;g++)T[g]&=allowed[g];
   int used=0;B cover[FAST];int lefts[FAST],ids[FAST];
   bool complete=false;
   for(int k=START;k>=0&&k<FAST;k+=STEP){
    ++fast;
    int a0=cm[k][a],b0=cm[k][b],c0=cm[k][c],d0=cm[k][d];
    int mm[]={a0,b0,c0,d0},usedEdge[4]={},left=full14;
    auto push=[&](auto&& self,int j,int& seen)->bool{
      for(int z=mm[j]&~seen;z;z&=z-1){
        int bit=z&-z;if(bit&seen)continue;seen|=bit;
        int i=0;for(;i<4&&usedEdge[i]!=bit;i++);
        if(i==4||self(self,i,seen)){usedEdge[j]=bit;return true;}
      }
      return false;
    };
    for(int j=3;j>=0;j--){int z=0;if(!push(push,j,z)){left=0;break;}}
    if(!left)continue;
    for(int b:usedEdge)left^=b;
    B G=nonempty[k][left];
    U non=0,miss=0;for(int g=0;g<5;g++){G[g]&=T[g];non|=G[g];miss|=T[g]&~G[g];}
    if(!miss&&dup[k][left]<=d){complete=true;++whole;break;}
    if(non){cover[used]=G;lefts[used]=left;ids[used++]=k;}
    if(used>=12)break;
   }
   if(complete)continue;
   ++fall;

   for(int e=d+1;e<Q-1;e++)if(e!=a&&o[e]>=av){
    B pair=T;
    for(int j=0;j<used;j++)if(cover[j][e/64]>>(e%64)&1){
      int z=cm[ids[j]][e]&lefts[j];
      if(z&(z-1)){for(int g=e/64;g<5;g++)pair[g]&=~cover[j][g];}
      else {const B& same=singleton[ids[j]][__builtin_ctz(z)][key[lefts[j]]];
            for(int g=e/64;g<5;g++)pair[g]&=~(cover[j][g]&~same[g]);}
    }
    for(int g=e/64;g<5;g++){
     U z=pair[g];if(g==e/64){int bit=e%64;z&=bit==63?0:~((1ULL<<(bit+1))-1);}
     for(;z;z&=z-1){
      int f=g*64+__builtin_ctzll(z);++rem;
      array<U,6> m={M[av],M[s[b]],M[s[c]],M[s[d]],M[s[e]],M[s[f]]};bool ok=false;
      for(int k=0;k<(int)C.size();k++){++slow;if(extend(C[k],m)){ok=true;break;}}
      if(!ok){++bad;printf("BAD %d %d %d %d %d %d\n",av,s[b],s[c],s[d],s[e],s[f]);}
     }
    }
   }
  }
  fprintf(stderr,"anchor %d prefixes %lld conditions %lld whole %lld fast %lld fallback %lld pairs %lld slow %lld bad %lld sec %.3f\n",av,pref,total,whole,fast,fall,rem,slow,bad,sec());
 }

```

### verify.py

```python
from itertools import combinations,product
from pathlib import Path
from math import comb
from random import Random
from collections import Counter
G=set(range(14));Q=(1<<14)-1
E=[(i,j) for i,j in combinations(range(14),2) if j-i in {1,4,7,10,13}]
A=[{w for w in G if tuple(sorted((v,w))) in E} for v in G]
stars={sum(1<<v for v in A[u]|{u}) for u in G}
F=set()
for V in map(set,combinations(G,7)):
 m=sum(1<<x for x in V); n=sum(len(A[u]&V) for u in V)//2
 L=[];T=set(V)
 while T:
  r=T.pop();co=[r]
  for x in co:
   s=A[x]&T;T-=s;co.extend(s)
  L.append(co)
 if n!=7-len(L):continue
 tail=Q^m
 outside=[];z=tail
 while True:
  outside.append(z)
  if not z:break
  z=(z-1)&tail
 for X in product(*L):
  w=sum(1<<t for t in X)
  F.update(w|q for q in outside)
allowed=set(range(1,Q+1))-F
S=[]
for m in sorted(allowed):
 if m in stars:S.append(m);continue
 z=(m-1)&m
 while z:
  if z in allowed-stars:break
  z=(z-1)&m
 if not z:S.append(m)
def least(m):
 return min(sum(1<<((sign*i+t)%14) for i in G if m>>i&1) for sign in (-1,1) for t in G)
R=[m for m in S if least(m)==m]
assert len(S)==317 and len(R)==18
orbit={m:least(m) for m in S}
canonical=sum(comb(sum(orbit[m]>=a for m in S if m!=a),5) for a in R)
assert canonical==79586400457 and len(R)*comb(316,5)==457843945104
C=[int(l.split()[1]) for l in Path('canon.out').read_text().splitlines() if l.startswith('HC ')]
assert len(C)==8697 and len(set(C))==len(C)
M={u:sum(1<<i for i,(x,y) in enumerate(E) if ((u>>x)&(u>>y)&1)) for u in S}
def match(L):
 if not L:return True
 L=sorted(L,key=int.bit_count); m,*R=L
 while m:
  w=m&-m;m^=w
  if match([u&~w for u in R]):return True
 return False
rng=Random(123); stats=Counter()
for k in range(4096):
 a=rng.choice(R)
 allowed=[u for u in S if u!=a and orbit[u]>=a]
 P=[a]+rng.sample(allowed,5)
 for h in C:
  stats['visits']+=1
  if match([M[u]&h for u in P]):break
 else:raise AssertionError(P)
 stats['pass']+=1
assert 'BAD ' not in Path('canon.out').read_text()
print('canonical',canonical,'unreduced',len(R)*comb(316,5),'direct match',dict(stats))
```
