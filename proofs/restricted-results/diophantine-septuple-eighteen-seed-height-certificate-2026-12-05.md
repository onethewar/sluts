# A bounded two-extension certificate for 18 listed rational Diophantine quintuples

Founding research direction: BUGZ. AI-assisted derivation, computation and exact replay: ChatGPT.
Recorded 2026-12-05T20:05:29.317Z UTC (not notarized).

**Statement.** For each of the 18 quintuples listed by [Dujella's catalogue](https://dujella.github.io/ratio.html) in the explicit section on almost septuples (three Gibbs and fifteen Dujella–Kazalicki–Petričević examples), the only distinct nonzero extensions with reduced 0<|numerator|≤4,000,000 and 1≤denominator≤4,000,000 are its two listed entries. In each case those two entries are mutually incompatible. Thus none of the 18 seeds extends to a rational Diophantine septuple with **both added fractions** in the stated box. No restriction on the heights of the five fixed entries is part of this statement. The seeds and known extensions are prior art; cf. also [Dujella et al., Strong Eulerian triples](https://web.math.pmf.unizg.hr/glasnik/53.1/53%281%29-03.pdf) for the first example. The contribution is the finite completeness certificate and compact root generation, not a new 20/21 example or a global septuple result. Independent external review and priority of this exact bounded exclusion are unverified.

## Constructive completeness below the height bound

Fix five distinct nonzero rational anchors a_i=P_i/Q_i in lowest terms, Q_i>0. Call a nonzero reduced fraction u/v an extension only if it is distinct from the anchors and all five 1+a_i u/v are rational squares. A septuple containing the anchors requires two distinct extensions whose mutual product plus one is a square.

Let S be the primes dividing 2 or any anchor numerator or denominator. The [previous exact denominator restriction](https://github.com/onethewar/sluts/blob/683b24ccaac2b0c67e515e1f02022b17026bcd1f/proofs/restricted-results/diophantine-sextuple-extension-denominator-sieve-2026-12-05.md) ensures that v=s b², where s is squarefree and supported on S, and every prime dividing b outside S is a simultaneous splitting prime for all ratios a_i/a₁. This follows locally because at any odd good prime dividing v, a_i u/v has strictly negative valuation; multiplying it by 1+(a_i u/v)^−1 does not change its square class. This restriction loses no extension, but does not imply that one exists.

Choose an anchor P/Q. For each s, write Qs=d H² with d squarefree. Then Qv=d(Hb)², so the first square obligation is exactly

    P u+Qv = d z²,  z an integer ≥0.

This follows by comparing every prime exponent of (P u+Qv)Qv, the integer whose square status equals that of the original rational expression. Impose the real inequalities 1+a_i u/v≥0 and |u|≤U, which cut a finite interval for z, then impose u=(d z²−Qv)/P∈Z. The latter congruence is exactly

    z² ≡ (Hb)²  (mod M),   M=|P|/gcd(|P|,d).

After this generation, test coprimality, nonzero and distinctness. For each remaining anchor 1+P_i u/(Q_i v), the integer (P_i u+Q_i v)Q_i v must be a square. A modular nonsquare screen can reject a candidate with no false rejection, and exact integer root checking decides every remaining case. The height-bounded certificate tests every unordered pair of the enumerated extensions. The square root of zero is allowed, so a possible boundary root is not silently discarded.

## Compressed modular roots, including ramified and zero targets

Given M and A=Hb, factor M=∏p^k and put t=min(k,v_p(A)) (including t=k if A≡0 mod p^k). For p^k:

- If 2t≥k, then all solutions to z²≡A² are represented by the single class z≡0 modulo p^(ceil(k/2)).
- If 2t<k, a solution necessarily has v_p(z)=t. Write A=p^t a, with a a unit, and put j=k−2t. Then z/p^t≡a w mod p^j, where w²=1 mod p^j. Thus each unit root gives one class modulo p^(k−t).

At an odd p there are two unit roots ±1: p cannot divide both w−1 and w+1. At p=2, their lists are {1} for j=1, {1,3} for j=2, and {1,−1,1+2^(j−1),−1+2^(j−1)} modulo 2^j for j≥3: exactly one of w−1,w+1 has valuation 1 and the other must have valuation at least j−1. Combine the coarsened prime-power classes by CRT. The resulting disjoint progressions enumerate all square-compatible z, even when M shares factors with Hb. They need not enumerate each of the many separate residues modulo M. This compression is necessary only for speed; a second implementation testing every z in the same interval gives an independent baseline for the congruence step.


## Verified extensions and missing pair

Rows are in the catalogue's order, omitting the non-data transition lines. For each listed pair, reduce its product plus one to N/D with D>0. If it were a rational square then ND would be an integer square. The final two columns give an explicit obstruction: ND modulo m is not a square residue modulo m. No m greater than 23 is needed.

| Seed | All extensions in box | Reduced N/D for their mutual check | m | ND mod m |
|---:|---|---|---:|---:|
| 1 | 196/45, 38269/6480 | 1948081/72900 | 13 | 6 |
| 2 | 43953/39605, 13/105 | 225234/198025 | 4 | 2 |
| 3 | 166600/37, 100/333 | 16672321/12321 | 11 | 6 |
| 4 | -242515/80736, -531/280 | 1441729/215296 | 17 | 12 |
| 5 | -18444/22445, 1532244/1584845 | 7311137689/35571846025 | 13 | 11 |
| 6 | 23616/148837, -47/2496 | 1929100/1934881 | 7 | 6 |
| 7 | 102641/28188, -13156/73167 | 178021600/515607849 | 17 | 10 |
| 8 | -3198/1225, -46008/16129 | 166891609/19758025 | 23 | 20 |
| 9 | -55352/37905, -18176/19635 | 9360121/3980025 | 17 | 12 |
| 10 | -23904/16055, 31119/64220 | 71795881/257763025 | 7 | 6 |
| 11 | -589/3036, 1047179/1606044 | 4259161153/4875949584 | 5 | 2 |
| 12 | 68425/46656, 9855/5488 | 4922627/1354752 | 11 | 7 |
| 13 | -10115/191844, 109395/221788 | 657812169/675376144 | 19 | 13 |
| 14 | -37/255, -1357/30855 | 7918234/7868025 | 4 | 2 |
| 15 | 20736/2873, 232/51 | 1652425/48841 | 7 | 3 |
| 16 | 146300/31329, 26600/114921 | 7491940009/3600360009 | 13 | 5 |
| 17 | 105/8, 3025715/864 | 105902329/2304 | 19 | 18 |
| 18 | 48351/29120, 34397/87360 | 1402350849/847974400 | 17 | 7 |

## Operational evidence

- Input: 180/180 anchor-pair squares, 36/36 prior extensions independently recovered, 18/18 terminal incompatibilities by integer squares and small modular certificates, 0 compatible terminal pairs. The complete results are identical for the raw z-interval replay and the progression search.
- Both processed 364,885 good-prime-eligible denominator instances across the 18 seeds. For the isolated step compared against a raw interval scan on identical numerator bounds and denominators: 486,164,038 z visits before, 22,240,949 after (4.57% retained), with 22,240,949/22,240,949 congruent values conserved. Both perform the same 1,991,320 downstream exact root checks with this screen. This operation-count reduction belongs to the z-scan layer; it is not a reduction in global mathematical proof obligations.
- Raw scan 126.020 s, progression 56.981 s in that matched run. The combined original run (including small exact replay and root controls) took 183.999 s. Independent full-rational brute replay on smaller boxes covered 201,994 reduced fractions across the 18 seeds. Exact root classification matched 474,600/474,600 small modular decisions.

- A stronger matched comparison uses one cache to build full modulo-M root tables by scanning each residue, or to build the compressed CRT classes. Both recover identical complete outputs and visit the same 22,240,949 congruent z values. Both perform 57,878,570 modular screen checks and 805,631 exact square checks with this stronger screen. The cached full-table baseline tested 1,108,959 modular roots over 2,330 table builds; the compressed method used 2,330 CRT class builds and did not scan these root tables. Times were 42.141 s cached full table and 42.427 s compressed, so **no wall-time improvement over the cached baseline is established** here. These builds are unequal unit costs. Larger-power and mixed-modulus root checks plus the small tests passed 2,045,793/2,045,793 cases. Aggregate second replay 85.601 s including controls. The decrease in exact square checks between the two experiments arises from the changed modular screen, not by itself from CRT class compression.

## Reproduce

Run each block separately in a JavaScript implementation with BigInt and console.log. Times are not assertions. The first block compares raw intervals with compressed progressions. The second uses an optimized cached full-residue reference. Both enumerate the explicit 18 known seeds and verify the bounded exclusion. No manuscript submission or prize entry was made.

```js
const TT=Date.now(),U=4000000,V=4000000;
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
function gcd(a,b){a=Math.abs(a);while(b)[a,b]=[b,a%b];return a;}
const primes=[];for(let i=2;i<=10000;i++){if(primes.every(p=>p*p>i||i%p))primes.push(i);}
const ff=new Map();
function fac(n){n=Math.abs(n);if(ff.has(n))return ff.get(n);let y=n,q=[];for(const p of primes){if(p*p>y)break;if(y%p===0){let e=0;while(y%p===0){y/=p;e++;}q.push([p,e]);}}if(y>1)q.push([y,1]);ff.set(n,q);return q;}
const squareFree=n=>fac(n).reduce((r,[p,e])=>e%2?r*p:r,1);
function inv(a,m){let [x,y,u,v]=[a,m,1,0];while(y){const q=Math.floor(x/y);[x,y,u,v]=[y,x-q*y,v,u-q*v];}need(x===1,"inverse");return mod(u,m);}
function rootsA(M,A){
 let classes=[0],mm=1;
 for(const [p,k] of fac(M)){
  let t=0,y=A;while(t<k&&y%p===0){t++;y/=p;}
  let d,rr;
  if(2*t>=k){d=p**Math.ceil(k/2);rr=[0];}
  else{
   const a=k-2*t,f=p**a,h=p**t;d=p**(k-t);
   let units=p!==2?[1,f-1]:a===1?[1]:a===2?[1,3]:[1,f-1,1+f/2,f/2-1];
   rr=units.map(r=>h*mod(r*y,f));}
  const wi=inv(mm,d);
  classes=classes.flatMap(z=>rr.map(w=>z+mm*mod((w-z)*wi,d)));mm*=d;
 }
 return {classes,step:mm};
}
let rootsChecks=0,rootsBins=0;
for(let m=1;m<=112;m++)for(let a=0;a<m;a++){
 const r=rootsA(m,a),S=new Set(r.classes);need(m%r.step===0&&S.size===r.classes.length,"class partition");
 for(let z=0;z<m;z++){need(S.has(z%r.step)===(z*z%m===a*a%m),"direct root enumeration");rootsChecks++;}
 rootsBins++;
}
function jac(n,p){let b=mod(n,p),e=p>>1,s=1;while(e){if(e&1)s=s*b%p;b=b*b%p;e>>=1;}return s===p-1?-1:s;}
const char=([p,q],r)=>jac(p,r)*jac(q,r);
function sq(N,D){if(N<0n)return false;const n=N*D;if(n<2n)return true;let a=1n<<BigInt(Math.ceil(n.toString(2).length/2));while(true){const b=(a+n/a)>>1n;if(b>=a)return a*a===n;a=b;}}
const exact=(a,b)=>sq(BigInt(a[0])*BigInt(b[0])+BigInt(a[1])*BigInt(b[1]),BigInt(a[1])*BigInt(b[1]));
const modM=1152,table=new Uint8Array(modM);for(let i=0;i<modM;i++)table[i*i%modM]=1;
const fmt=([a,b])=>a+"/"+b;
const canon=hits=>hits.map(fmt).sort().join(",");
const ceilDiv=(u,p)=>-floorDiv(-u,p);
function floorDiv(u,p){let a=Math.floor(u/p);if(a*p>u)a--;if((a+1)*p<=u)a++;return a;}
const out=[];let positives=0,basePairs=0,missingPairControls=0,edges=0;
for(let id=0;id<rows.length;id++){
 const R=rows[id].split(" ").map(x=>x.split("/").map(Number)),A=R.slice(0,5).sort((a,b)=>Math.abs(a[0])-Math.abs(b[0])),known=R.slice(5),anchors=new Set(A.map(fmt));
 for(const [p,q] of R)need(gcd(p,q)===1,"input reduced");
 for(let i=0;i<5;i++)for(let j=i+1;j<5;j++){need(exact(A[i],A[j]),"base");basePairs++;}
 for(const x of known){need(A.every(a=>exact(a,x)),"known extension");positives++;}
 need(!exact(...known),"listed terminal pair must fail");missingPairControls++;
 const [P,Q]=A[0],bad=new Set([2]);for(const a of A)for(const x of a)for(const [p] of fac(x))bad.add(p);
 const ss=[1];for(const p of bad)for(const s of ss.slice())if(s*p<=V)ss.push(s*p);
 const cap=Math.floor(Math.sqrt(V));const allowed=Array(cap+1).fill(true);
 for(const p of primes){if(p>cap)break;if(bad.has(p)||A.every(a=>char(a,p)===char(A[0],p)))continue;for(let n=p;n<=cap;n+=p)allowed[n]=false;}
 const bs=[];for(let b=1;b<=cap;b++)if(allowed[b])bs.push(b);
 let lo=null,hi=null;
 for(const [p,q] of A){if(p>0){if(!lo||q*lo[1]<lo[0]*p)lo=[q,p];}else if(!hi||q*hi[1]<hi[0]*-p)hi=[q,-p];}
 function run(CU,CV,plain){
  const T=Date.now();let den=0,zSpace=0,visits=0,congruences=0,live=0,gcdN=0,local=0,exactN=0,cosetCalls=0;const hits=[],RC=new Map();
  for(const s of ss){if(s>CV)continue;
   const d=squareFree(Q*s),H=Math.round(Math.sqrt(Q*s/d));need(d*H*H===Q*s,"squarefree decomposition");
   const M=Math.abs(P)/gcd(P,d);
   for(const b of bs){const v=s*b*b;if(v>CV)break;den++;
    const l0=lo?Math.max(-CU,-floorDiv(lo[0]*v,lo[1])):-CU,h0=hi?Math.min(CU,floorDiv(hi[0]*v,hi[1])):CU;
    const D=Q*v,Nmin=Math.max(0,D+Math.min(P*l0,P*h0)),Nmax=D+Math.max(P*l0,P*h0);
    if(Nmax<0||l0>h0)continue;need(Number.isSafeInteger(Nmax)&&Number.isSafeInteger(d),"safe integer search");
    let l=Math.floor(Math.sqrt(Nmin/d)),h=Math.floor(Math.sqrt(Nmax/d));
    while(d*l*l<Nmin)l++;while(d*h*h>Nmax)h--;while(d*(h+1)*(h+1)<=Nmax)h++;
    if(h<l)continue;zSpace+=h-l+1;
    function pick(z){visits++;const n=d*z*z-D;if(n%P){need(plain,"optimized progression exact");return;}congruences++;
     const u=n/P;if(!u)return;need(u>=l0&&u<=h0,"range");gcdN++;
     if(gcd(u,v)!==1||anchors.has(fmt([u,v])))return;live++;
     for(const [p,q] of A.slice(1)){const D=q*v,N=D+p*u;need(Number.isSafeInteger(D)&&Number.isSafeInteger(N),"safe finite product before reduction");
      local++;if(N<0||!table[mod(N,modM)*mod(D,modM)%modM])return;
      exactN++;if(!sq(BigInt(N),BigInt(D)))return;}
     hits.push([u,v]);}
    if(plain){for(let z=l;z<=h;z++)pick(z);}
    else{const aa=H*b%M,key=M+":"+aa;if(!RC.has(key)){RC.set(key,rootsA(M,aa));cosetCalls++;}
     const {classes,step}=RC.get(key);for(const r of classes)for(let z=l+mod(r-l,step);z<=h;z+=step)pick(z);}
   }
  }return {den,zSpace,visits,congruences,live,gcdN,local,exactN,cosetCalls,hits,ms:Date.now()-T};
 }
 const fast=run(U,V,false);
 const plain=run(U,V,true);
 need(canon(fast.hits)===canon(plain.hits)&&fast.congruences===plain.congruences&&fast.den===plain.den,"full direct square parameter replay");
 for(const x of known)need(fast.hits.some(y=>fmt(x)===fmt(y)),"known recovery");
 let ps=0,psOk=0;for(let i=0;i<fast.hits.length;i++)for(let j=i+1;j<fast.hits.length;j++){ps++;if(exact(fast.hits[i],fast.hits[j])){psOk++;console.log({septuple:[...A,fast.hits[i],fast.hits[j]]});}}
 edges+=ps;
 let visits=0,raw=[];for(let v=1;v<=96;v++)for(let u=-96;u<=96;u++)if(u&&gcd(u,v)===1&&!anchors.has(fmt([u,v]))){visits++;if(A.every(a=>exact(a,[u,v])))raw.push([u,v]);}
 need(canon(raw)===canon(run(96,96,false).hits),"independent direct rational box");
 out.push({id:id+1,P,Q,fast,plain,ps,psOk,brute:visits});
}
const result={U,V,rootsChecks,rootsBins,positives,basePairs,missingPairControls,edges,out,ms:Date.now()-TT};console.log(result);
```

```js
const TT=Date.now(),U=4000000,V=4000000;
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
let rootsChecks=0,rootsBins=0;const tr=Date.now();
for(let m=1;m<=112;m++)for(let a=0;a<m;a++){const r=rootsA(m,a),S=new Set(r.classes);need(m%r.step===0&&S.size===r.classes.length,"partition");for(let z=0;z<m;z++){need(S.has(z%r.step)===(z*z%m===a*a%m),"direct roots");rootsChecks++;}rootsBins++;}
for(const m of [128,1024,16384,5120,729,2187,15625,5760,9072,15680,49152])for(const a of [0,1,2,3,8,16,81,144,384,625,1728,10240,65535]){
 const r=rootsA(m,a),S=new Set(r.classes);need(m%r.step===0&&S.size===r.classes.length,"partition big");for(let z=0;z<m;z++){need(S.has(z%r.step)===(z*z%m===a*a%m),"direct roots big");rootsChecks++;}rootsBins++;
}const rootsMs=Date.now()-tr;
function jac(n,p){let b=mod(n,p),e=p>>1,s=1;while(e){if(e&1)s=s*b%p;b=b*b%p;e>>=1;}return s===p-1?-1:s;}
const char=([p,q],r)=>jac(p,r)*jac(q,r);
function sq(N,D){if(N<0n)return false;const n=N*D;if(n<2n)return true;let a=1n<<BigInt(Math.ceil(n.toString(2).length/2));while(true){const b=(a+n/a)>>1n;if(b>=a)return a*a===n;a=b;}}
const exact=(a,b)=>sq(BigInt(a[0])*BigInt(b[0])+BigInt(a[1])*BigInt(b[1]),BigInt(a[1])*BigInt(b[1]));
const modM=115200,table=new Uint8Array(modM);for(let i=0;i<modM;i++)table[i*i%modM]=1;
const fmt=([a,b])=>a+"/"+b,canon=hits=>hits.map(fmt).sort().join(",");
function floorDiv(u,p){let a=Math.floor(u/p);if(a*p>u)a--;if((a+1)*p<=u)a++;return a;}
const out=[];let positives=0,basePairs=0,missingPairControls=0,edges=0;
for(let id=0;id<rows.length;id++){
 const R=rows[id].split(" ").map(x=>{const [p,q]=x.split("/").map(Number),g=gcd(p,q);return [p/g,q/g];});
 const A=R.slice(0,5).sort((a,b)=>Math.abs(a[0])-Math.abs(b[0])),known=R.slice(5),others=A.slice(1);
 for(let i=0;i<5;i++)for(let j=i+1;j<5;j++){need(exact(A[i],A[j]),"base");basePairs++;}
 for(const x of known){need(A.every(a=>exact(a,x)),"known extension");positives++;}
 need(!exact(...known),"listed pair fails");missingPairControls++;
 const [P,Q]=A[0],bad=new Set([2]);for(const a of A)for(const x of a)for(const [p] of fac(x))bad.add(p);
 const ss=[1];for(const p of bad)for(const s of ss.slice())if(s*p<=V)ss.push(s*p);
 const cap=Math.floor(Math.sqrt(V));const allowed=Array(cap+1).fill(true);
 for(const p of primes){if(p>cap)break;if(bad.has(p)||A.every(a=>char(a,p)===char(A[0],p)))continue;for(let n=p;n<=cap;n+=p)allowed[n]=false;}
 const bs=[];for(let b=1;b<=cap;b++)if(allowed[b])bs.push(b);
 let lo=null,hi=null;
 for(const [p,q] of A){if(p>0){if(!lo||q*lo[1]<lo[0]*p)lo=[q,p];}else if(!hi||q*hi[1]<hi[0]*-p)hi=[q,-p];}
 function run(CU,CV,mode){
  const T=Date.now();let den=0,zSpace=0,visits=0,local=0,full=0,gcdN=0,cosetCalls=0,rootTrials=0;const hits=[],RC=new Map();
  for(const s of ss){if(s>CV)continue;
   const d=sfprod(Q,s),H=Math.round(Math.sqrt(Q*s/d));need(d*H*H===Q*s,"squarefree decomposition");
   const M=Math.abs(P)/gcd(P,d);
   for(const b of bs){const v=s*b*b;if(v>CV)break;den++;
    const l0=lo?Math.max(-CU,-floorDiv(lo[0]*v,lo[1])):-CU,h0=hi?Math.min(CU,floorDiv(hi[0]*v,hi[1])):CU;
    const D=Q*v,Nmin=Math.max(0,D+Math.min(P*l0,P*h0)),Nmax=D+Math.max(P*l0,P*h0);
    if(Nmax<0||l0>h0)continue;need(Number.isSafeInteger(Nmax)&&Number.isSafeInteger(d),"safe integer search");
    let l=Math.floor(Math.sqrt(Nmin/d)),h=Math.floor(Math.sqrt(Nmax/d));
    while(d*l*l<Nmin)l++;while(d*h*h>Nmax)h--;while(d*(h+1)*(h+1)<=Nmax)h++;
    if(h<l)continue;zSpace+=h-l+1;
    const aa=H*b%M,key=M+":"+(aa*aa%M);
    if(!RC.has(key)){
     if(mode){const classes=[];for(let r=0;r<M;r++){rootTrials++;if(r*r%M===aa*aa%M)classes.push(r);}RC.set(key,{classes,step:M});}
     else RC.set(key,rootsA(M,aa));
     cosetCalls++;
    }
    const {classes,step}=RC.get(key);
    for(const r of classes)for(let z=l+mod(r-l,step);z<=h;z+=step){
     visits++;const u=(d*z*z-D)/P;if(!u)continue;need(Number.isInteger(u)&&u>=l0&&u<=h0,"range");
     let yes=true;for(const [p,q] of others){const D=q*v,N=D+p*u;need(Number.isSafeInteger(D)&&Number.isSafeInteger(N),"integer operands");
      local++;if(N<0||!table[mod(N,modM)*mod(D,modM)%modM]){yes=false;break;}}
     if(!yes)continue;gcdN++;if(gcd(u,v)!==1||A.some(([p,q])=>p*v===u*q))continue;
     for(const [p,q] of others){full++;if(!sq(BigInt(q*v+p*u),BigInt(q*v))){yes=false;break;}}
     if(yes)hits.push([u,v]);}
   }
  }return {den,zSpace,visits,local,full,gcdN,cosetCalls,rootTrials,hits,ms:Date.now()-T};
 }
 const pred=run(U,V,false), ref=run(U,V,true);
 need(canon(ref.hits)===canon(pred.hits)&&ref.visits===pred.visits&&ref.den===pred.den,"matching full cache baseline");
 for(const x of known)need(pred.hits.some(y=>fmt(x)===fmt(y)),"known recovery");
 let ps=0,psOk=0;for(let i=0;i<pred.hits.length;i++)for(let j=i+1;j<pred.hits.length;j++){ps++;if(exact(pred.hits[i],pred.hits[j])){psOk++;console.log({septuple:[...A,pred.hits[i],pred.hits[j]]});}}
 edges+=ps;
 let visits=0,raw=[];for(let v=1;v<=96;v++)for(let u=-96;u<=96;u++)if(u&&gcd(u,v)===1&&!A.some(([p,q])=>p*v===u*q)){visits++;if(A.every(a=>exact(a,[u,v])))raw.push([u,v]);}
 need(canon(raw)===canon(run(96,96,false).hits),"independent direct rational box");
 const entry={id:id+1,P,Q,pred,ref,ps,psOk,brute:visits};out.push(entry);
}
const result={U,V,rootsChecks,rootsBins,rootsMs,positives,basePairs,missingPairControls,edges,out,ms:Date.now()-TT};console.log(result);
```

**Residual.** Other seeds, extensions beyond the box, and the global rational Diophantine septuple question remain open. Nor does this computation rule out additional extensions of these seeds at greater height.
