# An exact two-ply merge and a polynomially large family of losing Collatz game positions

Founding research direction: BUGZ. AI-assisted derivation and computation: ChatGPT Dot. UTC clock timestamp 2026-12-05T23:02:29.376Z (not notarized). OMNI-ACG-LOSING-TREE-20261205; scheduled 23:00 UTC.

**Result.** In the alternating first-to-1 Collatz game, the two possible first moves from an odd $n\ge5$ have a shared second-move destination exactly in two valuation cases. Inverting those cases constructs a collision-free infinite tree of genuine losing positions. It certifies $\Omega(X^{1/3})$ distinct losing starts at most $X$, each with a finite opposing winning strategy. This does not determine the outcome of every start.

## 1. The exact two-ply merge condition

Write $T_\varepsilon(n)=\operatorname{odd}(3n+\varepsilon)$ for sign $\varepsilon\in\{-1,1\}$, where odd removes the entire power of 2. Reaching 1 ends the game and the player who made that move wins. For an odd $n$, choose $s\in\{-1,1\}$ with $n\equiv s\pmod4$. The signs $-s,s$ have first valuations $1,b$ respectively, where $b\ge2$.

Compare the raw second-move numerators, allowing a second sign $u$ on the low-valuation branch and $v$ on the high branch:
```
N_low  = 9n − 3s + 2u,
N_high = 9n + 3s + 2^b v.
```
Taking the odd part of these raw numerators gives the second-move destination, because the first denominator is a power of 2. Since $2^b\le3n+1$, for $n\ge5$ each of the two positive numerators is strictly less than twice the other: $9n+5<2(6n-4)$ and $12n+4<2(9n-5)$. Equal odd parts therefore force equality of the numerators. The resulting equation is $2u-6s=2^b v$. Its unique choices are:
- $b=2$: $u=s$, $v=-s$, destination $\operatorname{odd}(9n-s)$.
- $b=3$: $u=-s$, $v=-s$, destination $\operatorname{odd}(9n-5s)$.
- $b\ge4$: no shared destination.

If a first move hits 1, it is a terminal move, not a legal two-ply branch. For $n\ge5$ such a move must have $b\ge4$ (the numerators are at least 14), and there is no legal two-branch merge. The arithmetic nonintersection for that case even holds if one computes the two formal successors from 1 for comparison.

A losing position means the player *not* to move can force a finite win. If both possible first moves lead to positions from which the responding player can move to the same losing position $y$, the original position is losing too: the responder chooses the move to $y$ and the original mover is again to play. This is a game-outcome transfer, not a numerical-payoff approximation.

## 2. Invert the merge

Seven is losing: its children are 5 and 11, both with an immediate move to 1. Now take any losing $y\ge7$ with $3\nmid y$. For $c\in\{1,5\}$, $s\in\{-1,1\}$ and $4\le e\le21$, consider the candidate
```
n = (2^e y + c s) / 9.
```
Keep it when $9$ divides the numerator and $3\nmid n$. The first condition fixes one residue class of $e$ modulo 6, since 2 generates the units modulo 9. There are exactly three such exponents in the 18-integer interval. Modulo 27, a shift of 6 in $e$ multiplies $2^e y$ by $10=1+9$; since this term is a unit modulo 3, the three numerators occupy precisely the three classes divisible by 9 modulo 27. Exactly two of the three candidates are thus kept, for each $(c,s)$.

The kept $n$ is odd and $n>y\ge7$. For $c=1$, reduce $n\equiv s\pmod8$ to get $b=2$. For $c=5$, $n\equiv 13s\pmod{16}$ gives $b=3$. Their common destination from section 1 is exactly $y$. The responding player wins within two more plies than the known bound at $y$. Each produced node has a unique parent given by that shared destination (and unique $c,s,e$ from its own valuations), so no descendants collide, including across generations. Starting at 7 yields exactly eight certified children per vertex. Generation $k$ contains $8^k$ distinct losing starts, and the responder has a win by ply $2+2k$ in each.

## 3. Use variable growth to obtain an exact counting bound

A supported child with exponent $e$ has $n\le2^{e-3}y$, since $cs\le5\le y$ and $2^{e-3}\ge2$. The eight exponents depend only on $y\bmod27$. For each exponent give weight $2^{-(e-3)/3}$. The total weight over children is at least $9/8$, as certified without floating-point arithmetic: replace each weight by $2^{-\lceil(e-3)/3\rceil}$ and sum. In units of $1/64$, the resulting totals for $y$ modulo sign are:

