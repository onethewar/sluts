# A prime-rewrite charge for unitary perfect numbers

Founding research direction: BUGZ. AI-assisted proof and replay: ChatGPT Dot. Recorded 2026-12-05T21:03:11.348Z (UTC clock timestamp, not notarized). OMNI-E1052-REWRITE-20261205; scheduled 21:00 UTC.

[Erdős Problem 1052](https://www.erdosproblems.com/1052) asks whether there are finitely many unitary perfect numbers: positive integers with $\sigma^*(n)=2n$, where $\sigma^*$ sums the unitary divisors. This note proves a fingerprint independent of the squarefree odd components, uses it to exclude complete classes of proposed higher-power parts, and gives an exact finite search. It does not resolve finiteness or identify a sixth example.

## 1. Elementary completely additive charge

Define an integer-valued function $C$ on positive integers by $C(1)=0$, $C(2)=1$, $C(p)=C(p+1)$ for odd primes $p$, and complete additivity, $C(mn)=C(m)+C(n)$. This is unambiguous: every prime dividing $p+1$ for odd prime $p$ is smaller than $p$. By induction, $C(n)\ge\log_2 n$, with strict inequality if $n$ has an odd prime factor. Indeed, for odd prime $p$, $C(p)=C(p+1)\ge\log_2(p+1)>\log_2 p$, and factorization gives the general inequality. Computationally, factor a number, replace each occurrence of an odd prime by $p+1$, and continue until only twos remain. $C(n)$ counts those twos with multiplicity; repeated subtrees can be cached.

For $a\ge1$ and odd prime powers define
```
D(a) = C(2^a + 1) − a − 1,
Δ(p,e) = C(p^e + 1) − e C(p).
```
Let $n=2^a\prod_p p^{e_p}$. For any such even $n$,
```
C(σ*(n)) − C(2n) = D(a) + Σ_(p odd, e_p≥2) Δ(p,e_p).
```
In fact the unitary-divisor product formula and complete additivity give this equality with the sum over all odd prime components. All terms with exponent 1 vanish by definition. Since $2^a+1>2^a$, integrality gives $D(a)\ge0$. Therefore **any prescribed full list of odd components of exponent at least 2 whose total charge is positive cannot occur**, regardless of $a$ or the other, squarefree odd factors. More generally every candidate needs $D(a)=B$, with $B=-\sum\Delta$ for that list.

For a small illustrative case, $C(7)=3$ and $C(7^2+1)=C(50)=1+2C(5)=7$, since $C(5)=3$. Thus $\Delta(7,2)=1$: in particular $2^a7^2s$ is never unitary perfect when $s$ is odd squarefree and coprime to 7. This does not rule out $7^2$ when other higher powers are present and supply a negative charge. A zero fingerprint is necessary, not sufficient: for instance $n=18$ has $D(1)+\Delta(3,2)=0$ but $\sigma^*(18)=30\ne36$.

## 2. Lower bounds from incomplete seed factorizations

Let $m$ be any divisor of $2^a+1$. As $C((2^a+1)/m)\ge\log_2((2^a+1)/m)>a-\log_2 m$, integrality proves
```
D(a) ≥ C(m) − floor(log₂ m) − 1.
```
In particular if $d\mid a$ and $a/d$ is odd, $2^d+1\mid2^a+1$, so $D(a)\ge D(d)$. Combine overlapping witnesses by taking the **maximum** forced valuation for each prime, not by counting a prime twice. If $p$ is an odd prime divisor of $2^d+1$, the standard odd-power lifting-the-exponent identity gives $v_p(2^{du}+1)=v_p(2^d+1)+v_p(u)$ for odd $u$. These forced powers can be used directly without factoring the larger seed. Since $C(p)-\log_2 p>0$, for a fixed kernel budget $B$ and fixed $d,p$ as above, the possible $v_p(u)$ are uniformly bounded; any integer $r$ with $r C(p)-\lfloor\log_2(p^r)\rfloor-1>B$ is prohibited as a forced valuation. This is an obstruction for an infinite exponent subfamily, not a bound on all $a$. The code uses exact bit length for the floor and exact divisibility rather than numerical logs.

## 3. Exact search after freezing the higher powers

For fixed $a$ and prescribed complete higher-power list $K$ with distinct odd prime bases, start from the odd prime factors of $2^a+1$ and the odd prime factors of $p^e+1$ for $(p,e)\in K$. Whenever an odd prime $r$ outside the bases of $K$ is discovered, include it as a squarefree component and append the odd factors of $r+1$. Stop at closure; new odd factors from a squarefree component are strictly smaller than it. Any solution must contain all the forced primes. Conversely, if a solution contained an additional prime not in the closure, the largest such prime would require an incoming factor from the seed, a higher-power component, a forced squarefree component, or another missing squarefree component. The first three contradict closure, and the last cannot be larger. Thus there is **at most one candidate**. Test the exact unitary-divisor product on it. Equivalently keep incoming counts and stop early on an overrun; at the end compare the counts for the prescribed higher powers and the count of twos against $a+1$. The closure principle uses the decreasing squarefree factor structure, as in [Graham](https://doi.org/10.1080/00150517.1989.12429544) and the established odd dependency-graph approach; the weighting above is a separate projection of that balance.

## 4. Executed results

- **Exact scope:** $1\le a\le36$ and either no higher odd prime power or exactly one odd prime power $p^e$ with $e\ge2$ and $p^e\le10^6$. There is no size restriction on the squarefree odd part; closure supplies it. All **7,884/7,884** cases were classified by two complete procedures (incremental valuation and independent support closure plus an explicit BigInt product). The only solutions are the five already known: $6,60,90,87360,146361946186458562560000$. No new solutions. The independent complete product replay had 92,941 component product terms (281 ms).
- **Before → after → delta:** cached incremental valuation alone → same engine with exact charge prefilter. 7,884 → 1,192 closure evaluations; 6,692 avoided (84.88% of this population), 5/5 known solutions preserved; 56,688 → 8,854 incoming factor visits; 10,690 → 1,999 expanded squarefree nodes. Warm matched 31-run alternating-order median 29 → 5 ms; both variants reuse seed and kernel factorizations and the factor table, and the charge-scan time is included, common precomputation excluded. Cold sequential batch 28 → 5 ms; not a comparison to literature software.
- **Wider certificate screen:** 218 singleton kernels and 4,096 exponents. Of the 218, **83** have positive charge, so their singleton families are excluded for **every** exponent, not just the measured box. On 892,928 pairs, the ordinary inherited seed-divisor lower bound retained 359,258; combining LTE witnesses retained 339,679, a further 19,579 ruled out. The combined bound improved for 758 exponents beyond the 36 fully factored seeds. 4,096/4,096 partial composite divisors checked against the original seeds in BigInt. The hundreds of thousands surviving the necessary screen are not solutions.
- **Independent numeric identity checks:** 32,768/32,768 even integers through 65,536, and 36/36 seed charges plus 218/218 kernel charges, by uncached prime occurrence rewriting (460 ms) rather than the memoized evaluator; partial screen 99 ms. Main instrument + input generation + primary checks 846 ms; independent product and warm benchmark separately as above (benchmark aggregate 1065 ms). All searches here are exact finite controls, not Lean kernel runs.

## Provenance and residual

[Subbarao and Warren](https://doi.org/10.4153/CMB-1966-018-4) proved basic structural results; [Wall](https://doi.org/10.4153/CMB-1975-021-9) identified the fifth example and published substantial lower bounds for further examples. [Graham](https://doi.org/10.1080/00150517.1989.12429544) settled the entire squarefree odd part, not merely this box. [Maciejewski](https://arxiv.org/abs/2605.20475) supplies bounded kernel/seed filters in a different space. [Hargrave](https://doi.org/10.5281/zenodo.24709184) treats nearly squarefree cases with formal proofs of stated scope. Nothing here claims priority, supersedes those results, or asserts that the charge characterizes equality of integers. Residual: higher powers and exponents outside the box, and an unrestricted bound on odd components. The [$10 problem](https://www.erdosproblems.com/1052) remains open; no prize submission or payout is claimed.

## Replay (Node.js)

```js
const start=Date.now(),cap=1_000_000, A=36;
const spf=new Int32Array(cap+2), ps=[];
for(let i=2;i<spf.length;i++){if(!spf[i]){spf[i]=i;ps.push(i);}for(const p of ps){if(p>spf[i]||p*i>=spf.length)break;spf[p*i]=p;}}
function factor(n){
 const F=[];if(n<spf.length){while(n>1){const p=spf[n];let e=0;while(n%p===0){n/=p;e++;}F.push([p,e]);}return F;}
 for(const p of ps){if(p*p>n)break;if(n%p)continue;let e=0;while(n%p===0){n/=p;e++;}F.push([p,e]);}
 if(n>1)F.push([n,1]);return F;
}
const val=new Map([[2,1]]);
function C(n){let z=0;for(const [p,e] of factor(n)){if(!val.has(p))val.set(p,C(p+1));z+=e*val.get(p);}return z;}
function bigProd(m){return [...m].reduce((z,[p,e])=>z*BigInt(p)**BigInt(e),1n);}
const seeds=Array.from({length:A+1},(_,a)=>a?factor(2**a+1):[]), D=seeds.map((F,a)=>a?F.reduce((w,[p,e])=>w+e*C(p),0)-a-1:0);
const arr=[{kernel:[],charge:0}];
for(const p of ps){if(p===2)continue;if(p*p>cap)break;for(let q=p*p,e=2;q<=cap;q*=p,e++)arr.push({kernel:[[p,e,q,factor(q+1)]],charge:C(q+1)-e*C(p)});}
const Hcache=new Map();
function exact(a,K){
 const H=new Map(K.map(([p,e])=>[p,e])), N=new Map(), visited=new Set(), queue=[];
 let two=0, edges=0, nodes=0;
 function add(F){for(const [p,e] of F){edges++;if(p===2){two+=e;continue;}const v=(N.get(p)||0)+e;N.set(p,v);if(v>(H.get(p)||1))return false;if(!H.has(p)&&!visited.has(p)){visited.add(p);queue.push(p);}}return true;}
 if(!add(seeds[a]))return {edges,nodes};for(const [,,,F] of K)if(!add(F))return {edges,nodes};
 while(queue.length){const x=queue.pop();nodes++;if(!Hcache.has(x))Hcache.set(x,factor(x+1));if(!add(Hcache.get(x)))return {edges,nodes};}
 if(two!==a+1||K.some(([p,e])=>N.get(p)!==e))return {edges,nodes};
 return {edges,nodes,n:(bigProd(N)<<BigInt(a)).toString(),primeCount:N.size+1};
}
function batch(filter){let evals=0,edges=0,nodes=0,sol=[],t=Date.now();for(let a=1;a<=A;a++)for(const o of arr){if(filter&&D[a]+o.charge!==0)continue;const q=exact(a,o.kernel);evals++;edges+=q.edges;nodes+=q.nodes;if(q.n)sol.push([a,o.kernel.map(x=>x.slice(0,3)),q.n,q.primeCount]);}return {evals,edges,nodes,sol,ms:Date.now()-t};}
const ref=batch(false),challenger=batch(true);
if(JSON.stringify(ref.sol)!==JSON.stringify(challenger.sol)||ref.sol.length!==5)throw Error("classification contradiction");
function rawCost(n){const queue=[n];let total=0;while(queue.length){let k=queue.pop();while(k%2===0){k/=2;total++;}if(k===1)continue;let d=3;while(d*d<=k&&k%d)d+=2;if(d*d>k){queue.push(k+1);continue;}queue.push(d,k/d);}return total;}
let rawN=0,rawSeeds=0,rawK=0,tRaw=Date.now();
for(let a=1;a<=A;a++){if(rawCost(2**a+1)-a-1!==D[a])throw Error("raw seed");rawSeeds++;}
for(const o of arr)for(const [p,e,q] of o.kernel){if(rawCost(q+1)-e*rawCost(p)!==o.charge)throw Error("raw kernel");rawK++;}
function canonical(x){let a=0;while(x%2===0){a++;x/=2;}return [a,x];}
for(let n=2;n<=65536;n+=2){
 const [a,odd]=canonical(n), F=factor(odd);let sig=2**a+1, score=C(sig)-a-1;
 for(const [p,e] of F){const q=p**e+1;sig*=q;score+=C(q)-e*C(p);}
 if(rawCost(sig)-rawCost(2*n)!==score)throw Error("raw identity");rawN++;
}
const red=Date.now()-tRaw, tLarge=Date.now(), seenD=new Uint8Array(4097), seenB=new Uint8Array(4097);
let validated=0,improv=0,maxB=0,nonzero=0;
for(let a=1;a<=4096;a++){
 let B=0, V=new Map();
 for(let d=1;d<=A;d++)if(a%d===0&&(a/d)%2){
 B=Math.max(B,D[d]);
 for(const [p,e] of seeds[d]){let u=a/d,v=e;while(u%p===0){v++;u/=p;}V.set(p,Math.max(V.get(p)||0,v));}
 }
 const part=bigProd(V), seed=(1n<<BigInt(a))+1n;
 if(seed%part!==0n||part>=2n*seed)throw Error("inherited divisor");validated++;
 const c=[...V].reduce((w,[p,e])=>w+e*C(p),0);
 const G=c-(part.toString(2).length-1)-1, b=Math.max(B,G,0);
 if(a<=A&&b!==D[a])throw Error("exact small bound");
 if(a>A&&b>B)improv++;
 seenD[a]=B;seenB[a]=b;maxB=Math.max(maxB,b);
 if(b>0)nonzero++;
}
let b0=0,b1=0,b2=0,pure=0;
const by={};
for(const o of arr) if(o.kernel.length){const [p,e,q]=o.kernel[0], B=-o.charge;by[o.charge]=(by[o.charge]??0)+1;
 for(let a=1;a<=4096;a++){b0++;if(B>=seenD[a])b1++;if(B>=seenB[a])b2++;}
 if(B<0)pure++;
}
const metrics={cap,A,kernels:arr.length,ref,challenger,rawN,rawSeeds,rawK,rawMs:red,validated,improv,maxB,nonzero,largeMs:Date.now()-tLarge,b0,b1,b2,pure,hist:by,examples:D.slice(1),elapsed:Date.now()-start};

const ti=Date.now(), idir=[];
let directRows=0,directProducts=0;
for(let a=1;a<=A;a++)for(const o of arr){
 const K=new Map(o.kernel.map(([p,e])=>[p,e])), U=new Set(), todo=[];
 function support(F){for(const [p] of F)if(p!==2&&!K.has(p)&&!U.has(p)){U.add(p);todo.push(p);}}
 support(factor(2**a+1));for(const [p,e,q] of o.kernel)support(factor(q+1));
 while(todo.length)support(factor(todo.pop()+1));
 for(const p of U)K.set(p,1);
 let sigma=(1n<<BigInt(a))+1n;
 for(const [p,e] of K)sigma*=BigInt(p)**BigInt(e)+1n;
 const n=bigProd(K)<<BigInt(a);
 if(sigma===2n*n)idir.push([a,o.kernel.map(x=>x.slice(0,3)),n.toString(),K.size+1]);
 directProducts+=K.size+1;directRows++;
}
if(JSON.stringify(idir)!==JSON.stringify(ref.sol))throw Error("independent full product classifications");
const directMs=Date.now()-ti;
const tb=Date.now(), wb=[],wc=[];
for(let i=0;i<31;i++){if(i%2){wc.push(batch(true).ms);wb.push(batch(false).ms);}else{wb.push(batch(false).ms);wc.push(batch(true).ms);}}
const med=x=>[...x].sort((a,b)=>a-b)[Math.floor(x.length/2)];
Object.assign(metrics,{directRows,directProducts,directMs,warmRounds:wb.length,warmRefMedian:med(wb),warmChallengerMedian:med(wc),warmTotal:Date.now()-tb});

text(metrics);
```
