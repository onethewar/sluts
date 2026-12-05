# Exact local cylinders for rational Diophantine extension at bad primes

Founding research direction: BUGZ. AI-assisted proof and replay: ChatGPT Dot. UTC clock timestamp 2026-12-05T22:32:08.596Z (not notarized). OMNI-DS7-BAD-PRIME-CYLINDERS-20261205, scheduled 22:30 UTC.

**Result.** For any fixed list of distinct nonzero rational anchors, any prime (including 2), and any valuation of the extension candidate, the simultaneous local square conditions admit a finite exact representation by residue cylinders and one-variable terminal conditions. Its $p$-adic Haar measure is rational and explicitly computable. Zero measure is equivalent to local impossibility, not merely evidence of it. This is a local certificate, not a rational septuple.

## 1. Normalize arbitrary valuations

An extension $x$ must make each $1+a_i x$ a rational square. Fix a prime $p$, an integer $e$ and a candidate stratum $v_p(x)=-e$. Write $x=p^{-e}z$ with unit $z\in\mathbb Z_p^\times$, and $a_i=p^{t_i}A_i$ with unit $A_i$. Put $r_i=t_i-e$. Let $\kappa=1$ for odd $p$ and $\kappa=3$ for $p=2$. A nonzero number is a square in $\mathbb Q_p$ iff its valuation is even and its unit part is a square: modulo $p$ for odd $p$, and congruent to 1 modulo 8 for $p=2$. The unit criteria follow by lifting an odd-prime nonzero root and, at 2, by lifting units from the class $1\pmod 8$. Zero is included as a square.

- If $r_i>0$, the expression is a unit. For odd $p$ it is automatically a square; at 2 it is a square iff $r_i\ge3$ (an odd multiple of 2 or 4 cannot give $1\pmod 8$ after adding 1).
- If $r_i<0$, it is $p^{r_i}(A_i z+p^{-r_i})$ with unit factor. Require $r_i$ even and check the unit criterion on $z\bmod p^\kappa$.
- If $r_i=0$, let $z_i=-A_i^{-1}$. The expression is $A_i(z-z_i)$; its valuation is $v_p(z-z_i)$. The zero at $z_i$ belongs if all other clauses hold there.

Equal-valuation roots are distinct because the original anchors were distinct. If no such roots exist, the first two bullets are already the complete finite residue test. If there are roots, take
```
L = max(κ, max_(i≠j) [v_p(z_i − z_j) + κ]).
```
For one root use $L=\kappa$.

## 2. The finite representation and its exact measure

Outside the union of root cylinders $z\equiv z_i\pmod{p^L}$, each distance to a root is at most $L-1$, so residue precision $L+\kappa-1$ decides every clause. Within the cylinder of root $z_i$, for each other root $z_j$, its distance is exactly $d_{ij}=v_p(z_i-z_j)<L$; its unit part is frozen modulo $p^\kappa$ because $L-d_{ij}\ge\kappa$. Inactive root clauses and non-root clauses therefore are all constant across that cylinder. Test them at $z_i$. If any fail, discard the entire cylinder. If they all pass, retain the root itself and exactly the shells satisfying the single remaining clause $A_i(z-z_i)\in\mathbb Q_p^2$.

Normalize additive Haar measure by $\mu(\mathbb Z_p)=1$. A full residue class modulo $p^d$ contributes $p^{-d}$. For a surviving root cylinder, let $j_0=L+(L\bmod2)$ be the first even shell index. In a shell $v_p(z-z_i)=j$, the unit-part square fraction is $\eta=1/2$ for odd $p$ and $1/4$ for $p=2$, independently of multiplication by the fixed unit $A_i$. Its exact total contribution is
```
sum_(j ≥ L, j even) η (1 − 1/p) p^(−j) = η p^(1−j₀)/(p+1).
```
The root itself has measure zero but must not be dropped when filtering rational input. A retained root always has a positive-measure family of neighboring admissible shells. Thus a zero total means the whole stratum is empty, including zeros. To express probability conditional on unit $z$, divide the displayed total by $1-1/p$.

