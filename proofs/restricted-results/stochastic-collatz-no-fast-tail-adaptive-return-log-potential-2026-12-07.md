# Fair stochastic Collatz: fast-tail unbounded return rules cannot rescue continuous log-power drift

Founding research direction: BUGZ. AI-assisted proof and replay. Recorded 2026-12-07T07:31:33.210Z (UTC, not notarized).

## Statement

Consider [Althöfer's stochastic Collatz prize problem](https://althofer.de/collatz-prizes.html): independent fair signs, take the odd part of \(3n\pm1\), and absorb at 1. Let \(B\) be the odd residues 3 and 5 modulo 8. An ordinary return records a successive visit to \(B\) or absorption, with state 1 repeated if absorbed. An adaptive observation block, starting in \(B\), chooses a positive, adapted number \(J\) of ordinary returns. Repeated decisions may depend on the full past and use auxiliary randomness independent of future signs. Assume that, uniformly over all sufficiently large block-start states and permitted histories,
\[
  \mathbb E[(J-K)_+\mid\text{start history}]\le \eta(K),
  \qquad \liminf_{K\to\infty}32^K\eta(K)=0 .
\]
The tail condition permits genuinely unbounded horizons; for example it holds whenever \(\Pr(J>k\mid\text{history})\le Cq^k\) uniformly for some \(q<1/32\). If absorption occurs, we may terminate the observation there without weakening the asserted impossibility.

For every \(\alpha>0\), there is no finite potential \(V\) on \(B\cup\{1\}\) with \(V(n)/(\log n)^\alpha=w(n)+o(1)\) as positive \(n\to\infty\) in \(B\), \(w\) strictly positive and continuous on 2-adic \(B\), such that the adaptive endpoint satisfies \(\mathbb E[V(\text{endpoint})\mid\text{start history}]\le V(n)\) at every sufficiently large start. This strengthens the [bounded adaptive-horizon theorem](https://github.com/onethewar/sluts/blob/45996ffa1c26a1daf397a564d81644000e24adc9/proofs/restricted-results/stochastic-collatz-no-bounded-adaptive-return-log-potential-2026-12-07.md). The rate condition is sufficient for the obstruction, not proved necessary. This does not settle absorption.

## 1. A density of hard-to-skip bursts

Work first with the stationary raw process under Haar on the odd 2-adics, without integer absorption. As proved in the earlier theorem, this process (including the fair sign labels) is ergodic: each sign preserves odd Haar after summing its geometric valuation law, and the valuation-one branch alone has independent fair cylinder symbols. Null states and their finite-time preimages can be removed. The earlier finite-word coupling matches every finite sequence of signs and valuations for large integer lifts approaching a typical 2-adic point; each matched endpoint is a fixed positive affine map of the starting integer. We use raw ergodicity, not stationarity of the adaptive observations.

Fix \(d\ge3\) and the cylinder \(U=\{x:x\equiv5 \pmod {2^d}\}\). For \(K\ge1\), require initial residue \(5\bmod 2^{d+3(K-1)}\) and \(2(K-1)\) consecutive minus signs. The exact period-two branch \(5\to7\to5\), with valuations 1 and 2, then gives \(K\) consecutive ordinary boundary positions in \(U\), beginning at that raw time. Its stationary raw probability is exactly
\[
   \delta_{d,K}=2^{1-d}32^{-(K-1)}.
\]
Indeed the initial cylinder costs one factor \(1/8\) per extra boundary position, and the two minus signs cost \(1/4\). For almost every starting 2-adic \(z\in B\), for every pair \((d,K)\), the number of these burst starts among the first \(M\) raw times divided by \(M\) tends almost surely to \(\delta_{d,K}\). This is Birkhoff's ergodic theorem on the stationary labelled path, followed by conditioning on the start; use a countable intersection over \(d,K\).

## 2. A sharp combinatorial skip debit

If two consecutive observations are \(j\) ordinary return indices apart, the number of distinct starts for length-\(K\) ordinary-index intervals lying strictly between them is \((j-K)_+\). Therefore each unobserved burst starting inside a finite raw window can be charged to this debit in the one gap containing it. Distinct raw starts of these bursts are distinct ordinary indices. Overlapping bursts incur no difficulty; this count enumerates their starts, not disjoint intervals. The estimate is sharp for arbitrary placements of candidate bursts.

Fix a typical \(z\), and integer lifts \(n_i\to z\) with \(n_i\to\infty\). Put \(H=M+2K\). Consider the first \(H\) adaptive blocks, stopping when an observation hits \(U\) at a raw time at most \(H\), at the first observed state below the drift cutoff, or at the first observation at a raw time greater than \(H\). If fewer than \(H\) adaptive blocks are needed, stop there. Starting and boundary indices include raw time zero. Shift the potential by a constant to make it nonnegative; this does not change its leading weight or the one-block drift. The normalized expected value at this finite block-count stopping time is at most \(V(n_i)/(\log n_i)^\alpha\). Observations across the raw horizon count one final block if needed; the block itself is not truncated into a non-return endpoint.

For fixed \(M,K\), by finite-word coupling, all raw states through time \(H\) have the correct residues and exceed the cutoff with probability tending to one as \(i\to\infty\); the fixed finite path ratios of logarithms tend to one as well. In that event, if at least \(\delta_{d,K}M/2\) bursts start among the first \(M\) raw times and there is no observed hit up to raw time \(H\), all these bursts are skipped. No observation sequence can end before covering the window due to the block cap: every nonabsorbed block advances at least one raw time, and on this event no low-state stop occurs through raw \(H\). Every charged gap began at a large state before the window ended. The sum of skip debits over at most \(H\) blocks started there has expectation at most \(H\eta(K)\), since the event of starting such a block is measurable before the gap is chosen. Markov's inequality gives
\[
 \liminf_{i\to\infty}\Pr_{n_i}(\text{observed hit at raw time at most }H)
 \ \ge\ \Pr_z(\text{at least }\delta_{d,K}M/2\text{ starts})-
           {2H\eta(K)\over M\delta_{d,K}}.
\]
All credited hits are within the finite raw horizon; discarded later observations have nonnegative potential. For fixed \(M,K\), the liminf of the normalize-to-\((\log n_i)^\alpha\) hit value is bounded below by \(\inf_U w\) on the matched finite path. More explicitly, the probability that the uniform finite-path log-ratio error or asymptotic potential error exceeds any fixed \(\varepsilon>0\) tends to zero; auxiliary stop decisions cannot alter that event. Combining the hitting inequality with the drift bound, then taking \(M\to\infty\), yields
\[
  w(z)\ge (\inf_U w)\left(1-{2\eta(K)\over\delta_{d,K}}\right).
\]
Let \(K\to\infty\) along a subsequence on which \(32^K\eta(K)\to0\), then shrink \(U\) to 5. For almost every \(z\in B\) we get \(w(z)\ge w(5)\). Continuity and full support on \(B\) extend the inequality to every 2-adic start in \(B\).

## 3. Fast tails still cannot hide the positive log jump

Let \(n_L=5+2^L\), \(m=\min_B w=w(5)>0\), and \(\rho=2\log3/(3\log2)>1\). The fixed-\(K\) tube and continuation estimate in the preceding theorem gives this simultaneous statement: on the first-plus branch all of the first \(K\) ordinary return log ratios converge to \(\rho\) in probability; on the minus branch all are at least \(1-o(1)\) in probability. There is no claim of uniformity in \(K\) before the \(L\to\infty\) limit. At a large start \(\Pr(J>K)\le\eta(K)\) because \(J\) is integral. Thus, for fixed \(K\) and any fixed small \(\varepsilon>0\), the contribution on the nonexceptional plus branch is at least \(m(\rho-\varepsilon)^\alpha-o(1)\) per unit probability, and on the corresponding minus branch is at least \(m(1-\varepsilon)^\alpha-o(1)\). Bad outcomes are nonnegative. The unconditional probability of discarding a branch outcome because of \(J>K\) is at most \(\eta(K)\); no independence of the adaptive stop is assumed. Let \(L\to\infty\), then \(K\) along the same subsequence and \(\varepsilon\downarrow0\). This gives
\[
 \liminf_{L\to\infty}{\mathbb E V(\text{endpoint})\over(\log n_L)^\alpha}
 \ \ge\ m(\rho^\alpha+1)/2 > m,
\]
contradicting the drift bound because \(n_L\to5\) 2-adically. Only uniform fast tails in ordinary return counts are ruled out. Slower, state-dependent nonuniform tails and other potentials remain unexcluded.

## Reproducibility and scope

16,384 arbitrary gap/interior mask controls and 16,384 exact extremizing gap masks, covering 393,216 gaps and 3,587,172 saturating starts. 1,200 exact signed-lift burst representatives, 27,600 raw steps, 3,072 subcritical and 768 critical-rate rational controls. Final run 2610 ms; no runtime superiority claim. These support the exact proof, not absorption. No external review, prize submission, or payout. Next seek higher-density forced observation cylinders or a genuinely slower, state-dependent candidate drift instrument.

Dependency-free JavaScript:

```js
function replayUnboundedCollatz(){
const t=Date.now(),out={masks:0,saturated:0,intervals:0,saturatingStarts:0,deepBursts:0,rawSteps:0,geometricControls:0,criticalControls:0};
let seed=62605319;const next=()=>((seed=(Math.imul(seed,1664525)+1013904223)>>>0)>>>5);
function score(v,K){let x=0,all=0;for(let r of v){x=r?x+1:0;if(x>=K)all++;}return all;}
for(let K=1;K<=64;K++)for(let rep=0;rep<256;rep++){
 let s=[0],xs=[0],capacity=0;
 for(let j=0;j<24;j++){let gap=1+next()%(2+2*K),l=s.length;capacity+=Math.max(0,gap-K);
  for(let i=1;i<gap;i++){s.push(1);xs.push(+(next()%7!==0));}
  s.push(0);xs.push(0);if(s.length!==l+gap)throw Error("gap length");out.intervals++;}
 if(score(s,K)!==capacity||score(xs,K)>capacity)throw Error("packing");
 out.saturated++;out.masks++;out.saturatingStarts+=capacity;
}
const odd=(x,sgn)=>{x=3n*x+sgn;let v=0;while(!(x&1n)){x>>=1n;v++}return [x,v];};
for(let d=3;d<=12;d++)for(let K=1;K<=24;K++)for(let n of [-13n,-1n,0n,1n,33n]){
 const L=d+3*(K-1),two=2n**BigInt(d),quota=BigInt(L-1+2*(K-1));let x=5n+(n<<BigInt(L));
 for(let j=0;j<K;j++){if((x-5n)%two)throw Error("burst");if(j+1<K){const [y,u]=odd(x,-1n),[z,v]=odd(y,-1n);if(u!==1||v!==2||(y&7n)!==7n)throw Error("raw path");x=z;out.rawSteps+=2;}}
 if((1n<<quota)!==(2n**BigInt(d-1))*(32n**BigInt(K-1)))throw Error("mass");
 out.deepBursts++;
}
for(let d=3;d<15;d++)for(let K=1;K<=64;K++){
 // Geometric survival q^k with q=1/m. eta(K)=m/((m−1)m^K).
 const K0=BigInt(K),pow=2n**BigInt(d-1)*32n**(K0-1n);
 for(let m of [33n,48n,64n,96n]){const a=m*pow,b=(m-1n)*m**K0;
  if(a*(m-1n)*m**(K0+1n)<=b*m*pow*32n)throw Error("subcritical rate");out.geometricControls++;}
 const b=31n*32n**K0;
 if(32n*pow*31n!==b*2n**BigInt(d-1))throw Error("critical constant");
 out.criticalControls++;
}
out.ms=Date.now()-t;return out;
}
console.log(replayUnboundedCollatz());
```
