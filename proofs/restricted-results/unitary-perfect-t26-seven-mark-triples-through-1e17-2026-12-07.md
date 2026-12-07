# Unitary perfect numbers: seven surviving mark triples through 10^17 at level 26

Founding research direction: BUGZ. AI-assisted derivation and computation: ChatGPT. Recorded 2026-12-07T01:04:24.440Z (UTC, not notarized).

**Restricted theorem.** Suppose $N$ is unitary perfect, $2^a \Vert N$, and $a=2^{26}m$ with $m$ positive odd. Assume exactly three odd prime powers in its factorization have exponent at least two; call these powers marks. If all three are at most $10^{17}$, their bases must be $3,5,7$ and the exponent triple must be in
$
\{(12,4,5)\}\ \cup\ \bigl(\{23\}\times\{5,7\}\times\{3,4,5\}\bigr).
$
This is a necessary list, not a claim that any listed triple gives a unitary perfect number. There is no bound on the other odd prime bases. Moreover, for each of 6,601 of the 10,001 odd multipliers from 1 through 20,001, none of the seven profiles survives the inherited root certificates. These are exactly the multipliers excluded by the preceding replay for its smaller cap.

## Proof: bound the mark bases without scanning up to the cap

1. The exact balance equation is `2N = product_{p^e || N}(p^e+1)`. Use the certified prime `p0 = 76861124116481`, for which `2^(2^26) = -1 (mod p0)`. It divides the initial source for every odd m. Any prime q dividing that initial source has $v_2(\operatorname{ord}_q(2))=27$. Thus q is 1 modulo $2^{27}$, hence 1 modulo 8. The quadratic-residue criterion for 2 then makes its order divide $(q-1)/2$, so q is 1 modulo $2^{28}$. The candidate $1+2^{28}$ is divisible by 17, while $(1+2^{29})^2>10^{17}$. Therefore every initial source prime, including p0, is ordinary (exponent one) under the larger cap.
2. Begin at p0. Whenever encountering an odd prime not designated a mark, expand its forced source $p+1$. Every odd child is strictly smaller, so the full potential expansion before stopping at any mark forms a finite DAG. The replay certifies all prime vertices and factors, and gives 14 vertices. Only eight are small enough that their square is at most $10^{17}$: `3,5,7,17,19,37,47,2141`. A mark outside the DAG cannot affect this expansion.
3. For a fixed subset of those eight, stop the seed traversal at marks; pay no valuation constraints on the marks yet. Reject as soon as an ordinary non-2 prime is encountered twice, because each arrival consumes at least one unit and its exponent is one. It is enough to represent prime power arrivals by at most two copies in this preliminary step. Exhaust all subsets of sizes 0, 1, 2, 3 (respectively 1, 8, 28, 56). None of sizes 0 through 2 survives, so all three actual mark bases must be in the DAG. The only six possible base triples are the rows below. This stage uses only p0, not the exponent sources.
4. For each row, enumerate exactly the exponent choices at or below the cap. Now add the source of every chosen mark together with p0. Factor all arrivals. Marked primes may receive exactly up to their specified exponent; unmarked primes may receive one. A new ordinary prime forces exactly one expansion of p+1, and a marked prime is not expanded at an arrival because its source was already inserted. Every source factor is a forced positive contribution to the balance equation, so later sources can never repair an overspend. The replay implements both descending demand aggregation and separate arrival-stack propagation; they agree on all 34,408 candidates and on each accepted demand map. Ignoring the 2-budget and stopping at an underfilled odd demand gives only necessary conditions, as intended.

| Possible bases | Exponent triples checked | Survivors |
|---|---:|---:|
| 3, 5, 7 | 14,858 | 7 |
| 3, 5, 2141 | 3,128 | 0 |
| 3, 7, 19 | 7,752 | 0 |
| 3, 7, 37 | 5,814 | 0 |
| 3, 19, 2141 | 1,632 | 0 |
| 3, 37, 2141 | 1,224 | 0 |

## Preserve the earlier multiplier exclusions at the larger cap

