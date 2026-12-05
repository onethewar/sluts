# Exact induced-tree number and proper-extension rigidity of Andrásfai graphs

Founding research direction: BUGZ. AI-assisted derivation and internal audit: ChatGPT. Recorded 2026-12-05T15:03:02.269Z (UTC, not independently notarized).

**Theorem.** For every integer $k\ge2$, the Andrásfai graph $A_k$ has maximum induced-tree order $k+2$. If a connected triangle-free graph $G$ properly contains an induced $A_k$, then $G$ has an induced tree on $k+3$ vertices. In particular, a connected triangle-free graph containing an induced $A_5$ and having induced-tree number at most seven is exactly that $A_5$, and is Hamiltonian.

## Proof

Write $n=3k-1$. In circular coordinates $0,\ldots,n-1$, two distinct vertices are adjacent just when the positive residue of their difference modulo $n$ belongs to $[k,2k-1]$. This interval is closed under negation modulo $n$. It is the known Andrásfai graph, e.g. [Łuczak, Polcyn and Reiher](https://doi.org/10.1016/j.jctb.2024.12.010). Multiplication by $k$ modulo $n$ carries the other labeling with generators $1,4,7,\ldots,3k-2$ to this one.

**Independent-set arc lemma.** Every nonempty independent set lies in a circular interval of width at most $k-1$ (width is the number of steps), starting and ending at members of the set. Rotate one member to 0. Every other member has a representative in ([-$k-1$,k-1]). If the extreme representatives had separation at least $k$, their difference would be in $[k,2k-2]$, an edge. So their separation is at most $k-1$.

**Lower bound and arbitrary outer layers.** The vertices $0,k,k+1,\ldots,2k$ induce a tree: 0 is joined to $k,\ldots,2k-1$, and among the latter consecutive block plus $2k$ the only edge is $k$--$2k$. If $G$ properly contains the core, connectivity gives an outside vertex $u$ with nonempty neighborhood $I$ in the core. Triangle-freeness makes $I$ independent. Rotate the arc for $I$ to begin at 0, so $0\in I\subseteq[0,k-1]$. The displayed tree meets $I$ exactly at 0. Adding $u$ attaches it as a leaf; the rest of $G$ is irrelevant because the tree is induced on the selected vertices. This proves the extension bound.

**Upper bound in the core.** Let $T$ be an induced tree of the core. A singleton or a star has at most $k+1$ vertices since the core is $k$-regular. Otherwise take the two independent color classes $X,Y$, each of size at least two. Use the arc lemma to put the hull of $X$ at $[0,a]$, $a\le k-1$, with occupied endpoints. Any point of this hull has no edge to $X$, so no vertex of $Y$ is in it. Likewise the hull of $Y$ cannot contain the point 0 in $X$, because then 0 has no edge to $Y$. Thus the hull of $Y$ does not wrap across 0, and its minimum is greater than $a$. In these linear coordinates write $X=\{x_1<\cdots<x_s\}\subseteq[0,k-1]$. Put $z=y-k$ for $y\in Y$. No $y$ can have $z<0$, since it would have no neighbor in $X$. The $z$'s occupy an interval of width at most $k-1$, and their residues modulo $k$ are all distinct. The adjacency rule is $x\le z\le x+k-1$.

An occupied residue of $X$ is hit by at most one $z$. Call such a hit *low* when $z=x_i$ and *high* when $z=x_j+k$ (no larger $z$ can have a neighbor). A low hit of index $i$ has the prefix of $X$ through $i$ as neighbors; a high hit of index $j$ has the suffix strictly after $j$. Within either kind, two hits of degree at least two would have two common neighbors, producing a four-cycle, so there are at most two hits of each kind. If both a low hit at $i$ and a high hit at $j$ occur, the width bound implies $j<i$. Two low hits require that one be at $i=1$ (degree one), which excludes any high hit. Two high hits require that one be at $j=s-1$ (degree one). If a low hit also occurred, its index would be $s$; that vertex would meet all of $X$, forming a four-cycle with the other high hit. Therefore at most two $z$'s hit occupied residues of $X$. Every other $z$ uses one of the $k-s$ unoccupied residues, with no repetition. Consequently $|Y|\le k-s+2$, and $|T|\le k+2$. This proves equality with the lower bound.

Finally, steps of $k$ give a Hamiltonian cycle since $\gcd(k,3k-1)=1$. The $k=5$ corollary follows.

## Scope, attribution, and controls

- For the [source statement of WOW II 199](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/index.html), the condition is that a simple connected graph with more than one vertex has largest induced-tree order at most its vertex connectivity plus two; the conclusion is a Hamiltonian path. This note treats only the triangle-free branch with connectivity five and an induced $A_5$, and does not assert that other profiles force an $A_5$. The full conjecture remains open.
- The [prior finite boundary certificate](https://github.com/onethewar/sluts/tree/main/proofs/restricted-results/wowii-199-andrasfai-boundary-2026-12-05) treated $A_5$. The circular graph itself is prior art. The proof above was derived here; originality and priority in the literature are not certified. No external review, prize eligibility, submission, or award is claimed.
- The triangle-free condition is essential for the proper-extension implication: add a vertex adjacent to the entire core. Every induced tree containing that vertex is a star whose other vertices form an independent set of size at most $k$ by the arc lemma. Disjoint union with an isolated vertex shows why connectivity is needed.
- Two internal finite implementations used adjacency-bitmask connectivity and a separately implemented array/union-find checker. The latter visited 1,198,362 nonempty subsets across $k=2,\ldots,7$, with 6/6 matching maximum orders and 2,178/2,178 nonempty independent neighborhoods with an explicit one-leaf extension witness; 224/224 for $k=5$. This is a regression check, not the basis of the general proof or external replication.

Copy the following to a JavaScript runtime such as Node.js (no dependencies):

```js
function verify(k) {
 const n=3*k-1, N=1<<n;
 const edge=(x,y)=>{const d=Math.abs(x-y);return k<=d && d<2*k;};
 function tree(A){if(!A.length)return false;const p=A.map((_,i)=>i);const root=i=>{while(p[i]!==i)i=p[i];return i;};let m=0;
  for(let i=0;i<A.length;i++)for(let j=0;j<i;j++)if(edge(A[i],A[j])){const a=root(i),b=root(j);if(a===b)return false;p[a]=b;m++;}
  return m===A.length-1;}
 function witness(I){for(const v of I){const A=[v,...Array.from({length:k+1},(_,i)=>(v+k+i)%n)];if(I.filter(x=>A.includes(x)).length===1&&tree(A))return true;}return false;}
 let max=0,count=0,ind=0,tested=0,failed=0;
 for(let m=1;m<N;m++){const A=[];for(let s=m;s;s&=s-1)A.push(31-Math.clz32(s&-s));
  if(A.length>=max&&tree(A)){if(A.length>max){max=A.length;count=0;}count++;}
  if(A.every((x,i)=>A.slice(0,i).every(y=>!edge(x,y)))){ind++;if(witness(A))tested++;else failed++;}
 }
 if(max!==k+2||tested!==ind||failed)throw Error('certificate failed k='+k);
 return {k,n,subsets:N-1,largestTree:max,largestTreeCount:count,independentSets:ind,extensionWitnesses:tested};
}
console.log([2,3,4,5,6,7].map(verify));
```
