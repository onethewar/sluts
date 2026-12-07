# Fair stochastic Collatz: bounded adaptive return rules cannot rescue continuous log-power drift

Founding research direction: BUGZ. AI-assisted derivation and replay: ChatGPT. Recorded 2026-12-07T03:02:27.464Z (UTC, not notarized).

## Theorem

Use the independent fair signs of [Althöfer’s stochastic Collatz prize](https://althofer.de/collatz-prizes.html): from an odd positive integer apply the odd part of 3n±1 and absorb at 1. Let B be the odd residues 3 and 5 modulo 8. The ordinary return chain records successive visits to B or absorption, repeating the absorbing state if reached.

Fix an integer K≥1 and α>0. A bounded adaptive block is any rule that, started in B, chooses an adapted stopping index among the first K ordinary returns, with absorption allowed and with independent auxiliary randomness allowed. The rule may differ arbitrarily with the starting integer and may see the raw sign sequence up to its stopping decision. There is **no** real finite potential V on B∪{1} with

    V(n)/(ln n)^α = w(n)+o(1)  as n→∞ in B,

where w is strictly positive and continuous on the 2-adic B, such that the expected value at the block endpoint is at most V(n) for every sufficiently large n in B. The conclusion also holds for a history-dependent repeated rule if that drift inequality is required conditionally on each past history at every large observed state. This extends the [fixed return-block obstruction](https://github.com/onethewar/sluts/blob/ca806edd64c33eed02079facce87ec32ffd71b49/proofs/restricted-results/stochastic-collatz-no-fixed-block-log-potential-2026-12-06.md); it neither proves nor disproves absorption.

## 1. Long bursts at the two-step return near 5

Normalize Haar probability on the odd 2-adic integers. For fixed sign ε, requiring an odd output y modulo 2^m at valuation v≥1 specifies the single odd input class 3x+ε ≡ 2^v y mod 2^(v+m), of probability 2^(1−v−m). Summing over v gives the original Haar mass 2^(1−m). Thus the raw fair kernel P is stationary under odd Haar. Zero-numerator states and their finite-time preimages have measure zero.

This stationary raw process is ergodic. Indeed, a bounded P-harmonic function h has E[(h(X_1)−h(X_0))²]=0 under stationarity. The sign giving valuation one is chosen with probability 1/2 at each state, so h is invariant almost everywhere under that deterministic one-bit map F. Each of its two mod-4 branches maps bijectively to all odd 2-adic values. Its successive branch symbols are independent fair bits under Haar, and the first j symbols specify one class mod 2^(j+1). Therefore an invariant function is measurable in the independent tail and is almost everywhere constant. For any shift-invariant event of the stationary raw path (including its signs), its conditional probability from the current state is such a harmonic function. The conditional martingale converges to the event indicator, so the event has probability zero or one. This proof uses the raw chain only. No stationarity assertion is made for an adaptively stopped chain. See also the [earlier exact Haar return law](https://github.com/onethewar/sluts/blob/faa1865745ca9c4d57a2836c8becc378835a5fab/proofs/restricted-results/stochastic-collatz-haar-renewal-continuous-residue-obstruction-2026-12-06.md).

Now fix a cylinder U around 5 modulo 2^d, d≥3. The exact negative-sign path goes 5→7→5; the middle state is outside B. At depth L≥6, starting at 5+2^L t, the two negative signs give

    5+2^L t → 7+3·2^(L−1)t → 5+9·2^(L−3)t,

with removed valuations 1 then 2. Choose initial precision L=d+3(K−1). A positive Haar cylinder of starts, and the prescribed first 2(K−1) negative signs, thus give K consecutive ordinary return positions inside U, starting with the current boundary position. This raw event has positive probability under stationarity. Its infinite recurrence is shift-invariant. If recurrence had probability zero, its time-t indicator would tend almost surely to zero, contradicting its constant positive mean. Hence such bursts occur almost surely, including for almost every 2-adic boundary start after conditioning on B. Do this for the countable family of U.

## 2. Every bounded adaptive drift must minimize w at 5

Adding a constant makes V nonnegative on its whole domain. Write m0=min w>0. For a typical 2-adic z in B with the recurrence property above, couple positive integers n_j→∞ tending 2-adically to z under identical raw signs. For any realization with finitely many successful 2-adic returns, all signs, valuations and boundary memberships along that finite path agree for large j. Every corresponding integer endpoint is c n_j+d with fixed c>0 and d, and the log ratio tends to one. In particular all of those finitely many endpoint states eventually exceed the drift cutoff. This finite-word fact does not require residue-continuity of the stopping rule.

Fix a cylinder U as above, and freeze the adaptive observation process at its first visit to U, at any state below the drift cutoff, or after M blocks, whichever happens first. The expected nonnegative stopped potential is at most V(n_j). A skeleton with gaps at most K cannot skip K consecutive ordinary return positions: to pass from strictly before them to strictly after them would require a gap of at least K+1. If a burst occurs among the first M ordinary boundary positions in the coupled 2-adic path, by block M the positive skeleton has hit U for all sufficiently large j, regardless of its choices of gaps. Indeed all needed states, up to at most KM ordinary returns, have stable residues and are large on that finite path. The possible frozen endpoint in U has normalized potential at least inf_U w minus a term tending to zero, uniformly over the finitely many eligible endpoints on that path.

Fatou's lemma consequently gives w(z) ≥ (inf_U w) times the probability from z of a burst among the first M positions. Let M tend to infinity. Almost-sure recurrence gives w(z)≥inf_U w; shrink U to 5. For almost every z in B, w(z)≥w(5). Haar has full support on B and w is continuous, so w(5)=m0. We do not need w constant elsewhere.

## 3. Starting near that minimizer forces the opposite drift

Take n_L=5+2^L as L→∞. The first plus sign sends it to 1+3·2^(L−4), beginning a tube outside B. A tube around 1 with start 1+t·2^r, t fixed positive odd and r large, ends when the accumulated fair one- or two-bit consumptions reach r−2. Its exit value is 1+t·3^T·2^(2−O), where T is the number of raw steps and O is the overshoot, zero or one. Thus T/r→2/3 and the exit log relative to r ln 2 tends to

    ρ = 2 ln(3)/(3 ln(2)) > 1.

For completeness, the masses at T=j for exact hit and one-bit overshoot at depth h=r−2 are 2^(−j) binom(j,h−j) and 2^(−j) binom(j−1,h−j). The two weight sequences are unimodal (their adjacent ratios decrease), their maxima are O(h^(−1/2)) by the binomial bound, and their total masses tend respectively to 2/3 and 1/3 by the one/two-step recurrence. Total variation from one translation is bounded by twice the maximum mass. Therefore conditional exit times become uniform modulo any fixed modulus, and the exit residues tend to a non-atomic 2-adic law since powers of 3 have unbounded order modulo powers of two. For a non-atomic start, any finite affine raw path avoids the exact tube centers and zero numerators almost surely. Tubes end in finite raw time, with chance at least one half to exit directly into B (residual depth two, by the elementary one/two-step recurrence); if necessary, repeat. Consequently any fixed number of subsequent B returns can be captured up to arbitrarily small exception by finitely many valuation/sign/cylinder paths. On each such continuation the endpoint is a fixed positive affine function of the exit, preserving its leading log. This finite-word argument is the same as in the [fixed-block tube proof](https://github.com/onethewar/sluts/blob/ca806edd64c33eed02079facce87ec32ffd71b49/proofs/restricted-results/stochastic-collatz-no-fixed-block-log-potential-2026-12-06.md).

Thus on the first-plus branch the first K ordinary return log ratios all tend to ρ in probability, because there are only finitely many K of them. On the first-minus branch, couple the large integer with the fixed reference 5 using the same signs with first sign minus (so the reference first goes to 7). Follow the reference through K boundary returns or until it reaches 1, whichever comes first; this takes finite time almost surely by the tube-exit argument, allowing absorption. On any fixed reference word before absorption, the large integer follows matching valuations and differs by a positive dyadic multiple of 2^L. Hence the leading log ratio of such returns is one. If the reference instead hits 1, the large integer is then 1+t·2^(L+c) with fixed positive odd t and fixed integer c. It enters the preceding tube and any remaining finite number of observed return log ratios tend to ρ. Truncating to finitely many reference words and letting their total probability tend to one establishes that, on the initial-minus branch, all first K ratios are at least 1−o(1) in probability. No eventual absorption probability at a fixed integer is assumed.

These simultaneous bounds hold for any adaptive choice of one of the first K return positions. Every such observed potential is nonnegative, and w≥m0. Truncation from below or Fatou's lemma with the branchwise probability bounds gives

    lim inf E[V(block endpoint) | n_L] / (ln n_L)^α
       ≥ m0(ρ^α+1)/2  >  m0.

But V(n_L)/(ln n_L)^α→w(5)=m0, a contradiction. This rules out any finite uniform return-horizon bound for this potential class, not just fixed or residue-selected block lengths. Unbounded stopping horizons, other potential scalings and the actual positive-integer absorption conjecture remain open.

## Executed controls

Exact: 5,120/5,120 positive- and signed-2-adic burst representatives; 322,560 validated raw burst steps; 4,725/4,725 insufficient-precision controls; 31,978/31,978 bounded-gap traps and 31,978/31,978 shorter-burst controls (4,753,352 DP cells). The arbitrary adaptive endpoint choice is covered by the analytic gap argument, not by assuming that the stop schedule is independent.

Finite diagnostics: 6,144 deterministic seeded BigInt trajectories, 765,323 raw steps, all prescribed endpoints found. For L=512 and K=8 the entire plus endpoint range is within 0.044 of ρ for 176/192 traces, and all 192/192 minus traces had minimum ratio >0.96. These are diagnostics, not absorption evidence or a proof of the limiting law. Full replay 918 ms in the verified copy (prior run 923 ms). No external adjudication, prize submission, or payout.

Save the block as `replay.js` and run `node replay.js`.

```js
const T=Date.now();
function raw(x,e){let z=3n*x+e;if(!z)throw Error("zero numerator");let v=0;while(!(z&1n)){z>>=1n;v++;}return [z,v];}
const inB=x=>(x&7n)===3n||(x&7n)===5n;
let tubeCases=0,tubeSteps=0,negTube=0;
for(let K=1;K<=64;K++)for(let d=3;d<=18;d++)for(const m of [-37n,-1n,1n,5n,43n]){
 const L=d+3*(K-1),initial=5n+(m<<BigInt(L));let x=initial,c=1n;
 for(let j=0;j<K;j++){
  const want=5n+((c*m)<<BigInt(L-3*j));
  if(x!==want||((x-5n)&((1n<<BigInt(d))-1n))!==0n||!inB(x))throw Error("burst shape");
  if(j+1<K){
   const [y,u]=raw(x,-1n),[z,v]=raw(y,-1n);
   if((y&7n)!==7n||u!==1||v!==2||!inB(z))throw Error("between returns");
   tubeSteps+=2;x=z;c*=9n;
  }
 }
 tubeCases++;
 if(K>1&&d>3){
  let n=5n+(m<<BigInt(L-1));for(let j=1;j<K;j++){const [y]=raw(n,-1n);[n]=raw(y,-1n);}
  if(((n-5n)&((1n<<BigInt(d))-1n))===0n)throw Error("precision negative control");
  negTube++;
 }
}
let trap=0,trapNeg=0,dpCells=0;
function avoid(K,L,U,W){
 const reach=new Uint8Array(W+1);reach[0]=1;let window=1;
 for(let j=1;j<=W;j++){
   if(window&&!(L<=j&&j<=U))reach[j]=1;
   window+=reach[j]-(j>=K?reach[j-K]:0);dpCells++;
 }
 return Boolean(reach[W]);
}
for(let K=1;K<=24;K++)for(let H=K+1;H<=128;H++)for(let a=1;a+K-1<H;a+=Math.max(1,Math.floor(H/13))){
 if(avoid(K,a,a+K-1,H))throw Error("missed guaranteed burst");trap++;
 if(!avoid(K,a,a+K-2,H))throw Error("missed negative short burst");trapNeg++;
}
const log=x=>{const l=x.toString(2).length,k=Math.max(0,l-52);return Math.log(Number(x>>BigInt(k)))+k*Math.LN2;};
let seed=2718807792, rawSteps=0,runs=0;
function rnd(){seed^=seed<<13;seed^=seed>>>17;seed^=seed<<5;return (seed>>>0)&1;}
const rho=2*Math.log(3)/(3*Math.LN2),diag=[];
for(const L of [64,128,256,512])for(const K of [1,2,4,8]){
 const initial=5n+(1n<<BigInt(L)), q=log(initial);let nearPlus=0,noMinusShrink=0,policyStops=0,fallback=0;
 for(const sign of [1n,-1n])for(let run=0;run<192;run++){
  let [x]=raw(initial,sign),j=0,min=Infinity,max=-Infinity,seen=0,steps=0;rawSteps++;
  while(j<K&&steps<20000){
   if(x===1n||inB(x)){const y=log(x)/q;seen++;min=Math.min(min,y);max=Math.max(max,y);if(++j===K)break;}
   if(x!==1n){[x]=raw(x,rnd()?1n:-1n);rawSteps++;}steps++;
  }
  if(j<K){fallback++;continue;}
  if(sign===1n&&Math.max(Math.abs(min-rho),Math.abs(max-rho))<.044)nearPlus++;
  if(sign===-1n&&min>.96)noMinusShrink++;
  policyStops+=seen;runs++;
 }
 diag.push({L,K,nearPlus,noMinusShrink,den:192,policyStops,fallback});
}
const out={tubeCases,tubeSteps,negTube,trap,trapNeg,dpCells,runs,rawSteps,diag,ms:Date.now()-T};console.log(JSON.stringify(out));
```
