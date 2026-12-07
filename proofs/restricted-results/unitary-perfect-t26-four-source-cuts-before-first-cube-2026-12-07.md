# Unitary perfect numbers: four compulsory-source cuts at level 26

Founding research direction: BUGZ. AI-assisted derivation and exact replay: ChatGPT. Recorded 2026-12-07T02:34:17.504Z (UTC, not notarized).

## Restricted result

Let N be unitary perfect and write its two-part as 2^a with a=2^26 m for positive odd m. Assume N has exactly three odd prime-power components of exponent at least two (marks), each at most **3,002,116,539,323,597,672,757,972,089,178 = 14,425,886,659³−1**. No size restriction is made on additional odd primes of exponent one. Then the three marked bases are 3, 5 and 7, and the exponent triple lies in
```text
(12,4,5), or (23,e,f) with e in {5,7} and f in {3,4,5}.
```
The endpoint keeps the three large branch marks at exponent two; no claim is made that this method is maximal or that the cap bounds unitary perfect numbers. These seven profiles are necessary, not constructions. The prior 6,601 exclusions among 10,001 odd m from 1 to 20,001 all survive at the new cap.

## Two layers of forced-source certificates

The [classical balance equation](https://www.cambridge.org/core/journals/canadian-mathematical-bulletin/article/unitary-perfect-numbers/741FD190AF22FFAC67645BCB29324531) is 2N = product of (p^e+1) over prime powers in the factorization. The replay proves p0 prime and 2^(2^26) = −1 mod p0, so p0=76,861,124,116,481 belongs to the initial source for every odd m. The new cap exceeds p0², so its status as ordinary is not automatic. If p0 were marked it would have exponent two because p0³ exceeds the cap. Its source would then be
```text
p0²+1 = 2 × 58,410,073 × 6,234,930,281 × 8,110,807,937.
```
Expand the latter source, stopping at p0 and omitting the sources of any two other marks. There are 23 possible effective additional stops in the full ordinary descendant DAG. No outside stop changes that DAG, and all 277 choices of zero, one or two effective stops force an ordinary overspend. The two independent propagation algorithms agree. Thus p0 is ordinary after all and contributes p0+1. Every ordinary odd prime met in a forced source contributes its own source p+1 exactly once. Its odd descendants strictly decrease. If a non-2 prime not marked receives two units, no new source can remove those units.

**Seed cut.** Expand the descending potential DAG from p0 with every vertex initially considered ordinary. A candidate marked base stops expansion at its occurrence; adding its actual marked source is postponed. A mark outside this DAG cannot affect the seed cut. There are 14 seed vertices including p0; 13 are eligible as marked bases when they occur in this DAG. Exhaust the 378 subsets with at most three eligible bases. Survivors by subset size 0,1,2,3 are 0,1,14,97. That seed cut by itself no longer forces every mark base to be in the DAG.

**Mandatory marked-source cut.** Put d=12,810,187,352,747, u=14,425,886,659 and v=28,851,773,317. All three would have to be squared if marked, since their cubes exceed the cap. The one viable singleton and all but two viable pairs of seed mark bases contain d. The exceptions are {3,u} and {3,v}. Rule these out as follows.

1. If d is marked, include both the initial p0 demand and every prime-power factor of d²+1. Treat d as a stop; ignore its demand limit. Make the full ordinary descendant DAG from these demands, stopping at d. Reclassifying other bases as marks removes their expansions; it cannot introduce any new potential vertices until their own sources are added, which we deliberately omit in this test. Thus any choice of at most two other marks is represented by a subset of at most two of the potential stop vertices. The 19 such vertices, excluding p0 and d, give 191 subsets. Every subset still forces a repeated ordinary prime. Therefore d cannot be a mark, even with two freely placed other marks.
2. If {3,u} or {3,v} are marks, respectively include u²+1 or v²+1 and the p0 demand. Treat 3 and the large mark as stops and ignore their demand limits and the source of 3. The same logic reduces an arbitrary remaining mark to zero or one extra stops in the reachable graph. The 17 and 15 cases respectively, including no effective stop, are all contradictory. This also rejects any inside-DAG triple containing one of those pairs.

These cut tests need not factor any proposed outside mark's source. Anything added after a proven overspend can only worsen it. Independent descending exponents and individual stack arrivals both certify the 223 additional cut rejections. Consequently all actual marks are in the seed DAG (an outside mark would have left at most two cuts in it), and only 12 of the 97 seed-admissible triples remain. For these 12 base triples, enumerate all exact exponent choices under the cap and add all three marked sources. The two propagation methods agree on all 238,948 comparisons and on the full demand maps of the seven survivors. Staying under budget is necessary, not sufficient; in particular no equality of the remaining valuation balance, including its two-part, is claimed.

## Inherited multiplier certificates

Regenerate the [2,235 pinned modular root records](https://github.com/onethewar/sluts/blob/19a9e995d8591e554b222ffbae62dc2cad90a666/proofs/restricted-results/unitary-perfect-t26-ancestry-896-multiplier-classes-2026-12-06.md). Against each of the seven surviving profiles, the replay checks primality, rechecks the modular relation, and inserts the resulting compulsory root alongside p0. Such roots are ordinary in these profiles because their prime bases are not 3, 5 or 7; we do not assume they are ordinary for every possible input before the classification. As in the [previous proof](https://github.com/onethewar/sluts/blob/5ad0eaae851ea144a82bb21ce77d9da4368fbafe/proofs/restricted-results/unitary-perfect-t26-seven-mark-triples-through-1e17-2026-12-07.md), keep the additional mod-3 obstruction only for the (12,4,5) profile. Class masks propagate to every odd multiple of a certificate label. Exact divisibility and progression marking agree on all 10,001 reported m. All seven exclude exactly the same 6,601 of those multipliers as the preceding proof.

## Verification and residual

- Before → after: the previous verified component cap was 10^17. The new cap is about 3.00×10^30, over 30 trillion times larger. Both leave the same seven possible exponent triples. At the new cap the cut gate removes 85/97 base triples and avoids 43,896 of 282,844 exponent candidates from the seed-admissible profiles. The count is from integer-power range lengths, not a measured runtime improvement.
- 238,941 of 238,948 remaining exponent tests reject. Every asserted prime factor was certified by sieve or Lucas, and each factorization checked by exact multiplication. The large probable-prime filter is used only to select candidates; it is not evidence of primality. The replay fails if any necessary factorization or exact certification is unavailable.
- The standalone replay includes 378 seed subsets, 92 separate seed-threshold tests excluding p0 as a candidate, 500 dual source-cut checks, 6,744,476 descending and 5,197,890 stack transitions in the retained profiles. A second phase checks 2,235 roots, 15,645 profile comparisons and 10,001 coverage decisions. In a byte-exact rerun, the classification stage took 39.147 s, including 6,438 independent gate transitions, 1,101,905 rho steps, 5,277 factor-product checks, 414 nontrivial Lucas certifications and 2,146 witness trials. The optional inherited overlay took 9.167 s after separate regeneration of the root bank in 39.138 s. No equal-budget external speed comparison is claimed.
- The unrestricted problem [Erdős #1052](https://www.erdosproblems.com/1052) remains open. The 3,400 remaining tracked m, the composite F26 cofactor, other mark counts, and scopes above the cap are not resolved by this theorem. No novelty certification, prize submission, or payout.

## Runnable replay

Save the following block as `replay.js`; run `node replay.js` for the classification. For the optional multiplier replay, append `require("node:fs").writeFileSync("roots.json", JSON.stringify(rows.map(({m,p})=>({m,p}))))` to the pinned root-record replay, run it, then run `node replay.js roots.json`. The current replay independently checks every input root and the reported coverage.

```js
const T=Date.now(),cap=1e6,A=36,spf=new Int32Array(cap+2),ps=[];
for(let i=2;i<spf.length;i++){if(!spf[i]){spf[i]=i;ps.push(i);}for(const p of ps){if(p>spf[i]||p*i>=spf.length)break;spf[p*i]=p;}}
const fac=new Map();
function F(n){let old=n;if(fac.has(n))return fac.get(n);const a=[];if(n<spf.length){while(n>1){const p=spf[n];let e=0;do{n/=p;e++;}while(n%p===0);a.push([p,e]);}}else{for(const p of ps){if(p*p>n)break;let e=0;while(n%p===0){n/=p;e++;}if(e)a.push([p,e]);}if(n>1)a.push([n,1]);}fac.set(old,a);return a;}
const P=[];for(const p of ps){if(p===2)continue;if(p*p>cap)break;for(let q=p*p,e=2;q<=cap;q*=p,e++)P.push({p,q,e,f:F(q+1)});}
function close(roots,K,work){const use=new Set(),cnt=[0,0,0],todo=roots.slice();let tw=0;
 while(todo.length){const [p,e]=todo.pop();work.n++;if(p===2){tw+=e;continue;}
 let i=p===K[0].p?0:p===K[1].p?1:K[2]&&p===K[2].p?2:-1;
 if(i>=0){cnt[i]+=e;if(cnt[i]>K[i].e)return {bad:2};continue;}
 if(e!==1||use.has(p))return {bad:1};use.add(p);for(const v of F(p+1))todo.push(v);
 }return {tw,use,cnt,bad:0};}
function gcd(a,b){while(b)[a,b]=[b,a%b];return a<0n?-a:a;}
function pow(a,e,m){let o=1n;for(a%=m;e>0n;e>>=1n,a=a*a%m)if(e&1n)o=o*a%m;return o;}
const MRbases=[2n,325n,9375n,28178n,450775n,9780504n,1795265022n];
function probable(n){
 if(n<1000002n)return n>1n&&spf[Number(n)]===Number(n);
 if(!(n&1n))return false;
 let d=n-1n,s=0;while(!(d&1n)){d>>=1n;s++;}
 for(const a of MRbases){if(a%n===0n)continue;let y=pow(a,d,n);if(y===1n||y===n-1n)continue;
 let yes=false;for(let j=1;j<s;j++){y=y*y%n;if(y===n-1n){yes=true;break;}}
 if(!yes)return false;
 }return true;
}
let rhoOps=0,divChecks=0,certs=0,certAttempts=0;
function nontriv(n){
 for(const p of ps.slice(0,45)){const q=BigInt(p);if(n%q===0n)return q;}
 for(let c=1n;c<=12n;c++){let x=2n,y=2n,d=1n;
  for(let j=0;j<120000;j++){x=(x*x+c)%n;y=(y*y+c)%n;y=(y*y+c)%n;d=gcd(x-y,n);rhoOps++;if(d!==1n)break;}
  if(d!==1n&&d!==n)return d;
 }
 throw Error("rho residual "+n);
}
const FACT=new Map([["1",[]]]),CERT=new Map();
function factor(n){const S=String(n);if(FACT.has(S))return FACT.get(S);
 let v;if(n<1000002n)v=F(Number(n)).map(([p,e])=>[BigInt(p),e]);
 else if(probable(n))v=[[n,1]];else{const q=nontriv(n);const m=new Map();for(const [p,e] of [...factor(q),...factor(n/q)])m.set(p,e+(m.get(p)||0));v=[...m].sort((a,b)=>a[0]<b[0]?-1:1);}
 if(v.reduce((y,[p,e])=>y*p**BigInt(e),1n)!==n)throw Error("product");divChecks++;FACT.set(S,v);return v;
}
function certify(n){if(n<1000002n){if(n<=1||spf[Number(n)]!==Number(n))throw Error("base");return;}
 if(CERT.has(n))return;
 const F=factor(n-1n);for(const [p] of F)certify(p);
 for(let a=2n;a<2048n;a++){certAttempts++;if(pow(a,n-1n,n)===1n&&F.every(([p])=>gcd(pow(a,(n-1n)/p,n)-1n,n)===1n)){CERT.set(n,a);certs++;return;}}
 throw Error("no Lucas proof "+n);
}
function closeBig(roots,K,combine){
 const M=new Map(),grades=new Map(K.map(x=>[BigInt(x.p),x.e]));let steps=0;
 function add(p,k){M.set(p,(M.get(p)||0)+k);}
 if(combine)for(const r of K)for(const [p,e] of r.f)add(BigInt(p),e);
 for(const p of roots)add(p,1);
 let P=[];
 while(M.size){let p=0n;for(const q of M.keys())if(q>p)p=q;
 const e=M.get(p);M.delete(p);steps++;
 if(p===2n)continue;
 if(grades.has(p)){if(e>grades.get(p))return {pass:false,steps};P.push([p,e,true]);continue;}
 if(e!==1)return {pass:false,steps};
 P.push([p,e,false]);certify(p);
 for(const [q,d] of factor(p+1n)){certify(q);add(q,d);}
 }
 return {pass:true,steps,P};
}

function independent(roots,K,virtual=[]){
 const stack=roots.concat(virtual).map(p=>[p,1]);
 for(const x of K)for(const [p,e] of x.f)stack.push([BigInt(p),e]);
 const used=new Map(),grades=new Map(K.map(x=>[BigInt(x.p),x.e]));let visits=0;
 while(stack.length){
  const [p,e]=stack.pop();visits++;
  if(p===2n)continue;
  const n=(used.get(p)||0)+e;
  if(n>(grades.get(p)||1))return {pass:false,p:String(p),n,visits};
  used.set(p,n);
  if(grades.has(p))continue;
  certify(p);
  for(const [q,v] of factor(p+1n)){certify(q);stack.push([q,v]);}
 }
 return {pass:true,visits};
}

const CT=Date.now(), oldV=76861124116481n, root=1n<<26n,cap17=14425886659n**3n-1n;
if(pow(2n,root,oldV)!==oldV-1n||oldV**3n<=cap17)throw Error('seed root not ordinary');
const F0=factor(oldV*oldV+1n);for(const [q] of F0)certify(q);
const dag0=new Map(),todo0=F0.map(x=>x[0]);
while(todo0.length){const p=todo0.pop();if(p===2n||p===oldV||dag0.has(p))continue;const f=factor(p+1n);for(const [q] of f)certify(q);dag0.set(p,f);todo0.push(...f.map(x=>x[0]));}
const b0=[...dag0.keys()],good0=[],bad0=[];let trials0=0;
function g0(K){trials0++;const used=new Set(),cut=new Set([oldV,...K]),stack=F0.slice();
 while(stack.length){const [p,e]=stack.pop();if(p===2n||cut.has(p))continue;if(e>1||used.has(p)){bad0.push(K.map(String));return;}used.add(p);stack.push(...dag0.get(p));}
 good0.push(K);
}
g0([]);for(let i=0;i<b0.length;i++){g0([b0[i]]);for(let j=0;j<i;j++)g0([b0[i],b0[j]]);}
if(good0.length||trials0!==277)throw Error("p0 source repair");
const p0data={F0:F0.map(([p,e])=>[String(p),e]),n0:b0.length,trials0};
const seedGraph=new Map(),draw=[oldV];let graphEdges=0;
while(draw.length){
 const p=draw.pop();if(p===2n||seedGraph.has(p))continue;certify(p);
 const f=factor(p+1n);seedGraph.set(p,f);for(const [q,e] of f){if(q!==2n&&q>=p)throw Error("descending");draw.push(q);graphEdges++;}
}
const bases=[...seedGraph.keys()].filter(p=>p!==oldV&&p*p<=cap17).sort((a,b)=>a<b?-1:1);
let seedCombos=0,seedVisits=0;
const viable=[],capCounts=[0,0,0,0], safeCounts=[0,0,0,0];
function seedOK(K){
 const marks=new Set(K),arr=[oldV],used=new Set();
 while(arr.length){
  const p=arr.pop();seedVisits++;if(p===2n||marks.has(p))continue;if(used.has(p))return false;
  used.add(p);for(const [q,e] of seedGraph.get(p))if(q!==2n)for(let j=0;j<Math.min(2,e);j++)arr.push(q);
 }
 return true;
}
const all=[...seedGraph.keys()].filter(q=>q!==oldV), bounds=[];let thresholdTests=0;
function threshold(K){thresholdTests++;if(seedOK(K))bounds.push({K:K.map(String),m:K.reduce((s,x)=>x*x>s?x*x:s,0n)});}
threshold([]);for(let i=0;i<all.length;i++){threshold([all[i]]);for(let j=0;j<i;j++)threshold([all[i],all[j]]);}
bounds.sort((a,b)=>a.m<b.m?-1:a.m>b.m?1:0);
if(bounds[0].m!==14425886659n**2n)throw Error("proof boundary");
const tight=bounds.filter(z=>z.m===bounds[0].m).map(z=>z.K);
const pairGate=[];
for(const p0 of [14425886659n,28851773317n]){
 const f=factor(p0*p0+1n);const Q=[[oldV,1],...f],seen=new Set();
 while(Q.length){
  const [p,e]=Q.pop();if(p===2n||p===3n||p===p0||seen.has(p))continue;
  seen.add(p);certify(p);Q.push(...factor(p+1n));
 }
 const good=[],bad=[];
 for(const w of [0n,...seen]){
  if(w===oldV)continue;
  const stack=[[oldV,1],...f],use=new Set();let hit=null;
  while(stack.length){
   const [p,e]=stack.pop();if(p===2n||p===3n||p===p0||p===w)continue;
   if(e>1||use.has(p)){hit=p;break;}
   use.add(p);stack.push(...factor(p+1n));
  }
  if(!hit)good.push(String(w));else bad.push([String(w),String(hit)]);
 }
 pairGate.push({p:String(p0),good,bad,count:seen.size});
}

const big=12810187352747n, FF=factor(big*big+1n);for(const [q] of FF)certify(q);
const graph=new Map(),q3=[oldV,...FF.map(x=>x[0])];
while(q3.length){const p=q3.pop();if(p===2n||p===big||graph.has(p))continue;certify(p);const f=factor(p+1n);graph.set(p,f);q3.push(...f.map(x=>x[0]));}
const b3=[...graph.keys()].filter(x=>x!==oldV), safe3=[], bad3=[];let trials3=0;
function gate3(K){
 trials3++;const X=new Set([big,...K]),U=new Set(),D=[[oldV,1],...FF];
 while(D.length){const [p,e]=D.pop();if(p===2n||X.has(p))continue;
  if(e>1||U.has(p)){bad3.push([K.map(String),String(p)]);return;}U.add(p);D.push(...graph.get(p));
 }
 safe3.push(K.map(String));
}
gate3([]);for(let i=0;i<b3.length;i++){gate3([b3[i]]);for(let j=0;j<i;j++)gate3([b3[i],b3[j]]);}
if(safe3.length||big**3n<=cap17)throw Error("two spare marks");
function enoughIndependent(cuts,roots){
 const cut=new Set(cuts.map(BigInt)),D=new Map();let steps=0;
 const ins=(p,e)=>{if(p!==2n&&!cut.has(p))D.set(p,(D.get(p)||0)+e);};
 for(const [p,e] of roots)ins(p,e);
 while(D.size){
  let p=0n;for(const v of D.keys())if(v>p)p=v;const e=D.get(p);D.delete(p);steps++;
  if(e>1)return {bad:true,steps};
  certify(p);for(const [q,v] of factor(p+1n))ins(q,v);
 }
 return {bad:false,steps};
}
let handTrials=0,handSteps=0;
for(const a of pairGate){
 const p=BigInt(a.p), markSources=[[oldV,1],...factor(p*p+1n)];
 for(const [w] of a.bad){const t=enoughIndependent([3n,p,BigInt(w)],markSources);if(!t.bad)throw Error("independent pair");handTrials++;handSteps+=t.steps;}
}
for(const [K] of bad3){
 const t=enoughIndependent([big,...K],[[oldV,1],...FF]);if(!t.bad)throw Error("independent two spares");handTrials++;handSteps+=t.steps;
}
for(const K of bad0){
 const t=enoughIndependent([oldV,...K],F0);if(!t.bad)throw Error("independent seed square");handTrials++;handSteps+=t.steps;
}
if(handTrials!==500)throw Error("independent source checks");

const gate3data={F:FF.map(([q,e])=>[String(q),e]),b:b3.map(String),bad3,trials3};
const admitted=bounds.filter(x=>x.m<=cap17&&!x.K.includes(String(big)));
if(admitted.length!==2||admitted.some(x=>x.K.length!==2||!x.K.includes("3")||!pairGate.some(z=>x.K.includes(z.p)&&!z.good.length&&BigInt(z.p)**3n>cap17)))throw Error("outside mark gate");
function families(lo,K){
 capCounts[K.length]++;seedCombos++;
 if(seedOK(K)){safeCounts[K.length]++;viable.push(K);}
 if(K.length<3)for(let i=lo;i<bases.length;i++)families(i+1,[...K,bases[i]]);
}
families(0,[]);const before=viable.filter(x=>x.length===3).length;let scopeRejected=0;
for(let i=viable.length-1;i>=0;i--){
 const K=viable[i], forbidden=K.includes(big)||(K.includes(3n)&&K.some(p=>pairGate.some(z=>z.p===String(p))));
 if(K.length!==3||forbidden){if(K.length===3)scopeRejected++;viable.splice(i,1);}
}
if(viable.length!==12)throw Error("filtered base count");
const powers=new Map(),S=Date.now();
for(const p of new Set(viable.flat())){const opts=[];for(let q=p*p,e=2;q<=cap17;q*=p,e++){const f=factor(q+1n);for(const [u] of f)certify(u);opts.push({p,q,e,f});}powers.set(p,opts);}
const buildMs=Date.now()-S;
function closure(items,descending,extra=[]){
 const marks=new Map(items.map(x=>[x.p,x.e])),q=new Map(),use=new Map(),stack=[[oldV,1],...extra.map(p=>[p,1])], expands=[];
 for(const t of items)stack.push(...t.f);let steps=0;
 if(descending)for(const [p,e] of stack)q.set(p,(q.get(p)||0)+e);
 while(descending?q.size:stack.length){
  let z,e;
  if(descending){z=0n;for(const p of q.keys())if(p>z)z=p;e=q.get(z);q.delete(z);}
  else [z,e]=stack.pop();
  steps++;if(z===2n)continue;const u=(use.get(z)||0)+e;
  use.set(z,u);if(u>(marks.get(z)||1))return {ok:false,z,steps};
  if(marks.has(z))continue;
  certify(z);expands.push(z);
  for(const [p,k] of factor(z+1n)){
   if(p!==2n&&p>=z)throw Error("source decreases");
   if(descending)q.set(p,(q.get(p)||0)+k);else stack.push([p,k]);
  }
 }
 return {ok:true,steps,expands,use};
}
const kept=[],groups=[];let combos=0,descSteps=0,stackSteps=0,aboveOld=0;
for(const K of viable){
 let c=0,surv=0;
 for(const a of powers.get(K[0]))for(const b of powers.get(K[1]))for(const d of powers.get(K[2])){
  const V=[a,b,d],x=closure(V,true),y=closure(V,false);combos++;c++;descSteps+=x.steps;stackSteps+=y.steps;
  if(V.some(t=>t.q>1000000n))aboveOld++;
  if(x.ok!==y.ok)throw Error("independent closure");
  if(x.ok){
   if(x.use.size!==y.use.size||[...x.use].some(([p,e])=>e!==y.use.get(p)))throw Error("accepted output mismatch");
   surv++;kept.push({q:V.map(x=>String(x.q)),p:V.map(x=>String(x.p)),e:V.map(x=>x.e),used:[...x.use].map(([k,e])=>[String(k),e])});
  }
 }
 groups.push({K:K.map(String),c,surv});
}
const result={seedGraph:seedGraph.size,graphEdges,bases:bases.map(String),capCounts,safeCounts,seedCombos,seedVisits,powers:[...powers].map(([k,v])=>[String(k),v.length]),groups,kept,combos,aboveOld,descSteps,stackSteps,buildMs,rhoOps,divChecks,certs,certAttempts,ms:Date.now()-CT};
const expected="12,4,5|23,5,3|23,5,4|23,5,5|23,7,3|23,7,4|23,7,5";
Object.assign(result,{cap:String(cap17),thresholdTests,tight,threshold:String(bounds[0].m),admitted:admitted.map(x=>x.K),pairGate,gate3data,before,scopeRejected,p0data,handTrials,handSteps,ordinaryCutoff:String(oldV*oldV)});
const answer="12,4,5|23,5,3|23,5,4|23,5,5|23,7,3|23,7,4|23,7,5";
if(combos!==238948||before!==97||kept.map(x=>x.e.join(",")).join("|")!==answer)throw Error("wide cap survivors");
console.log(JSON.stringify(result));
const rootFile=process.argv.slice(2).find(z=>z!=="--full");
if(rootFile){
const rows=JSON.parse(require("node:fs").readFileSync(rootFile,"utf8"));
if(!Array.isArray(rows)||rows.length!==2235||rows.some(x=>!Number.isSafeInteger(x.m)||x.m<1||x.m>20001||x.m%2!==1||typeof x.p!=="string"||!/^\d{1,18}$/.test(x.p)))throw Error("root data");
const DS=Date.now(),roots=rows.map(r=>({m:r.m,p:r.p})),cut=new Uint8Array(20002), masks=new Map();let rootChecks=0,comparisons=0,costA=0,costB=0,marks=0;
for(const r of roots){
 const p=BigInt(r.p);certify(p);if(p===oldV||kept.some(b=>b.p.includes(String(p)))||pow(2n,root*BigInt(r.m),p)!==p-1n)throw Error("root certificate");rootChecks++;
 let mask=0;
 for(let i=0;i<kept.length;i++){
  const b=kept[i], K=b.p.map((p,j)=>powers.get(BigInt(p)).find(x=>String(x.q)===b.q[j]));
  const x=closure(K,true,[p]),y=closure(K,false,[p]);comparisons++;costA+=x.steps;costB+=y.steps;
  if(x.ok!==y.ok)throw Error("root closure");
  if(!x.ok||(i===0&&p%3n===2n))mask|=1<<i;
 }
 if(!masks.has(r.m))masks.set(r.m,0);
 masks.set(r.m,masks.get(r.m)|mask);
}
for(const [m,mask] of masks)for(let j=m;j<cut.length;j+=2*m){cut[j]|=mask;marks++;}
const check=[];let full=0;const branch=Array(kept.length).fill(0);
for(let m=1;m<cut.length;m+=2){
 let mask=0;
 for(const [d,c] of masks)if(m%d===0)mask|=c;
 if(mask!==cut[m])throw Error("independent marking");
 check.push([m,mask]); if(mask===127)full++;
 for(let i=0;i<branch.length;i++)if(mask&(1<<i))branch[i]++;
}
if(branch[0]!==6601)throw Error("inherited range");
const u={full,branch,rootChecks,comparisons,costA,costB,marks,classes:masks.size,coverageChecks:check.length,rhoOps,divChecks,certs,certAttempts,ms:Date.now()-DS};
if(u.full!==6601||u.branch.some(x=>x!==6601))throw Error("cross-profile result");console.log(JSON.stringify(u));
}


```