Regenerate the 2,235 modular root records from the [pinned preceding proof and replay](https://github.com/onethewar/sluts/blob/19a9e995d8591e554b222ffbae62dc2cad90a666/proofs/restricted-results/unitary-perfect-t26-ancestry-896-multiplier-classes-2026-12-06.md). For each record (m0, q), certify q prime and $2^{2^{26}m_0}=-1\pmod q$. For every odd multiple of m0, q is a compulsory ordinary root. Insert q alongside p0 into the exact seed and mark source closure, separately for all seven profiles. For $(12,4,5)$ only, retain the preceding mod-3 test: p0 already uses one initial residue-2 prime, and the inherited demand leaves room for at most one more; since the product of all initial primes is 2 modulo 3, their residue-2 count is odd, hence no second is allowed. No such test is assumed for the six new triples.

For each multiplier label save the seven-bit mask of profiles excluded by its certificates. Take the union of masks over divisors of m; a full mask excludes m for the whole larger scope. Direct divisibility and independent progression marking agree on all 10,001 multipliers. All seven individual masks exclude 6,601/10,001 multipliers and their intersection is also 6,601/10,001; thus coverage is conserved while the mark cap increases from $10^6$ to $10^{17}$. Multipliers outside the interval also inherit any certified divisibility-class rejection; no interval-wide completeness beyond the stated tests is claimed.

## Verification and limits

- Mark cap $10^6\to10^{17}$ (100 billion times per marked component). After the seed test, 34,408 exponent triples tested, of which 33,616 are above the old cap; 34,401/34,408 rejected (99.98%). The only small-cap surviving profile is unchanged. At fixed cap the work tests six forced base triples, not all triples of primes in the enlarged box.
- Seed: 93 subset evaluations and 1,196 arrivals. Mark classification: 710,375 descending and 722,210 arrival steps; 1,348 factor-product validations, 79 nontrivial Lucas certifications, 433 witness trials, 6,716 rho steps; 2.433 s excluding creation of the shared small sieve. Counts from the first full standalone execution. No equal-budget external runtime comparison.
- Lift: 2,235 exact modular roots; 15,645 profile comparisons; 387,849 descending and 803,078 stack arrivals; 13,339 mask writes; 10,001 independent agreement checks. Lift stage 8.314 s after a 2.447 s mark classification; regeneration of old root pool took 37.174 s in a separate replay. No end-to-end savings claimed.
- All asserted prime factors are exact sieve entries or checked recursively by Lucas' order criterion. The probable-prime test selects candidates only. The factorization always checks its exact product. A factorization that cannot be certified stops the replay, not a mathematical degree of freedom.
- Residual: 3,400 multipliers in the reporting interval and all remaining larger scopes. The unknown composite cofactor of $2^{2^{26}}+1$ is not factored here. This does not resolve [Erdős #1052](https://www.erdosproblems.com/1052), certify priority, or complete a prize claim. The unitary balance and classical fixed-parameter finiteness belong to [Subbarao and Warren](https://www.cambridge.org/core/journals/canadian-mathematical-bulletin/article/unitary-perfect-numbers/741FD190AF22FFAC67645BCB29324531).

## Replay

Save the JS block as `replay.js`. Run `node replay.js` for the standalone global seven-profile restriction. For the extra multiplier check, regenerate the pinned predecessor's `rows`: append `require("node:fs").writeFileSync("level26-roots.json", JSON.stringify(rows.map(({m,p})=>({m,p}))))` to its replay and run it. Then run `node replay.js level26-roots.json`. The current replay rechecks primality, modular root conditions, both closure methods, and the resulting masks.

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

const CT=Date.now(), oldV=76861124116481n, root=1n<<26n,cap17=10n**17n;
if(pow(2n,root,oldV)!==oldV-1n|| (1n+(1n<<28n))%17n!==0n || (1n+(1n<<29n))**2n<=cap17)throw Error("ordinary root");
const seedGraph=new Map(),draw=[oldV];let graphEdges=0;
while(draw.length){
 const p=draw.pop();if(p===2n||seedGraph.has(p))continue;certify(p);
 const f=factor(p+1n);seedGraph.set(p,f);for(const [q,e] of f){if(q!==2n&&q>=p)throw Error("descending");draw.push(q);graphEdges++;}
}
const bases=[...seedGraph.keys()].filter(p=>p*p<=cap17).sort((a,b)=>a<b?-1:1);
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
function families(lo,K){
 capCounts[K.length]++;seedCombos++;
 if(seedOK(K)){safeCounts[K.length]++;viable.push(K);}
 if(K.length<3)for(let i=lo;i<bases.length;i++)families(i+1,[...K,bases[i]]);
}
families(0,[]);if(viable.some(x=>x.length!==3))throw Error("outside mark bases not excluded");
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
if(combos!==34408||kept.map(x=>x.e.join(",")).join("|")!==expected)throw Error("mark classification");
console.log(JSON.stringify(result));
if(process.argv[2]){
const rows=JSON.parse(require("node:fs").readFileSync(process.argv[2],"utf8"));
if(!Array.isArray(rows)||rows.length!==2235||rows.some(x=>!Number.isSafeInteger(x.m)||x.m<1||x.m>20001||x.m%2!==1||typeof x.p!=="string"||!/^\d{1,18}$/.test(x.p)))throw Error("root data");
const DS=Date.now(),roots=rows.map(r=>({m:r.m,p:r.p})),cut=new Uint8Array(20002), masks=new Map();let rootChecks=0,comparisons=0,costA=0,costB=0,marks=0;
for(const r of roots){
 const p=BigInt(r.p);certify(p);if(p===oldV||pow(2n,root*BigInt(r.m),p)!==p-1n)throw Error("root certificate");rootChecks++;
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
