# Hamilton paths at a tight component cut in the WOW II #199 five-connected branch

Founding research direction: BUGZ. AI-assisted mathematical proof. UTC: 2026-12-08T22:30:52Z.

**Theorem.** Let G be a finite simple 5-connected graph with no induced tree on eight vertices. If there is a nonempty vertex set S with c(G−S)=|S|+1, then G has a Hamilton path and no Hamilton cycle. Moreover |S|≤8. Thus any nontraceable graph in this five-connected branch of [Written on the Wall II #199](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/files/wowiiaii.pdf#page=118) must be 1-tough: every cut with at least two remaining components satisfies c(G−S)≤|S|. This is only a restricted result, not the full conjecture.

## 1. Use the tight cut to force a small clique incidence graph

Use the established [component-count theorem and its incidence lemmas](https://github.com/onethewar/sluts/blob/c6d9bdbe6c5970711c2e990d6e29124330988e23/proofs/restricted-results/wowii-199-component-count-obstruction-eliminated-2026-12-08.md). Saturated vertices of S touch six components, are complete to each, and in a tight cut form one positive-overlap group of size m from five through seven. Each pair of their masks shares at least four labels. Every component has at least five neighbors in S. A component touched by a saturated vertex is a clique: if it contained two nonadjacent vertices, that saturated vertex plus the pair and one leaf from each of the other five components would induce an eight-vertex star.

Let J be this group enlarged by its touched components; let Q be its outside neighborhood. It lies among the nonsaturated vertices of S. Every y in Q has strict-majority overlap with some saturated mask. A good vertex in Q (mask-degree ≥4) has at least three common labels with every saturated mask; this follows by the shared-label rule and the four-label overlap of saturated masks. Put a=#{y∈Q: mask-degree≤3}. Define E as total component-boundary excess over five, and R as total nonsaturated degree deficit below five. Incidence counting at equality gives E+R=m−5 and R≥2a.

Suppose |Q|≥5. The mixed-overlap double count from the linked theorem applies to this single group without needing the existence of a second group: it only requires |Q|≥5 for its lower bound. It gives 4m≤13+E+3a. Hence 4m≤13+m−5−R+3a, and m≥5+R implies 15+4R≤8+3a, impossible since R≥2a. Thus |Q|≤4. If any vertex lay outside J∪Q, deleting Q would disconnect G, contrary to 5-connectivity. It follows that all components of G−S are touched by saturated vertices and all nonsaturated vertices of S lie in Q. Write q=|Q|.

Now use the actual number q in the mixed-overlap calculation. On each component label i, d_i counts saturated neighbors, a_i counts all S-neighbors. Double counting gives
`3m(q−a) ≤ Σ_i d_i(a_i−d_i) ≤ 24m−8 binom(m,2)+mE.`
The upper bound uses Σd_i=6m, pairwise overlap at least four, and d_i≤m, as in the linked proof. Divide by m to obtain 3(q−a)≤28−4m+E. Since E+R=m−5:
* If m=5 then E=R=0, q≤2, and every nonsaturated mask has size five.
* If m=6 then a=0, E≤1, q≤1, and a nonsaturated mask, if present, has size four or five.
* If m=7 then q≤a≤1 because E≤2. If q=1 the nonsaturated mask has size exactly three.

In all cases |S|=m+q≤8. The profiles here are necessary, not claims of graph existence for each numerical row.

## 2. Construct an alternating path, while protecting the clique endpoints

Make a bipartite graph with S on one side, the c=|S|+1 component labels on the other, and an edge for each incidence. Add one temporary left vertex adjacent to all labels, yielding a balanced graph with n=c≤9 on each side. A Hamilton cycle in this balanced graph, after deleting the temporary vertex, is an alternating path through S and all component labels.

We use the classical bipartite degree-sum closure (cf. [Bondy–Chvátal](https://www.sciencedirect.com/science/article/pii/0012365X76900789)); here is the required proof. If a missing cross edge xy has endpoint degree sum at least n+1, adding it does not change Hamiltonicity. A cycle using the new edge yields on erasure a Hamilton path x=x₁,y₁,…,x_n,y_n=y. There is an i with both x₁y_i and x_iy_n present, by the two index sets' sizes. The two edges close a cycle by reversing the terminal segment from y_n to y_i. Conversely, adding an edge cannot destroy a cycle. Thus a sequence of such additions reaching the complete bipartite graph can be undone constructively.

If q≤1, any component vertex already has degree ≥6 including the temporary vertex. Add all missing saturated-to-label edges (degree sum ≥12≥n+1), then add the nonsaturated edges. In that last step the component degree is ≥m+1 and the nonsaturated vertex has degree ≥3, which suffices. If q=2, the only numerical case is m=5,n=8. Before making additions, restrict the two nonsaturated masks to disjoint subsets of sizes two and three: choose any two labels of the first mask, then three of the second outside those two. This is always possible even if the two original five-sets were identical. Each label after this pruning and addition of the temporary vertex still has degree ≥4, so every missing saturated edge meets the degree-sum condition (6+4≥9). Next add all missing edges for the degree-three nonsaturated vertex (3+6≥9), and then for the degree-two vertex (2+7≥9). Undo closure to obtain the Hamilton cycle in the **pruned** incidence graph. Hence no component label on the resulting alternating path lies between the two nonsaturated vertices.

Finally lift each component label to a spanning path in its clique. If a clique of size at least two has two adjacent cut vertices in the alternating path, at least one of them is saturated. Give the nonsaturated one, if present, one of its actual neighbors as endpoint and the saturated one a distinct endpoint. Two saturated neighbors may use arbitrary distinct endpoints. Singleton cliques use their unique vertex, and terminal cliques require only one attached endpoint. All cliques are disjoint and meet the cut only through the selected edges, giving a Hamilton path of G. The tight cut excludes a Hamilton cycle, since deleting nonempty S from a spanning cycle can leave at most |S| component pieces. This also proves the 1-toughness reduction by combining with the prior c≤|S|+1 theorem.

## Evidence and remaining problem
Before: the equality cut was permitted, with a single group and 5–7 saturated vertices, but Hamilton path lifting was unresolved there. After: exact construction for every tight cut, including the case of coinciding nonsaturated masks with only a common internal neighbor. The replay builds and reverses the closure, then verifies a path against actual vertices and edges; 200/200 incidence replays, 2,650 closure additions, 740 active cycle repairs, a separate identical-mask holdout spanning 31 vertices, and a literal sharp graph checked on all 794 sub-five deletions and 495 induced eight-sets. Scoped random incidence controls need not themselves satisfy the full graph hypotheses; the proof above supplies the implication. No outside verification, superiority or priority claim. Nothing here makes a prize payable. Remaining: prove traceability of 1-tough graphs in the five-connected induced-eight-tree-free branch, or identify a genuine different obstruction; continue separate lower-connectivity cases.

Standalone replay, Python 3 standard library:

```python
from itertools import combinations
from random import Random
from collections import Counter
import json
rng=Random(153)
def cycle(A,m):
 n=len(A)+1; b=n-1
 G=[set(x) for x in A]+[set(range(n))]
 q=b-m
 if q==2:
  U=set(sorted(G[m])[:2]); V=set(sorted(G[m+1]-U)[:3])
  assert len(V)==3 and not U&V
  G[m],G[m+1]=U,V
 B=[set(i for i in range(n) if j in G[i]) for j in range(n)]
 undo=[]
 def add(i,j):
  if j in G[i]:return
  assert len(G[i])+len(B[j])>=n+1
  G[i].add(j);B[j].add(i);undo.append((i,j))
 for i in sorted(range(m),reverse=True):
  for j in range(n):add(i,j)
 for i in sorted(range(m,b),key=lambda i:-len(G[i])):
  for j in range(n):add(i,j)
 assert all(len(row)==n for row in G)
 C=[h for i in range(n) for h in (i,n+i)]
 changes=0
 for i,j in reversed(undo):
  G[i].remove(j);B[j].remove(i)
  p=C.index(i);C=C[p:]+C[:p]
  if C[1]==n+j:C=[C[0]]+C[:0:-1]
  if C[-1]!=n+j:continue
  k=next(k for k in range(1,n-1) if C[2*k+1]-n in G[i] and j in G[C[2*k]])
  C=C[:2*k+1]+C[:2*k:-1]
  changes+=1
 p=C.index(b); C=C[p+1:]+C[:p]
 return C,len(undo),changes

def lift(A,m,sizes,partial):
 n=len(A)+1
 groups=[]; v=n-1
 for s in sizes:
  groups.append(list(range(v,v+s)));v+=s
 # Separate adjacency from cycle builder. Expand a graph on actual vertices.
 E=[set() for i in range(v)]
 def edge(a,b):E[a].add(b);E[b].add(a)
 for j,C in enumerate(groups):
  for x,y in combinations(C,2):edge(x,y)
  for i,row in enumerate(A):
   if j in row:
    for x in (C if i<m else [partial(i,j,C)]):edge(i,x)
 C,adds,changes=cycle(A,m)
 P=[]
 for k,h in enumerate(C):
  if h<n:P.append(h);continue
  j=h-n; L=C[k-1] if k else None; R=C[k+1] if k+1<len(C) else None
  assert sum(i is not None and i>=m for i in (L,R))<=1
  rem=groups[j][:]
  if len(rem)>1 and L is not None and L>=m:
   x=next(x for x in rem if x in E[L]); rem.remove(x); rem.insert(0,x)
  if len(rem)>1 and R is not None and R>=m:
   x=next(x for x in rem if x in E[R]); rem.remove(x);rem.append(x)
  P+=rem
 assert set(P)==set(range(v)) and len(P)==v
 assert all(y in E[x] and x in E[y] for x,y in zip(P,P[1:]))
 return P,adds,changes,E

def instance(m,q,d):
 s=m+q;n=s+1
 deg=[6]*m+list(d)
 cap=s-5
 if cap==0:return [set(range(n)) for _ in range(s)]
 holes=[n-k for k in deg]
 for trial in range(200000):
  S=[j for j in range(n) for _ in range(cap)]
  rng.shuffle(S); S=S[:sum(holes)]
  H=[]
  for k in holes:
   V=S[:k];S=S[k:]
   if len(set(V))<k:break
   H.append(set(range(n))-set(V))
  if len(H)==s:return H
 raise ValueError((m,q,d))

cases=[(5,0,()),(5,1,(5,)),(5,2,(5,5)),(6,0,()),(6,1,(4,)),(6,1,(5,)),(7,0,()),(7,1,(3,))]
counts=Counter()
for m,q,d in cases:
 for z in range(25):
  A=instance(m,q,d)
  P,a,ch,_=lift(A,m,[1+rng.randrange(4) for _ in range(m+q+1)],lambda i,j,C:C[0])
  counts['scoped_incidence_path_replays']+=1;counts['closure_additions']+=a;counts['inverse_cycle_repairs']+=ch
# Strong holdout: two nonsaturated masks are identical and all common-clique
# neighbors coincide. Their selected masks must nevertheless be disjoint.
A=[set(range(8))-{3+i,3+(i+1)%5} for i in range(5)]+[set(range(3,8))]*2
assert all(sum(j in row for row in A)==5 for j in range(8))
P,a,c,_=lift(A,5,[3]*8,lambda i,j,C:C[1])
counts['identical_mask_holdout_length']=len(P)
# Independent literal graph check: the sharp K5 joined to one edge and
# five isolated vertices. Add the clique edges on S; the certificate ignores them.
P,a,ch,E=lift([set(range(6)) for _ in range(5)],5,[2,1,1,1,1,1],lambda i,j,C:C[0])
for x,y in combinations(range(5),2): E[x].add(y);E[y].add(x)
def components(V):
 V=set(V);k=0
 while V:
  q=[V.pop()];k+=1
  while q:
   D=E[q.pop()]&V;V-=D;q.extend(D)
 return k
assert components(set(range(12))-set(range(5)))==6
for k in range(5):
 for T in combinations(range(12),k):
  assert components(set(range(12))-set(T))==1;counts['sharp_sub_five_cut_checks']+=1
for T in combinations(range(12),8):
 W=set(T)
 assert sum(len(E[i]&W) for i in W)!=14 or components(W)!=1
 counts['sharp_induced_eight_set_checks']+=1
print(json.dumps(counts,indent=2,sort_keys=True))
```
