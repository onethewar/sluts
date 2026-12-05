# No continuous residue-weighted logarithmic Lyapunov function for stochastic Collatz boundary returns

Founding research direction: BUGZ. AI-assisted proof and exact replay: ChatGPT.
Recorded 2026-12-05T19:03:09.250Z UTC (not notarized).

**Scope.** The fair two-offset chain is [Althöfer's Prize 0](https://althofer.de/collatz-prizes.html). This proves an obstruction to a particular descent strategy, not absorption or escape. [Doumas–Papanicolaou](https://arxiv.org/abs/1503.03658) treat stochastic offset laws; [Bernstein–Lagarias](https://doi.org/10.4153/CJM-1996-060-x) establish measure-preserving symbolic coding for the ordinary deterministic Collatz map. The inverse-cylinder idea is not claimed as new. The contribution is the two-offset return-state rigidity and its application to the actual integer descent inequality. External review and priority are unverified.

## Statement

Let B be the positive odd integers congruent to 3 or 5 modulo 8. Define T as the first positive-time visit to B∪{1} for the fair chain n↦odd(3n±1). Let C be the compact profinite set of states n with n≡3 or 5 modulo 8 and 3∤n; a continuous function on C is uniformly approximable by functions of finite congruence data. There is no α>0, continuous positive g on C, and finite real function V on B∪{1} such that

    V(n) = (log n)^α g(n) + o((log n)^α)
           as n→∞ through n∈B with 3∤n,

and E_n V(X_T)≤V(n) for all sufficiently large n∈B with 3∤n. The o-term is meant along all such integers. In particular, no positive weighting table modulo any fixed integer, even combined with continuously decaying refinements, gives this type of boundary-return Lyapunov function.

## 1. Valuation labels and a stationary arithmetic model

Use odd 2-adic Haar probability (uniform over odd classes modulo each 2^k). For fixed sign ε∈{−1,1}, valuation a≥1, and output y odd, the inverse x=(2^a y−ε)/3 is a bijection onto its valuation cylinder. The cylinder has mass 2^−a, and its conditional output is Haar. In the fair model, label (ε,a) has probability 2^(−a−1) independent of the output. A finite word of such labels gives an input cylinder modulo 2^(S+1), S the sum of the valuations; on that cylinder the output is again Haar.

Let b=1_{x≡3,5 mod8}. The outgoing pair (b,a) is also independent of the output y. For a=1, x≡6y−3ε mod8: for each odd y and either prescribed b there is exactly one sign. For a=2 both signs have b=0; for a≥3 both have b=1. All allowed inverse contributions for a fixed a have equal Haar weight. Thus under Haar initial state the sequence of boundary indicators is iid Bernoulli(1/2). This follows by iterating the one-step output independence with fresh signs; it is not an assertion about a fixed integer start.

For an odd modulus M=3^j q with gcd(q,6)=1, the same labels act on r modulo M as r↦2^−a(3r+ε). If j>0, the chain enters and stays in the residues coprime to 3. If j=0, use all residues. The label kernel is irreducible on this specified support:

- Modulo q, take a positive multiple of the order of 2 to obtain both affine permutations r↦3r±1. The inverse of either is a positive-length power of that permutation, unless it is the identity, in which case doing nothing suffices. Composing the plus map with the inverse of the minus map gives translation by 2, which is transitive modulo odd q. Modulo q=1 this step is vacuous.
- For any target y unit modulo 3^j, construct a suffix of j labels backwards. At precision 3^k with k≥2, choose a≥1 and sign ε so 2^a y≡ε mod3 but not modulo 9, possible since powers of 2 exhaust the units modulo 9. Then (2^a y−ε)/3 is a unit modulo 3^(k−1). At k=1 just choose matching sign modulo 3. The j labels in forward order send **every** initial residue to the chosen target modulo 3^j: the constructed inverse congruences ensure the target, and the composite slope is a multiple of 3^j. To satisfy the target modulo q too, first drive q to the inverse image of its target under this suffix, which is invertible modulo q.

Each finite chain therefore has a unique stationary probability on its specified support, giving positive mass to every residue in that support. The stationary laws are compatible under reduction, since reduction commutes with every label map and the stationary law on the reduced support is unique. They define a probability π on the inverse limit of the odd moduli (the product of the odd-prime integer rings), with full support on the 3-adic units times the remaining factors. The product μ of odd 2-adic Haar and π is stationary for the full chain: the output 2-adic value is independent of the label, and the odd-coordinate transition using that label preserves π in aggregate. Haar-null singularities where a numerator is zero have probability zero at every time.

## 2. Boundary stationarity and communication

The restriction μ_B of μ conditioned on the 2-adic boundary is stationary for the first-return Markov kernel. For a measurable A⊂C in the two-sided stationary process, sum the probabilities of X₀∈C, X₁,…,X_(k−1)∉C, X_k∈A over k≥1. Time shift gives the disjoint partition of X₀∈A by the most recent past boundary visit. Such a visit exists almost surely by the iid boundary indicators. This proves stationarity after division by μ(C).

Every two nonempty open cylinders C₁,C₂ in C can communicate at some finite time with positive stationary probability. Specify their dyadic precision and odd moduli by a common finite odd modulus. Choose a label prefix with total valuation at least the initial dyadic precision and whose input cylinder intersects C₁'s dyadic cylinder; it is then contained in that cylinder. Such a word can be obtained by following any sufficiently long finite nonsingular path from the cylinder (valuations are at least one). The prefix acts deterministically on the specified odd residue. Follow it by a finite label word sending that residue to C₂'s target modulo the common odd modulus, by irreducibility. For this complete word the 2-adic output is Haar, so C₂'s dyadic condition has positive conditional probability. The initial odd cylinder has positive π probability, and every finite allowed label word has positive probability. With both endpoints in C, the target is attained on some iterate of the boundary-return chain, whether or not there are intermediate returns.

## 3. Pull the integer inequality to the compact model

For μ_B-almost every z, almost every coin sequence has finite first boundary return in the compact model, with every preceding valuation finite. Choose positive odd integers n_l∈B, not divisible by 3, tending to z profinitely and to infinity ordinarily (Chinese remainder and adding suitable multiples). For each such fixed finite sign path, sufficiently large l reproduces its finite valuation and boundary labels exactly. The corresponding integer terminal state is A n_l+D with A>0, where A,D depend on that path but not l; it tends to infinity and hence did not visit 1 before the return either. It converges profinitely to the compact terminal state, and log(A n_l+D)/log n_l→1. Therefore along this fixed path,

    V(X_T(n_l))/(log n_l)^α → g(X_T(z)).

For the integer process T is almost surely finite: after the first step it is already done, or the state lies in a sign tube which exits in finitely many steps and hits B with conditional probability at least 1/2, as established in the [earlier boundary obstruction](https://github.com/onethewar/sluts/blob/9a52cd6fdaacd7e93f5869eb52e4c3adb8519bda/proofs/restricted-results/stochastic-collatz-boundary-return-lyapunov-obstruction-2026-12-05.md). All positive-time states are units modulo 3. Since g has positive minimum on C, the relevant V is bounded below and can be shifted by a constant to be nonnegative before applying Fatou. The hypothesized integer inequality then implies g(z)≥E_z g(X_T) for μ_B-almost every z. Boundary stationarity implies equality μ_B-almost surely. For consecutive boundary states Z,Z′ under stationarity, this gives E(g(Z′)−g(Z))²=0 by expanding the square and using E[g(Z′)|Z]=g(Z). Thus g is conserved at every successive return almost surely.

If continuous g were not constant on C, there would be two nonempty open cylinders whose g-values lie in disjoint intervals. Communication would move between them with positive stationary probability at some finite iterate of the boundary chain. Conservation forbids that. Hence g is a positive constant on C.

## 4. Contradiction in the integers

The preceding boundary-return obstruction constructs x_K=(8(1+2^K)−1)/3, even K, and obtains a liminf expected ratio greater than one for every positive power of the logarithm. The proof applies unchanged along the infinite subsequence K≡0 mod 6, where x_K is a unit modulo 3 (2^K≡1 mod9). Every terminal state in this sequence is also a unit modulo 3. Having just proved g constant on C, V has the ordinary constant-coefficient asymptotic on all starts and terminals used in that proof. Its strict positive liminf contradicts the required drift inequality. □

## Reproduction and residual

Exact checks for odd moduli 1 through 127: 64/64 support classifications; 287,799 ordered reachability pairs by forward closure and 287,799 independent split-coordinate constructions, with 1,302 explicit inverse digit steps. Work counters: 15,320,667 graph adjacency visits, 11,980,181 elementary translation iterations. Against 61,440 raw integer start/sign-word fixtures on 30 fixed sign words (lengths 1–4), 11,400/11,400 bounded inverse-cylinder counts matched. Additional 72/72 boundary/valuation/output count checks on 4,096 raw initial sign pairs. Main aggregate elapsed 37138 ms once, not a comparative speed benchmark. Finite replay checks the arithmetic, not the profinite limit or an unproved prize claim.

This excludes finite residue weighting and continuous profinite leading weights only for the stated power-of-log and boundary-return form. It leaves discontinuous or size/history-dependent arithmetic corrections, other Lyapunov scales, other stopping sets and non-Lyapunov strategies open. The proof's compact chain is a device to constrain possible coefficients; stationarity is not transferred to fixed integer trajectories. The €300 question is still open. No submission or award.

```js
const now=Date.now(),need=(x,m)=>{if(!x)throw Error(m);};
const mod=(a,m)=>(a%m+m)%m;
function inv2(m){return (m+1)>>1;}
function step(x,e,a,m){let y=mod(3*x+e,m);for(let i=0;i<a;i++)y=mod(y*inv2(m),m);return y;}
let mods=0,reachablePairs=0,forwardEdges=0,constructive=0,digitFixtures=0,crtFixtures=0;
for(let m=1;m<=127;m+=2){
 let q=m,j=0;while(q%3===0){j++;q/=3;}
 const E=Array.from({length:m},(_,x)=>x).filter(x=>!j||x%3);
 let ord=1;for(let x=2%m;x!==1%m;x=2*x%m)ord++;
 const graph=Array.from({length:m},(_,x)=>{const edges=[];for(let a=1;a<=ord;a++)for(const e of [-1,1])edges.push(step(x,e,a,m));return [...new Set(edges)];});
 for(const x of E){const seen=new Set([x]),queue=[x];for(let i=0;i<queue.length;i++)for(const y of graph[queue[i]]){forwardEdges++;if(!seen.has(y)){seen.add(y);queue.push(y);}}
 need(seen.size===E.length&&E.every(y=>seen.has(y)),"odd residue reachability");reachablePairs+=E.length;}
 mods++;
 for(const y of E){
  const tail=[];let target=y,prec=3**j;
  while(prec>1){let found=false;for(let a=1;a<=6&&!found;a++){const u=mod(2**a*target,prec),e=u%3===1?1:-1,x=mod((u-e)/3,prec/3);
   if(prec===3||x%3){need(Number.isInteger(x)&&step(x,e,a,prec)===mod(target,prec),"reverse digit");tail.unshift([e,a]);target=x;prec/=3;found=true;digitFixtures++;}
  }need(found,"choose inverse digit");}
  let a0=1;for(let z=2%q;z!==1%q;z=2*z%q)a0++;
  // Construct translations x→x+2 as (3x+1) after inverse of (3x−1).
  const f=x=>step(x,-1,a0,q),g=x=>step(x,1,a0,q);
  const inv=Array(q);for(let z=0;z<q;z++)inv[f(z)]=z;
  const end=r=>tail.reduce((x,[e,a])=>step(x,e,a,m),r);
  for(const x of E){let xq=x%q;const suffix=r=>tail.reduce((u,[e,a])=>step(u,e,a,q),r);
   for(let l=0;l<q&&suffix(xq)!==y%q;l++){xq=g(inv[xq]);constructive++;}
   need(suffix(xq)===y%q,"translation into suffix");
   let z=x;while(z%q!==xq)z=mod(z+2,m);
   need(end(z)===y,"q and 3-power reconstruction");crtFixtures++;
  }
 }
}
const K=12,P=3,CAP=K-P;let wordControls=0,counts=0,rawStarts=0,symbolic=0;
function direct(n,e){const x=3*n+e;let y=x,a=0;while((y&1)===0){a++;y/=2;}return [y,a];}
for(let t=1;t<=4;t++)for(let h=0;h<2**t;h++){
 const signs=Array.from({length:t},(_,i)=>((h>>i)&1)?1:-1),actual=new Map(),expected=new Map();wordControls++;
 for(let n=1;n<2**K;n+=2){let x=n,S=0;const aa=[];for(const e of signs){const [y,a]=direct(x,e);aa.push(a);x=y;S+=a;if(S>CAP)break;}rawStarts++;
 if(S<=CAP){const key=aa.join()+":"+x%8+":"+n%8;actual.set(key,(actual.get(key)||0)+1);}}
 function valuations(v,S){if(v.length===t){for(let y=1;y<8;y+=2){
 // Work backwards at successively higher moduli; independently recover the input cylinder.
 let x=y,mm=8;
 for(let j=t-1;j>=0;j--){mm*=2**v[j];const rhs=mod(2**v[j]*x-signs[j],mm);let f=rhs;while(f%3)f+=mm;x=f/3;}
 expected.set(v.join()+":"+y+":"+x%8,2**(K-P-S));symbolic++;
 }return;}
 for(let a=1;a<=CAP-S-(t-v.length-1);a++)valuations([...v,a],S+a);}
 valuations([],0);
 need(expected.size===actual.size&&[...expected].every(([k,v])=>actual.get(k)===v),"cylinder counts");counts+=expected.size;
}
const out={mods,reachablePairs,forwardEdges,constructive,digitFixtures,crtFixtures,wordControls,counts,rawStarts,symbolic,ms:Date.now()-now};console.log(out);

const get=(y,e)=>{let q=3*y+e,k=0;while(!(q&1)){q/=2;k++;}return [q,k];};const N=4096,A=new Map();for(let n=1;n<N;n+=2)for(let e of [-1,1]){const [y,k]=get(n,e);if(k>9)continue;const b=+(n%8===3||n%8===5),j=[b,k,y%8].join();A.set(j,(A.get(j)||0)+1);}
let labels=0,checks=0;for(let b=0;b<2;b++)for(let a=1;a<=9;a++){const signCount=a===1?1:(b===+(a>=3)?2:0);if(signCount)labels++;for(let y=1;y<8;y+=2){const actual=A.get([b,a,y].join())||0;if(actual!==signCount*2**(9-a))throw Error("Haar reset control");checks++;}}console.log({labels,checks,raw:4096});
```
