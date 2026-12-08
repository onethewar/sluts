# Three lower templates yield Hamilton cycles in the C14 branch of WOW II #199

Founding research direction: BUGZ. AI-assisted proof and exact replay. Verified 2026-12-08 05:01:37 UTC.

**Restricted theorem.** Let G be finite, simple, 2-connected, with no induced tree on eight vertices, and let H be an induced C14(1,4,7). Suppose exactly six vertices outside H have nonempty proper neighborhoods in H. Let S be the 317 lower templates defined in the [two-template theorem](https://github.com/onethewar/sluts/blob/51d67678f51054d27efedeaaf5cf4620b5d71292/proofs/restricted-results/wowii-199-c14-six-distinct-two-lower-templates-2026-12-08.md). Suppose the six neighborhoods contain a selection of lower templates from S using exactly three different templates. Require each exact closed-neighborhood template to be used at most once; as in the earlier selection rule, only use an exact closed-neighborhood template for that same actual neighborhood. Then G is Hamiltonian, with no total-order bound. For this three-template theorem, the six actual neighborhoods need not be distinct beyond the stated conditions. With the earlier two-template theorem, the six-distinct case is covered whenever at most three lower templates suffice. Neither result establishes unrestricted [WOW II #199](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/files/wowiiaii.pdf#page=118).

## Proof

As in the [six-attachment outer-layer reduction](https://github.com/onethewar/sluts/blob/c6942f6d5846245534d77c8e02c5c1b5d0c5adcf/proofs/restricted-results/wowii-199-c14-six-incomplete-five-neighborhoods-2026-12-08.md#reduction), all other vertices lie in at most six disjoint paths with endpoints complete to H. It suffices to construct a Hamilton cycle on H plus the six attachment labels with at least six retained core edges. Here all certificates leave eight.

The search works on the lower templates only: remove all attachment–attachment edges and retain only the chosen core-neighbor mask. The 317 templates are the 14 closed stars and the 303 minimal nonstar admissible masks. The admissibility test forbids masks that meet every component of a seven-core-vertex induced forest in exactly one vertex, which would yield an induced eight-tree with the attachment. Anchor one template by a dihedral symmetry; there are 18 representatives. Take an unordered pair of *different* other templates, both different from the anchor. Assign positive multiplicities summing to six with no repeated exact star. Every input to the theorem is covered, although these normalized conditions are not unique graphs.

For a fixed Hamilton cycle in H, let A, B, C be the pools of cycle edges with both ends in each of the three templates. With demands w, v, t, the six identical-within-group lists admit a matching just when the seven nonempty subsets of types satisfy Hall's inequality: their union size is at least the corresponding summed demand. Partial subsets of one type need no additional test; including all its copies gives its strongest inequality. Shifting each attachment into its designated edge gives the required cycle. Of the 8,202,672 normalized conditions, 8,202,663 pass this direct-splicing test. A second program reconstructs S from reverse forest enumeration and tests matching by augmenting paths instead of seven union inequalities. It checks the core cycles and reproduces exactly the same nine exceptions. An independent star/nonstar count reproduces the denominator.

For each exception, an integrated Hamilton cycle exists on the lower graph itself, where consecutive core neighbors through an attachment need not be adjacent in H. Supply the nine explicit cycles below, the first six entries of each line after its index giving the masks for labels 14–19. The verifier checks every edge and vertex and exactly eight retained core edges. No extra vertex in an actual mask and no additional relation between actual neighborhoods is used. Thus every tested condition gives a certificate; inserting the outer paths into retained H-edges proves the stated restricted theorem.

## Verification and scope

BEFORE→AFTER: direct placement 8,202,663/8,202,672 → full placement 8,202,672/8,202,672, +9. Both matching scans made 32,867,103 visits. Wall: primary build .783 s, primary .097 s, audit build 1.516 s, audit 1.001 s, certificate generation build .306 s and run .004 s, independent denominator/cycle script .023 s. Source retrieval and packaging not separately measured. This is an internally audited finite core reduction and unbounded-order restricted proof, not external replication, prize eligibility or payment. No private information or new payment involved.

Next after rotating other frontiers: handle four lower templates with two-pending-template Hall batching, then direct integrated-cycle repair before expanding masks. No defensible ETA for the unrestricted problem.

## Reproduce

Extract the code and data blocks. Compile with assertions on. Native compiler optimization is not required.

    g++ -O3 -std=c++17 three.cpp -o three
    ./three > primary.txt
    g++ -O3 -std=c++17 audit.cpp -o audit
    ./audit < primary.txt > audit.txt
    python verify0.py

The archive also includes the search generator for the nine witnesses. A subordinate exploratory test of extra-vertex expansions was not needed for the proof and is not counted as a proof improvement.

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


 vector<int> s,r;array<bool,L> starMask{};array<ll,L> M{};
 for(int i:S)s.push_back(b[i]);for(int i:R)r.push_back(b[i]);
 for(size_t i=0;i<b.size();i++){starMask[b[i]]=type[b[i]]==2;M[b[i]]=masks[i];}
 auto test=[](ll p,ll q,ll r,int a,int b,int c){
  return size(p)>=a&&size(q)>=b&&size(r)>=c&&size(p|q)>=a+b&&size(p|r)>=a+c&&size(q|r)>=b+c&&size(p|q|r)>=a+b+c;
 };
 auto run=[&](ll p,ll q,ll r,int a,int b,int c){return test(p,q,r,a,b,c);};
 auto isStar=[&](int a){return starMask[a];};
 auto& C=cycles;
#include "drive.inc"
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
 vector<int> s=S,r=SR;
 auto run=[](U p,U q,U r,int a,int b,int c){
  U A[6],used[6]={};int cursor=0;
  for(int i=0;i<a;i++) A[cursor++]=p;
  for(int i=0;i<b;i++) A[cursor++]=q;
  for(int i=0;i<c;i++) A[cursor++]=r;
  auto push=[&](auto&& self,int i,U &seen)->bool{
   for(U s;;){s=A[i]&~seen;if(!s)return false;U k=s&-s;seen|=k;
    int j=0;while(j<6&&used[j]!=k)++j;
    if(j==6||self(self,j,seen)){used[i]=k;return true;}
   }
  };
  for(int i=0;i<cursor;i++){U z=0;if(!push(push,i,z))return false;}
  return true;
 };
 auto isStar=[&](int a){return star.count(a)>0;};
#include "drive.inc"
}

```

### drive.inc

```cpp
 long long visit=0,yes=0,no=0,triples=0,ncombo=0;
 for(int a:r)for(int i=0;i<(int)s.size();i++)for(int j=i+1;j<(int)s.size();j++){
  int b=s[i],c=s[j];if(a==b||a==c)continue;
  ++triples;
  int w[10],v[10],t[10],n=0, pending=0;
  for(int x=1;x<=4;x++)for(int y=1;y<=5-x;y++){
   int z=6-x-y;
   if((x>1&&isStar(a))||(y>1&&isStar(b))||(z>1&&isStar(c)))continue;
   w[n]=x;v[n]=y;t[n]=z;pending|=1<<n;++n;
  }
  ncombo+=n;
  for(auto h:C){
   if(!pending)break;
   auto p=M[a]&h,q=M[b]&h,r=M[c]&h;
   for(int need=pending;need;need&=need-1){
    int z=__builtin_ctz(need);++visit;
    if(run(p,q,r,w[z],v[z],t[z]))pending^=1<<z;
   }
  }
  for(int k=0;k<n;k++)if(pending>>k&1){
   ++no;printf("BAD %d %d %d %d %d %d\n",a,b,c,w[k],v[k],t[k]);
  }else ++yes;
 }
 fprintf(stderr,"triple %lld profiles %lld yes %lld no %lld visits %lld\n",triples,ncombo,yes,no,visit);

```

### zeroresult.txt

```
0 2343 2361 2367 2367 2367 2367 YES 19 0 7 6 10 9 13 12 2 14 1 16 3 15 5 17 8 18 4 11 19
1 2343 9372 9406 9406 9406 9406 YES 19 0 14 8 9 5 12 11 1 16 4 15 2 6 7 17 10 18 3 19 13
2 2343 9372 10543 10543 10543 10543 YES 19 0 4 15 7 6 10 9 13 12 5 14 8 16 3 17 2 18 1 11 19
3 2343 10543 10543 10543 10543 12873 YES 19 0 4 3 7 6 10 9 19 12 13 15 2 14 5 16 8 17 1 11 18
4 2343 12873 14923 14923 14923 14923 YES 19 0 4 5 14 8 7 11 10 3 2 1 16 6 15 9 17 12 18 13 19
5 2343 14628 14631 14631 14631 14631 YES 19 0 4 3 7 6 10 9 13 15 2 14 5 16 1 17 8 18 11 12 19
6 2367 2367 2367 2367 2343 2361 YES 19 0 7 6 10 9 13 12 2 18 1 14 3 15 5 16 8 17 4 11 19
7 2429 2429 2429 2429 2361 4686 YES 19 0 7 6 10 9 13 12 19 1 2 14 3 15 5 16 8 17 4 11 18
8 2429 2429 2429 2429 2361 9444 YES 19 0 1 2 9 10 19 13 12 5 18 3 7 6 14 8 15 4 16 11 17

```

### verify0.py

```python
from pathlib import Path
from collections import Counter
from itertools import combinations
profiles=[tuple(map(int,l.split()[1:])) for l in Path('audit.txt').read_text().splitlines()]
assert Path('audit.txt').read_text()==''.join(l+'\n' for l in Path('primary.txt').read_text().splitlines() if l.startswith('BAD '))
assert len(profiles)==len(set(profiles))==9
# One representative star and 17 nonstars; 14 stars and 303 nonstars.
# The other two templates are an unordered pair chosen outside the anchor.
def choose(n,k):
 return __import__('math').comb(n,k)
expected=0
for sa,na in ((0,17),(1,1)):
 for sb in range(2):
  for sc in range(2):
   if sb>sc:continue
   left=[303-(1-sa),14-sa]
   ways=choose(left[sb],2) if sb==sc else left[sb]*left[sc]
   # If pair has one star and one nonstar, the number of profiles does not
   # depend on which mask sorts first, by permutation of multiplicities.
   ww=sum(x+y+z==6 and all(not s or t==1 for s,t in zip((sa,sb,sc),(x,y,z)))
          for x in range(1,5) for y in range(1,5) for z in range(1,5))
   expected+=na*ways*ww
assert expected==8202672
seen=set()
for l in Path('zeroresult.txt').read_text().splitlines():
 a=l.split();i,*N=map(int,a[:7]);C=list(map(int,a[9:]))
 assert i not in seen and a[7]=='YES';seen.add(i)
 p=profiles[i];assert N==sum(([m]*w for m,w in zip(p[:3],p[3:])),[])
 assert sorted(C)==list(range(20))
 edges=list(zip(C,C[1:]+C[:1]))
 for x,y in edges:
  x,y=sorted((x,y))
  assert (y-x in {1,4,7,10,13}) if y<14 else (x<14 and N[y-14]>>x&1)
 assert sum(max(x,y)<14 for x,y in edges)==8
assert seen==set(range(9))
print('Independent denominator:',expected,'exact lower-cycle witnesses:',len(seen))

```
