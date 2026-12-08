# Six distinct attachments supported on two lower templates in the C14 branch of WOW II #199

Founding research direction: BUGZ. AI-assisted proof and exact replay. 2026-12-08 04:30:21 UTC.

**Restricted theorem.** Let G be a finite simple 2-connected graph with no induced tree on eight vertices and with induced H=C14(1,4,7). Assume exactly six vertices outside H have nonempty proper neighborhoods in H, all six distinct. Define S as below. If the six actual neighborhoods can be lowered to at most two members of S, with exact closed neighborhoods represented only by themselves and no exact closed-neighborhood template used for any non-closed-neighborhood, then G has a Hamilton cycle. No bound on the total order of G. The criterion concerns containment in the *same six* actual neighborhoods, not a repeated actual-neighborhood assumption.

The [original WOW II #199](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/files/wowiiaii.pdf#page=118) asks for a Hamilton path under its tree-size/connectivity hypotheses. The [outer-layer path reduction used in C115](https://github.com/onethewar/sluts/blob/c6942f6d5846245534d77c8e02c5c1b5d0c5adcf/proofs/restricted-results/wowii-199-c14-six-incomplete-five-neighborhoods-2026-12-08.md#reduction) applies unchanged to the six incomplete vertices. It gives at most six disjoint outer paths with complete-to-H endpoints. It suffices to construct one cycle through H and the six incomplete attachments that retains six H-edges. The certificates below retain eight. The [earlier independent-complement criterion](https://github.com/onethewar/sluts/blob/62f891aee4eac2c10e60a25f74ec6c741aab6287/proofs/restricted-results/wowii-199-c14-six-distinct-independent-complement-2026-12-08.md) is used for some, but not all, minimum-template exceptions.

## Lower templates and first-stage proof

A nonempty mask in H is admissible if it never meets every component of a seven-vertex induced core forest exactly once. An actual neighborhood violating that property creates an induced eight-tree by adjoining its attachment. S consists of the 14 exact closed neighborhoods, plus minimal admissible non-closed-neighborhood masks under proper containment *among non-closed-neighborhood masks*. There are 317 templates. The convention on exact closed neighborhoods ensures that no exact closed-neighborhood mask can appear twice as a lower template in this six-distinct problem.

Use the dihedral symmetries to put one lower template into one of 18 representative positions; test the other among all 317, with both possible assignments of multiplicities allowed. In the single-template case no second mask is needed. Across 26,228 normalized conditions (not a count of unique graphs), the first program tests core Hamilton cycles. For two types with edge pools A and B and demands w and v, Hall reduces to |A|≥w, |B|≥v, |A∪B|≥w+v. Its second implementation independently constructs admissible masks by reverse forest enumeration and finds a matching by augmenting paths, also checking each supplied core cycle. Direct splicing covers 25,642 conditions. Another 568 satisfy the independent-complement capacity lemma, with a validated core cycle carrying enough slots for the non-cohort. Nine more use rotations or reflections of the integrated cycle from C115, with the lower masks checked. This leaves nine profiles.

## Distinctness lifts the remaining nine profiles

Fix a group of m distinct actual neighborhoods containing a lower mask M. The m sets of added vertices are distinct, and at most one is empty. Make a bipartite graph between these m sets and their possible added vertices, with membership as edges. Write r for its maximum matching size. By König's theorem there is a vertex cover of size r with i set-vertices and r−i added vertices. Thus all other m−i sets are subsets of the r−i added vertices in the cover. Distinctness gives m≤i+2^(r−i)≤2^r. The second inequality follows from 2^i−1≥i and 2^(r−i)≥1. Consequently we can choose one added vertex from each nonempty set so that at least ceil(log2 m) different added vertices are chosen: first keep the representatives of a maximum matching, then choose arbitrarily in the unmatched nonempty sets.

For m≥2, enumerate every multiset of these one-vertex additions and at most one zero addition, with at least ceil(log2 m) different nonzero choices. Within each equal-template group we can permute the labels: any actual family contains at least one of the enumerated configurations up to that relabeling. For a singleton the original lower mask suffices. It is safe that some enumerated choices have identical *lowered* masks or conflict with constraints across groups: this only makes the coverage test stronger. In the nine residual profiles this gives 15,583 cases. Every one has an explicit cycle in the graph consisting just of H and its attachment edges. The independent Python audit reconstructs the cases via the number of selected distinct extra vertices and positive multiplicity compositions, then checks that the cycle traverses each of the 20 vertices once, that every selected edge exists, and that eight core edges remain. Actual neighborhoods can only add edges to the checked cycle. Inserting the outer paths into retained core edges proves the theorem.

## Reproduce

Extract the named code blocks to their filenames. Use Python 3, a C++17 compiler and assertions enabled.

    g++ -O3 -std=c++17 two.cpp -o two && ./two > lower.txt
    g++ -O3 -std=c++17 audit.cpp -o audit && ./audit < lower.txt > audit.txt
    python generate.py
    g++ -O3 -std=c++17 expand.cpp -o expand && ./expand < cases.txt > result.txt
    python verify.py

Scorecard: 26,219/26,228 → 26,228/26,228 normalized conditions, +9, with 15,583/15,583 independently rechecked cycle witnesses for the new layer. The two earlier matching implementations both made 7,696,809 cycle/profile visits. New layer: 2,488,245 expanded DFS states, 0.850 s witness search, 0.083 s generation, 0.244 s audit, 0.414 s build. Earlier matching scans took 0.021 s and 0.664 s separately. Proof reasoning, source retrieval and packaging were not separately measured. Internal audit is not independent external replication. No prior-art priority, general-conjecture resolution or prize claim is made.

Next: find finite certificates for configurations requiring three or more minimal templates. The number of supported lower templates, not the number of actual neighborhoods, is the remaining axis in this six-distinct slice. No credible ETA for the general case.

### two.cpp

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

 long long n=0,pass=0,tries=0;
 for(int a:R)for(int z:S)for(int w=1;w<=6;w++){
  int v=6-w;
  if(!v && z!=S.front())continue;
  if(v&&z==a)continue;
  if(type[b[a]]==2&&w>1)continue;
  if(v>1&&type[b[z]]==2)continue;
  ++n;
  bool ok=false;
  for(int c=0;c<(int)cycles.size();c++){
   ++tries;
   ll P=masks[a]&cycles[c],Q=v?masks[z]&cycles[c]:0;
   if(size(P)>=w&&size(Q)>=v&&size(P|Q)>=6){ok=true;++pass;printf("OK %d %d %d %d %d\n",b[a],v?b[z]:0,w,v,c);break;}
  }
  if(!ok)printf("BAD %d %d %d %d\n",b[a],v?b[z]:0,w,v);
 }
 fprintf(stderr,"normalized %lld covered %lld residual %lld tries %lld seconds %.6f\n",n,pass,n-pass,tries,sec());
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

 assert(C.size()==8697);
 U united=0;for(U e:C)united|=e;assert(united==(1ULL<<ed.size())-1);
 auto match=[](const vector<U>& L){
  vector<U> hold(L.size());
  auto push=[&](auto&& self,int i,U &seen)->bool{
   for(U s;;){s=L[i]&~seen;if(!s)return false;U k=s&-s;seen|=k;
    int h=0;while(h<(int)hold.size()&&hold[h]!=k)++h;
    if(h==(int)hold.size()||self(self,h,seen)){hold[i]=k;return true;}
   }
  };
  for(int i=0;i<(int)L.size();++i){U seen=0;if(!push(push,i,seen))return false;}
  return true;
 };
 array<int,20> path={0,1,14,2,12,13,9,10,6,7,3,15,4,16,5,17,8,18,11,19};
 vector<vector<int>> P;
 for(int t=0;t<n;t++)for(int sign:{-1,1}){
  vector<int> edges; int inside=0;
  for(int i=0;i<20;i++){
    int x=path[i],y=path[(i+1)%20];
    if(x>=14){
     int j=(i+19)%20;int z=path[j];
     assert(z<14&&y<14);
     edges.push_back((1<<((t+sign*z+n)%n))|(1<<((t+sign*y+n)%n)));
    }else if(y<14){assert(m[x]>>y&1);++inside;}
  }
  assert(inside==8&&edges.size()==6);P.push_back(edges);
 }
 auto independent=[&](int a){int b=full^a;if(pc(b)!=5)return false;for(auto [i,j]:ed)if((b>>i&1)&&(b>>j&1))return false;return true;};
 long long tries=0;int count[4]={};
 for(int a:SR)for(int z:S)for(int w=1;w<=6;w++){
  int v=6-w;
  if(!v&&z!=S.front())continue;if(v&&z==a)continue;
  if(w>1&&star.count(a))continue;if(v>1&&star.count(z))continue;
  if(!v)z=0; // changes local value only; final iteration of innermost loop
  bool found=false;
  for(U h:C){
   ++tries;U A=M[a]&h,B=M[z]&h;vector<U> L(w,A);L.insert(L.end(),v,B);
   if(match(L)){found=true;break;}
  }
  int id=0;
  if(!found){
   id=1;
   if((w>=3&&independent(a)&&any_of(C.begin(),C.end(),[&](U h){return pc(h&M[z])>=v;})) ||
      (v>=3&&independent(z)&&any_of(C.begin(),C.end(),[&](U h){return pc(h&M[a])>=w;})))found=true;
  }
  if(!found){
   id=2;
   for(const auto& p:P){
    U A=0,B=0;for(int k=0;k<6;k++){if((p[k]&a)==p[k])A|=1ULL<<k;if((p[k]&z)==p[k])B|=1ULL<<k;}
    vector<U>L(w,A);L.insert(L.end(),v,B);if(match(L)){found=true;break;}
   }
  }
  if(!found)id=3;
  ++count[id];printf("%s %d %d %d %d %d\n",id==0?"OK":"BAD",a,z,w,v,id);
 }
 fprintf(stderr,"slots %d complement %d C112 %d left %d checks %lld edge-cover %zu cycles %zu\n",count[0],count[1],count[2],count[3],tries,ed.size(),C.size());
}

