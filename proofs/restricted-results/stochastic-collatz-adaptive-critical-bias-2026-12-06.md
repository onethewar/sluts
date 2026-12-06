# Stochastic 3n±1: absorption under adaptive critical high-branch bias

Founding research direction: BUGZ. AI-assisted derivation and replay: ChatGPT. Recorded 2026-12-06T10:03:46.820Z (UTC clock, not notarized). This result concerns a modified law and does not solve [Althöfer's Prize 0](https://althofer.de/collatz-prizes.html).

### Claim

On positive odd integers, let L(x) and H(x) be the odd parts of 3x±1, ordered by the removed power of two: L removes one factor of two and H removes at least two. Absorb at 1. Steps may depend on the entire past, but assume that whenever not absorbed, the conditional probability q of using H is at least p★ = log₂(3/2) ≈ 0.584963. Then for every fixed positive odd start x the process hits 1 almost surely.

Write Y(x)=ln(max{1,x−1}), y=Y(x), and c=ln(4/3). For h>y and integer t≥1, with τ the time of first reaching 1,
* P(supₛ Y(Xₛ) ≥ h) ≤ y/h.
* P(τ>t) ≤ y/h + y(2(h+ln 2)−y)/(c²t). In particular at critical bias the bound is Oₓ(t⁻¹ᐟ²) for fixed x, uniformly over eligible adaptive policies.
* If q is at least a fixed p>p★ whenever not absorbed, Eτ ≤ y/((p−p★)ln 2).

The threshold is exact for the global one-step nonpositive-drift certificate Y, not proved sharp for almost-sure absorption of the chain.

### Proof

The case x=1 is immediate. At x≥3 let σ=±1 denote the sign in 3x+σ used by H, and let D=x−1≥2. The low branch uses −σ. Put e=(1−σ)/(3D) ∈ [0,1/3]. Since L=(3x−σ)/2 and L>1,
  exp(Y(L)−Y(x)) = (3/2)(1+e).
The high branch satisfies H≤(3x+σ)/4, and (3x+σ)/4−1≥1. Therefore even with clipping at H=1,
  exp(Y(H)−Y(x)) ≤ (3/4)(1−e).
The conditional expected increment of Y is at most
  ln(3/2) − q ln 2 + (1−q)ln(1+e)+q ln(1−e)
  ≤ −(q−p★)ln 2 + (1−2q)e
  ≤ −(q−p★)ln 2,
where ln(1+z)≤z and p★>1/2 because 9>8. Thus Y(Xₜ) is a nonnegative supermartingale. Integrability follows from the bounded upward increment (≤ln 2). Stopping at the first crossing of h, truncated at t, gives probability ≤y/h, and monotone convergence gives the maximum inequality. Summing the strict drift until absorption gives (p−p★)ln 2 · Σₛ₌₀ᵗ⁻¹P(τ>s)≤y, then the mean bound.

For the tail bound, stop at ρ=min(τ, first crossing of h). Before ρ each step changes Y by Δ; the low branch increases it by at least ln(3/2), and the high branch decreases it by at least c. Both have |Δ|≥c. A crossing overshoots by at most ln 2. Use F(z)=z(2(h+ln 2)−z), nonnegative on all stopped values, with the identity
  F(z+Δ)−F(z) = 2(h+ln 2−z)Δ−Δ².
At any pre-stop state z<h the coefficient of Δ is positive. Its conditional expectation is therefore at most −c². Summing gives Eρ ≤ F(y)/c². The event τ>t entails either having crossed h before absorption or staying unstopped through time t, so the claimed bound follows from the maximum inequality and Markov's inequality. Taking h of order √t proves absorption even at criticality, without independence. For exactness of the one-step threshold, take any x>1 with x≡1 (mod 8): σ=+1, H removes exactly two factors, both envelopes are equalities and e=0. The drift is exactly ln(3/2)−q ln 2, positive for a fixed q<p★.

### What remains for the fair-sign prize

For a fair sign the H probability is exactly 1/2. This violates the condition; the theorem supplies neither an accepted proof nor a counterexample nor evidence of prize eligibility. The target still asks for fixed-start absorption under independent fair signs, not uniform random initial residues. A necessary property of a fair-sign escaping path, almost surely on the nonabsorption event, is that
  limsupₜ t⁻¹ Σₛ<ₜ max(v₂(3Xₛ+signₛ)−2,0) ≤ log₂ 3 − 3/2 ≈ 0.084963.
Indeed every bounded set is visited finitely on nonabsorption: at visits spaced by M moves to [1,M], an all-high block of length M has probability 2⁻ᴹ and forces absorption because each high step strictly decreases odd states greater than 1. Thus Xₛ→∞ on nonabsorption. The exact identity ln Xₜ=ln x+t ln 3−ln 2 Σ v₂+Σ ln(1+signₛ/(3Xₛ)) has correction o(t). The fair high indicators are independent fair bits by conditional symmetry and Σ v₂=t+Σ 1_H+Σ max(v₂−2,0). Use the strong law and ln Xₜ≥0. This is a diagnostic, not a demonstration that positive-probability escape exists or that the necessary property is impossible.

Prior art: the biased theorem uses classical exponential/logarithmic drift and differs from the sponsor's reported mixed-offset variant. The [earlier sign-tube result](https://github.com/onethewar/sluts/blob/45d002b8f3e7ec33115877d35e2be9404564ed3f/proofs/restricted-results/stochastic-collatz-sign-tube-exit-law-2026-12-05.md) analyzes independent fair signs and exits of one tube. Here the critical case comes from the global envelope for x−1 plus the two-sided increment bound. No novelty, external review or independent certification claim.

### Replay and scope

999,999/999,999 odd inputs from 3 through 1,999,999 passed the exact integer envelope and negative-drift-at-3/5 comparators, and 249,999/249,999 checked x≡1 mod 8 inputs gave equality in both branch envelopes. Exact mass propagation versus literal independent sign-tree enumeration: 1,872/1,872 finite fixtures at rational bias 3/5, 4/5, or adaptive switching between them. 186,636 merged states and 373,272 edge propagations versus 6,027,057 literal terminal leaves, which are different units. Elapsed 6434 ms including 910 ms for the integer check and 5524 ms for the paired mass and bound checks; no paid compute. Quantitative bound cross-checks are floating point sanity tests; exact proof above does not use them. Replay with plain Node.js:

```js
console.log(eval("const stamp=Date.now(),D=x=>Math.max(1,x-1),L2=Math.log(2), c=Math.log(4/3);let ncase=0,tube=0,jumps=0,above=0,rows=0,controls=0,leafs=0,branch=0,boundary=0, exactDrift=0,flatNeg=0;\nfunction odd(y){while(y%2===0)y/=2;return y;}\nfunction listed(n){let a=3*n-1,b=3*n+1,l=a%4===2?-1:1;return [l===-1?a/2:b/2,odd(l===-1?b:a),-l];}\nconst driftStart=Date.now();\nfor(let n=3;n<2e6;n+=2){const [a,b,h]=listed(n),d=D(n),A=D(a),B=D(b);if(!(2*A===3*d+1-h&&4*B<=3*d+h-1&&4*B<=3*d&&2*A>=3*d&&A<=2*d))throw Error(\"exact envelope \"+n);\n if(3**2<=2**3||3**5>=2**8)throw Error(\"critical bracketing\");\n if(BigInt(A)**2n*BigInt(B)**3n>=BigInt(d)**5n)throw Error(\"p=3/5 nonnegative drift\");\n exactDrift++;jumps+=2;if(n%8===1){if(2*A!==3*d||4*B!==3*d)throw Error(\"plus tube equality\");tube++;}\n if(n%8===3||n%8===5){if(8*B>3*n+h&&b!==1)throw Error(\"B sharp\");boundary++;}ncase++;}\nconst driftMs=Date.now()-driftStart;\nfunction propagate(x,T,H,mode){\n let M=new Map([[x,1n]]),ex=0n,ab=0n,killed=0n;let S=1n;\n for(let t=0;t<T;t++){let N=new Map();S*=5n;ex*=5n;ab*=5n;\n  for(let [n,w] of M){rows++;const [l,h]=listed(n);let p=mode===0?3:mode===1?4:(n%5===t%5?4:3);\n   for(const [a,b] of [[l,5-p],[h,p]]){branch++;let z=w*BigInt(b);if(a===1)ab+=z;else if(a>=H)ex+=z;else N.set(a,(N.get(a)??0n)+z);}\n  }M=N;\n }let surv=[...M.values()].reduce((a,b)=>a+b,0n);if(surv+ex+ab!==S)throw Error(\"conservation\");return [surv,ex,ab,S];}\nfunction direct(x,T,H,mode){let counts=[0n,0n,0n],K=5n**BigInt(T);\n function go(n,t,w){if(t===T){counts[0]+=w;leafs++;return;}let m=3*n-1,p=3*n+1,e=0,f=0;while(m%2===0){m/=2;e++;}while(p%2===0){p/=2;f++;}\n  let cap=mode===0?3:mode===1?4:n%5===t%5?4:3;\n  for(const [a,z] of [[m,e>f?cap:5-cap],[p,e>f?5-cap:cap]]){const w1=w*BigInt(z);if(a===1||a>=H){counts[a===1?2:1]+=w1*5n**BigInt(T-t-1);leafs++;}else go(a,t+1,w1);}\n }go(x,0,1n);return [...counts,K];}\nconst gridStart=Date.now();\nfor(let n=3;n<80;n+=2)for(let H of [81,201,1025,2001])for(let T of [5,8,12,16])for(let m=0;m<3;m++){\n const a=propagate(n,T,H,m),b=direct(n,T,H,m);if(a.some((x,i)=>x!==b[i]))throw Error(\"exact path mass\");controls++;\n const y=Math.log(D(n)),h=Math.log(D(H));if(Number(a[1])/Number(a[3])>y/h+1e-13)throw Error(\"exit bound\");\n if(Number(a[0]+a[1])/Number(a[3])>y/h+2*(h+L2)*y/(c*c*T)+1e-13)throw Error(\"tail bound\");\n}\n({ncase,tube,jumps,boundary,exactDrift,controls,rows,leafs,branch,driftMs,gridMs:Date.now()-gridStart,totalMs:Date.now()-stamp})"));
```