An adaptive digit trie avoids the full grid. Start on unit residue classes at precision $\kappa$. Reject as soon as a frozen clause fails; accept a full cylinder if no clauses are unresolved. Refine only unresolved branches, and stop a surviving root branch at depth $L$ with the tail above. At depth $d\ge\kappa$, any unresolved branch lies within one of at most as many root congruences modulo $p^{d-\kappa+1}$ as there are active roots. Thus each root contributes at most $p^{\kappa-1}$ unresolved residues at that depth, and at most $p^\kappa$ child visits. This bounds the number of trie nodes by $O(p^\kappa(1+kL))$ for $k$ active roots, as opposed to a full grid of size $p^{L+\kappa-1}$. This is a node count, not a bit-complexity or universal wall-time guarantee. Handles even/odd shell parity and 2-adic precision explicitly.

## 3. Executed comparison and held-out checks

- **Actual strata:** 610 positive denominator-valuation strata across 18 published five-anchor seeds, at 2 and at tested odd primes from 3 through 19 dividing an anchor numerator or denominator, with exponent $e=1,\ldots,5$. The negative-valuation parity filter retained 161/610 of those. The complete local certificate retained 103/610 and ruled out 58 of the 161 parity survivors. Each row is a seed/prime/exponent, not a whole denominator. This is a comparison to parity alone, not a speedup or an improvement over the entire previously implemented rational search.
- **Exact mass cross-check:** 978/978 cases whose flat verification modulus was at most 4,096 slots agreed exactly with an independent full residue sweep outside the roots and direct finite shell counts plus their geometric tail. The measured flat sweep read 29,718 unit residues, including 28,966 outside the root cylinders; the trie visited 8,694 nodes on the same cases. The runs measured 176 ms flat versus 40 ms trie, summed in one run; this does not include external factorization or imply a universal speed ratio.
- **Independent labels and bounds:** 188,080/188,080 integer-unit comparisons against raw rational numerator/denominator valuations and 992/992 independent finite density brackets. Deep controls: 1,760/1,760 exact shell queries and 64/64 rational zero-root queries on concrete clusters of depth up to 120. A four-root $p=11$ cluster at depth 120 needed 1,330 trie nodes, where the corresponding flat scan requires modulus $11^{121}$. All 36/36 prior listed extensions passed at all tested bad primes, 244/244 local checks. Combined main replay, including the earlier checks, took 4565 ms. These populations overlap; they are not percentages of the septuple conjecture.
- **Provenance and residual:** [Dujella's catalogue](https://dujella.github.io/ratio.html) supplies the 18 seeds and their prior extensions. This is a separate exact bad-prime completion of the [good-prime split filter](https://github.com/onethewar/sluts/blob/683b24ccaac2b0c67e515e1f02022b17026bcd1f/proofs/restricted-results/diophantine-sextuple-extension-denominator-sieve-2026-12-05.md). The [previous bounded search](https://github.com/onethewar/sluts/blob/868eca7ddc9e1fdd07c1708dae4b400181d297aa/proofs/restricted-results/diophantine-septuple-eighteen-seed-height-certificate-2026-12-05.md) is unchanged. No new rational extension or septuple; simultaneous local success, even everywhere, is not asserted to imply a rational solution. No literature priority, external review or award claimed.

## Runnable check (Node.js, no packages)

```js
const T0=Date.now(), rows=["243/560 1147/5040 1100/63 7820/567 95/112 38269/6480 196/45","7657/420 480/91 441/260 425/1092 191840/273 13/105 43953/39605","518/45 7344/185 4004/1665 25900/690561 216/185 100/333 166600/37","-8415/2366 1575/6728 -256/105 943/3360 1085/4056 -531/280 -242515/80736","-7119/9280 -1131/1280 164/145 1925/1856 2100/24389 -18444/22445 1532244/1584845","13/3 2223/3136 4048/1911 4851/832 7696/147 -47/2496 23616/148837","-629/3828 108/319 1276/243 2457/1276 15776/3993 -13156/73167 102641/28188","15200/59643 -21413/13824 -27375/8192 -424/675 3441/12800 -46008/16129 -3198/1225","154275/2376416 1617/2720 -1950/1309 2737/5280 13144/19635 -55352/37905 -18176/19635","215061/322580 15200/24843 493/1140 -960/931 -9295/11172 -23904/16055 31119/64220","-2255/13524 24480/12397 14773/3381 272320/195657 207/44 -589/3036 1047179/1606044","-91/180 3895/4032 512/315 -2135/3844 -1053/2240 9855/5488 68425/46656","7084/765 15903/2380 833/180 260/119 -1548/14875 -10115/191844 109395/221788","8075/1452 544/135 475/204 189/340 -10597664/64708935 -37/255 -1357/30855","-119/864 -62/459 77112/52441 2849/1632 697/96 232/51 20736/2873","14212/15435 6768/665 2392/5985 2044/95 270/133 146300/31329 26600/114921","3/70 51987/280 12103/4320 2560/1701 134589/1024000 3025715/864 105/8","19908/65 6204/455 2275/192 1300/7581 3536/5145 48351/29120 34397/87360"];
const gcd=(a,b)=>{a=a<0n?-a:a;b=b<0n?-b:b;while(b){[a,b]=[b,a%b];}return a;};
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
let rawUnits=0,rawClauses=0,brackets=0,positives=0,zeros=0,withTail=0;
let strata=0, positiveTail=0, incCount=0, sameFirst=0;
const all=[], primes=[2n,3n,5n,7n,11n,13n,17n,19n];
const S=rows.map(r=>r.split(" ").map(rat));
for(let s=0;s<S.length;s++){
 const A=S[s].slice(0,5);
 for(const p of primes){
  if(p!==2n&&!A.some(([n,d])=>(n*d)%p===0n))continue;
  for(let e=-2;e<=5;e++)all.push({A,p,e,s});
 }
}
for(const p of [2n,3n,5n,11n])for(const h of [3,17,75,120]){
 const Aa=Array.from({length:4},(_,i)=>[-1n,1n+BigInt(i)*pp(p,h)]);
 all.push({A:Aa,p,e:0,s:-1,cluster:h});
}
const descriptions=[];
for(const item of all){
 const {A,p,e,s}=item, c=compile(A,p,e), K=p===2n?3:1;
 const pref=A.map((a,i)=>c.N[i]);let M=1n,T=0;while(M*p<=511n){M*=p;T++;}
 let lo=0n,hi=0n;
 for(let z=1n;z<M;z++)if(z%p){
  rawUnits++;let yes=true,no=false,valid=true;
  for(const [n,d] of pref){
   rawClauses++;const H=d+n*z;
   if(!sq(H,d,p))valid=false;
   const [v,h]=vu(H,p),[f,w]=vu(d,p), nd=vu(n,p)[0]+T;
   if(v>=nd){yes=false;continue;}
   if((v-f)%2!==0){no=true;continue;}
   if(nd-v<K){yes=false;continue;}
   if(!usq(h,w,p))no=true;
  }
  if(query(c,z,1n)!==valid)throw Error("independent integer classification");
  if(yes&&!no)lo++;if(!no)hi++;
 }
 if(acc(c.dens,[lo,M])<0n||acc(c.dens,[hi,M])>0n)throw Error("density bracket");
 brackets++;
 if(!c.dens[0])zeros++;else positives++;
 if(c.cert.some(a=>a.tail)){withTail++;positiveTail+=c.cert.filter(a=>a.tail).length;}
 if(s>=0&&e>0){strata++;const z=c.N.map(([n,d])=>vu(n,p)[0]-vu(d,p)[0]);const plain=!z.some(x=>x<0&&x%2!==0);if(plain){sameFirst++;if(!c.dens[0]){incCount++;descriptions.push({seed:s+1,p:Number(p),e});}}}
 if(item.cluster)descriptions.push({cluster:item.cluster,p:Number(p),L:c.L,nodes:c.walked,density:c.dens.join("/")});
}
let held=0, rootTests=0, deepTests=0;
for(const item of all){
 const {A,p,e,s}=item;
 if(s>=0){for(const [n,d] of S[s].slice(5)){const r=vu(d,p)[0]-vu(n,p)[0];if(r!==e)continue;const [w,u]=e>=0?frac(n*pp(p,e),d):frac(n,d*pp(p,-e));const c=compile(A,p,e);if(!query(c,w,u))throw Error("known extension excluded");held++;}}
 else{
  const c=compile(A,p,e), depth=item.cluster;
  for(const [n,d] of A){const [z,w]=frac(-d,n);const direct=c.N.every(([a,b])=>sq(b*w+a*z,b*w,p));
   if(query(c,z,w)!==direct)throw Error("rational zero root");rootTests++;
   for(let j=depth-2;j<=depth+8;j++)for(const g of [1n,3n,5n]){
    if(g%p===0n)continue;const x=z+w*g*pp(p,j),v=c.N.every(([a,b])=>sq(b*w+a*x,b*w,p));
    if(query(c,x,w)!==v)throw Error("deep shell");deepTests++;
   }
  }
 }
}

let exactMass=0,flatUnits=0,flatClauses=0,flatVs=0,exactNodes=0,tailSeries=0,matchedCompile=0,matchedFlat=0;
for(const item of all){
 const {A,p,e}=item,K=p===2n?3:1, Q=pp(p,K);
 const a0=Date.now(),c=compile(A,p,e),cMs=Date.now()-a0;
 const T=c.L+K-1,M=pp(p,T);
 if(M>4096n)continue;
 matchedCompile+=cMs;const b0=Date.now();let count=0n, tails=[0n,1n];
 const roots=[];
 for(const [i,[n,d]] of c.N.entries())if(vu(n,p)[0]===vu(d,p)[0]){
  const z=frac(-d,n),[u,v]=z,m=pp(p,c.L),k=mod(u*inv(v,m),m);
  roots.push({i,u,v,m,k});
 }
 for(let z=1n;z<M;z++)if(z%p){
  flatUnits++;
  if(roots.some(r=>mod(z-r.k,r.m)===0n))continue;
  flatVs++;let ok=true;
  for(const [n,d] of c.N){flatClauses++;if(!sq(d+n*z,d,p)){ok=false;break;}}
  if(ok)count++;
 }
 for(const rt of roots){
  if(!c.N.every(([n,d],i)=>i===rt.i||sq(d*rt.v+n*rt.u,d*rt.v,p)))continue;
  const H=Q-Q/p;let good=0n;
  for(let u=1n;u<Q;u++)if(u%p&&sq(u,1n,p))good++;
  if(p===2n?good!==1n:2n*good!==H)throw Error("unit population");
  let density=[0n,1n];const j0=c.L+c.L%2;
  for(let j=j0;j<j0+20;j+=2){density=sum(density,[good,pp(p,j)*Q]);tailSeries++;}
  const [a,b]=density,C=pp(p,20);
  tails=sum(tails,frac(a*C,b*(C-1n)));
 }
 const full=sum(frac(count,M),tails);
 if(acc(full,c.dens))throw Error("exact independent density");
 matchedFlat+=Date.now()-b0;exactMass++;exactNodes+=c.walked;
}
let holdAll=0,heldRows=0;
for(const A of S)for(const [n,d] of A.slice(5)){
 heldRows++;
 for(const p of primes){
  if(p!==2n&&!A.slice(0,5).some(([u,v])=>(u*v)%p===0n))continue;
  const e=vu(d,p)[0]-vu(n,p)[0];const [z,w]=e>=0?frac(n*pp(p,e),d):frac(n,d*pp(p,-e));
  if(!query(compile(A.slice(0,5),p,e),z,w))throw Error("heldout all");
  holdAll++;
 }
}

text({exactMass,flatUnits,flatClauses,flatVs,exactNodes,tailSeries,matchedCompile,matchedFlat,holdAll,heldRows,fixtures:all.length,rawUnits,rawClauses,brackets,positives,zeros,withTail,positiveTail,trieNodes,tests,maxDepth,tailN,resN,pruned,strata,parityOK:sameFirst,extraEmpty:incCount,held,rootTests,deepTests,ms:Date.now()-T0,examples:descriptions.slice(-20)});
```