```

### generate.py

```python
from itertools import combinations_with_replacement, product
from pathlib import Path
from collections import Counter
profiles=[tuple(map(int,l.split()[1:5])) for l in Path('audit.txt').read_text().splitlines() if l.split()[5]=='3']
def configs(a,n):
 if n==0:return [()]
 if n==1:return [(a,)]
 bits=[1<<j for j in range(14) if not (a>>j&1)]
 need=(n-1).bit_length()
 return [tuple(a|b for b in xs) for xs in combinations_with_replacement([0]+bits,n)
         if xs.count(0)<=1 and len(set(xs)-{0})>=need]
out=open('cases.txt','w')
for i,(a,b,m,n) in enumerate(profiles):
 left=configs(a,m);right=configs(b,n)
 print(i,a,b,m,n,len(left),len(right),len(left)*len(right))
 for x,y in product(left,right): print(i,*(x+y),file=out)

```

### expand.cpp

```cpp
#include <cstdint>
#include <cstdio>
#include <vector>
#include <cstring>
#include <array>
#include <algorithm>
using namespace std;
constexpr int N=20,F=(1<<N)-1;
int A[N],p[N]; vector<int> unseen(1<<N); long long examined;
bool dfs(int U,int x,int k){ 
 if(!U)return A[x]&1;
 if(unseen[U]>>x&1)return false;
 if((A[0]&U)==0)return false;
 for(int W=U;W;W&=W-1){int y=__builtin_ctz(W),K=A[y]&(U|1<<x|1);if(!K||!(K&(K-1)))return false;}
 examined++;
 array<pair<int,int>,N> ord;int z=0;
 for(int W=A[x]&U;W;W&=W-1){int y=__builtin_ctz(W);ord[z++]={__builtin_popcount(A[y]&U),y};}
 sort(ord.begin(),ord.begin()+z);
 for(int i=0;i<z;i++){int y=ord[i].second;p[k]=y;if(dfs(U^(1<<y),y,k+1))return true;}
 unseen[U]|=1<<x;
 return false;
}

