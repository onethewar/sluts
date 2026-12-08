# WOW II #199: no cap on the number of dense attachment neighborhoods
Founding research direction: BUGZ. AI-assisted proof and exact replay. Recorded 2026-12-08T17:01:23Z.

## Restricted theorem

Let G be a finite simple 2-connected graph containing an induced H=C14(1,4,7), with no induced tree on eight vertices. Assume that every exterior vertex with a nonempty proper neighborhood in H has at least ten neighbors in H. Then G has a Hamilton cycle. There is no bound on the number of distinct such neighborhoods, the number of incomplete vertices or the number of exterior vertices in all. This is distinct from the prior [at-most-three-neighborhood result](https://github.com/onethewar/sluts/blob/60805ccc27a86f0b1054c2429cd918111e52af2b/proofs/restricted-results/wowii-199-c14-three-neighborhoods-2026-12-08.md), which did not require density. The [original #199](https://www.uhd.edu/documents/academics/sciences/ind-radius-hamiltonian-pathsdec.pdf#page=29) asks for a Hamilton path under a more general hypothesis and is not settled.

## A. The denser endpoint count replaces a common-root condition

Cover the incomplete vertices by disjoint paths in their induced subgraph. Start with singletons and merge paths whenever two distinct paths have adjacent endpoints; stop when none can be merged. One endpoint chosen from every path gives an independent set. Each chosen vertex has at least ten neighbors on H, and each vertex of H has at most six such independent neighbors: seven would produce an induced eight-vertex star. Counting the incidences proves that there are at most floor((14·6)/10)=8 paths. The same star test applies to any collection of distinct paths with a shared vertex in one chosen endpoint neighborhood. No pairwise-neighborhood admissibility check is needed for this argument.

## B. Every incomplete path gets a distinct splice edge

Use the natural Hamilton cycle (0,1,...,13,0) of H. For a path with endpoint masks A and B, call a cycle edge eligible if its endpoints belong respectively to A and B, in either order. For a singleton take A=B.

- If A=B, its complement M has size at most four. At most 2|M|≤8 edges touch M, so the path accepts at least six edges.
- If A≠B, write c=|(H\A)∩(H\B)|≤3, with disjoint differences U=(H\A)\(H\B) and V=(H\B)\(H\A). An edge is ineligible precisely when it touches a vertex missing from both masks, or both its ends are in U, or both in V. This is the direct failure of both assignments of its endpoints. At most 2c edges touch the shared complement. Each proper subset W of the cycle induces a forest of paths with at most max(|W|−1,0) edges, and |U|,|V|≤4−c. Hence at most 2c+2(3−c)=6 edges are ineligible and at least eight are eligible.

Now consider any nonempty collection of paths and the pool S of edges eligible for at least one of them. If |S|≥8, it is large enough for all paths. Otherwise every path in the collection has equal endpoint masks and 6≤|S|≤7. If |S|=6, each path accepts all six edges, so all masks contain a shared vertex (for example either endpoint of an edge of S). The star bound gives at most six paths. If |S|=7 and S contains consecutive cycle edges, their shared vertex belongs to every mask: each path accepts at least six of the seven edges, including at least one from that consecutive pair. Again the star bound applies. Finally, if the seven edges in S are pairwise disjoint, they form one of the two alternating perfect matchings of the 14-cycle. The complement is also a perfect matching; for any path's mask to accept no edge of that complementary matching its omitted vertices must hit all seven disjoint edges, contradicting that at most four are omitted.

Thus every collection satisfies Hall's inequality, including every number of repeated endpoint types. Assign distinct splice edges and insert the incomplete paths, in the matching orientation.

## C. Complete the rest of the outside layer

The [previous outer-layer theorem](https://github.com/onethewar/sluts/blob/000ce1bbdf7f7e663b0b4ca66a8df444878619de/proofs/restricted-results/wowii-199-c14-outer-layer-structure-2026-12-07.md) gives that the vertices at distance two from H form clique components, each with its own disjoint set of full-to-H first-layer neighbors, all adjacent to every vertex of that clique. There is no third layer, and each of the neighbor sets has size at least the connectivity, hence at least two. For each clique choose two distinct neighbors as endpoints and list its clique vertices between them in any order. Add each unused full-to-H vertex as a singleton. These paths cover precisely the remaining exterior vertices and have endpoints complete to H. Merging paths with adjacent endpoints preserves complete endpoints. Seven pairwise nonadjacent chosen complete endpoints would form an induced eight-star with any H vertex, so the resulting cover uses at most six paths. At least 14−8=6 original cycle edges remain after the incomplete splices. Insert the remaining paths there. All vertices of G now lie on one Hamilton cycle.

## Verification and evidence

The proof is analytic, with a separate exact C++ audit of every mask allowed by density on the fixed cycle, without prefiltering by core admissibility. For unequal masks it compares literal endpoint tests with a cyclic shift formula for forbidden edges. Separately it checks all pools of size six or seven by explicitly intersecting the masks of all eligible loop types trapped in the pool. The inner star reason and the outer-layer hypotheses are part of the paper proof, not inferred from finite tests. See command below. The full conjecture remains open; no priority or outside review is claimed. Remaining core-specific work: four or more arbitrary neighborhoods that include low-degree masks, and mixed-density variants.

```sh
g++ -O3 -std=c++17 verify.cpp -o verify && ./verify
```

```cpp
#include <cassert>
#include <cstdint>
#include <iostream>
#include <vector>
using namespace std;
constexpr unsigned n=14,F=(1u<<n)-1;
int pop(unsigned x) {return __builtin_popcount(x);}
unsigned next(unsigned x){return ((x<<1)&F)|(x>>(n-1));}
unsigned accepted(unsigned a,unsigned b) {
 unsigned e=0;
 for(unsigned i=0;i<n;i++){
  unsigned ia=1u<<i,ib=1u<<((i+1)%n);
  if(((a&ia)&&(b&ib))||((a&ib)&&(b&ia)))e|=ia;
 }
 return e;
}
int main(){
 vector<unsigned> masks,loops;
 for(unsigned a=1;a<F;a++)if(pop(a)>=10){masks.push_back(a);auto e=accepted(a,a);assert(pop(e)>=6);loops.push_back(e);}
 unsigned long long pairs=0;
 for(unsigned i=0;i<masks.size();i++)for(unsigned j=0;j<i;j++){
  unsigned e=accepted(masks[i],masks[j]);assert(pop(e)>=8);
  unsigned a=F^masks[i], b=F^masks[j], c=a&b,u=a&~b,v=b&~a;
  unsigned bad=c|next(c)|(u&next(u))|(v&next(v));
  unsigned e2=((e<<1)&F)|(e>>(n-1));
  assert((F^e2)==bad);pairs++;
 }
 unsigned pools=0,occupied=0,placements=0,pool6=0,pool7=0;
 for(unsigned s=1;s<=F;s++)if(pop(s)==6||pop(s)==7){
  ++pools;
  unsigned common=F,num=0;
  for(unsigned i=0;i<masks.size();i++)if((loops[i]&s)==loops[i]){common&=masks[i];num++;}
  if(num){
   assert(common!=0);
   if(pop(s)==6)++pool6;else ++pool7;
   occupied++;placements+=num;
  }
 }
 cout<<"masks "<<masks.size()<<" pairs "<<pairs<<" pools "<<pools<<" occupied "<<occupied<<" placements "<<placements<<" (size-six "<<pool6<<", size-seven "<<pool7<<")\n";
 assert(masks.size()==1470&&pairs==1079715&&pools==6435);
}
```
