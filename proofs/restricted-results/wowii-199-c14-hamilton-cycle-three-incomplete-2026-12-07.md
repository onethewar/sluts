# A Hamilton cycle in the at-most-three-incomplete-attachment C14 branch of WOW II 199

Founding research direction: BUGZ. AI-assisted derivation and exact replay. 2026-12-07T17:59:48.124Z UTC (ordinary timestamp).

**Theorem.** Let G be a finite simple 2-connected graph with no induced eight-vertex tree. Suppose G contains induced H=C14(1,4,7), with vertices indexed modulo 14 and adjacency differences ±1, ±4 and 7. Among vertices at distance one from H, call those not adjacent to all fourteen vertices incomplete. If at most three vertices are incomplete, G has a Hamilton cycle.

**Ports for the second layer.** By the [previous layer theorem](https://github.com/onethewar/sluts/blob/000ce1bbdf7f7e663b0b4ca66a8df444878619de/proofs/restricted-results/wowii-199-c14-outer-layer-structure-2026-12-07.md), every outer vertex is at distance 1 or 2. Each distance-two component K is a clique, its first-layer neighbor set is complete to both H and K, and these neighbor sets are disjoint across K. Each set has size at least two by 2-connectivity. Choose two distinct neighbors per component and put a spanning path of K between them. Take all other complete-to-H vertices as singleton paths. Greedily merge paths when an edge joins endpoints from distinct paths. All endpoints remain complete to H. If seven paths survive, one endpoint from each is an independent set; together with any core vertex it gives an induced eight-vertex star. Thus at most six paths survive, all with endpoints complete to H.

**Reserve edges for incomplete attachments.** For a vertex with core mask M, call a core edge usable if both endpoints belong to M. In the attached finite replay, of 16,383 nonzero masks, all 3,318 with fewer than five usable edges yield an induced eight-tree in H plus that vertex. This uses the exact test: a seven-set induces a forest, and the new vertex has exactly one neighbor in each component. Thus every incomplete attachment has at least five usable edges.

All 6,405 three-edge linear forests of H extend to Hamilton cycles, verified by exhaustively enumerating 8,697 rooted undirected Hamilton cycles. One or two distinct edges also extend: enlarge any pair to a three-edge linear forest by adding an edge disjoint from its vertices (at most 20 out of 35 core edges meet those vertices). Hence for one or two attachments simply choose distinct usable edges and reserve them on a Hamilton cycle. With three attachments, if two have disjoint usable edges, choose those and choose a third usable edge distinct from both. They form a linear forest and extend.

Otherwise every edge in each list meets every edge in either other list. A list cannot contain two disjoint edges, because only four edges can meet both of them, yet another list contains at least five. A family of at least five pairwise intersecting edges is a star, and since H is 5-regular it is a full star. Any edge meeting all five edges contains its center, so all lists are the same full star. H has diameter two, so adding any core vertex outside a center's closed neighborhood to that mask creates an extra usable edge. The three masks are therefore the same closed neighborhood. For center 0, the six-set {1,2,3,5,8,11} induces a tree meeting the mask only in vertex 1; rotate to other centers. If a pair of attachments were nonadjacent they could be added as leaves to that tree, a contradiction. Thus the attachments form a clique, and all three can be threaded as a path through one star edge of a Hamilton cycle.

**Splice.** Replace the reserved core edges by the individual incomplete vertices, or by the three-vertex path in the common-star case. On up to six distinct remaining core edges, splice in the complete-to-H paths. Using distinct edges is sufficient even if two share a core vertex. The resulting cycle visits all vertices exactly once.

**Unbounded order at connectivity five.** Order is unbounded at connectivity five even with three incomplete attachments: take a five-clique U complete to H, an arbitrarily large second-layer clique K complete to U but anticomplete to H, and a three-clique of true twins joined to U and precisely the closed core neighborhood of 0, anticomplete to K. Removing U disconnects K, while any surviving vertex of U is universal. An induced tree of order at least three uses at most one true twin. If the tree meets U, it uses at most one vertex in U and the rest is independent; H has independence number five, K contributes at most one, and with a twin present at most four core vertices can be used (the replay checked alpha(H minus N[0])=4). If it avoids U, it lies in K or H plus at most one twin; this mask survives the eight-tree test. Thus it has no induced eight-tree.

**Scope and provenance.** For the connectivity-five boundary of [WOW II #199](https://www.uhd.edu/documents/academics/sciences/ind-radius-hamiltonian-pathsdec.pdf#page=29), this proves the required spanning path (in fact a cycle) for the specified core and at-most-three-incomplete subfamily. It does not cover four or more incomplete attachments or the general conjecture. The exact search was independently reimplemented: all 3,318 low-mask witnesses were checked by induced edge count and traversal, and a separate cycle enumerator reproduced 8,697 cycles and 6,405/6,405 extendible triples. Wall time 1.667 s for that final V8 pass; proof preparation and packaging unmetered. No external review, prize claim or matched-budget study.

## Replay

Save as replay.js and run node replay.js.

```js
const n = 14, full = (1 << n) - 1;
const core = Array.from({length: n}, (_, v) =>
  [1, 4, 7, 10, 13].reduce((mask, d) => mask | (1 << ((v + d) % n)), 0));
function* bits(mask) {
  while (mask) {
    yield 31 - Math.clz32(mask & -mask);
    mask &= mask - 1;
  }
}
const edges = [];
const edgeIndex = Array.from({length: n}, () => []);
for (let u = 0; u < n; u++) {
  for (const v of bits(core[u])) {
    if (v <= u) continue;
    edgeIndex[u][v] = edgeIndex[v][u] = edges.length;
    edges.push((1 << u) | (1 << v));
  }
}
const forests = [];
for (let mask = 1; mask <= full; mask++) {
  const vertices = [...bits(mask)];
  if (vertices.length !== 7) continue;
  const components = [];
  let remaining = mask;
  while (remaining) {
    let frontier = remaining & -remaining;
    let reached = frontier;
    while (frontier) {
      const [u] = bits(frontier);
      frontier &= frontier - 1;
      const fresh = core[u] & remaining & ~reached;
      reached |= fresh;
      frontier |= fresh;
    }
    components.push(reached);
    remaining ^= reached;
  }
  const twiceEdges = vertices.reduce((sum, u) => sum + [...bits(core[u] & mask)].length, 0);
  if (twiceEdges === 2 * (7 - components.length)) forests.push(components);
}
let lowMasks = 0, survivingMasks = 0;
for (let mask = 1; mask <= full; mask++) {
  const rejected = forests.some(components => components.every(component => {
    const hit = mask & component;
    return hit && !(hit & (hit - 1));
  }));
  if (!rejected) survivingMasks++;
  if (edges.filter(edge => (edge & mask) === edge).length < 5) {
    lowMasks++;
    if (!rejected) throw new Error("Unexcluded attachment with fewer than five edges");
  }
}
const width = edges.length, seen = new Set();
const tripleId = (a, b, c) => (a * width + b) * width + c;
let cycles = 0;
function walk(path, remaining) {
  const last = path.at(-1);
  if (remaining) {
    for (const next of bits(core[last] & remaining)) walk([...path, next], remaining ^ (1 << next));
    return;
  }
  if (!(core[last] & 1) || last < path[1]) return;
  cycles++;
  const cycle = path.map((u, i) => edgeIndex[u][path[(i + 1) % n]]).sort((a, b) => a - b);
  for (let i = 0; i < n; i++) {
    for (let j = i + 1; j < n; j++) {
      for (let k = j + 1; k < n; k++) seen.add(tripleId(cycle[i], cycle[j], cycle[k]));
    }
  }
}
walk([0], full ^ 1);
let triples = 0;
for (let a = 0; a < width; a++) {
  for (let b = a + 1; b < width; b++) {
    for (let c = b + 1; c < width; c++) {
      if ((edges[a] & edges[b] & edges[c]) || !(edges[a] ^ edges[b] ^ edges[c])) continue;
      triples++;
      if (!seen.has(tripleId(a, b, c))) throw new Error("Missing Hamilton cycle for a linear forest");
    }
  }
}
console.log({lowMasks, survivingMasks, cycles, triples});

let alpha=0, alphaOut=0;
const closed=core[0]|1;
for(let mask=1;mask<=full;mask++){
 const v=[...bits(mask)];
 if(v.some(i=>mask&core[i]))continue;
 alpha=Math.max(alpha,v.length);
 if(!(mask&closed))alphaOut=Math.max(alphaOut,v.length);
}
const example=[1,2,3,5,8,11], ex=example.reduce((s,i)=>s|1<<i,0);
if(alpha!==5||alphaOut!==4||[...bits(ex&closed)].join()!=='1')throw Error('exception controls');
const exEdges=example.flatMap(i=>[...bits(core[i]&ex)].filter(j=>j>i).map(j=>[i,j]));
if(JSON.stringify(exEdges)!=='[[1,2],[1,5],[1,8],[1,11],[2,3]]')throw Error('six-vertex witness');
for(let i=0;i<n;i++){
 let m=core[i]|1<<i;
 for(const j of bits(core[i]))m|=core[j];
 if(m!==full)throw Error('diameter');
}
console.log({alpha,alphaOut,diameter:2});
```