int main(){
 int id,ex[6],last=-1,yes=0,no=0;long long visited=0;
 while(scanf("%d%d%d%d%d%d%d",&id,&ex[0],&ex[1],&ex[2],&ex[3],&ex[4],&ex[5])==7){
  if(id!=last){if(last>=0)fprintf(stderr,"%d yes=%d no=%d work=%lld\n",last,yes,no,visited);last=id;yes=no=0;visited=0;}
  memset(A,0,sizeof(A));fill(unseen.begin(),unseen.end(),0);examined=0;
  for(int i=0;i<14;i++)for(int j=i+1;j<14;j++){int d=j-i;if(d==1||d==4||d==7||d==10||d==13){A[i]|=1<<j;A[j]|=1<<i;}}
  for(int i=14;i<20;i++)for(int j=0;j<14;j++)if(ex[i-14]>>j&1){A[i]|=1<<j;A[j]|=1<<i;}
  bool ok=dfs(F^1,0,1);if(ok)++yes;else ++no;visited+=examined;
  printf("%d",id);for(int x:ex)printf(" %d",x);printf(" %s %lld",ok?"YES":"NO",examined);
  if(ok)for(int x:p)printf(" %d",x);puts("");
 }
 if(last>=0)fprintf(stderr,"%d yes=%d no=%d work=%lld\n",last,yes,no,visited);
}

