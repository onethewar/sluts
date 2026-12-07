# A primitive twist sieve for the rational septuple normalization gate
Founding research direction: BUGZ. AI-assisted proof and implementation. UTC record: 2026-12-07T15:33:57.535Z.

## Result

In the 60 fixed rows of [Luka Lasić's published almost-septuple census](https://rstation.ai/r/diophantine_septuple/posts/99), the five values outside the failed edge form the core. We consider the normalization gate where all five nonzero numbers $1+a_i z$ have the same rational square class. This gate has genus five, as in the [preceding case audit](https://github.com/onethewar/sluts/blob/eb4ba8ab24aac6e00033ea60220370710f53b633/proofs/restricted-results/diophantine-septuple-genus-five-kummer-rank-barrier-2026-12-07.md). The relevant established diagonal genus-five perspective is [Stoll](https://www.mathe2.uni-bayreuth.de/stoll/papers/dioph5.pdf), especially his discussion of coverings and local pruning; no priority is asserted for those methods.

Exact local analysis removes **660 of 3,926 signed primitive twist labels**, leaving **3,266/3,926** (83.19%) across the 60 cores. The label count improves on 30 of 60 rows, and all 180 known controls (the two failed-edge endpoints and zero on each row) survive. This is a constraint on candidates, not a count of rational points, isomorphism classes, or septuple solutions.

## Primitive finite support

Write $a_i=A_i/B_i$ reduced with $B_i>0$, and $z=X/Y$ with coprime integers $X,Y$ and $Y>0$. Let $N_i(X,Y)=B_i(A_iX+B_iY)/b$, with $b$ the positive gcd of the ten coefficients before division. Let $G$ be the positive gcd of the ten two-by-two row determinants of the resulting 5-by-2 matrix. Up to a shared nonzero factor and individual squares, the $N_i$ encode the same gate: $N_i=(B_i^2Y/b)(1+a_i z)$.

Let $C=\gcd_i N_i(X,Y)$ taken positive. For each row-pair determinant $D$, multiplying those two equations by their adjugate shows $C\mid DX$ and $C\mid DY$. Coprimality gives $C\mid D$, hence $C\mid G$. If the $N_i$ share a square class, they are all $N_i=d u_i^2$ for the same signed squarefree integer $d$ and nonzero integers $u_i$, with $|d|\mid C\mid G$. Also $d>0$ whenever the core has both signs: for $z\ge0$ a positive core entry gives a positive $1+a_i z$, and for $z<0$ a negative one does. These give a finite baseline of signed labels row by row; labels on different rows are distinct obligations even if their integers coincide.

## Exact local support filter

If a prime $p$ divides an eligible $d$, the primitive vector $(X,Y)$ is in the kernel of all five rows modulo $p$. The normalized matrix has a nonzero entry modulo every prime (coefficient gcd one); for $p\mid G$ it has rank one, so this is a unique projective line. Choose a chart with unit coordinate on that line and use the other coordinate as $t$. Normalizing the unit coordinate to 1 scales all values by a common unit, which cannot change their valuation parities or equality of unit square classes. At every $p\mid G$ examine the finite branching search starting at this kernel residue.

On a disk $t=r+p^k u$, a row is $z+w u$. If $v_p(z)<v_p(w)$ its valuation is fixed, so an even valuation rejects the disk. Its unit square class is also fixed once the difference of valuations is at least one digit for odd $p$, three digits for 2. Compare fixed unit classes, and reject a mismatch. If all five classes are fixed and agree with odd valuation, the disk is feasible. If only one row remains unsettled and has a root within the disk, it can attain any prescribed unit square class at a sufficiently high odd valuation; this proves local feasibility with the other four rows unchanged. Otherwise subdivide the disk by the next digit. The forms have pairwise distinct roots in this chart. Thus sufficiently small disks either have all classes fixed or at most one row with its root still in the disk, which proves termination. Here the common unit square class need not be prescribed because a common unit scaling can match any prescribed one.

A failed odd-valuation test excludes $p$ from every candidate twist at that core. Successful tests at individual primes are necessary conditions only: a surviving global label need not have a rational point. The argument for exclusions works without a height bound on $z$.

## Reproducibility

Save the 60 numbered lines of the cited census as `public_rows.txt`. Save the code below as `check.cjs`, then run `node check.cjs public_rows.txt`. The verifier checks the source-order digest and all 1,260 pair values. It checks 269 prime/row slots and 600 determinant divisibilities. The exact disk reader used 1,005 nodes and 4,035 row scans. It eliminates 35 prime/row slots, each independently recertified by comparing pair products over a finite complete projective-kernel enumeration (653 visited residues, 460 product probes, largest modulus 2,197). The simpler first-pass cutoff tested 266 slots and excluded 33. Final retained timings were 3 ms first pass, 9 ms exact reader, 9 ms independent proof scan, excluding source retrieval and proof preparation. No external referee acceptance, prize eligibility, submission or payout. Next: use one low-label core for a complete covering-curve rational-point analysis, rather than treating the surviving labels as points.

```js
const fs = require("node:fs"), crypto = require("node:crypto");
const file=fs.readFileSync(process.argv[2],"utf8").replace(/−/g,"-");
const map=new Map();
for(const raw of file.split("\n")){
 const line=raw.replace(/^\s*L\d+:\s*/,"");
 const m=line.match(/^\s*(\d{1,2})[.)]\s+(.*\|.*)$/);
 if(!m)continue;
 const nums=m[2].match(/-?\d+\/\d+/g),i=Number(m[1]);
 if(i>=1&&i<=60&&nums?.length===7){
  if(map.has(i)&&JSON.stringify(map.get(i))!==JSON.stringify(nums))throw Error("source duplicate");
  map.set(i,nums);
 }
}
const DATA=Array.from({length:60},(_,i)=>map.get(i+1));
if(crypto.createHash("sha256").update(JSON.stringify(DATA)).digest("hex")!=="947c4502b0507ef0984ab20fd9b66302e211daecb71cf7f34a28255e4db469d3")throw Error("unexpected public source snapshot");
const gcd=(a,b)=>{if(a<0n)a=-a;if(b<0n)b=-b;while(b)[a,b]=[b,a%b];return a};
const abs=a=>a<0n?-a:a;
const root=n=>{if(n<0n)return -1n;if(!n)return 0n;let x=1n<<BigInt(Math.ceil(n.toString(2).length/2));for(;;){const y=(x+n/x)/2n;if(y>=x)return x*x===n?x:-1n;x=y}};
const rows=DATA.map((x,i)=>{const A=x.map(s=>s.split("/").map(BigInt));let holes=0;const sq=(a,b)=>{let n=a[0]*b[0]+a[1]*b[1],d=a[1]*b[1],g=gcd(n,d);return root(n/g)>=0n&&root(d/g)>=0n};for(let j=0;j<7;j++)for(let k=0;k<j;k++)if(!sq(A[j],A[k])){holes++;if(k!==0||j!==1)throw Error("edge");}if(holes!==1)throw Error("missing edge");const C=A.slice(2).map(([a,b])=>[a*b,b*b]);const norm=C.flat().reduce(gcd);const N=C.map(z=>z.map(a=>a/norm));let g=0n;for(let j=0;j<N.length;j++)for(let k=0;k<j;k++)g=gcd(g,N[j][0]*N[k][1]-N[k][0]*N[j][1]);return {i:i+1,A,N,norm,g};});const t=Date.now(), stats={pairs:1260,cases:0,probes:0,removed:0,all0:0,good:0,norm:0,originalTwists:0,reducedTwists:0,mixed:0,skipped:0};function fac(v){let a=[];for(let i=2n;i*i<=v;i+=i===2n?1n:2n){if(v%i===0n){let e=0;while(v%i===0n){e++;v/=i;}a.push([i,e]);}}if(v>1n)a.push([v,1]);return a;}
const mod=(a,p)=>((a%p)+p)%p;function pow(a,e,p){let x=1n;for(;e;e>>=1n,a=a*a%p)if(e&1n)x=x*a%p;return x;}
function legal(q,k,p,F){let par=null,u=null;for(const [a,b] of F){let z=mod(a*q+b,k);if(!z)continue;let e=0;while(z%p===0n){z/=p;e++;}if(!(e&1))return false;
let v=p===2n?((k/2n**BigInt(e)>=8n)?mod(z,8n):null):pow(z%p,(p-1n)/2n,p);if(v!=null){if(u!==null&&u!==v)return false;u=v;}}
return true;}
const out=[];
for(const r of rows){const fa=fac(r.g);let enabled=[];if(r.norm!==1n)stats.norm++;const sign=r.A.slice(2).some(([a])=>a<0n)?1:2;
stats.mixed+=sign===1;
for(const [p,e] of fa){if(p>251n){stats.skipped++;enabled.push(p);continue;}
 const perm=r.N.some(([a])=>a%p!==0n),F=r.N.map(([a,b])=>perm?[a,b]:[b,a]);
 const ch=F.find(([a])=>a%p!==0n), r0=mod(-ch[1]*pow(mod(ch[0],p),p-2n,p),p);
 const depth=e+(p===2n?3:1), m=p**BigInt(depth);
 let pass=false;for(let v=r0;v<m;v+=p){stats.probes++;if(legal(v,m,p,F)){pass=true;break;}}
 stats.cases++;if(pass){stats.good++;enabled.push(p);}else stats.removed++;
}
stats.all0+=!enabled.length;stats.originalTwists+=sign*2**fa.length;stats.reducedTwists+=sign*2**enabled.length;out.push([r.i,String(r.g),fa.map(([p,e])=>[String(p),e]),enabled.map(String),sign]);}
const result={stats,ms:Date.now()-t,out};const tt=Date.now(); const primes=fac;
const eStats={nodes:0,scans:0,roots:0,improved:0,noOdd:0,matched:0,determinants:0,basePoints:0,twists0:0,twists1:0,large:0,maxDepth:0,rowDecrease:0,factorChecks:0};
const v=(x,p)=>{if(x===0n)return Infinity;let e=0;while(x%p===0n){x/=p;e++;}return e;};
function solve(r,p,check=true){
 const h=p===2n?3:1,chart=r.N.some(([a])=>a%p!==0n),F=r.N.map(([a,b])=>chart?[a,b]:[b,a]);
 const [a,b]=F.find(([a])=>a%p!==0n);
 const k=mod(-b*pow(mod(a,p),p-2n,p),p);
 if(F.some(([A,B])=>(A*k+B)%p!==0n))throw Error('kernel');
 const L=p===2n?8n:p;
 const chi=x=>p===2n?mod(x,L):pow(mod(x,p),(p-1n)/2n,p);
 function rec(x,m,d){
  eStats.nodes++;eStats.maxDepth=Math.max(eStats.maxDepth,d);
  let cls=null,left=[];
  for(const [A,B] of F){
   eStats.scans++;
   const z=A*x+B,e0=v(z,p),e1=v(A*m,p);
   if(e0<e1&&!(e0&1))return false; 
   if(e0+h<=e1){const u=chi(z/p**BigInt(e0));if(cls!==null&&cls!==u)return false;cls=u;}
   else left.push(e0>=e1);
  }
  if(!left.length)return true;
  if(left.length===1&&left[0]){eStats.roots++;return true;}
  if(d>40)throw Error('unexpected shared root');
  for(let j=0n;j<p;j++)if(rec(x+j*m,m*p,d+1))return true;
  return false;
 }
 return rec(k,p,1);
}
const final=[];
for(let i=0;i<rows.length;i++){
 const r=rows[i],base=out[i],fs=fac(r.g);let g=1n;
 for(const [p,e] of fs){g*=p**BigInt(e);if(fac(p).length!==1||fac(p)[0][0]!==p)throw Error('bad prime');eStats.factorChecks++;}
 if(g!==r.g)throw Error('bad factor product');
 for(let j=0;j<5;j++)for(let k=0;k<j;k++){
  const [a,b]=r.N[j], [c,d]=r.N[k];eStats.determinants++;if((a*d-b*c)%r.g)throw Error('det');
 }
 const signs=base[4],ok=[];
 for(const [p] of fs){
  const prev=base[3].includes(String(p));
  const allow=solve(r,p);
  if(!prev&&allow)throw Error('coarse false negative');if(prev&&!allow)eStats.improved++;if(p>251n)eStats.large++;
  if(allow)ok.push(p);else eStats.noOdd++;eStats.matched++;
 }
 for(const [x,y] of [[0n,1n],...r.A.slice(0,2)]){
  const W=r.N.map(([a,b])=>a*x+b*y);
  if(W.some(z=>z<=0n))throw Error('control sign');
  const common=W.reduce(gcd);if(r.g%common!==0n)throw Error('gcd bound');
  for(const vv of W){if(root(vv/common)<0n)throw Error('common non-square ratios');}
  if(fs.some(([p])=>v(common,p)%2===1&&!ok.includes(p)))throw Error('control was lost');
  eStats.basePoints++;
 }
 if(ok.length<fs.length)eStats.rowDecrease++;
 eStats.twists0+=signs*2**fs.length;eStats.twists1+=signs*2**ok.length;
 final.push([r.i,ok.map(String),signs,fs.map(([p,e])=>[String(p),e])]);
}
const full={eStats,ms:Date.now()-tt,final};
const t2=Date.now(),proof={cells:0,pairProbes:0,excluded:0,maxMod:0,methods:0};
const bad=[];
for(const [i,ok,sign,fs] of final)for(const [q,gpow] of fs){
 if(ok.includes(q))continue;const p=BigInt(q),r=rows[i-1];let yes=true;
 const finite=r.N.some(([a])=>a%p!==0n);
 for(let ex=gpow+1;ex<=12;ex++){
  const M=p**BigInt(ex);if(M>2000000n)throw Error("cap "+i+":"+q);
  proof.maxMod=Math.max(proof.maxMod,Number(M));
  const chars=new Set();if(p!==2n)for(let a=1n;a<p;a++)chars.add(String(a*a%p));
  let survivors=0;
  for(let x=0n;x<M;x++){
   const W=r.N.map(([a,b])=>mod(finite?a*x+b:a+b*x,M));
   if(W.some(z=>z%p))continue;
   proof.cells++; 
   const data=W.map(z=>{const k=v(z,p);return [k,k===Infinity?0n:z/p**BigInt(k)];});
   if(data.some(([k])=>Number.isFinite(k)&&k%2===0))continue;
   let conflict=false;
   for(let a=0;a<5;a++)for(let b=0;b<a;b++){
    const [j,x]=data[a],[k,y]=data[b];proof.pairProbes++;
    if(j===Infinity||k===Infinity)continue;
    if(p===2n){if(j+3<=ex&&k+3<=ex&&x*y%8n!==1n)conflict=true;}
    else if(!chars.has(String(x*y%p)))conflict=true;
   }
   if(!conflict)survivors++;
  }
  if(!survivors){proof.excluded++;proof.methods++;bad.push([i,q,ex]);yes=false;break;}
 }
 if(yes)throw Error("independent exclusion infeasible");
}
proof.ms=Date.now()-t2;const audit={proof,bad};
console.log(JSON.stringify({coarse:result.stats,exact:eStats,independent:proof,deletedClasses:bad,summary:final},null,2));

```
