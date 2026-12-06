# Independent source conflicts for two higher powers in unitary perfect numbers

Founding research direction: BUGZ. AI-assisted proof and exact replay: ChatGPT Dot. UTC clock timestamp 2026-12-06T00:00:27.060Z (not notarized). OMNI-E1052-TWO-KERNELS-20261206, scheduled 00:00 UTC.

**Result.** Among the 23,521 possible unordered pairs of odd prime powers of exponent at least two and value at most $10^6$, with distinct prime bases, 23,247 cannot be the complete pair of higher-power odd components of a unitary perfect number, for **any** power of 2 and any squarefree remainder. The remaining 274 pairs yield no solutions with $1\le a\le36$, where $2^a$ is the exact power-of-two component. None of those remaining pairs can occur at any exponent $a\equiv32\pmod{64}$ either. This is neither a proof of general finiteness nor an exclusion for arbitrary additional higher-power components.

## 1. Exact fixed-kernel assembly

The unitary divisor sum has product form. If $n=2^a\prod_{p\in K}p^{e_p}\prod_{r\in U}r$ with $K,U$ disjoint odd prime sets and all $e_p\ge2$, then the balance equation is
```
(2^a+1) · product_(p in K)(p^e_p+1) · product_(r in U)(r+1)
  = 2^(a+1) · product_(p in K)p^e_p · product_(r in U)r.
```
The pair classification freezes all of $K$ and its exponents. The following construction also works for larger fixed lists.

Treat the odd factors of the explicit factors on the left as required arrival counts. When an odd prime $r\notin K$ arrives, it must be in $U$ (it has valuation 1 on the right), and it generates all prime factors of $r+1$ on the left. Every prime factor of $r+1$ is smaller than $r$, so this forward expansion terminates if the base roots are finite. Store:
- the set of ordinary primes encountered, requiring exactly one arrival each;
- the signed-free arrival counts for marked primes in $K$, whose fixed factors already generate their own separate source terms and are therefore not expanded as $p+1$;
- the arrival count of 2.

Ordinary repeats, multiplicities greater than one, or a marked arrival overflow make the prescribed kernel impossible. That conclusion holds already if a conflict is found using only some of the source terms: no additional terms can subtract required arrival counts. A seed with no conflict must still meet exact marked counts and the count $a+1$ of twos, not merely upper bounds. There can be no extra ordinary primes outside the closure: the largest missing one would have to arrive from an explicit source or a larger ordinary prime whose factor $r+1$ supplies it, and neither is possible. Conversely, if every ordinary prime appears once and all terminal counts match, this closure yields equality by unique factorization.

