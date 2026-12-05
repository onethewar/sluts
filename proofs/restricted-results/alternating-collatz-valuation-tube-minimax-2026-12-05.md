# Exact exit minimax and a ranking-function obstruction for the alternating Collatz game

Founding research direction: BUGZ. AI-assisted derivation and computational replay: ChatGPT Dot. Recorded 2026-12-05T20:32:12.411Z (UTC clock timestamp; not a notarization). Cycle OMNI-ACG-TUBE-MINIMAX-20261205, scheduled 20:30 UTC.

**Scope.** The original [3n±1 game](https://althofer.de/collatz-prizes.html) alternates signs chosen by two players; the player who moves to 1 wins. Below, *minimizer* and *maximizer* instead refer to a finite auxiliary game with the same transitions before exit and the numerical exit state as payoff. No equivalence to the original win/loss strategy is asserted. The growth bound applies to the original transition rules against every opponent, but only through a specified finite horizon.

## 1. Exact reduction

Let $s\in\{-1,1\}$, $m$ be a positive odd integer, $K\ge3$, $n=s+2^Km$, and $L=K-2$. For a move with sign $\varepsilon$, replace $x$ by the odd part of $3x+\varepsilon$. Before the accumulated halving count $S_t$ reaches $L$, the state is
```
x_t = s + 3^t · 2^(K−S_t) · m.
```
Indeed, if $e=K-S_t\ge3$, then $3x_t+s=4s+3^{t+1}2^em$ has exact valuation 2, while $3x_t-s=2s+3^{t+1}2^em$ has exact valuation 1. After the stated division both have the same form with exponent $e-2$ or $e-1$. Thus each player literally chooses the next increment $a\in\{1,2\}$ until exit. Let $\tau=\min\{t:S_t\ge L\}$ and $O=S_\tau-L\in\{0,1\}$. No move before or at exit hits 1 because $3^t2^{K-S_t}m\ge2$ and is strictly greater than 2 for $t\ge1$. The exit state is $s+3^\tau 2^{2-O}m$. It increases strictly with $\tau$ when comparing different times, regardless of overshoot (one factor of 3 beats a factor of 2); for tied time it decreases with $O$.

## 2. A saddle point, not just a simulation

The minimizer plays 2 and the maximizer plays 1. Write $S_t^*$ for the sums of this reference play up to exit, and extend its increment schedule if needed. With the maximizer fixed, any deviation by the minimizer gives $S_t\le S_t^*$ up to the earlier stopping point. It therefore exits no earlier; at equal exit time its overshoot is no larger. Its payoff is at least the reference payoff. With the minimizer fixed the reversed inequalities show any maximizer deviation has payoff at most the reference payoff. These comparisons apply to arbitrary history-dependent replies and to each subgame with a given residual threshold and seat; they establish the saddle point.

For $L=3q+r$, the exact $(\tau,O)$ is:

| $r$ | Maximizer moves first | Minimizer moves first |
|---|---|---|
| 0 | $(2q,0)$ | $(2q,0)$ |
| 1 | $(2q+1,0)$ | $(2q+1,1)$ |
| 2 | $(2q+2,1)$ | $(2q+1,0)$ |

The table evaluates the pair in a constant number of integer operations. Materializing the potentially large exit integer itself still requires exponentiation and big-integer arithmetic.

## 3. Uniformly forced growth, with residue constraints

Fix $M=2^a M_o$ with $M_o$ odd and any fixed positive odd $m$ divisible by $M_o$. Start at $n=1+2^Km$. Put $b=\max(a,3)$ and $k=\lfloor(K-b)/3\rfloor$ for $K\ge b$. Designate either player as the delaying player. On every turn that player chooses exponent 1 (sign −1). The opponent contributes at most 2 per full pair, hence $S_{2j}\le3j$ for $0\le j\le k$. Intermediate $S_t$ is increasing, so the whole prefix lies at remaining exponent at least $b\ge3$ (the induction cannot leave that range before the bound), no state hits 1, and every state is 1 modulo $M$. For each full pair,
```
x_(2j) − 1 ≥ (9/8)^j · (n − 1).
```
For fixed $M,m$, the horizon is at least $\tfrac23\log_2 n-O(1)$ plies along these starts, and at the final checkpoint
```
log(x_(2k)) / log(n) ≥ ρ − o(1),    ρ = 2 log₂(3) / 3 = log₈(9) > 1.
```
In fact, writing $n-1=2^Km$ gives $\log_2(n-1)=K+O(1)$; the extra log growth is at least $k\log_2(9/8)$. This is a lower bound on delay and size, not a draw or an infinite play certificate.

### Consequence: a class of two-ply descent certificates cannot work

For either seat to move first, there is no strategy for one player that makes a potential
```
V(n) = (log n)^α g(n) + o((log n)^α),   α > 0
```
nonincreasing after every full pair against every opponent outside some finite exceptional set, where $g$ is positive and continuous on the odd profinite integers. This includes a positive periodic leading weight for any finite modulus. In fact continuity at 1 and $g(1)>0$ suffice. Choose $\delta>0$ so that $\rho^\alpha(1-\delta)/(1+\delta)>1$. By continuity, choose $M$ so that on $x\equiv1\pmod M$ the leading weight differs from $g(1)$ by at most $\delta g(1)$. Run the delay strategy of Section 3 with fixed $m$ and $K\to\infty$. Every pair checkpoint stays outside the finite exceptional set, since it is at least $n$; a first-seat intermediate checkpoint can shrink by a factor $3/4$ at worst and still tends uniformly to infinity. The asymptotic errors at the first and final states vanish relative to their positive leading terms. The lower limit of the ratio of their potentials is at least $\rho^\alpha(1-\delta)/(1+\delta)>1$, contradiction. The same contradiction holds for any fixed block length of an even number of plies: take the largest whole number of blocks inside the prefix; the lost number of pairs is bounded. Also, two-ply descent is impossible for any potential bounded above and below by positive multiples of $n^\beta$ eventually, for $\beta>0$: the size gain raised to $\beta$ grows without bound, regardless of any residue modulation. This is an obstruction to these proof instruments, not to strategic play based on nonlocal win/loss labels.

## Verification and cost

- **Before → After:** reserve-state dynamic program, $O(L)$ computation for the two seats through threshold $L$ → exact table, $O(1)$ integer operations per $(L,\text{seat})$. The batch was 16,384/16,384 identical pairs, thresholds 1–8,192. Transition scores evaluated by the DP: 32,768 → 0 in the closed-form batch; this does not count the table's own arithmetic as free. Small one-shot timings on this batch were 3 ms DP and 6 ms table plus comparison, so no measured wall-clock speedup is claimed.
- **Independent replay:** raw signed big-integer successor trees for $K=3,\ldots,16$, both centers, $m=1,3,7$, both seats: 168/168 roots, 61,608/61,608 raw move valuation matches, 30,804/30,804 greedy internal-node tests, 61,776 node visits (65 ms). An additional 31,200/31,200 raw prefix checks on prescribed opponents, both seats, several moduli, and $K$ up to 521 (29 ms). These are overlapping controls, not percentages of the conjecture.
- **Provenance:** [Althöfer, Hartisch, and Zipproth](https://doi.org/10.1007/978-3-031-54968-7_11) introduced and analyzed the two-player game. The [sponsor](https://althofer.de/collatz-prizes.html) reports prior optimal-outcome computation through $10^9-1$. This note transfers the earlier [shifted valuation-tube identity](https://github.com/onethewar/sluts/blob/45d002b8f3e7ec33115877d35e2be9404564ed3f/proofs/restricted-results/stochastic-collatz-sign-tube-exit-law-2026-12-05.md) from random to adversarial play and proves a separate obstruction. No claim of literature priority or comparison with the original game's full solver. Residual: the original terminal win/loss objective after tube exit, and the €500 universal prize condition, are open. No submission or award claimed.

## Executable independent checks

Save as `verify.cjs` and run with Node.js. Millisecond timings vary.

```js
const ans=(L,H)=>{const q=Math.floor(L/3),r=L%3;return [2*q+(r?(H?1:r):0),r===0?0:+(H?r===1:r===2)]};
const lex=(x,y)=>x[0]-y[0]||y[1]-x[1];
const maxL=8192,T0=Date.now();
const dp=[new Int32Array(maxL+1),new Int32Array(maxL+1)];
for(let i=1;i<=maxL;i++)for(let H=0;H<=1;H++){
 const a=i===1?2:dp[1-H][i-1]+2,b=i<=2?2-(2-i):dp[1-H][i-2]+2;
 dp[H][i]=H?Math.min(a,b):Math.max(a,b);
}
let td=Date.now()-T0,t=Date.now(),mismatches=0,checksum=0;
for(let L=1;L<=maxL;L++)for(let H=0;H<=1;H++){const [p,o]=ans(L,H);if(2*p-o!==dp[H][L])mismatches++;checksum+=2*p-o;}
const tf=Date.now()-t;
const next=(x,e)=>{let y=3n*x+BigInt(e),a=0;while((y&1n)===0n){y>>=1n;a++;}return [y,a];};
let rawNodes=0,roots=0,edges=0,signMatches=0,greedy=0;
let traw=Date.now();
for(let K=3;K<=16;K++)for(const s of [-1n,1n])for(const m of [1n,3n,7n])for(let H=0;H<=1;H++){
 const n=s+(1n<<BigInt(K))*m,L=K-2;
 function walk(x,h,depth,S){
   rawNodes++;
   if(S>=L){const o=S-L, v=s+3n**BigInt(depth)*(1n<<BigInt(2-o))*m;if(x!==v)throw Error("raw exit");return [depth,o,x];}
   const a=[];
   for(const e of [-1,1]){
    const [y,p]=next(x,e);edges++; if(!(y>1n))throw Error("premature hit");
    if(p!==(BigInt(e)===s?2:1))throw Error("raw exponent");
    signMatches++;a.push(walk(y,1-h,depth+1,S+p));
   }
   const c=a[0][2]<a[1][2]?-1:a[0][2]>a[1][2]?1:0;
   if(c!==Math.sign(lex(a[0],a[1])))throw Error("payoff ordering");
   let j=h?(c<=0?0:1):(c>=0?0:1);
   const g=(h?Number(s):-Number(s))===-1?0:1;
   if(a[j][2]!==a[g][2])throw Error("greedy not optimal");
   greedy++;
   return a[j];
 }
 const p=walk(n,H,0,0),q=ans(L,H);if(lex(p,q)!==0)throw Error("initial root");roots++;
}
traw=Date.now()-traw;
let prefixChecks=0, minDepth=Infinity, last=null,tpre=Date.now();
for(const K of [15,16,23,24,32,51,64,101,128,257,521])for(const q of [1n,15n,45n,105n,945n]){
 const k=Math.floor((K-5)/3), n=1n+(1n<<BigInt(K))*q, M=32n*q;
 for(const signRule of [0,1,2,3])for(const seat of [0,1]){
  let x=n,S=0,t=0;
  for(let j=1;j<=2*k;j++){
   const maxTurn=j%2===1-seat, e=maxTurn?-1:signRule===0?1:signRule===1?-1:signRule===2?(j%4<2?1:-1):((x>>3n)&1n?1:-1);
   const [y,a]=next(x,e);x=y; S+=a;
   if((x-1n)%M!==0n||x<=1n||S>=K-2)throw Error("prefix");
   if(j%2===0){t++;if((x-1n)*8n**BigInt(t)<(n-1n)*9n**BigInt(t))throw Error("gain"); }
   prefixChecks++;
  }
  minDepth=Math.min(minDepth,t);
  last={K,pairs:t};
 }
}
if(mismatches)throw Error("DP");
text({maxL,dpChecks:2*maxL,dpChildExam:4*maxL,td,tf,checksum,roots,rawNodes,edges,signMatches,greedy,traw,prefixChecks,prefixMs:Date.now()-tpre,last});
```