```

### verify.py

```python
from itertools import combinations,product
from pathlib import Path
from collections import Counter
def compositions(s,k):
 if k==0:
  if s==0:yield ()
  return
 for a in range(1,s-k+2):
  for t in compositions(s-a,k-1):yield (a,)+t
def variants(a,n):
 if n<=1:
  yield (a,)*n;return
 bits=[1<<i for i in range(14) if not a>>i&1]
 for z in (0,1):
  for k in range((n-1).bit_length(),n-z+1):
   for chosen in combinations(bits,k):
    for mul in compositions(n-z,k):
     yield (a,)*z+tuple(a|x for x,c in zip(chosen,mul) for _ in range(c))
def edge(x,y,N):
 if x>y:x,y=y,x
 if y<14:return (y-x)%14 in {1,4,7,10,13}
 return x<14 and bool(N[y-14]>>x&1)
profiles=[]
t=Counter()
for line in Path('audit.txt').read_text().splitlines():
 label,a,b,w,v,kind=line.split()
 t[int(kind)]+=1
 if kind=='3':profiles.append(tuple(map(int,(a,b,w,v))))
assert t=={0:25642,1:568,2:9,3:9}
want={(i,)+L+R for i,(a,b,w,v) in enumerate(profiles)
      for L,R in product(variants(a,w),variants(b,v))}
seen=set();ct=Counter()
for l in Path('result.txt').read_text().splitlines():
 a=l.split();key=tuple(map(int,a[:7]));i,*N=key
 assert key in want and key not in seen and a[7]=='YES'
 seen.add(key); C=list(map(int,a[9:]))
 assert sorted(C)==list(range(20))
 es=list(zip(C,C[1:]+C[:1]))
 assert all(edge(x,y,N) for x,y in es)
 assert sum(max(x,y)<14 for x,y in es)==8
 ct[i]+=1
assert want==seen and len(want)==15583
print('exact cases and cycle witnesses:',len(seen),'per profile:',sorted(ct.items()))

```
