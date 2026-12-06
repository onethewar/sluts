# A projection certificate for three higher powers in unitary perfect numbers

Founding research direction: BUGZ. AI-assisted proof and exact computations: ChatGPT Dot. Recorded 2026-12-06T03:33:55.984Z (UTC; clock timestamp, not notarized). OMNI-E1052-TRIPLE-PROJECTION; scheduled 03:30 UTC.

## The restricted theorem

Let the exact odd prime powers of exponent at least two in a unitary perfect number consist of **exactly three** (p^e), each at most (10^6) and with distinct odd prime bases. All other odd prime exponents are one, with no size limit on those primes. Write (2^a) for the exact power of two. Then there is no such number if (1\le a\le36), or if (a/d) is a positive odd integer for any (d\in\{24,25,32,35,36\}). Among all 1,674,970 possible triples, 1,672,159 distinct triples are impossible for **every** (a\ge1), irrespective of the five exponent classes.

This is not a solution of [Erdős #1052](https://www.erdosproblems.com/1052), which asks about all unitary perfect numbers. No prize eligibility, independent external acceptance, or originality priority is asserted. Compare [Maciejewski's source-SCC box](https://arxiv.org/html/2605.20475v2#S1.SS2), which bounds different objects; neither result is inferred from an inclusion of the boxes.

## Exact construction and projection

1. At a fixed marked list (K=\{p_i^{e_i}\}), expand the factors of all (p_i^{e_i}+1) as source arrivals, and optionally add the seed (2^a+1). An arriving ordinary odd prime (r) must occur exactly once on the left of the unitary balance and must appear with exponent one on the right, so it forces a source (r+1); any repeat or valuation greater than one is fatal. Arrivals at marked primes accumulate but do not generate a new source, since the original list already includes their correct (p_i^{e_i}+1). Accumulating more than (e_i) is fatal. Each ordinary expansion strictly decreases odd prime factors, so the construction terminates. Exactly the ordinary primes reached must be used: a largest additional ordinary prime not reached would require an arrival from a root or from a larger ordinary prime, neither possible. For a full seed, requiring exact marked totals and exactly (a+1) twos is necessary and sufficient by factorization of the unitary balance. With some roots omitted, ordinary conflicts and marked overflows still imply impossibility: omitted arrivals cannot subtract.
2. For the fast projection, take the first two marked powers in base/exponent order and temporarily omit the third source and mark. Compute their full ordinary support while ignoring duplicates and overflows, still stopping at the first two marks. If the pair has a conflict and the intended third prime base is **absent** from this support, adding its mark cannot change any step or conflict of the pair-only computation. Adding its source subsequently cannot erase the conflict. If the intended mark is in the support, the shortcut cannot be used. The full recomputation actually recovers 157 admissible partial triples from previously failing partial pairs: 149 ordinary-conflict cases and 8 marked-overflow cases. For example, 9 and 15,625 have an ordinary conflict that no longer occurs with 49 marked and added; 9 and 3,125 have a marked overflow that is absent with 271,441 marked and added. These are partial assemblies, not unitary perfect numbers.
3. For inherited classes, if (a=d(2j+1)) then (2^d+1\mid 2^a+1). A conflict from the triple sources plus that divisor of the seed rejects the entire class. Do not impose the exact terminal counts on a partial seed. For (d=24,25,32,35,36), all 2,811 source survivors conflict using only these partial checks. The actual finite computations are below.

## Audit: before → after → delta → verification → residual

- The [earlier BUGZ certificate](https://github.com/onethewar/sluts/blob/cda7a2bc2332cfe96f3ee4a3b4bcf943dfda09d6/proofs/restricted-results/unitary-perfect-two-higher-power-kernels-2026-12-06.md) covered **two** marked powers, not three. The new population comes from 218 odd prime power types, producing 1,674,970 candidate triples. The exact triple source exclusions are 1,634,170 first ordinary conflicts and 37,989 first marked overflows, leaving 2,811. The 740,122 positive additive charge tests reject no additional source survivors, so no class exclusion relies on that auxiliary filter. Its necessity follows by applying the completely additive weight (C) with (C(2)=1, C(r)=C(r+1)) for each odd prime (r), which makes ordinary terms cancel.
- Matched source scan: 14,055,388 stack visits → 839,025 closure visits +584,681 unpruned support visits, with 1,634,252 support membership queries and 1,618,278 actual shortcut rejections. Source scan wall samples: 7,739→815 ms and 7,633→929 ms, baseline first both times. Shared factor/setup stages 272 and 327 ms. This compares the exact same finite population against cached full expansion, not against another author's algorithm.
- A descending-prime count implementation that factors by trial division independently of the memoized factorizer checked all 1,674,970/1,674,970 decisions one by one, and repeated the 101,196 survivor/exact-seed cases. It used 50,630,558 arrival additions, 109,914,863 max-key scanning visits, and 15,657,647 processed prime keys. Its complete matched audit cell took 37,617 ms including the prerequisite pair/stack baseline; a separate recount without per-row comparisons took 29,413 ms including shared setup.
- Full seed survivors: 101,196/101,196 gave identical direct, compiled, and literal BigInt product decisions with zero solutions. Literal products used 1,666,708 terms; uncached-per-row closure 3,137,104 arrival visits, compiled full and inherited checks together 1,237,045 visits (different scopes, not a speed ratio). Full stage 3,616 ms including inherited class testing; main replay 12,442 ms. Partial classes are structural exclusions, not a finite sample over (a).
- **Residual:** other exponent classes, three larger marked powers, four or more marked powers, and unrestricted finiteness. Preserve independent source conflict support rather than treating any failed lower-dimensional closure as automatically fatal after adding a mark. No Lean kernel certification, payout, outside submission or proprietary dependency.

## Standalone Node.js replay

The first section prints the direct/compiled/literal results and the second prints the independently ordered comparison. Date-based timings vary.

```js
const T=Date.now(),cap=1e6,A=36,spf=new Int32Array(cap+2),ps=[];
for(let i=2;i<spf.length;i++){if(!spf[i]){spf[i]=i;ps.push(i);}for(const p of ps){if(p>spf[i]||p*i>=spf.length)break;spf[p*i]=p;}}
const fac=new Map();
function F(n){let old=n;if(fac.has(n))return fac.get(n);const a=[];if(n<spf.length){while(n>1){const p=spf[n];let e=0;do{n/=p;e++;}while(n%p===0);a.push([p,e]);}}else{for(const p of ps){if(p*p>n)break;let e=0;while(n%p===0){n/=p;e++;}if(e)a.push([p,e]);}if(n>1)a.push([n,1]);}fac.set(old,a);return a;}
const charge=new Map([[2,1]]);
function C(n){let z=0;for(const [p,e] of F(n)){if(!charge.has(p))charge.set(p,C(p+1));z+=e*charge.get(p);}return z;}
const P=[];for(const p of ps){if(p===2)continue;if(p*p>cap)break;for(let q=p*p,e=2;q<=cap;q*=p,e++)P.push({p,q,e,c:C(q+1)-e*C(p),f:F(q+1)});}
const seeds=Array.from({length:A+1},(_,a)=>a?F(2**a+1):[]),D=seeds.map((f,a)=>a?f.reduce((z,[p,e])=>z+e*C(p),0)-a-1:0);
function close(roots,K,work){const use=new Set(),cnt=[0,0,0],todo=roots.slice();let tw=0;
 while(todo.length){const [p,e]=todo.pop();work.n++;if(p===2){tw+=e;continue;}
 let i=p===K[0].p?0:p===K[1].p?1:K[2]&&p===K[2].p?2:-1;
 if(i>=0){cnt[i]+=e;if(cnt[i]>K[i].e)return {bad:2};continue;}
 if(e!==1||use.has(p))return {bad:1};use.add(p);for(const v of F(p+1))todo.push(v);
 }return {tw,use,cnt,bad:0};}
function support(roots,lastK){const U=new Set(),todo=roots.slice();while(todo.length){const [p]=todo.pop();if(p===2||U.has(p)||lastK.some(q=>q.p===p))continue;U.add(p);for(const v of F(p+1))todo.push(v);}return U;}
const setup=Date.now()-T, wb={n:0},wf={n:0}, wbSeed={n:0}, wfSeed={n:0}, ms0=Date.now(), survivors=[],decisions=new Uint8Array(1700000);let triples=0, rawBy=[0,0,0], pos=0, posClean=0;
for(let i=0;i<P.length;i++)for(let j=i+1;j<P.length;j++){const q=P[i],r=P[j];if(q.p===r.p)continue;
 for(let k=j+1;k<P.length;k++){const s=P[k];if(s.p===q.p||s.p===r.p)continue;const K=[q,r,s],x=close([...q.f,...r.f,...s.f],K,wb),c=q.c+r.c+s.c;decisions[triples++]=x.bad||c>0?1:0;rawBy[x.bad]++;if(c>0)pos++;if(!x.bad){if(c>0)posClean++;else survivors.push({K,x,c});}
 }}
const baseline=Date.now()-ms0, ms1=Date.now();let gate=0, pairs=0, repairOrdinary=0, repairMarked=0, checked=0;
for(let i=0;i<P.length;i++)for(let j=i+1;j<P.length;j++){const q=P[i],r=P[j];if(q.p===r.p)continue;
 const roots=[...q.f,...r.f],base=close(roots,[q,r],wf),U=base.bad?support(roots,[q,r]):null;pairs++;
 for(let k=j+1;k<P.length;k++){const s=P[k];if(s.p===q.p||s.p===r.p)continue;let verdict;
  if(base.bad&&!U.has(s.p)){gate++;verdict=true;}else{const x=close([...roots,...s.f],[q,r,s],wf);verdict=!!x.bad||q.c+r.c+s.c>0;if(!verdict&&base.bad===1)repairOrdinary++;if(!verdict&&base.bad===2)repairMarked++;}
  if(+verdict!==decisions[checked++])throw Error("projection");
 }}
const fast=Date.now()-ms1;if(checked!==triples||triples>decisions.length)throw Error("capacity");
function assemble(a,K,x,w,partial){const z=close(seeds[a],K,w);if(z.bad)return false;if(K.some((o,j)=>partial?x.cnt[j]+z.cnt[j]>o.e:x.cnt[j]+z.cnt[j]!==o.e))return false;for(const p of x.use)if(z.use.has(p))return false;return partial||x.tw+z.tw===a+1;}
function literal(a,K){const n=1n<<BigInt(a), roots=[...seeds[a],...K.flatMap(o=>o.f)], U=support(roots,K);let left=n+1n,right=2n*n,terms=1;
 for(const o of K){left*=BigInt(o.q)+1n;right*=BigInt(o.q);terms++;}
 for(const p of U){left*=BigInt(p)+1n;right*=BigInt(p);terms++;}
 return [left===right,terms];}
const ms2=Date.now(),by=Array(A+1).fill(0),cNo=Array(A+1).fill(0),both=Array(A+1).fill(0);let full=0, rawTerms=0, sols=[],scalarOpen=0;
for(const {K,x,c} of survivors)for(let a=1;a<=A;a++){
 const all=close([...seeds[a],...K.flatMap(o=>o.f)],K,wbSeed),direct=!all.bad&&all.tw===a+1&&K.every((o,j)=>all.cnt[j]===o.e);
 const v=literal(a,K),comp=c+D[a]===0&&assemble(a,K,x,wfSeed,false);rawTerms+=v[1];full++;if(c+D[a]===0)scalarOpen++;
 if(comp!==direct||v[0]!==direct)throw Error("seed mismatch");if(comp)sols.push([a,K.map(u=>u.q)]);
 const part=!assemble(a,K,x,wfSeed,true),charge=c+D[a]>0;
 if(part)by[a]++;if(charge)cNo[a]++;if(part||charge)both[a]++;
}
const out={types:P.length,triples,rawBy,pos,posClean,survivors:survivors.length,pairs,gate,repairOrdinary,repairMarked,setup,baseline,fast,baseVisits:wb.n,fastVisits:wf.n,full,scalarOpen,rawTerms,sols,seedBase:wbSeed.n,seedFast:wfSeed.n,by,cNo,both,seedMs:Date.now()-ms2,ms:Date.now()-T};
console.log(out);

const separateStart=Date.now(),af=new Map(), A2=36;
function refFact(n){
 if(af.has(n))return af.get(n); const x=n,o=[];
 for(const p of ps){if(p*p>n)break;let v=0;while(n%p===0){n/=p;v++;}if(v)o.push([p,v]);}
 if(n>1)o.push([n,1]);
 if(o.reduce((a,[p,v])=>a*p**v,1)!==x)throw Error("factor product");af.set(x,o);return o;
}
let moves=0,vis=0,parts=0,verified=0,sourceLive=0, seedRows=0, sum=0;
function descending(K,a=0){
 const M=new Map(), mark=new Map(K.map(x=>[x.p,x.e]));
 function add(n){for(const [p,v] of refFact(n)){M.set(p,(M.get(p)||0)+v);moves++;}}
 if(a)add(2**a+1);for(const q of K)add(q.q+1);
 const checked=new Set();let tw;
 while(M.size){
  let p=0;for(const z of M.keys()){vis++;if(z>p)p=z;}
  const k=M.get(p);M.delete(p);parts++;
  if(p===2){tw=k;break;}
  if(mark.has(p)){if(a?k!==mark.get(p):k>mark.get(p))return false;checked.add(p);}
  else{if(k!==1)return false;add(p+1);}
 }
 return !a||checked.size===K.length&&tw===a+1;
}
const lists=[];
for(let i=0;i<P.length;i++)for(let j=i+1;j<P.length;j++){const q=P[i],r=P[j];if(q.p===r.p)continue;for(let k=j+1;k<P.length;k++){const s=P[k];if(s.p===r.p||s.p===q.p)continue;const K=[q,r,s];const ok=descending(K);if(ok===(decisions[verified]===1))throw Error('per-triple independent disagreement '+verified);verified++;if(ok){sourceLive++;lists.push(K.map(o=>o.q).join(":"));for(let a=1;a<=A2;a++){seedRows++;if(descending(K,a))throw Error("descending solution");}}}}
const hash=lists.reduce((s,t)=>{for(let i=0;i<t.length;i++)s=(Math.imul(31,s)+t.charCodeAt(i))>>>0;return s;},2166136261);
const verifiedResult={verified,sourceLive,seedRows,moves,vis,parts,hash,distinctFactors:af.size,ms:Date.now()-separateStart};console.log(verifiedResult);
```