Thus the incoming counts from the **kernel sources** $\prod(p^{e_p}+1)$ can be compiled once, independent of $a$. For the **seed source** $2^a+1$, expand just once per exponent and marked prime set, independent of marked exponents. If neither side conflicts on its own, combine them by checking disjointness of their ordinary-prime sets and adding terminal counts. Repeated ordinary primes across the two sides are just as fatal as repeats within one side. This is an exact alternative to replaying the whole closure for each test. It is related to the [established dependency graph approach](https://arxiv.org/abs/2605.20475); this certificate uses the complete specified nonsquarefree list, not the same source-component box as that work.

## 2. Inherited exponent classes

If $d\mid a$ and $a/d$ is odd, then $2^d+1$ divides $2^a+1$. Run the same monotone conflict checks on the kernel sources plus the smaller seed $2^d+1$. A conflict rules out the entire class, though *absence* of a conflict never shows existence. Also the [prior additive charge result](https://github.com/onethewar/sluts/blob/fc01e6c5bd7c5eb37b6b74e2cda1ce0b2acd00c6/proofs/restricted-results/unitary-perfect-prime-rewrite-charge-2026-12-05.md) gives $D(d)\le D(a)$ on this class; if the fixed total charge plus $D(d)$ is positive, it is another sound rejection. Do not require exact equality of the terminal counts with a partial seed, since missing contributions could still arrive.

In particular $d=2^t$ covers precisely $v_2(a)=t$. On the 274 surviving pairs, the numbers excluded in those six disjoint valuation classes are as follows (the same pair may be excluded in several classes):

| $t$ | 0 | 1 | 2 | 3 | 4 | 5 |
|---|---:|---:|---:|---:|---:|---:|
| Pairs excluded out of 274 | 92 | 164 | 195 | 187 | 265 | 274 |

The $t=5$ result, together with the kernel-only exclusions, yields the full $a\equiv32\pmod{64}$ exclusion within the specified two-power box, without bounding $a$ itself. Across $1\le d\le36$, there are 8,855 excluded pair/class combinations (overlapping classes), with at least one such exclusion for all 274 pairs.

## 3. What was executed

- **Scope:** exactly two odd higher prime powers ($e\ge2$ and $p^e\le10^6$ each), distinct odd prime bases, no bound on squarefree odd factors. Enumeration of all 218 components yielded 23,521 eligible unordered pairs. The source-only check rejected 22,965 by ordinary repeats/overcounts and 282 by marked overflow as the first failure; only 274 pass. The independent scalar positivity restriction rejects 9,739 pairs, all already rejected by source conflicts in this box. No priority claim is made for every individual exclusion.
- **Before → after → delta:** for each of 36 exactly factored seeds, a complete cached incremental closure on all pairs gave zero candidates. Exact scalar bucket join leaves 112,743/846,756 case rows to enter the compiled pipeline; only 1,983 survive the source-only gate, 1,389 fail seed closure, and none of the remainder meet the summed terminal counts. Full direct pass 6,882,407 arrival visits (3698 ms), versus 189,869 source visits and 11,882 seed visits (source compilation 103 ms plus combined pass 30 ms); this is an end-to-end single-run comparison on this population, not a machine-independent speed or literature record. The compiled pass computed 1,091 distinct seed signatures and had 892 cache hits. Seed exact factorizations and component generation are shared and omitted from this timed comparison.
- **Independent readout:** an unpruned support closure followed by literal BigInt product equality checked all 112,743 scalar survivors and 3,587 additional tested parity-free scalar rejections drawn from 4,096 fixed trials. It evaluated 1,707,888 component terms (3586 ms). Coherence is also required across all 846,756 baseline versus compiled classifications. Inherited conflicts used 93,850 arrival visits (46 ms); main replay 7424 ms before inherited-class checks.
- **Provenance and residual:** [Subbarao and Warren](https://doi.org/10.4153/CMB-1966-018-4), [Wall](https://doi.org/10.4153/CMB-1975-021-9), [Graham](https://doi.org/10.1080/00150517.1989.12429544) and [Maciejewski](https://arxiv.org/abs/2605.20475) are relevant antecedents; the [single-power computation](https://github.com/onethewar/sluts/blob/fc01e6c5bd7c5eb37b6b74e2cda1ce0b2acd00c6/proofs/restricted-results/unitary-perfect-prime-rewrite-charge-2026-12-05.md) remains separate. The 274 surviving source pairs outside the excluded exponent classes, larger prime powers, and kernels with more than two higher powers remain unresolved. The [$10 Erdős finiteness problem](https://www.erdosproblems.com/1052) remains open. No formal Lean run, literature priority, submission, or award claimed.

## Exact executable replay (Node.js)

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

const metricStart=Date.now(), pairs=[], fcache=new Map(), chargeBuckets=new Map(), sourceData=new Map(), seedCache=new Map();
function poll(x){if(!fcache.has(x))fcache.set(x,factor(x+1));return fcache.get(x);}
for(let i=1;i<arr.length;i++)for(let j=i+1;j<arr.length;j++){
 const Q=arr[i].kernel[0],R=arr[j].kernel[0];if(Q[0]===R[0])continue;
 const key=pairs.length,payload={key,Q,R,c:arr[i].charge+arr[j].charge};
 pairs.push(payload);if(!chargeBuckets.has(payload.c))chargeBuckets.set(payload.c,[]);chargeBuckets.get(payload.c).push(payload);
}
let sourceWork=0,seedWork=0,baseWork=0,combineWork=0,sourceOK=0,seedMemoHits=0,baseCap=0,baseTry=0;
function close(start,p,q,count,limit1=Infinity,limit2=Infinity){
 const use=new Set(), stack=[...start];let tw=0,ap=0,aq=0;
 while(stack.length){
  const [r,e]=stack.pop();count(1);
  if(r===2)tw+=e;
  else if(r===p){if((ap+=e)>limit1)return {bad:"marked"};}
  else if(r===q){if((aq+=e)>limit2)return {bad:"marked"};}
  else{if(e!==1||use.has(r))return {bad:"ordinary"};use.add(r);for(const f of poll(r))stack.push(f);}
 }
 return {use,tw,ap,aq};
}
function independent(a,K){
 const X=new Set(),todo=[],mark=new Map(K);
 function add(f){for(const [p] of f)if(p!==2&&!mark.has(p)&&!X.has(p)){X.add(p);todo.push(p);}}
 add(factor(2**a+1));for(const [p,e] of K)add(factor(p**e+1));
 while(todo.length)add(factor(todo.pop()+1));
 let S=(1n<<BigInt(a))+1n, N=1n<<BigInt(a), terms=1;
 for(const p of X)mark.set(p,1);
 for(const [p,e] of mark){const q=BigInt(p)**BigInt(e);N*=q;S*=q+1n;terms++;}
 return [S===2n*N?(N.toString()):null,terms];
}
const sourceFirst=Date.now(),stats={cases:pairs.length*A,pairs:pairs.length,ordinary:0,marked:0,positive:0,positiveClean:0,universal:0,sourceMs:0,baseMs:0,combinedMs:0};
for(const {key,Q,R,c} of pairs){
 if(c>0)stats.positive++;
 const d=close([...Q[3],...R[3]],Q[0],R[0],x=>sourceWork+=x,Q[1],R[1]);
 if(d.bad)stats[d.bad]++;else{if(c>0)stats.positiveClean++;sourceOK++;}
 if(d.bad||c>0)stats.universal++;
 sourceData.set(key,d);
}
stats.sourceMs=Date.now()-sourceFirst;
function reference(a,o,count=true){
 const [p,e,,P]=o.Q,[q,f,,Q]=o.R;
 if(count)baseTry++;
 const n=close([...seeds[a],...P,...Q],p,q,v=>{if(count)baseWork+=v;},e,f);
 if(n.bad||n.ap!==e||n.aq!==f||n.tw!==a+1)return null;
 return ((bigProd([[p,e],[q,f],...[...n.use].map(t=>[t,1])]))<<BigInt(a)).toString();
}
let t=Date.now();
const base=[];
for(let a=1;a<=A;a++)for(const o of pairs){const v=reference(a,o);if(v)base.push([a,o.key,v]);}
stats.baseMs=Date.now()-t;t=Date.now();
const fast=[],scored=[];
let bucketRows=0,compileRows=0,markedOK=0,overlapBad=0, seedRows=0,seedBad=0, nullCharge=0;
for(let a=1;a<=A;a++){
 const curr=chargeBuckets.get(-D[a])??[];bucketRows+=curr.length;
 for(const o of curr){
  scored.push([a,o]);const c=sourceData.get(o.key);if(c.bad)continue;
  const [p,e]=o.Q,[q,f]=o.R,name=a+":"+p+":"+q;compileRows++;
  if(!seedCache.has(name)){seedRows++;seedCache.set(name,close(seeds[a],p,q,n=>seedWork+=n));}else seedMemoHits++;
  const z=seedCache.get(name);if(z.bad){seedBad++;continue;}
  if(c.ap+z.ap!==e||c.aq+z.aq!==f||c.tw+z.tw!==a+1)continue;
  markedOK++;let pass=true;
  for(const r of c.use){combineWork++;if(z.use.has(r)){overlapBad++;pass=false;break;}}
  if(!pass)continue;
  const n=(bigProd([[p,e],[q,f],...[...c.use,...z.use].map(k=>[k,1])])<<BigInt(a)).toString();
  fast.push([a,o.key,n]);
 }
}
stats.combinedMs=Date.now()-t;
if(JSON.stringify(base)!==JSON.stringify(fast))throw Error("classifier mismatch");
let fixedVerify=0,rawTerms=0,rand=0x52ab1907, rawTime=Date.now();
for(const [a,o] of scored){
 const v=independent(a,[[o.Q[0],o.Q[1]],[o.R[0],o.R[1]]]);rawTerms+=v[1];
 if(v[0]!==reference(a,o,false))throw Error("full product scorer");
 fixedVerify++;
}
let negV=0;for(let j=0;j<4096;j++){
 rand=(Math.imul(rand,1664525)+1013904223)>>>0;
 const a=1+rand%A;rand=(Math.imul(rand,1664525)+1013904223)>>>0;const o=pairs[rand%pairs.length];
 if(o.c+D[a]===0)continue;
 const v=independent(a,[[o.Q[0],o.Q[1]],[o.R[0],o.R[1]]]);rawTerms+=v[1];if(v[0])throw Error("charge false rejection");negV++;
}
const result={...stats,solutions:fast,baseTry,baseWork,sourceWork,sourceOK,bucketRows,compileRows,seedRows,seedMemoHits,seedWork,seedBad,markedOK,overlapBad,combineWork,fixedVerify,negV,rawTerms,rawMs:Date.now()-rawTime,ms:Date.now()-metricStart,powerTypes:arr.length-1,chargeDistribution:[...chargeBuckets].map(([k,v])=>[k,v.length]).sort((a,b)=>a[0]-b[0])};

const certStart=Date.now(), survivors=pairs.filter(o=>!sourceData.get(o.key).bad&&o.c<=0);
let inheritedNo=0, inheritedLocal=0, inheritedCharge=0, parityGroupsCovered=0, eliminatesSomeClass=0, residueBuckets=new Map(), inheritedVisits=0;
for(const o of survivors){
 const [p,e]=o.Q,[q,f]=o.R,n=sourceData.get(o.key);let any=false;
 for(let d=1;d<=A;d++){
  const s=close(seeds[d],p,q,x=>inheritedVisits+=x,e,f);
  let local=!!s.bad;
  if(!local){local=n.ap+s.ap>e||n.aq+s.aq>f;
   if(!local)for(const a of s.use){if(n.use.has(a)){local=true;break;}}
  }
  const ch=D[d]+o.c>0;
  if(ch)inheritedCharge++;
  if(local)inheritedLocal++;
  if(ch||local){
    any=true; inheritedNo++;if((d&(d-1))===0)parityGroupsCovered++;
    residueBuckets.set(d,(residueBuckets.get(d)||0)+1);
  }
 }
 if(any)eliminatesSomeClass++;
}
Object.assign(result,{survivors:survivors.length,inheritedNo,inheritedLocal,inheritedCharge,parityGroupsCovered,eliminatesSomeClass,inheritedVisits,inheritedMs:Date.now()-certStart,parityBreakdown:[1,2,4,8,16,32].map(d=>[d,residueBuckets.get(d)||0])});

text(result);
```
