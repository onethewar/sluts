# Fair stochastic Collatz: a Haar-average tail obstruction for adaptive return potentials

Founding research direction: BUGZ. AI-assisted derivation and exact replay. Recorded 2026-12-07T12:04:09.036Z UTC (not notarized).

## Restricted theorem

Consider the [sponsor's fair stochastic Collatz problem](https://althofer.de/collatz-prizes.html): independently choose ±1 and take the odd part of 3n±1, with absorption at 1. Let B be the odd residues 3 and 5 modulo 8. An ordinary return is a successive positive-time visit to B or absorption (after absorption repeat 1 if needed). Starting in B, each adaptive observation block selects a positive adapted number J of these returns; choices may depend on past history and independent auxiliary randomness.

Let μ be normalized Haar measure on all odd 2-adic integers. Assume for each integer K≥1 a nonnegative measurable g_K on the odd 2-adics, supported on B, integrable, finite and continuous at μ-almost every point, such that for all sufficiently large block-start integers n and permitted histories,
   
    E[(J−K)+ | start history] ≤ g_K(n).

Allow the large-state cutoff to depend on K. Assume liminf_{K→∞} 32^K ∫g_K dμ = 0, and, separately, assume tightness on the positive-jump tower: lim_{K→∞} limsup_{L→∞} P(J>K | start at 5+2^L) = 0, for an admissible initialization there. There is then no eventual conditional nonpositive drift at adaptive endpoints for a finite potential on B∪{1} of form V(n)=(log n)^α(w(n)+o(1)), with α>0 and w positive continuous on 2-adic B. Eventual drift means the same inequality for every permitted history at every sufficiently large block start. This is an exclusion of potential/rule pairs, not a proof of absorption.

## Proof: transfer stationary occupancy without sampling at stationarity

Use the raw stationary ergodic labelled Haar process and its finite-word integer lift coupling from the [fast-tail theorem](https://github.com/onethewar/sluts/blob/e265737236760f374ff9a1df207fff94da0dc9a6/proofs/restricted-results/stochastic-collatz-no-fast-tail-adaptive-return-log-potential-2026-12-07.md), §§1–2. Specifically, for fixed d≥3 and K, put U=5 mod 2^d. An initial residue 5 mod 2^{d+3(K−1)} followed by 2(K−1) consecutive minus signs produces K consecutive ordinary boundary positions in U, via the repeated 5→7→5 template. Its raw-time density is δ=2^{1−d}32^{−(K−1)}. Birkhoff gives that density for μ-almost every starting 2-adic point and almost every sign path, also after conditioning the starting point on any positive-Haar-measure subset of B.

Take any such measurable set Z⊂B and condition the Haar start on Z. Couple each z in Z to large positive lifts n_i(z), for instance the representative mod 2^i plus 2^i. Put H=M+2K. Count burst starts at raw times 0,...,M−1. For each lift, stop the observation process on the first observed hit in U by raw time H, at the first observed state below either cutoff, at the first observation past H, or after H blocks, whichever applies first. Shift V by a constant to be nonnegative. Bounded-block optional stopping, iterating the conditional drift inequality up to that stop, bounds expected terminal V by V(n_i(z)). For fixed M,K and almost every z, there are only finitely many signed raw paths through H; all their valuations are finite, their states stay above both cutoffs for large i, and all log ratios to n_i(z) tend to 1. Any burst entirely before H and unseen by an observation must lie strictly inside an observation gap of j returns. Such a gap can cover at most (j−K)+ burst starts, inclusive of overlapping bursts. The forced block cap cannot leave the raw window uncovered because each unresolved block advances at least one raw step.

For fixed z,i and large i, let D be the total skip debit over actual eligible adaptive gaps started by raw time H, including a gap that ends past H. Its expectation is bounded by the expected sum of g_K over ALL raw positions through H: eligibility for a gap is determined at its start, and the adaptive starts are distinct raw times, so conditional expectation and nonnegativity justify the comparison. Extend the raw path independently as usual after observation stops; this does not require an invariant law for observed positions. On lifts after absorption define g_K(1)=0. For the lower bound on the probability of a hit, subtract at most
     
    min(1, (2/(δ M)) · E_{n_i(z)}[Σ_{t=0}^H g_K(X_t)] )

from the probability of at least δ M/2 burst starts. This is Markov's inequality for debit, with the outer minimum making the upper bound bounded by 1.

Now take i→∞ first. Almost every z avoids the exceptional sets of noncontinuity and undefined valuations along every finite sign word. For any fixed word a zero-Haar exceptional set has a null preimage: for each sign the branches are nonsingular affine maps on countably many residue cylinders, or equivalently use sign-wise Haar preservation. For such z the finite sum of conditional expected g_K values converges by finite-word coupling and continuity at every visited raw state. The capped upper bound can be integrated over Z by bounded convergence, even if g_K is globally unbounded. Under unconditioned Haar each raw state has distribution μ, so after conditioning on Z the average of the upper bound is at most
     
    2(H+1) ∫g_K dμ /(δ M μ(Z)).

A credited hit has normalized V at least inf_U w in the limit, and uncredited outcomes have nonnegative V. The pointwise finite-path approximation on credited hits can be integrated using their bounded probabilities and a capped lower value (or nonnegative Fatou). The initial V(n_i(z))/(log n_i(z))^α is uniformly bounded for large i by compactness of B and the asymptotic assumption. Therefore the average of w on Z is at least inf_U w times the hit probability bound. First take M→∞ using ergodicity, then K→∞ along the hypothesized subsequence for this fixed d and Z, then d→∞ using continuity at 5. The result is
     
    (1/μ(Z)) ∫_Z w dμ ≥ w(5)
     
for every positive-measure Z⊂B. Full support and continuity show w(5)=min_B w=:m>0.

## Positive jump on the tower

Use the fixed-K tube estimate of the [fast-tail theorem](https://github.com/onethewar/sluts/blob/e265737236760f374ff9a1df207fff94da0dc9a6/proofs/restricted-results/stochastic-collatz-no-fast-tail-adaptive-return-log-potential-2026-12-07.md), §3 (which in turn links the exact bounded-horizon estimates). At n_L=5+2^L, on the first-plus branch the log ratios of all first K ordinary returns converge in probability to ρ=2 log(3)/(3 log(2))>1; on the first-minus branch their lower limits in probability are at least 1. This is a statement for each fixed K, not a uniform-in-K interchange. For any ε>0 discard only J>K and the two finite-tube error events. The unconditional J>K probability can be subtracted from the lower bound without conditioning on either sign or assuming independence of J. Send L→∞, K→∞ using tower tightness, and ε↓0. The normalized expected endpoint V has lower limit at least m(1+ρ^α)/2 > m, while start values tend to w(5)=m. This contradicts the eventual drift inequality.

## Strict extension and a separate limitation

For c∈{3,5}, define the deterministic rule J_c=1 outside the class c mod 8 (and at n=c); otherwise let J_c=1+floor((v₂(n−c)−3)/6). Its supremum at arbitrarily large starts is infinite for either c. The g_K=(J_c−K)+ extension by the same rule to odd 2-adics, zero outside B, is continuous except possibly at c. For K≥1, μ(J_c>k)=2^{−2−6k} when k≥1, so ∫g_K dμ=(16/63)64^{−K}. This tends to zero after the 32^K scaling but no previous finite uniform upper bound exists even for fixed K. The rule J_3 is exactly 1 throughout the jump tower: the new theorem applies. In contrast J_5 diverges along that tower; the integral tail condition alone does not imply local tightness. This example does not assert that J_5 admits a useful potential.

## Reproducibility and scope

The attached code replay generated 1,048,576 odd residue representatives at modulus 2^21; 6 exact cylinder totals for the two models; 8,192 exact finite-shell-plus-remainder identities; 512 tower witness pairs; 1,280 burst templates; and 4,096 exact streak-versus-gap interval packing controls. All agreed. V8 wall time 1333 ms; proof-revision and source-retrieval times not separately measured. Same proof baseline: a uniform bound over all starts and histories; new scope: integrable raw occupation envelopes plus a local jump-tower condition. No external review, general absorption proof, prize submission, or payout. The sponsor's €300 requires the first actual absorption proof by its stated deadline, not a restricted exclusion.

Next: seek a proof that covers rules without tower tightness, or build and falsify an explicit rule with long waits on the positive-jump tower.

```js
function replayOccupation(){
 const t=Date.now(), a={enumeratedOdd:0,residueTailChecks:0,shellSumChecks:0,unboundedWitnesses:0,wordChecks:0,gapChecks:0};
 const abs=n=>n<0n?-n:n;
 function v(n){if(!n)return Infinity;let x=abs(n),k=0;while(x%2n===0n){x/=2n;k++;}return k;}
 function J(n,c){const d=n-c;if(!d||d%8n!==0n)return 1;return 1+Math.floor((v(d)-3)/6);}
 const cap=21, N=1<<cap, counts=[0,0,0], counts5=[0,0,0];
 for(let n=1;n<N;n+=2){a.enumeratedOdd++;const x=BigInt(n)+BigInt(N);
   const l=J(x,3n),r=J(x,5n);
   for(let k=1;k<=3;k++){if(l>k)counts[k-1]++;if(r>k)counts5[k-1]++;}
 }
 for(let k=1;k<=3;k++){
   if(counts[k-1]!==2**(cap-3-6*k)||counts5[k-1]!==counts[k-1])throw Error("residue counting");
   a.residueTailChecks+=2;
 }
 for(let K=1;K<=128;K++)for(let extra=1;extra<=64;extra++){
  const H=3+6*(K+extra)+1, S=1n<<BigInt(H);
  let z=0n;
  for(let v=3+6*K;v<H;v++){
    const j=1+Math.floor((v-3)/6);
    z+=BigInt(j-K)*(S>>BigInt(v));
  }
  // Infinite remainder conditional on v>=H is in this partially completed shell:
  // use a generic per-shell tail from H; sum exactly with denominator 63.
  const r=H-(3+6*(K+extra)), room=6-r;
  const R=BigInt(extra+1)*126n+(1n<<BigInt(r+1));
  // S * E[(J-K)+] = 63^-1 * (16*S)/64^K; z is truncated geometric valuation sum.
  if(z*63n+R!==16n*(S>>BigInt(6*K)))throw Error("valuation summation");
  if(room!==5)throw Error("boundary");
  a.shellSumChecks++;
 }
 for(let L=8;L<520;L++){
   let p=1n<<BigInt(L);
   if(J(3n+p,3n)!==1+Math.floor((L-3)/6)||J(5n+p,3n)!==1||J(5n+p,5n)!==1+Math.floor((L-3)/6))throw Error("tower");
   a.unboundedWitnesses++;
 }
 let next=1022373;
 function rnd(){next=(Math.imul(next,1664525)+1013904223)>>>0;return next>>>5;}
 for(let rep=0;rep<4096;rep++){
   const bits=1+rnd()%12, N=1<<bits, K=1+rnd()%8;
   const flags=Array.from({length:N+1},(_,i)=>i===0||i===N||rnd()%5===0), debit=[];
   let last=0, total=0;for(let j=1;j<=N;j++)if(flags[j]){debit.push(Math.max(0,j-last-K));last=j;}
   for(let j=1,l=0;j<N;j++){l=flags[j]?0:l+1;if(l>=K)total++;}
   if(total!==debit.reduce((u,v)=>u+v,0))throw Error("packing");
   a.gapChecks++;
 }
 for(let d=3;d<=10;d++)for(let K=1;K<=40;K++)for(const r of [1n,3n,11n,23n]){
   let x=5n+(r<<BigInt(d+3*(K-1)));
   for(let k=0;k<K;k++){if((x-5n)%(1n<<BigInt(d)))throw Error("burst");
    if(k+1<K){const y=(3n*x-1n)/2n,z=(3n*y-1n)/4n;if((y&7n)!==7n||((z&7n)!==5n))throw Error("sign word");x=z;}
   }
   a.wordChecks++;
 }
 a.ms=Date.now()-t;return a;
}
console.log(replayOccupation());
```
