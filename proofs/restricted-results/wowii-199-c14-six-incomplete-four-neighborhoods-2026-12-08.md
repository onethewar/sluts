# The C14 branch of WOW II 199 with six incomplete attachments and up to four core neighborhoods

Founding research direction: BUGZ. AI-assisted proof and exact replay. Recorded UTC 2026-12-08T03:02:22Z.

**Restricted theorem.** Let G be a finite simple 2-connected graph with no induced tree on eight vertices. Suppose it contains the induced circulant H=C14(1,4,7), with edges at differences ±1, ±4, 7 modulo 14. Suppose exactly six vertices outside H have nonempty proper neighborhoods in H, and these six vertices have at most four different actual neighborhoods in H. Then G has a Hamilton cycle. No bound is imposed on |V(G)|.

The [published three-neighborhood proof](https://github.com/onethewar/sluts/blob/1567be2ad8cb43a39fb69e4b3b0ef68eee4d9441/proofs/restricted-results/wowii-199-c14-six-incomplete-three-neighborhoods-2026-12-08.md) handles at most three. This extends a restricted branch of the [original conjecture](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/files/wowiiaii.pdf#page=118), which gives a Hamilton path under tree(G)−2≤κ(G). It does not settle the original conjecture, or six incomplete attachments with five or six different core neighborhoods.

## Graph reduction

By the [outer-layer structure result](https://github.com/onethewar/sluts/blob/000ce1bbdf7f7e663b0b4ca66a8df444878619de/proofs/restricted-results/wowii-199-c14-outer-layer-structure-2026-12-07.md), the part outside H and the six attachments is covered by at most six vertex-disjoint paths with endpoints complete to H. Specifically, each second-layer clique threads through two distinct ports, unused complete ports give singleton paths, and merging paths along adjacent endpoints leaves at most six: one endpoint from each of seven surviving paths and any core vertex would otherwise induce an eight-star. There is no third layer.

Use the previous paper's lower-mask rules. For clarity: an admissible nonempty mask must not intersect every component of an induced seven-vertex core forest in exactly one vertex, for otherwise its attachment makes an induced eight-tree. An admissible mask is called threadable if it meets some induced six-vertex core tree in a single vertex. In that case attachments with this exact mask form a clique, because two nonadjacent copies would add two leaves and form an induced eight-tree. Collapse every repeated threadable group to one path; the other groups keep their multiplicities. If a group has effective size one, lower its mask to a member of S, the 14 exact closed core neighborhoods plus the 303 minimal admissible non-closed-neighborhood masks, preserving the exact closed-neighborhood classification. If a group still has size ≥2, lower to its contained inclusion-minimal admissible nonthreadable mask from T, a set of 448. Lowering means restricting the available core endpoints, not asserting an adjacency between attachments. Different groups may have the same lower mask unless it is an exact closed core neighborhood, which would require the same actual neighborhood.

For exactly four actual groups, the effective count profiles (in decreasing order) are precisely subcases of (3,1,1,1), (2,2,1,1), (2,1,1,1), (1,1,1,1). Normalize the first lower mask to a dihedral representative (24 for T, 18 for S). Sort the final equal-size singleton groups. We allow the second repeated group in (2,2,1,1) to be any member of T; this overcounts harmlessly. The four-profile census is therefore a covering of the actual cases, not a count of distinct graphs.

## Finite certificate

For a fixed core Hamilton cycle, the eligible list for any lower mask consists of its cycle edges with both endpoints in the mask. A system of distinct representative edges exists exactly when, for each of the 15 nonempty subsets of the four group types, the union contains at least the sum of their effective counts. This is Hall's condition, since each group consists of indistinguishable lists and using fewer copies only decreases the subset demand. If found, splice the individual attachments or clique paths onto the designated edges. The resulting cycle retains at least eight edges of the core, enough for the six other paths.

The executable certificate covers 895,167,801 normalized conditions across the four shapes (128,521,944; 541,782,528; 128,521,944; 96,341,385). The ordinary edge-list method resolves 895,167,793; eight failures are listed below. All have total effective count six, so no group needs clique expansion.

    2367 2343 2361 2367 ; 3 1 1 1
    2367 2343 2367 2367 ; 3 1 1 1
    2367 2361 2367 2367 ; 3 1 1 1
    2367 2367 2367 2367 ; 3 1 1 1
    2367 2367 2343 2361 ; 2 2 1 1
    2367 2367 2343 2367 ; 2 2 1 1
    2367 2367 2361 2367 ; 2 2 1 1
    2367 2367 2367 2367 ; 2 2 1 1

Number the six attachments 14,…,19 consecutively in group order. Take the cycle from the previous paper,
0 1 14 2 12 13 9 10 6 7 3 15 4 16 5 17 8 18 11 19 0,
with the same labels for all eight rows. For each row, the checker verifies that all twenty vertices occur once and all twelve attachment-to-core edges lie in the listed lower masks. There are no edges between attachments in this certificate. Each cycle has eight remaining core edges. Splice in the at-most-six complete-port paths. All edges certified at lower masks are valid at actual masks, which finishes the proof.

## Reproduce

Save the two code blocks as four.cpp and audit.cpp. Keep assertions enabled.

    g++ -O3 -mpopcnt -std=c++17 four.cpp -o four
    ./four > four.txt
    g++ -O3 -mpopcnt -std=c++17 audit.cpp -o audit
    ./audit < four.txt

If POPCNT is unavailable, omit -mpopcnt; it affects speed only.
The first program enumerates core cycles and uses the fifteen Hall
inequalities. The verifier independently generates forbidden masks
by reversing the forest test, derives the lower sets by submask
enumeration, validates each core cycle, and uses augmenting-path
matching over replicated lists. It does not need to assume the cycle
list is complete because it checks an explicit repair for every row
for which the supplied cycles fail. This is independent computational
replay, not external review or a claim to the general problem.

Measured wall: primary 5.696 s, audit 38.820 s (builds 0.822 s and
1.485 s). Both evaluated 915,221,164 row/cycle combinations; the
audit counted 11,072,686,581 augmenting-edge visits. Retrieval,
proof work and packaging were not separately timed. The gain is
coverage of a fourth neighborhood, not a runtime comparison
against the three-neighborhood proof.

Next: five distinct neighborhoods, using batched possible final edges
to reduce repeated matching; then unrestricted six. No reliable ETA
for the unrestricted conjecture and no prize claim.

### four.cpp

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
 long long cases=0,ns=0,failed=0,tested[4]{},bad[4]{};
 auto run=[&](int a,int b0,int c,int d,int w,int x,int y,int z,int id){
  int key[4]={a,b0,c,d};for(int u=0;u<4;u++)for(int v=0;v<u;v++)if(key[u]==key[v]&&type[b[key[u]]]==2)return;
  ++cases;++tested[id];
  ll A=masks[a],B=masks[b0],C=masks[c],D=masks[d];
  for(ll h:cycles){
   ns++;
   ll p=A&h,q=B&h,r=C&h,s=D&h;
   if(size(p)<w||size(q)<x||size(r)<y||size(s)<z)continue;
   if(size(p|q)<w+x||size(p|r)<w+y||size(p|s)<w+z||size(q|r)<x+y||size(q|s)<x+z||size(r|s)<y+z)continue;
   if(size(p|q|r)<w+x+y||size(p|q|s)<w+x+z||size(p|r|s)<w+y+z||size(q|r|s)<x+y+z||size(p|q|r|s)<w+x+y+z)continue;
   return;
  }
  ++failed;++bad[id]; printf("BAD %d %d %d %d %d %d %d %d\n",b[a],b[b0],b[c],b[d],w,x,y,z);
 };
 for(int a:U)for(int i=0;i<(int)S.size();i++)for(int j=i;j<(int)S.size();j++)for(int k=j;k<(int)S.size();k++)run(a,S[i],S[j],S[k],3,1,1,1,0);
 for(int a:U)for(int e:T)for(int j=0;j<(int)S.size();j++)for(int k=j;k<(int)S.size();k++)run(a,e,S[j],S[k],2,2,1,1,1);
 for(int a:U)for(int i=0;i<(int)S.size();i++)for(int j=i;j<(int)S.size();j++)for(int k=j;k<(int)S.size();k++)run(a,S[i],S[j],S[k],2,1,1,1,2);
 for(int a:R)for(int i=0;i<(int)S.size();i++)for(int j=i;j<(int)S.size();j++)for(int k=j;k<(int)S.size();k++)run(a,S[i],S[j],S[k],1,1,1,1,3);
 fprintf(stderr,"rows %lld trials %lld bad %lld seconds %.5f\n",cases,ns,failed,sec());
 for(int i=0;i<4;i++)fprintf(stderr,"shape %d rows %lld bad %lld\n",i,tested[i],bad[i]);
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
 set<array<int,8>> residual;
 long long rows=0,trial=0,add=0;
 auto classify=[&](int a,int b,int c,int d,int w,int x,int y,int z){
  int Z[4]={a,b,c,d};for(int i=0;i<4;i++)for(int j=0;j<i;j++)if(Z[i]==Z[j]&&star.count(Z[i]))return;
  ++rows;
  array<U,6> mask{};for(int i=0;i<w+x+y+z;i++)mask[i]=M[i<w?a:i<w+x?b:i<w+x+y?c:d];
  bool found=false;
  for(U e:C){
   ++trial;int own[35];fill(begin(own),end(own),-1);
   auto augment=[&](auto&&f,int v,U&seen)->bool{
    U t=mask[v]&e&~seen;
    while((t&=~seen)){int j=low(t);t&=t-1;seen|=1ULL<<j;++add;
     if(own[j]<0||f(f,own[j],seen)){own[j]=v;return true;}
    }return false;
   };
   bool ok=true;for(int i=0;i<w+x+y+z;i++){U seen=0;if(!augment(augment,i,seen)){ok=false;break;}}
   if(ok){found=true;break;}
  }
  if(!found)residual.insert({a,b,c,d,w,x,y,z});
 };
 for(int a:TR)for(int i=0;i<(int)S.size();i++)for(int j=i;j<(int)S.size();j++)for(int k=j;k<(int)S.size();k++)classify(a,S[i],S[j],S[k],3,1,1,1);
 for(int a:TR)for(int e:T)for(int j=0;j<(int)S.size();j++)for(int k=j;k<(int)S.size();k++)classify(a,e,S[j],S[k],2,2,1,1);
 for(int a:TR)for(int i=0;i<(int)S.size();i++)for(int j=i;j<(int)S.size();j++)for(int k=j;k<(int)S.size();k++)classify(a,S[i],S[j],S[k],2,1,1,1);
 for(int a:SR)for(int i=0;i<(int)S.size();i++)for(int j=i;j<(int)S.size();j++)for(int k=j;k<(int)S.size();k++)classify(a,S[i],S[j],S[k],1,1,1,1);
 const set<array<int,8>> expected={
 {2367,2343,2361,2367,3,1,1,1},{2367,2343,2367,2367,3,1,1,1},{2367,2361,2367,2367,3,1,1,1},{2367,2367,2367,2367,3,1,1,1},
 {2367,2367,2343,2361,2,2,1,1},{2367,2367,2343,2367,2,2,1,1},{2367,2367,2361,2367,2,2,1,1},{2367,2367,2367,2367,2,2,1,1}
 };
 assert(residual==expected&&rows==895167801);
 const array<int,20> P={0,1,14,2,12,13,9,10,6,7,3,15,4,16,5,17,8,18,11,19};
 for(auto [a,b,c,d,w,x,y,z]:expected){
  assert(w+x+y+z==6);
  array<int,6> Mv{};for(int i=0;i<6;i++)Mv[i]=i<w?a:i<w+x?b:i<w+x+y?c:d;
  array<int,6> order{14,15,16,17,18,19};
  bool found=false;
  do{
   int used=0,core=0;bool yes=true;
   for(int i=0;i<20;i++){
    int u=P[i],v=P[(i+1)%20];if(u>=14)u=order[u-14];if(v>=14)v=order[v-14];
    assert(0<=u&&u<20&&!(used>>u&1));used|=1<<u;
    if(u>v)swap(u,v);
    if(v<14){assert(m[u]>>v&1);++core;}
    else{assert(u<14);if(!(Mv[v-14]>>u&1))yes=false;}
   }
   assert(used==(1<<20)-1&&core==8);
   if(yes){found=true;printf("repair %d %d %d %d %d %d %d %d :",a,b,c,d,w,x,y,z);
    for(int k:order)printf(" %d",k);
    puts("");break;}
  }while(next_permutation(order.begin(),order.end()));
  assert(found);
 }
 printf("forests7 %d trees6 %zu cycles %zu rows %lld trials %lld augment_edges %lld repaired %zu\n",forest7,T6.size(),C.size(),rows,trial,add,expected.size());
}

```
