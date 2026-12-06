# A certified growth window for the alternating Collatz losing-position tree

Founding research direction: BUGZ. AI-assisted construction and exact replay: ChatGPT. This is a restricted result about a certificate family in the [alternating first-to-1 game](https://althofer.de/collatz-prizes.html), introduced by [Althöfer, Hartisch and Zipproth](https://doi.org/10.1007/978-3-031-54968-7_11). No originality, prize submission, independent human refereeing or resolution of general termination is claimed.


Recorded 2026-12-06T02:04:10.731Z (UTC clock, not notarized).

**Result.** For the full, untruncated two-ply merge tree rooted at the certified loss 7, the distinct losing starts up to X have a count between a constant times X^0.5405 and another constant times X^0.600, for sufficiently large X. The original eight-child subtree alone gives a lower exponent of 0.539, improving the [previous 0.510 certificate](https://github.com/onethewar/sluts/blob/25774119ca852e6c9305fbb84e01178a2a5898a6/proofs/restricted-results/alternating-collatz-residue-potential-2026-12-05.md) with no change in its edges or overshoot. Universal 3-adic subsolutions of the stated type have a separate analytic ceiling between 0.5604 and 0.5605.

Evidence map: **0.510 prior lower → 0.539 same-family lower → 0.5405 expanded-family lower | 0.5604–0.5605 method ceiling | 0.600 full-tree upper.** The method-ceiling marker constrains a certificate method, not the true tree growth rate.

## 1. Use the exact game tree and isolate its multiplicative error

The [prior two-ply merge proof](https://github.com/onethewar/sluts/blob/bc6739bf25046775c7fa050c7e8602c8c0f0160f/proofs/restricted-results/alternating-collatz-losing-position-tree-2026-12-05.md) starts at the losing position 7 and for each parent y keeps the children
$$
n=(2^e y+c)/9,\qquad c\in\{-5,-1,1,5\},\quad e\ge4,\quad 9\mid(2^e y+c),\quad 27\nmid(2^e y+c).
$$
The arithmetic for the previous fixed exponent range holds for all e≥4: n is odd, n>y, n is a unit modulo 3, the low and high first moves have one common second destination y, and n determines c, e and y uniquely. Thus the full tree and all its finite-range subtrees have distinct vertices, each with a finite forced loss for the player to move. The upper bound below concerns only vertices of this tree, not all losing starts.

Rather than charge the same worst-case additive error at every level, write
$$
n/y=(2^e/9)(1+\delta),\qquad |\delta|\le 5/(16y),\qquad n/y\ge107/63.
$$
The sum of these absolute errors on an entire branch is at most (5/112)/(1−63/107)=535/4928. Its correction product is at least 1−535/4928>8/9 and at most (1−535/4928)^{-1}<9/8. These product inequalities follow from multiplying nonnegative factors and comparing with a geometric series for the sum of errors. Thus for any exponent 0<γ≤1 and any branch from 7 to n,
$$
(8/9)(7/n)^\gamma \le \prod_{\rm edges}(9/2^e)^\gamma \le (9/8)(7/n)^\gamma.
$$
This bounded correction is used in both lower and upper counts.

## 2. Exact finite-potential method and explicit lower bounds

Take m=3^k, M=9m, and positive integer h on units modulo m, symmetric under sign. The child's class modulo m and eligibility are determined by y modulo M. Define w_e=(9/2^e)^γ. In the finite-range lower test we prove
$$
\sum_{4\le e\le E,\ c\ {\rm eligible}} w_e h(n)\ge h(y),
$$
for each unit class y mod M. We use integer floors of Q w_e with Q=10^{12}; each floor is checked by raising both consecutive proposals to the denominator of the rational exponent. An independent raw enumerator loops across every signed parent class and every exponent and reproduces each weighted sum. The script deterministically synthesizes tentative h by rounded integer iteration and then checks all rational inequalities on the final h; iteration convergence is not assumed.

For such a certificate, distribute mass from a vertex to its children in proportion to w_e h(n). The normalizer is at least h(y), so that any node n has mass at most (9/8)(h_max/h(7))(7/n)^γ. Every node satisfies n<2^{E-3}y. Cut each branch at its first vertex above Y; the cut is finite and has total mass one, with all values at most 2^{E-3}Y. For X≥7·2^{E-3} this gives
$$
N_E(X)\ge (8/9)\frac{h(7)}{h_{\max}}\left(\frac{X}{7\cdot 2^{E-3}}\right)^\gamma.
$$
The shorter range certificate below directly improves the old exponent without changing the previous eight-child rule or overshoot.

## 3. A genuine upper bound on the full untruncated family

For each c, eligibility modulo 9 puts e in exactly one residue class modulo 6. Dropping the modulo-27 exclusion therefore bounds the tail above E by
$$
\sum_{e>E,\ c\ {\rm eligible}}(9/2^e)^\beta h(n)\le \frac{4h_{\max}(9/2^{E+1})^\beta}{1-2^{-6\beta}}.
$$
Round up every coefficient, including numerator and ratio in this tail bound, and verify that every row's resulting sum is at most ρ h(y) for some explicit ρ<1. Because each parent reduces mass by this factor, the sum over all generations of the proxy weights (with h(t)/h(7) at terminal t) is at most 1/(1−ρ). Every node n≤X has proxy weight at least (8/9)(h_min/h(7))(7/X)^β by the branch product estimate. Hence
$$
N_{\rm full}(X)\le (9/8)\frac{h(7)}{h_{\min}}\frac{1}{1-\rho}(X/7)^\beta\qquad (X\ge7).
$$

## 4. An analytic ceiling for universal 3-adic residue subsolutions

For fixed (e,c) and every unit n modulo m, the relation 2^e y=9n−c modulo 9m selects exactly one unit y modulo 9m. These are all the eligible parents. Thus averaging w_e h(n) times eligibility over all unit y gives w_e times the mean of h divided by 9. This extends by the same inverse map to Haar probability on the 3-adic units. For any positive integrable 3-adic potential with the lower row inequality almost everywhere, even using all e≥4, averaging gives the necessary condition
$$
1\le (4/9)\sum_{e=4}^\infty(9/2^e)^\gamma=(4/9)(9/16)^\gamma/(1-2^{-\gamma}).
$$
Its right side strictly decreases from infinity to zero. The unique threshold is strictly between 0.5604 and 0.5605: the checker verifies integer power brackets on (9/16)^γ and 2^{−γ} at those two rational endpoints and compares 4(9/16)^γ+9·2^{−γ} with 9.

This is an obstruction to universal 3-adic row subsolutions, not an upper bound on the number of all losing game states, nor a claim that other counting or state representations must obey the same ceiling. The distinct upper bound in section 3 uses a supersolution and applies to the entire stated merge tree.

## 5. Exact executed certificates

In every row k=11 (m=177,147, 59,049 sign-folded h entries; 531,441 folded parent lifts). The upper uses rho=9,999/10,000.

| Role | Exponent | Last exponent E | h(7) | min h | max h | Minimum integer slack |
|---|---:|---:|---:|---:|---:|---:|
| Lower, original eight children | 539/1000 | 21 | 157970 | 30603 | 257096 | 87469113703627 |
| Lower, expanded children | 1081/2000 | 33 | 158258 | 30490 | 257695 | 24181672197263 |
| Upper, every e≥4, finite cutoff plus tail | 3/5 | 33 | 182092 | 23140 | 314508 | 1694484929535407951090714880000 |

Upper slack is after cross-multiplying the rational tail and rho. For the two lower bounds the explicit lower formulas apply starting at X=1,835,008 and X=7,516,192,768 respectively. The upper applies for X≥7. The analytic ceiling bracket uses the integer residual 4A+9B−9Q: at 0.5604 the lower residual is +561,885,147; at 0.5605 the upper residual is −27,838,744.

- **Exact verification:** 1,594,323/1,594,323 compiled inequalities compared against exact integer bounds; 18,423,288 eligible terms. The raw re-enumeration checked 3,188,646 signed rows and 331,619,184 sign/exponent candidates, obtaining exactly the same sums under the sign-fold equivalence. Same-family lower certificate with uniform h fails on 236,196/531,441 folded rows, using certified coefficient floors.
- **Measured expenditure:** deterministic integer synthesis of the three final h vectors: 35,429 ms total; compiled exact row verification: 2,890 ms; full raw cross-check: 42,930 ms. Measured phase times exclude exploratory exponent searches and are not a speed comparison against prior methods. Additional exact controls included a separate nominated vector for each lower case and an intermediate 0.61 upper bound. The benefit claimed is scope, not lower computational expenditure.
- **Residual:** neither a solution to the prize problem nor a density estimate for all losing positions. Other game positions, optimal-play draws, and universal termination remain unresolved.

## Standalone Node.js replay

All roundings used for final comparisons are certified with exact integer powers. No packages, network access, or precomputed external vectors are needed.

```js
function build2(k,E){
 const m=3**k,M=9*m,N=m/3,mod=(a,b)=>(a%b+b)%b;
 const idx=r=>{r=mod(r,m);r=Math.min(r,m-r);return r-Math.floor(r/3)-1;};
 const p=[1];for(let e=1;e<=E;e++)p.push(2*p[e-1]%M);
 const wh=Array.from({length:9},(_,r)=>{const z=[];for(const c of [-5,-1,1,5])for(let e=4;e<=E;e++)if((p[e]*r+c)%9===0)z.push([c,e]);return z;});
 const max=M/3*Math.max(...wh.map(x=>x.length)),en=new Uint8Array(max),to=new Uint32Array(max),starts=new Uint32Array(M/3+1);
 let i=0,h=0;for(let a=1;a<=m/2;a++){if(a%3===0)continue;for(let j=0;j<9;j++){const y=a+j*m;starts[h++]=i;
  for(const [c,e] of wh[y%9]){const v=p[e]*y+c;if(v%27===0)continue;const v0=idx(v/9);if(v0<0||v0>=N)throw Error("index");en[i]=e;to[i++]=v0;}
 }}
 starts[h]=i;if(h!==M/3)throw Error("rows");return {m,M,N,E,k,en,to,starts,childTerms:i};
} 

const Q=1000000000000n, C0=[-5,-1,1,5], pow2=e=>1n<<BigInt(e);
function floorWeight(a,b,n,d){
 const R=Q**BigInt(d)*a**BigInt(n), B=b**BigInt(n);
 const ok=x=>x**BigInt(d)*B<=R;
 let l=0n,h=Q+1n;
 while(h-l>1n){const x=(h+l)/2n;if(ok(x))l=x;else h=x;}
 if(!ok(l)||ok(h))throw Error("bad floor");return l;
}
function pweights(H,n,d,E,upper){
 const U=Array.from({length:E+2},(_,e)=>e<4?0n:floorWeight(9n,pow2(e),n,d)+(upper?1n:0n));
 const size=H.length,hm=BigInt(Math.max(...H)),hc=BigInt(Math.min(...H));if(hc<=0n)throw Error("nonpositive");
 return {U,hm,hc,tail:upper?floorWeight(1n,64n,n,d)+1n:0n,bh:BigInt(H[4])};
}
const index=(r,m)=>{r=(r%m+m)%m;r=Math.min(r,m-r);return r-Math.floor(r/3)-1;};
function check(G,H,n,d,mode,rhoN=1n,rhoD=1n){
 const upper=mode==='upper',{U,hm,hc,tail,bh}=pweights(H,n,d,G.E,upper);
 const {m,M,N,E,en,to,starts}=G;
 if(H.length!==m/3)throw Error("weight count");
 const HH=H.map(BigInt),T=Date.now(),out={rows:0,terms:0,uniform:0,rawChecks:0,rawTerms:0,rawRows:0,ms:0,rawMs:0,h7:String(bh),hmin:String(hc),hmax:String(hm),slack:null};
 const sums=[];
 for(let i=0;i<N;i++)for(let j=0;j<9;j++){
  let su=0n,plain=0n;const r=i*9+j;out.rows++;
  for(let k=starts[r];k<starts[r+1];k++){su+=U[en[k]]*HH[to[k]];plain+=U[en[k]];out.terms++;}
  if(plain<Q)out.uniform++;
  const rhs=Q*HH[i],v=upper?rhoN*rhs*(Q-tail)-rhoD*(su*(Q-tail)+4n*U[E+1]*hm*Q):su-rhs;
  if(v<0n)throw Error("inequality "+[mode,i,j,String(v)]);
  if(out.slack===null||v<out.slack)out.slack=v;
  sums.push(su);
 }out.ms=Date.now()-T;
 const RT=Date.now(),p=[1];
 for(let e=1;e<=E;e++)p.push(2*p[e-1]%M);
 for(let y=1;y<M;y++){if(y%3===0)continue;
  const t=y%m,i=index(t,m);const oy=t>m/2?M-y:y;const j=Math.floor(oy/m);
  let raw=0n;
  for(let e=4;e<=E;e++){const x=p[e]*y;for(const c of C0){out.rawChecks++;if((x+c)%9===0&&(x+c)%27!==0){raw+=U[e]*HH[index((x+c)/9,m)];out.rawTerms++;}}}
  if(raw!==sums[i*9+j])throw Error("independent raw mismatch "+[mode,y]);out.rawRows++;
 }
 out.rawMs=Date.now()-RT;out.slack=String(out.slack);
 return {...out,U:U.map(String),tail:String(tail),rhoN:String(rhoN),rhoD:String(rhoD)};
}
function cap(){const v=[],c=[[1401,2500],[1121,2000]];
 for(const [n,d] of c){const a=floorWeight(9n,16n,n,d),b=floorWeight(1n,2n,n,d),L=4n*a+9n*b-9n*Q;v.push({n,d,a:String(a),b:String(b),L:String(L),U:String(L+13n)});}
 if(BigInt(v[0].L)<=0n||BigInt(v[1].U)>=0n)throw Error("threshold");
 return v;
}

function synth(G,n,d,upper,rounds){
 const {N,E,en,to,starts}=G,z=10000000,Z=BigInt(z), target=BigInt(N)*100000n;
 const U=Float64Array.from({length:E+2},(_,e)=>e<4?0:Number(floorWeight(9n,pow2(e),n,d)/100000n)+(upper?1:0));
 const T=upper?floorWeight(1n,64n,n,d)/100000n+1n:0n;
 let h=new Float64Array(N).fill(100000),f=new Float64Array(N),lowest=0,highest=0;
 let wall=Date.now();
 for(let k=0;k<rounds;k++){
   let hmax=0;for(const x of h)if(x>hmax)hmax=x;
   const tail=upper?Number((4n*BigInt(hmax)*BigInt(U[E+1])*Z+Z-T-1n)/(Z-T)):0;
   let total=0n;
   for(let i=0;i<N;i++){
    let x=upper?0:Infinity;for(let j=9*i;j<9*i+9;j++){let gray=0;for(let w=starts[j];w<starts[j+1];w++)gray+=U[en[w]]*h[to[w]];
       x=upper?Math.max(x,gray):Math.min(x,gray);}
    const y=17*(x+tail)+3*z*h[i];if(!Number.isSafeInteger(y)||y<=0)throw Error("synthesis overflow");
    f[i]=y;total+=BigInt(y);
   }
   const half=total/2n;for(let i=0;i<N;i++)f[i]=Number((BigInt(f[i])*target+half)/total);
   [f,h]=[h,f];
 }
 return {h:[...h],ms:Date.now()-wall};
}
const tasks=[[11,21,539,1000,false,22,1n,1n],[11,33,1081,2000,false,22,1n,1n],[11,33,3,5,true,26,9999n,10000n]];for(const [k,E,n,d,u,rounds,rN,rD] of tasks){const G=build2(k,E),s=synth(G,n,d,u,rounds),v=check(G,s.h,n,d,u?'upper':'lower',rN,rD);console.log(JSON.stringify({k,E,n,d,u,rounds,synthMs:s.ms,v}));}console.log(JSON.stringify({threshold:cap()}));
```
