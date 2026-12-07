# Unitary perfect numbers: size-free source cuts at level 26

Founding research direction: BUGZ. AI-assisted proof and computation. Recorded 2026-12-07T09:33:16.964Z (UTC, not notarized).

## Theorem

Let \(N\) be unitary perfect with \(v_2(N)=2^{26}m\) for an odd positive integer \(m\). Suppose exactly three odd primes in \(N\) occur to an exponent at least two, called marks. Define
\[
 R=76{,}861{,}124{,}116{,}481,\quad D=12{,}810{,}187{,}352{,}747,\quad
 U=14{,}425{,}886{,}659,\quad V=28{,}851{,}773{,}317.
\]
If no marked exponent on \(R,D,U,V\) is divisible by four, then \(R\) is ordinary (its exponent is one), and the three marked bases must be one of these 12 triples:
\[
\begin{gathered}
(3,5,7),\quad (3,7,19),\quad (3,7,37),\\
(3,b,c)\quad (b\in\{5,19,37\},\ c\in\{2141,360647167,721294333\}).
\end{gathered}
\]
There is **no upper bound on exponent size** in this theorem. In particular the 12-base restriction is unconditional when the three marked prime powers are at most \(U^4-1=43308192933391536551322677297181694362960\), because \(U\) is the smallest of the four specified bases. This is a base classification, not an exponent classification above the [previous \(U^3-1\) cap](https://github.com/onethewar/sluts/blob/dc5af4b399476f850ec7428b961c761c8786279b/proofs/restricted-results/unitary-perfect-t26-four-source-cuts-before-first-cube-2026-12-07.md). The earlier seven possible exponent profiles in that old scope are unchanged and are not asserted in the enlarged scope.

## Proof

The [unitary balance identity](https://www.cambridge.org/core/journals/canadian-mathematical-bulletin/article/unitary-perfect-numbers/741FD190AF22FFAC67645BCB29324531) is \(2N=\prod_{p^e\parallel N}(p^e+1)\). The prime \(R\) divides \(2^{2^{26}m}+1\), since the replay certifies \(R\) and \(2^{2^{26}}\equiv-1\bmod R\). Its contribution is mandatory for every odd \(m\). An ordinary odd factor \(p\) demanded once contributes \(p+1\); its odd children are strictly smaller. A second unit of demand for an ordinary prime contradicts balance. Adding unspecified sources can never remove an overspend.

If \(e\) is odd, \(p+1\) divides \(p^e+1\). If \(e\equiv2\bmod4\), \(p^2+1\) divides \(p^e+1\). Use only the certified factorizations of these smaller **mandatory sub-sources**. For a tentative set of known marks include their indicated sub-sources, then skip their expansions on later arrivals; for as-yet-unknown marks allow a stop at their bases, omitting their unknown sources completely. In the full descending ordinary DAG built before inserting these latter stops, there are finitely many effective stop vertices. An unknown marked base outside that DAG cannot prevent an overspend. This is a necessary test only. The replay verifies both by stack arrivals and by collecting exponents in decreasing prime order; it certifies every factor with a sieve or recursive Lucas tests and checks exact products.

- **\(R\) ordinary.** Start from one appearance of \(R\), with up to three unknown stops. The counts surviving at stop sizes 0, 1, 2, 3 are 0, 1, 14, 97. Every surviving choice with fewer than three stops contains \(D\), contains \(\{3,U\}\), or contains \(\{3,V\}\). With \(D\) marked, add \(D^2+1\) for its \(2\bmod4\) class: all 191 cuts fail. For odd exponent on \(D\), add \(D+1\): 77 of 79 cuts fail; the remaining two require \(\{3,U\}\) or \(\{3,V\}\).
- **Paired stops when \(R\) is ordinary.** With marks \(\{3,U\}\), adding \(U+1\) or \(U^2+1\) kills every choice of one additional mark (12 and 17 effective cuts). For \(\{3,V\}\), the \(V^2+1\) gate kills all 15; for \(V+1\), only the additional stop \(U\) survives among 12, and the \(\{3,U\}\) gate already kills that triple. Thus none of the three dependency patterns can occur. The seed test now forces all three marked bases inside the seed graph, and deleting inadmissible patterns leaves exactly the 12 listed triples.
- **\(R\) marked.** The \(2\bmod4\) class is impossible by 277 cuts with mandatory \(R^2+1\). If its exponent is odd, use \(R+1\) as the initial ingredient and omit the initial demand on \(R\) itself; both are allowed since demands at marks are ignored. The only seed possibilities (15 of 92 cuts with at most two further marks) require a further \(D\), or both \(3,U\), or both \(3,V\). Reuse the odd and \(2\bmod4\) sub-sources at \(D,U,V\), now with \(R\) already spending one stop. The corresponding six cases have counts \(13,20,1,1,1,1\), all contradictory. This proves \(R\) ordinary under the stated assumption.

All omitted products are nonnegative additions to demand. This proof does not factor the full \(2^{2^{26}m}+1\) and does not assume a bound on ordinary primes. No result is asserted for unrestricted [Erdős #1052](https://www.erdosproblems.com/1052), four-divisible exponents on the four named bases, other mark counts, or complete balanced constructions. The prior 6,601/10,001 multiplier coverage remains tied to the earlier scope and was not extended here.

## Verification and executable certificate

The final signed-free demand replay checked 1,110 cut decisions in 15 DAGs: 12,132 stack arrivals and 16,133 sorted vertex visits. It used 41,799 rho steps, 315 factor-product checks, 27 nontrivial Lucas proofs and 99 witness trials, taking 575 ms in the retained local run. The matched classification baseline was the earlier strict cube cutoff; this is a logical scope gain, not a runtime comparison. No external referee acceptance, entry or prize claimed.

Run in Node.js as a single file; no dependencies.

```js
const T=Date.now(),cap=1e6,A=36,spf=new Int32Array(cap+2),ps=[];
for(let i=2;i<spf.length;i++){if(!spf[i]){spf[i]=i;ps.push(i);}for(const p of ps){if(p>spf[i]||p*i>=spf.length)break;spf[p*i]=p;}}
const fac=new Map();
function F(n){let old=n;if(fac.has(n))return fac.get(n);const a=[];if(n<spf.length){while(n>1){const p=spf[n];let e=0;do{n/=p;e++;}while(n%p===0);a.push([p,e]);}}else{for(const p of ps){if(p*p>n)break;let e=0;while(n%p===0){n/=p;e++;}if(e)a.push([p,e]);}if(n>1)a.push([n,1]);}fac.set(old,a);return a;}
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

const R=76861124116481n,D=12810187352747n,U=14425886659n,V=28851773317n;
certify(R);if(pow(2n,1n<<26n,R)!==R-1n)throw Error("initial root");
const work={cases:0,arrivals:0,descending:0,graphs:0},out=[];
function prove(tag,fix,roots,{test}={}){
 const skip=new Set([2n,...fix]),room=3-fix.length,dag=new Map(),todo=roots.slice();
 while(todo.length){const [p]=todo.pop();certify(p);if(skip.has(p)||dag.has(p))continue;
  const f=factor(p+1n);for(const [q] of f){certify(q);if(q!==2n&&q>=p)throw Error("descent");}dag.set(p,f);todo.push(...f);
 }
 const opts=[...dag.keys()].filter(p=>p!==R).sort((a,b)=>a<b?-1:1);
 let checks=0,cnt=[0,0,0,0],pass=[];
 function stackCheck(cuts){const skip2=new Set([...skip,...cuts]),arr=roots.slice(),seen=new Set();
  while(arr.length){const [p,e]=arr.pop();work.arrivals++;if(skip2.has(p))continue;if(e>1||seen.has(p))return false;seen.add(p);arr.push(...dag.get(p));}return true;
 }
 function sortedCheck(cuts){const stop=new Set([...skip,...cuts]),freq=new Map();
  function put(p,e){if(!stop.has(p))freq.set(p,(freq.get(p)||0)+e);}
  for(const [p,e] of roots)put(p,e);
  for(const p of [...dag.keys()].sort((a,b)=>a>b?-1:1)){work.descending++;const e=freq.get(p)||0;if(e>1)return false;if(e===1)for(const [q,v] of dag.get(p))put(q,v);}return true;
 }
 function rec(cuts,min){const p=stackCheck(cuts),q=sortedCheck(cuts);work.cases++;checks++;if(p!==q)throw Error("two traversals disagree");if(p){cnt[cuts.length]++;pass.push(cuts);if(test&&!test(cuts))throw Error("unexpected survivor "+tag);}
 if(cuts.length<room)for(let i=min;i<opts.length;i++)rec([...cuts,opts[i]],i+1);}
 rec([],0);work.graphs++;
 out.push({tag,checks,cnt,sources:roots.map(([p,e])=>[String(p),e]),passes:pass.map(k=>k.map(String))});return pass;
}
const rsrc=factor(R+1n), src=(p,e)=>factor(p**BigInt(e)+1n);
const hit=(f,...p)=>p.every(q=>f.includes(q));
const dead=()=>false;
const seed=prove("ordinary R seed",[],[[R,1]]);
if(seed.filter(q=>q.length<3).some(q=>!hit(q,D)&&!hit(q,3n,U)&&!hit(q,3n,V)))throw Error("seed dependency");
for(const e of [1,2]){
 prove("ordinary R, d "+e,[D],[[R,1],...src(D,e)],{test:e===1?(q=>hit(q,3n,U)||hit(q,3n,V)):dead});
 prove("ordinary R, 3 u "+e,[3n,U],[[R,1],...src(U,e)],{test:dead});
 prove("ordinary R, 3 v "+e,[3n,V],[[R,1],...src(V,e)],{test:e===1?(q=>hit(q,U)):dead});
}
prove("2 mod 4 R",[R],src(R,2),{test:dead});
prove("odd R seed",[R],rsrc,{test:q=>hit(q,D)||hit(q,3n,U)||hit(q,3n,V)});
for(const e of [1,2]){
 prove("odd R, d "+e,[R,D],[...rsrc,...src(D,e)],{test:dead});
 prove("odd R, 3 u "+e,[R,3n,U],[...rsrc,...src(U,e)],{test:dead});
 prove("odd R, 3 v "+e,[R,3n,V],[...rsrc,...src(V,e)],{test:dead});
}
const K=seed.filter(q=>q.length===3&&!hit(q,D)&&!hit(q,3n,U)&&!hit(q,3n,V)).map(q=>q.map(String));
if(K.length!==12)throw Error("base count");
const answer={K,out,cap:String(U**4n-1n),work,rhoOps,certs,certAttempts,divChecks,ms:Date.now()-T};

console.log(JSON.stringify(answer,null,2));
```