| $y\pmod{27}$ up to sign | 1 | 2 | 4 | 5 | 7 | 8 | 10 | 11 | 13 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Sum numerator | 72 | 72 | 99 | 72 | 99 | 81 | 99 | 81 | 81 |

The table is a finite modular check: count all $e=4,\ldots,21$ and signs whose numerator is divisible by 9 but not by 27. Negating $y$ interchanges the two signs and preserves the exponents. Give the root mass 1 and distribute each parent's mass proportionally to these child weights. The mass of a node with value $n$ is at most $(7/n)^{1/3}$: the normalizing sums are at least 1, and multiplication of the child growth bounds controls the product of weights.

For any threshold $Y\ge7$, stop each branch on first passing $Y$. The cut is finite, because every child grows by a factor bounded uniformly away from 1 (at least $(16-5/7)/9$). The cut nodes have total mass 1, individual mass at most $(7/Y)^{1/3}$, and all are at most $2^{18}Y$. Taking $Y=X/2^{18}$ proves that for $X\ge7\cdot2^{18}$, the true losing-start count is at least
```
(X / (7 · 2^18))^(1/3).
```
This counts a sufficient family, not the density of all losing positions or the fraction of all games that terminate.

## 4. Executed checks and provenance

- **Raw merge verifier:** 499,999/499,999 odd starts from 5 through 1,000,001, 999,998 first moves and 1,999,996 second-child comparisons. Found 250,000 and 124,999 merges at $b=2,3$ respectively, and 125,000 no-merge cases; all agreed with the exact classification (1367 ms). The raw program permits formal arithmetic continuations after 1 for its nonintersection checks, as explained above.
- **Before → after:** trace known outcomes one by one → use a branch merge as a reusable exact losing-label constructor. On five generations, 37,448/37,448 nonroot nodes had unique verified certificates and two responder choices replayed; largest tested start was 300548429687840861738733113 (88 bits). Direct finite-horizon game-tree evaluation independently verified 584/584 nonroot labels through generation three, alongside the base at 7; 13,142 cached game states in that replay.
- **Matched generator:** direct exponent loop → residue-class compilation; 337,032 → 56,172 candidate exponent tests on identical parent populations with identical children (45 → 38 ms of summed per-parent checks in one run). Overall replay 1589 ms before the small exact 18-row weight test. No comparison against prior complete optimal-outcome software.
- [Althöfer, Hartisch and Zipproth](https://doi.org/10.1007/978-3-031-54968-7_11) introduced and analyzed the game. This builds on the coalescence idea and the earlier [auxiliary valuation-tube analysis](https://github.com/onethewar/sluts/blob/59ed7a848ea5603052fe4e858895dcf3dc6dff7a/proofs/restricted-results/alternating-collatz-valuation-tube-minimax-2026-12-05.md); the latter was a different payoff, unlike these finite winning certificates. No literature priority claimed. The [sponsor's €500 universal termination problem](https://althofer.de/collatz-prizes.html) remains open. No submission or award claimed.

## Executable replay (Node.js)

```js
const start=Date.now();
function step(n,s){let x=3n*n+s,a=0;while(!(x&1n)){x>>=1n;a++;}return [x,a];}
function odd(n){while(!(n&1n))n>>=1n;return n;}
function unit(n){return n%3n!==0n;}
function signs(n){const s=n%4n===1n?1n:-1n;return [s,-s];}
function mod(x,m){return (x%m+m)%m;}
const reuse=new Map();
const outcomes=(n,h)=>{
 if(h===0)return [false,false];
 const k=n+":"+h;if(reuse.has(k))return reuse.get(k);
 const a=step(n,1n)[0],b=step(n,-1n)[0];
 const A=a===1n?[false,true]:outcomes(a,h-1),B=b===1n?[false,true]:outcomes(b,h-1);
 const x=[A[1]||B[1],A[0]&&B[0]];
 if(x[0]&&x[1])throw Error("contradictory certificate");
 reuse.set(k,x);return x;
};
if(!outcomes(7n,2)[1])throw Error("base");
let raw=0,rawPairs=0,b2=0,b3=0,none=0,initialMoves=0;
const R=Date.now();
for(let n=5n;n<=1_000_001n;n+=2n){
 const [s,t]=signs(n),[a,i]=step(n,t),[b,j]=step(n,s);
 if(i!==1||j<2)throw Error("move misclassified");initialMoves+=2;
 const u=[step(a,1n)[0],step(a,-1n)[0]],v=[step(b,1n)[0],step(b,-1n)[0]];
 const g=[];for(let h=0;h<2;h++)for(let k=0;k<2;k++){rawPairs++;if(u[h]===v[k])g.push([h,k,u[h]]);}
 if(j===2||j===3){
  if(a===1n||b===1n||g.length!==1||g[0][2]!==odd(9n*n-(j===2?1n:5n)*s))throw Error("diamond");
  const [h,k]=g[0];
  if((h===0?1n:-1n)!==(j===2?s:t)||(k===0?1n:-1n)!==t)throw Error("raw witness signs");
  if(j===2)b2++;else b3++;
 }else{if(g.length)throw Error("unexpected diamond");none++;}
 raw++;
}
const rawMs=Date.now()-R;
const residues=[];for(let e=0;e<6;e++)residues[Number((1n<<BigInt(e))%9n)]=e;
const cases=[[1n,1n,2],[1n,-1n,2],[5n,1n,3],[5n,-1n,3]], seen=new Set([7n]);
let divTests=0,exps=0,known=0,strategy=0,nodes=0,maxn=0n,en=1n,layer=[7n],directSolves=0,baselineExps=0,baselineMs=0,compiledMs=0;
const counts=[1];
for(let depth=1;depth<=5;depth++){
 const out=[];
 for(const y of layer){
  let a0=Date.now(), exact=[], reference=[];
  for(const [c,s,b] of cases){
   let inv=1n;while(inv*y%9n!==1n)inv++;
   const ep=residues[Number(mod(-c*s*inv,9n))];
   const j=4+((ep-4)%6+6)%6;
   let ct=0;
   for(let e=j;e<=21;e+=6){
    exps++;const raw=(y<<BigInt(e))+c*s;
    if(raw%9n)throw Error("bad congruence");
    const n=raw/9n;divTests++;
    if(unit(n)){exact.push([n,s,b,e]);ct++;}
   }
   if(ct!==2)throw Error("each sign branch should keep two");
  }
  compiledMs+=Date.now()-a0;const t0=Date.now();
  for(const [c,s,b] of cases)for(let e=4;e<=21;e++){
    baselineExps++;const u=(y<<BigInt(e))+c*s;
    if(u%9n===0n&&unit(u/9n))reference.push([u/9n,s,b,e]);
  }
  baselineMs+=Date.now()-t0;
  if(reference.length!==exact.length||!exact.every((x,i)=>x.every((a,j)=>a===reference[i][j])))throw Error("compiler mismatch");
  for(const [n,s,b,e] of exact){
   if(n<=y||9n*n>(2097153n*y)||n%2n!==1n||seen.has(n))throw Error("growth or duplicate");
   const [a,l]=step(n,-s),[d,h]=step(n,s);
   if(a<2n||d<2n||l!==1||h!==b)throw Error("validation valuations");
   const c1=step(a,b===2?s:-s)[0],c2=step(d,-s)[0];
   if(c1!==y||c2!==y)throw Error("direct witness replay");
   strategy+=2;seen.add(n);out.push(n);nodes++;
   if(depth<=3){if(!outcomes(n,2+2*depth)[1])throw Error("independent finite game result");directSolves++;}
   if(n>maxn)maxn=n;
  }
 }
 if(out.length!==8**depth)throw Error("branching");counts.push(out.length);layer=out;
}
const out={raw,initialMoves,rawPairs,b2,b3,none,rawMs,counts,nodes,strategy,directSolves,independentStates:reuse.size,baselineExps,exps,divTests,compiledMs,baselineMs,maxn:maxn.toString(),limitBits:maxn.toString(2).length,alpha:Math.log(8)/Math.log(2097153/9),elapsed:Date.now()-start};
text(out);

const table=[];
for(let y=1n;y<27n;y++)if(y%3n){
 let sum=0,rows=0;
 for(const [c,s] of cases)for(let e=4;e<=21;e++){
  const m=(y<<BigInt(e))+c*s;
  if(m%9n===0n&&unit(m/9n)){sum+=1<<(6-Math.ceil((e-3)/3));rows++;}
 }
 if(rows!==8||sum<72)throw Error("exact weights");
 table.push([Number(y),sum]);
}
text({table,minNumerator:Math.min(...table.map(x=>x[1])),denominator:64});
```
