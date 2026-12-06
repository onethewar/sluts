# A 64-million height certificate for 18 rational Diophantine quintuples

Founding research direction: BUGZ. AI-assisted construction, proof and replay: ChatGPT. The quintuples and their two extensions in each row are prior art due to Gibbs and Dujella–Kazalicki–Petričević, as attributed in [Dujella's catalogue](https://dujella.github.io/ratio.html). No historical priority or independent human review is claimed. Recorded 2026-12-06T01:31:54.853Z from the UTC execution clock (not notarized).

## Statement

For the 18 explicitly listed near-septuple quintuples in the catalogue (the data block in the replay), the only distinct nonzero rational extensions x=u/v in lowest terms with 0<|u|≤64,000,000 and 1≤v≤64,000,000 are the two previously listed extensions in each row. In all 18 rows, those two extensions fail the square condition with each other. Therefore none of these 18 quintuples is contained in a rational Diophantine septuple with both new entries in this height box.

This is a finite completeness certificate, not a new sextuple, not a global nonextension statement for these quintuples, and not a resolution of the existence of rational septuples. The [previous certificate had height bound four million](https://github.com/onethewar/sluts/blob/868eca7ddc9e1fdd07c1708dae4b400181d297aa/proofs/restricted-results/diophantine-septuple-eighteen-seed-height-certificate-2026-12-05.md).

## Completeness and the local denominator compiler

Write the reduced anchors as a_i=P_i/Q_i, Q_i>0. At an odd prime p dividing v but no anchor numerator or denominator, the square-class of 1+a_i u/v equals that of a_i u/v: the quotient is a principal unit. Hence the exponent of p in v is even and all ratios a_i/a_1 must be quadratic residues modulo p. By uniquely writing v=s b² with s squarefree, we enumerate every eligible denominator, with s supported only on 2 and the prime divisors of the anchor numerators or denominators. Prime factors of b outside this set must pass all ratio tests. We do not require good-prime splitting to be sufficient.

For a bad prime p at most 31 dividing v, fix e=v_p(v)>0, and put z=p^e x. Because u/v is reduced, z is a p-adic unit. Apply the [exact local cylinder compiler](https://github.com/onethewar/sluts/blob/71445872b5878954dc3768daaf61b1a3f8907c15/proofs/restricted-results/diophantine-extension-exact-bad-prime-cylinders-2026-12-05.md) to 1+a_i p^(-e)z. An empty unit stratum excludes the entire denominator, with no dependence on a later numerator. The exponent queried is exactly 1_{p|s}+2v_p(b), so the lookup is applied before generating any roots. Strata e=0 are not filtered. Bad primes above 31 are deliberately not filtered by this stage.

Every zero declaration also has a separate finite rejection certificate, without the compiler's root-tail or mass calculation. Define the integer polynomial F_i(z)=B_i(B_i+P_i z), B_i=Q_i p^e. It differs from 1+a_i p^(-e)z by multiplication by the square B_i². For a cylinder z≡z_0 mod p^h, put λ=v_p(B_i P_i) and κ=1 at odd p, 3 at p=2. If v_p(F_i(z_0))+κ≤h+λ, then the valuation and required unit residue are frozen throughout that cylinder. Reject the cylinder only when a frozen valuation is odd or its frozen unit fails the square test. If F_i(z_0)=0, leave this clause unresolved rather than discarding the root. Subdivide all remaining unit cylinders to the next precision. For each compiled empty case the second algorithm reached a depth with no cylinders left, thereby proving the exclusion independently of the compiled mass.

## Pivot-flexible generation and exact final test

For any pivot P/Q, write Qs=d H² with d squarefree. The pivot condition on u/v is equivalent to P u+Qv=d z² for an integer z≥0. Here z is a pivot square-root variable, not the local unit variable above. The height and real nonnegativity inequalities from all anchors bound z to a finite interval. The integrality of u is equivalent to z²≡(Hb)² mod |P|/gcd(|P|,d). Use prime-power roots and CRT as in the earlier certificate: if 2 v_p(Hb)≥k, all roots lie in one progression modulo p^ceil(k/2) for modulus p^k; otherwise remove the common valuation and use the unit roots of 1, with the complete 2-adic cases. These progressions are disjoint and complete. Consequently switching the pivot changes work, not the answer.

The two full runs choose the largest and second-largest absolute anchor numerators, respectively. For each generated u/v, reject zero, unreduced fractions and anchors themselves, and use exact BigInt integer-square tests for the remaining conditions. The preliminary modular square table checks the residue of (Q_i v+P_i u)(Q_i v): it can only reject a nonsquare, never certify a rational square. The exact products use BigInt; precursor operands are checked safe at the stated height, and factorization needs no primes larger than the supplied trial-division limit. Zero square roots are permitted. Finally, test every unordered pair of retained extensions using exact integer arithmetic.

## Verified results and matched comparison

- **4,000,000 → 64,000,000** in both height coordinates (16×). All eighteen fixed quintuples were already known; the bounded classification is the contribution. Both full pivot runs agreed on 18/18 complete result lists, containing exactly 36/36 known extensions and no new extension. All 18/18 pairs of added extensions failed; all 180/180 base-pair square checks and all 201,994 literal reduced-fraction controls on the smaller ±96 by 96 box were replayed. The 4-million run lists exactly matched the earlier bounded classification.
- **Local compiler:** 1,531 positive-valuation strata, of which all 1,342 empty strata independently verified. The independent homogeneous-linear certificate visited 11,538 unit-residue nodes and reached depth at most 4. The other 189 strata were not excluded. All 84 applicable known-extension bad-prime strata remained eligible. The maximum pivot modulus was 10,597,664; the independent square-residue recurrence agreed on all 185,482,468 checks across 681 divisor moduli and 3,265 targets. Its elapsed time was 32461 ms.
- **Fixed height 4m, before → after:** the earlier symbolic congruence algorithm with its original small pivot but no bad-prime exclusion → new large pivot plus exact denominator exclusion. Eligible denominator universe 364,885 in both. Generated congruence candidates 22,240,949 → 468,139 (97.90% fewer); one run 37,217 → 911 ms for the solver pass, plus local precomputation. The alternative single-change replays generated 18,005,169 candidates with only the pivot change, and 802,486 with only the denominator gate. Their times were 25,122 and 1,559 ms respectively, over separate runs and not interleaved timing. Whole primary run 55421 ms including setup, smaller controls and both full 64m routes; local compiler and independent exclusion setup 103 ms, ablation batch 26766 ms (54 ms local setup). Root audit elapsed is reported separately; some runs overlapped in wall time. No assertion of performance against other published methods.
- **At height 64m:** 1,078,894 denominators in the original good-prime eligibility envelope. Only 14,016/1,078,894 (1.30%) survive the bad-prime gate; the two pivots generated 4,415,899 and 5,653,991 congruence candidates in 7,071 and 9,502 ms, respectively. Each visited 2,000,824 local-stratum lookups. The integer-square workloads were 470,967 and 727,337 checks. These are visits, not distinct reduced fractions nor estimates of success beyond this height.

| Catalogue row | Original envelope | Survived bad-prime gate | Largest-pivot visits | Second-pivot visits | Extensions | Compatible pairs |
|---:|---:|---:|---:|---:|---:|---:|
| 1 | 65,602 | 401 | 299,073 | 148,231 | 2 | 0 |
| 2 | 64,839 | 482 | 136,901 | 92,244 | 2 | 0 |
| 3 | 39,507 | 163 | 77,796 | 67,275 | 2 | 0 |
| 4 | 98,656 | 808 | 361,039 | 553,494 | 2 | 0 |
| 5 | 39,203 | 340 | 41,548 | 42,619 | 2 | 0 |
| 6 | 22,134 | 228 | 426,352 | 136,474 | 2 | 0 |
| 7 | 33,144 | 1,027 | 429,605 | 173,221 | 2 | 0 |
| 8 | 51,635 | 753 | 248,414 | 59,222 | 2 | 0 |
| 9 | 85,560 | 1,093 | 33,201 | 49,383 | 2 | 0 |
| 10 | 69,224 | 597 | 134,417 | 439,727 | 2 | 0 |
| 11 | 59,217 | 1,473 | 271,996 | 275,658 | 2 | 0 |
| 12 | 39,255 | 1,674 | 527,214 | 1,805,625 | 2 | 0 |
| 13 | 100,980 | 709 | 54,996 | 208,487 | 2 | 0 |
| 14 | 64,479 | 997 | 83,332 | 600,679 | 2 | 0 |
| 15 | 23,066 | 472 | 218,682 | 66,174 | 2 | 0 |
| 16 | 89,645 | 456 | 136,964 | 215,274 | 2 | 0 |
| 17 | 61,629 | 940 | 159,692 | 244,877 | 2 | 0 |
| 18 | 71,119 | 1,403 | 774,677 | 475,327 | 2 | 0 |

## Standalone replay (Node.js)

The script runs the two full-height routes, prior-height comparison, independent local contradiction checks, modular-root audit, and a four-way ablation. Candidate counts and outputs are exact; elapsed times vary. No network or packages required.

```js
const TT=Date.now(),U=64000000,V=64000000;
const rows=[
"243/560 1147/5040 1100/63 7820/567 95/112 38269/6480 196/45",
"7657/420 480/91 441/260 425/1092 191840/273 13/105 43953/39605",
"518/45 7344/185 4004/1665 25900/690561 216/185 100/333 166600/37",
"-8415/2366 1575/6728 -256/105 943/3360 1085/4056 -531/280 -242515/80736",
"-7119/9280 -1131/1280 164/145 1925/1856 2100/24389 -18444/22445 1532244/1584845",
"13/3 2223/3136 4048/1911 4851/832 7696/147 -47/2496 23616/148837",
"-629/3828 108/319 1276/243 2457/1276 15776/3993 -13156/73167 102641/28188",
"15200/59643 -21413/13824 -27375/8192 -424/675 3441/12800 -46008/16129 -3198/1225",
"154275/2376416 1617/2720 -1950/1309 2737/5280 13144/19635 -55352/37905 -18176/19635",
"215061/322580 15200/24843 493/1140 -960/931 -9295/11172 -23904/16055 31119/64220",
"-2255/13524 24480/12397 14773/3381 272320/195657 207/44 -589/3036 1047179/1606044",
"-91/180 3895/4032 512/315 -2135/3844 -1053/2240 9855/5488 68425/46656",
"7084/765 15903/2380 833/180 260/119 -1548/14875 -10115/191844 109395/221788",
"8075/1452 544/135 475/204 189/340 -10597664/64708935 -37/255 -1357/30855",
"-119/864 -62/459 77112/52441 2849/1632 697/96 232/51 20736/2873",
"14212/15435 6768/665 2392/5985 2044/95 270/133 146300/31329 26600/114921",
"3/70 51987/280 12103/4320 2560/1701 134589/1024000 3025715/864 105/8",
"19908/65 6204/455 2275/192 1300/7581 3536/5145 48351/29120 34397/87360"];
const need=(x,m)=>{if(!x)throw Error(m);},mod=(x,p)=>(x%p+p)%p;
function gcd(a,b){a=Math.abs(a);while(b){const c=a%b;a=b;b=c;}return a;}
const primes=[];for(let i=2;i<=10000;i++)if(primes.every(p=>p*p>i||i%p))primes.push(i);
const ff=new Map();function fac(n){n=Math.abs(n);if(ff.has(n))return ff.get(n);let y=n,q=[];for(const p of primes){if(p*p>y)break;if(y%p===0){let e=0;while(y%p===0){y/=p;e++;}q.push([p,e]);}}if(y>1)q.push([y,1]);ff.set(n,q);return q;}
function sfprod(x,y){const t=new Set();for(const [p,e] of [...fac(x),...fac(y)])if(e%2){if(t.has(p))t.delete(p);else t.add(p);}let d=1;for(const p of t)d*=p;return d;}
function inv(a,m){let [x,y,u,v]=[a,m,1,0];while(y){const q=Math.floor(x/y);[x,y,u,v]=[y,x-q*y,v,u-q*v];}need(x===1,"inverse");return mod(u,m);}
function rootsA(M,A){
 let classes=[0],mm=1;
 for(const [p,k] of fac(M)){
  let t=0,y=A;while(t<k&&y%p===0){t++;y/=p;}
  let d,rr;
  if(2*t>=k){d=p**Math.ceil(k/2);rr=[0];}
  else{const a=k-2*t,f=p**a,h=p**t;d=p**(k-t);
   const units=p!==2?[1,f-1]:a===1?[1]:a===2?[1,3]:[1,f-1,1+f/2,f/2-1];rr=units.map(r=>h*mod(r*y,f));}
  const wi=inv(mm,d);
  classes=classes.flatMap(z=>rr.map(w=>z+mm*mod((w-z)*wi,d)));mm*=d;
 }return {classes,step:mm};
}
function jac(n,p){let b=mod(n,p),e=p>>1,s=1;while(e){if(e&1)s=s*b%p;b=b*b%p;e>>=1;}return s===p-1?-1:s;}
const char=([p,q],r)=>jac(p,r)*jac(q,r);
function sq(N,D){if(N<0n)return false;const n=N*D;if(n<2n)return true;let a=1n<<BigInt(Math.ceil(n.toString(2).length/2));while(true){const b=(a+n/a)>>1n;if(b>=a)return a*a===n;a=b;}}
const exact=(a,b)=>sq(BigInt(a[0])*BigInt(b[0])+BigInt(a[1])*BigInt(b[1]),BigInt(a[1])*BigInt(b[1]));
const modM=115200,table=new Uint8Array(modM);for(let i=0;i<modM;i++)table[i*i%modM]=1;
const fmt=([a,b])=>a+"/"+b,canon=hits=>hits.map(fmt).sort().join(",");
function floorDiv(u,p){let a=Math.floor(u/p);if(a*p>u)a--;if((a+1)*p<=u)a++;return a;}

const pLocal=(()=>{const gcd=(a,b)=>{a=a<0n?-a:a;b=b<0n?-b:b;while(b){[a,b]=[b,a%b];}return a;};
const mod=(a,b)=>(a%b+b)%b;
function frac(n,d){const h=gcd(n,d);return [n/h*(d<0n?-1n:1n),d/h*(d<0n?-1n:1n)];}
function sum([a,b],[c,d]){return frac(a*d+b*c,b*d);}
function acc([a,b],[c,d]){return a*d-b*c;}
const rat=s=>{const [a,b="1"]=s.split("/");return [BigInt(a),BigInt(b)];};
const pp=(p,e)=>p**BigInt(e);
function vu(n,p){if(!n)return [Infinity,0n];let k=0;while(n%p===0n){k++;n/=p;}return [k,n];}
function inv(n,m){n=mod(n,m);let x=1n,y=0n,r=m;while(r){const q=n/r;[n,r]=[r,n-q*r];[x,y]=[y,x-q*y];}if(n!==1n)throw Error("unit");return mod(x,m);}
function powm(a,b,p){let r=1n;a=mod(a,p);while(b){if(b&1n)r=r*a%p;a=a*a%p;b>>=1n;}return r;}
function usq(a,b,p){if(p===2n)return mod(a*inv(b,8n),8n)===1n;return powm(a*inv(b,p),(p-1n)/2n,p)===1n;}
function sq(n,d,p){if(!n)return true;const [a,u]=vu(n,p),[b,v]=vu(d,p);return (a-b)%2===0&&usq(u,v,p);}
function norm(A,p,e){return A.map(([n,d])=>e>=0?frac(n,d*pp(p,e)):frac(n*pp(p,-e),d));}
let trieNodes=0,tests=0,maxDepth=0,tailN=0,resN=0,pruned=0;
function compile(A,p,e){
 const K=p===2n?3:1,Q=pp(p,K),eta=p===2n?4n:2n,N=norm(A,p,e), R=[];
 const C=N.map(([n,d],i)=>{
 const [tn,u]=vu(n,p),[td,v]=vu(d,p),r=tn-td;
 if(r===0)R.push({i,u:-v,v:u});
 return {r,u,v,i};
 });
 let L=K;for(let a=0;a<R.length;a++)for(let b=0;b<a;b++){const x=R[a],y=R[b],d=x.u*y.v-y.u*x.v;if(!d)throw Error("distinct anchors");L=Math.max(L,vu(d,p)[0]+K);}
 const rootR=R.map(x=>({ ...x,z:mod(x.u*inv(x.v,pp(p,L)),pp(p,L))}));
 const cert=[];let dens=[0n,1n], walked=0;
 function visit(z,d,M){
  walked++;trieNodes++;maxDepth=Math.max(maxDepth,d);
  let live=false,pending=null;
  for(const {r,u,v,i} of C){
   tests++;
   if(r>0){if(p===2n&&r<=2){pruned++;return;}continue;}
   if(r<0){if(r%2!==0){pruned++;return;}if(!usq(u*z+v*pp(p,-r),v,p)){pruned++;return;}continue;}
   const F=v+u*z,[b,w]=vu(F,p);
   if(b>=d){live=true;pending=i;continue;}
   if(b%2!==0){pruned++;return;}
   if(d-b<K){live=true;continue;}
   if(!usq(w,v,p)){pruned++;return;}
  }
  if(!live){resN++;cert.push({z,d,M,tail:null});dens=sum(dens,[1n,M]);return;}
  if(d===L&&pending!==null){
   const rt=rootR.find(x=>x.i===pending);
   if(rt.z!==z)throw Error("root cylinder");
   if(!N.every(([n,den],i)=>i===pending||sq(den*rt.v+n*rt.u,den*rt.v,p)))throw Error("root zero singleton");
   const j=L+(L%2), part=frac(p,pp(p,j)*eta*(p+1n));
   tailN++;cert.push({z,d,M,tail:rt});dens=sum(dens,part);return;
  }
  if(d>=L+K-1)throw Error("unresolved complement");
  for(let a=0n;a<p;a++)visit(z+a*M,d+1,M*p);
 }
 for(let z=0n;z<Q;z++)if(z%p)visit(z,K,Q);
 return {p,e,N,L,cert,dens,walked};
}
function query(c,z,w){
 
 for(const a of c.cert){
  if(mod(z-w*a.z,a.M))continue;
  if(!a.tail)return true;
  const x=a.tail,[n,d]=c.N[x.i];
  return sq(d*w+n*z,d*w,c.p);
 }
 return false;
}
;return {compile,query,vu,usq,mod,pp,stats:()=>({trieNodes,tests,maxDepth,tailN,resN,pruned})};})();

function hardAudit(A,p,e,maxDepth){
 const P=BigInt(p),K=p===2?3:1,C=A.map(([a,b])=>{const B=BigInt(b)*P**BigInt(e),L=BigInt(a)*B;return [B*B,L,pLocal.vu(L,P)[0]];});
 let v=[0n],m=1n,surv=0,last=0;
 for(let h=1;h<=maxDepth;h++){const next=[];
  for(const a of v)for(let z=a;z<a+P*m;z+=m){if(z%P===0n)continue;surv++;
    let ok=true;for(const [c,l,t] of C){const [k,w]=pLocal.vu(c+l*z,P);if(k+K>h+t)continue;if(k%2||!pLocal.usq(w,1n,P)){ok=false;break;}}
    if(ok)next.push(z);}
  v=next;m*=P;last=h;if(v.length===0)return {surv,last};
 }
 throw Error("independent local impossibility unresolved "+[p,e,maxDepth,v.length]);
}
const localMemo=new Map(), prms=[2,3,5,7,11,13,17,19,23,29,31];
const totalLocal={zero:0,yes:0,queries:0,ind:0,depth:0,held:0,ms:0};const tStart=Date.now();
function conditions(R,index,CV,doAudit){
 const A=R.slice(0,5),bad=new Set([2]);for(const a of A)for(const x of a)for(const [p] of fac(x))bad.add(p);
 const ss=[1];for(const p of bad)for(const s of ss.slice())if(s*p<=CV)ss.push(s*p);
 const cap=Math.floor(Math.sqrt(CV));const allowed=new Uint8Array(cap+1).fill(1);
 for(const p of primes){if(p>cap)break;if(bad.has(p)||A.every(a=>char(a,p)===char(A[0],p)))continue;for(let n=p;n<=cap;n+=p)allowed[n]=0;}
 const bs=[];for(let b=1;b<=cap;b++)if(allowed[b])bs.push(b);
 let lo=null,hi=null;
 for(const [p,q] of A){if(p>0){if(!lo||q*lo[1]<lo[0]*p)lo=[q,p];}else if(!hi||q*hi[1]<hi[0]*-p)hi=[q,-p];}
 const active=prms.filter(p=>bad.has(p));const lc=Date.now(), st=active.map(p=>{
  const a=Array(Math.floor(Math.log(CV)/Math.log(p))+3).fill(true);
  for(let e=1;p**e<=CV;e++){
   const key=index+":"+p+":"+e;
   if(!localMemo.has(key)){
    const c=pLocal.compile(A.map(x=>x.map(BigInt)),BigInt(p),e),z=c.dens[0]===0n;a[e]=!z;localMemo.set(key,a[e]);
    if(z){totalLocal.zero++;if(doAudit){const x=hardAudit(A,p,e,c.L+(p===2?7:3));totalLocal.ind+=x.surv;totalLocal.depth=Math.max(totalLocal.depth,x.last);}}
    else totalLocal.yes++;
   }else a[e]=localMemo.get(key);
  }return a;
 });
 const bvs=bs.map(b=>active.map(p=>{let y=b,e=0;while(y%p===0){e++;y/=p;}return 2*e;}));
 const svs=ss.map(s=>active.map(p=>s%p===0?1:0));
 for(const [u,v] of R.slice(5))for(let i=0;i<active.length;i++){
  let a=v,e=0,p=active[i];while(a%p===0){a/=p;e++;}if(e>0&&v<=CV){need(st[i][e],"known denominator local");totalLocal.held++;}}
 totalLocal.ms+=Date.now()-lc;
 return {A,ss,bs,lo,hi,active,st,svs,bvs};
}
function solve(meta,CU,CV,rank,useLocal){
 const T=Date.now(), A=meta.A.slice().sort((a,b)=>Math.abs(b[0])-Math.abs(a[0])),[P,Q]=A[rank],others=A.filter((_,i)=>i!==rank).sort((a,b)=>Math.abs(a[0])-Math.abs(b[0]));
 const {ss,bs,lo,hi,st,svs,bvs}=meta;const hits=[],RC=new Map();let den=0,kill=0,queries=0,zSpace=0,visits=0,local=0,full=0,gcdN=0,cosets=0;
 const qq=others.map(([p,q])=>[p,q,p%modM,q%modM]);
 for(let i=0;i<ss.length;i++){const s=ss[i];if(s>CV)continue;
  const d=sfprod(Q,s),H=Math.round(Math.sqrt(Q*s/d));need(d*H*H===Q*s,"squarefree");
  const M=Math.abs(P)/gcd(P,d),sa=svs[i];
  for(let j=0;j<bs.length;j++){const b=bs[j],v=s*b*b;if(v>CV)break;den++;
   if(useLocal){const rb=bvs[j];let ok=true;for(let k=0;k<st.length;k++){queries++;if(!st[k][sa[k]+rb[k]]){ok=false;break;}}
    if(!ok){kill++;continue;}}
   const l0=lo?Math.max(-CU,-floorDiv(lo[0]*v,lo[1])):-CU,h0=hi?Math.min(CU,floorDiv(hi[0]*v,hi[1])):CU;
   const D=Q*v,Nmin=Math.max(0,D+Math.min(P*l0,P*h0)),Nmax=D+Math.max(P*l0,P*h0);
   if(l0>h0||Nmax<0)continue;need(Number.isSafeInteger(Nmax)&&Number.isSafeInteger(D)&&Number.isSafeInteger(Nmin),"precision");
   let l=Math.floor(Math.sqrt(Nmin/d)),h=Math.floor(Math.sqrt(Nmax/d));while(d*l*l<Nmin)l++;while(d*h*h>Nmax)h--;while(d*(h+1)*(h+1)<=Nmax)h++;if(l>h)continue;zSpace+=h-l+1;
   const aa=H*b%M,key=M+":"+(aa*aa%M);
   if(!RC.has(key)){RC.set(key,rootsA(M,aa));cosets++;}
   const {classes,step}=RC.get(key), vr=mod(v,modM);
   for(const r of classes)for(let z=l+mod(r-l,step);z<=h;z+=step){
    visits++;const u=(d*z*z-D)/P;need(Number.isInteger(u)&&u>=l0&&u<=h0,"range");if(!u)continue;
    let yes=true;const ur=mod(u,modM);
    for(const [p,q,pm,qm] of qq){local++;const dd=mod(qm*vr,modM),nn=mod(dd+pm*ur,modM);if(!table[nn*dd%modM]){yes=false;break;}}
    if(!yes)continue;gcdN++;if(gcd(u,v)!==1||A.some(([p,q])=>p*v===u*q))continue;
    for(const [p,q] of others){full++;
     const D=q*v,N=D+p*u;need(Number.isSafeInteger(D)&&Number.isSafeInteger(N),"exact integer operands");
     if(!sq(BigInt(N),BigInt(D))){yes=false;break;}}
    if(yes)hits.push([u,v]);
   }
  }
 }
 return {P,Q,den,kill,queries,zSpace,visits,local,full,gcdN,cosets,hits,ms:Date.now()-T};
}
function main(){
 const out=[];let base=0,knownN=0,missing=0,shortChecks=0,shortMatches=0;
 for(let i=0;i<rows.length;i++){
  const R=rows[i].split(" ").map(x=>{const [a,b]=x.split("/").map(Number),d=gcd(a,b);return [a/d,b/d];}),A=R.slice(0,5),known=R.slice(5);
  for(let j=0;j<5;j++)for(let k=0;k<j;k++){need(exact(A[j],A[k]),"quintuple");base++;}
  for(const x of known){need(A.every(a=>exact(a,x)),"known anchor");knownN++;}
  need(!exact(...known),"known incompatibility");missing++;
  const M=conditions(R,i,V,true);
  const first=solve(M,4000000,4000000,4,false);
  const clip=solve(M,4000000,4000000,0,true);
  need(canon(first.hits)===canon(clip.hits),"4m matched");
  const fast=solve(M,U,V,0,true);
  const other=solve(M,U,V,1,true);
  need(canon(fast.hits)===canon(other.hits),"two full pivots");
  need(canon(fast.hits.filter(([u,v])=>Math.abs(u)<=4000000&&v<=4000000))===canon(clip.hits),"nested completeness");
  const raw=[];for(let d=1;d<=96;d++)for(let u=-96;u<=96;u++)if(u&&gcd(u,d)===1&&!A.some(([p,q])=>p*d===u*q)){shortChecks++;if(A.every(a=>exact(a,[u,d])))raw.push([u,d]);}
  need(canon(raw)===canon(fast.hits.filter(([u,v])=>Math.abs(u)<=96&&v<=96)),"small literal scope");shortMatches++;
  need(known.every(x=>fast.hits.some(y=>fmt(x)===fmt(y))),"known full");
  let edges=0,ps=0;for(let j=0;j<fast.hits.length;j++)for(let k=0;k<j;k++){edges++;if(exact(fast.hits[j],fast.hits[k]))ps++;}
  out.push({id:i+1,first,clip,fast,other,edges,ps});
  console.log({i:i+1,v:[first.visits,clip.visits,fast.visits,other.visits],kills:fast.kill,den:fast.den,ms:[first.ms,clip.ms,fast.ms,other.ms],newN:fast.hits.length,ps});
 }
 const result={U,V,base,knownN,missing,shortChecks,shortMatches,local:totalLocal,localTrie:pLocal.stats(),out,ms:Date.now()-tStart};
 console.log(JSON.stringify(result));
}
main();
{
const tm=Date.now(),modes=new Set(),pivots=new Set(),raw=[];
for(const row of rows)for(const a of row.split(" ").slice(0,5)){const [p,q]=a.split("/").map(Number),M=Math.abs(p/gcd(p,q));pivots.add(M);let D=[1];for(const [r,e] of fac(M))for(const d of D.slice())for(let k=1;k<=e;k++)D.push(d*r**k);for(const x of D)modes.add(x);}
let calls=0,positions=0,roots=0,maxMode=0;
for(const M of modes){maxMode=Math.max(maxMode,M);const F=fac(M);
 const ab=new Set([0,1%M,Math.floor(M/3),(M-1)%M]);for(const [p,e] of F)ab.add((p**Math.floor(e/2))%M);
 for(const A of ab){const sqA=A*A%M, z=rootsA(M,A), S=new Set(z.classes);if(M%z.step||S.size!==z.classes.length)throw Error('bad partition');
  let q=0,inc=1%M;for(let x=0;x<M;x++){const yes=q===sqA;positions++;if(yes)roots++;if(S.has(x%z.step)!==yes)throw Error("independent roots "+[M,A,x]);q=(q+inc)%M;inc=(inc+2)%M;}calls++;
 }}
const result={pivots:pivots.size,modes:modes.size,maxMode,calls,positions,roots,ms:Date.now()-tm};
console.log(JSON.stringify(result));
}
{
localMemo.clear();for(const k of Object.keys(totalLocal))totalLocal[k]=0;
const output=[],T=Date.now();
for(let i=0;i<rows.length;i++){const R=rows[i].split(" ").map(x=>{const [a,b]=x.split("/").map(Number),d=gcd(a,b);return [a/d,b/d];});
const M=conditions(R,i,4000000,false), x=solve(M,4000000,4000000,0,false),y=solve(M,4000000,4000000,4,true);
if(canon(x.hits)!==canon(y.hits)||canon(x.hits)!==canon(R.slice(5)))throw Error("ablation");
output.push({id:i+1,x,y});}
const o={output,ms:Date.now()-T,setupMs:totalLocal.ms};console.log(JSON.stringify(o));
}
```
