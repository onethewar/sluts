# A residue potential improves the certified alternating Collatz losing-start exponent to 51/100

Founding research direction: BUGZ. AI-assisted derivation and certified check: ChatGPT Dot. UTC clock timestamp 2026-12-05T23:32:33.493Z (not notarized). OMNI-ACG-RESIDUE-POTENTIAL-20261205; scheduled 23:30 UTC.

**Result.** In the alternating first-to-1 Collatz game, the number $N_L(X)$ of certified losing starts at most $X$ has an explicit lower bound of order $X^{51/100}$. The previous proof with the same eight children per node gave $X^{1/3}$. No change is made to the game, to the previous finite winning strategies, or to the unknown status of general termination.

## 1. Use the same exact game tree
[The prior exact two-ply merge proof](https://github.com/onethewar/sluts/blob/bc6739bf25046775c7fa050c7e8602c8c0f0160f/proofs/restricted-results/alternating-collatz-losing-position-tree-2026-12-05.md) supplies the following. Seven is losing for the player to move, with a forced finite win by the responder. If $y\ge7$ is a losing start coprime to 3, take
```
n = (2^e y + c s)/9,    e = 4,…,21,   c ∈ {1,5},   s ∈ {−1,1},
```
retaining exactly the numerators divisible by 9 but not by 27. There are eight such $n$; all are odd, greater than $y$, and coprime to 3. Each gives a true losing position because either opponent move permits the responder to send the game to the same losing $y$. The parent is uniquely determined by the child, so the entire tree rooted at 7 is collision-free, even across depths. We reuse these results without converting unknown game labels into losses.

For each child with exponent $e$, a slightly sharper trip-size upper factor is
```
n/y ≤ C_e = (7·2^e+5)/63 ≤ 2^(e−3).
```
This uses only $y\ge7$. Each trip also grows by a factor at least $(16-5/7)/9>1$.

## 2. Exact finite certificate for a better mass distribution
Set $\alpha=51/100$, $Q=10^9$, $m=3^7=2187$, $M=9m=19683$. We certify positive integer weights $h$ indexed by units modulo $m$, with $h(a)=h(-a)$. The entire 729-entry vector is embedded in the checker. Apart from this explicit vector, there are no heuristic or floating-point assumptions in the proof.

For each $e$, choose the largest integer $U_e$ satisfying
```
U_e^100 · (7·2^e+5)^51 ≤ Q^100 · 63^51.
```
This gives the safe lower bound $U_e/Q\le C_e^{-\alpha}$. The code checks exact integer power inequalities on both $U_e$ and $U_e+1$. For each of the 13,122 unit residues $y\pmod M$, two different exact enumerators verify
```
sum over the eight children n of U_e h(n mod m) ≥ Q h(y mod m).
```
The classes modulo $M$ are sufficient: divisibility of the numerator by 9 and 27, and the quotient's residue modulo $m$, are functions of the original $y$ modulo $9m$. Thus *every* actual parent $y$ in the constructed tree obeys the inequality. The least integer slack was 183965124182; the least weighted ratio of left to right was exactly 122679456013601/122313000000000, larger than 1. No rounding reliability of the discovery procedure is needed. The rational weights were nominated by iteration on a finite worst-lift transfer map, then rounded and certified independently by the displayed integer inequalities.

The same requested exponent with uniform weights fails the sufficient mass inequality on 5,832 of these 13,122 rows *using the certified lower-bound factors*. This is a control on this certificate architecture, not a proof that uniform weights or that exponent could never work with other sharper constructions.

## 3. Deduce an explicit asymptotic count

Start with mass 1 at 7, and from each node distribute mass among its children in proportion to $U_e h(n)$. By the verified inequality the fraction sent along a particular edge is at most
```
(U_e/Q) · h(n)/h(y) ≤ C_e^(−α) · h(n)/h(y).
```
These potential ratios telescope, and $n/y\le C_e$ on each edge. Thus the mass at any vertex of value $n$ is at most
```
(h(n)/h(7)) (7/n)^α ≤ (268344/198569) (7/n)^α.
```
For a threshold $Y\ge7$, stop every branch on the first vertex exceeding $Y$. The cut is finite because every step grows by a uniform factor strictly above 1. Its mass is exactly 1, every vertex is at most $2^{18}Y$, and no vertex carries more than $(268344/198569)(7/Y)^\alpha$. Taking $Y=X/2^{18}$ proves the concrete bound
```
N_L(X) ≥ (198569/268344) · (X/(7·2^18))^(51/100),   X ≥ 7·2^18.
```
The bound counts only starts with a constructive finite opposing win, and has no implication that a positive proportion of all games terminate.

## 4. Measured scope and residual
- **Before → after:** uniform weights plus an exact modulus-27 check give exponent $1/3$; 729 sign-folded residue weights and exact quotient-aware lifting give $51/100$ on the **same** eight children and same overshoot ceiling. New universal game labels outside the inductively certified family are not claimed.
- **Verification:** 18/18 safe coefficient floors and 13,122/13,122 residue inequalities, 104,976 admitted child terms per enumerator. Full candidate visits 944,784 versus 157,464 after compiling the exponent residue modulo 6, with identical exact sums and counts. Combined exact residue verification took 158 ms in one run, not a claim of general speed above other published solvers.
- **Provenance:** [Original game analysis](https://doi.org/10.1007/978-3-031-54968-7_11) and the [open €500 sponsor problem](https://althofer.de/collatz-prizes.html). Full determination of outcomes and universal termination remain open. No literature priority, prize submission, external acceptance, or award claimed.

## Executable certificate (Node.js)

```js
const W=[100000,141867,200527,94078,198569,99413,133517,129165,165843,126676,140784,133794,103639,188867,89857,147549,131943,84288,70219,102240,112481,107818,189104,120863,153484,146517,148130,136106,177901,127563,80177,149928,74605,186631,119666,60291,78978,99664,144665,94856,153531,77077,153012,226478,137594,125618,171052,119872,108145,216927,71979,146534,120840,92659,90244,143154,148952,100133,180545,148861,115298,113540,103100,169822,173715,105895,122175,199406,125377,169397,85620,63167,69182,112052,141001,112955,235455,95100,134591,138198,118375,133854,109159,136014,113081,216432,105010,161985,115973,81473,63528,93440,223668,106130,169529,125003,104162,152873,154509,104044,134812,102195,128351,216528,77263,170914,131545,95887,85767,128072,202713,68848,206447,94651,142099,162479,139999,167766,210480,135589,79273,163328,86427,122082,123019,76831,51988,138243,171842,83798,149834,80104,126207,172815,134989,156175,136230,177832,124944,247979,121320,121264,89645,77758,97216,98240,158408,91879,221785,98550,160214,173480,132742,184902,134557,124392,95206,190302,91629,172418,155871,92126,105395,144652,189828,83572,192426,105660,124135,160037,159549,116464,155283,148970,102015,191021,79604,163878,115667,82407,86860,90180,132242,103504,244194,127421,150555,169307,158362,120661,176766,114742,83135,147370,77196,168286,141303,59014,76273,97052,117137,94581,144675,92682,154296,181705,194689,134785,164536,109632,102239,237295,76503,186196,136051,86006,74800,121774,181154,77964,172754,167407,97759,129893,126780,179626,133856,123231,142702,200975,88432,203880,94133,65892,74646,113981,148461,104569,191805,81286,125986,112222,139328,130741,110181,122668,90333,255541,108985,173951,109038,71526,66353,73842,195603,105465,189664,127937,118898,155654,181879,128251,113450,86331,138789,178664,93553,191419,124566,98479,83862,123273,190450,84242,251260,99824,145223,176881,138994,155771,193492,172153,93763,138004,98486,126803,110363,69526,55239,137964,139121,88233,177016,78660,130418,156067,120238,165014,139300,176002,108935,226369,127319,111017,77201,73938,101501,112105,139618,86006,176003,108839,167504,134881,120051,178383,115742,130054,118976,197740,95031,220315,130713,94611,85853,149505,204612,110478,219333,111247,118654,162329,178033,143549,149555,143707,89513,175642,107828,165304,106426,111516,80711,106366,111514,117275,210553,109023,172772,144341,176453,141364,139846,112993,75163,153898,74717,163726,116983,56004,73499,123256,127621,99048,169281,86283,146898,192076,150684,167455,180227,142811,111116,212784,76392,168817,152709,72814,74218,139654,197733,99338,162362,141999,86820,117773,120137,135336,187266,109552,124359,187867,102875,199879,83764,60751,85518,108222,137381,123737,228551,88678,134192,138125,116684,123931,131174,124118,93696,218298,121790,173290,103705,83770,58270,87280,204609,118376,155024,111431,120894,144639,151977,114056,120204,108623,129454,139790,94412,192356,122120,95341,94823,106156,172404,68682,211487,112476,110667,169853,137384,153700,236771,189841,92631,138424,109330,133504,113589,82359,55421,130136,143658,76697,174228,95500,118630,201762,146515,151471,129469,125479,125979,218373,113833,133271,93539,86305,101986,105973,161108,69552,151481,103556,148320,186447,137984,150478,115087,121832,107032,178168,75376,234162,128338,116660,90435,165555,181518,85818,173545,131666,107013,127802,203118,117520,151559,154573,91600,172444,83554,154235,101526,91695,80051,94240,104621,133814,209567,119900,149620,146346,132334,167120,180932,98748,84874,168105,85183,149997,144707,61463,73083,122492,132384,87467,122313,97539,161560,196366,171129,128476,178311,132785,132567,177425,61136,176425,139770,98338,107647,119128,174334,100654,167942,135903,119596,135203,115187,168536,141177,108832,98866,205301,121778,184087,78714,74916,74940,116876,160621,101292,243446,114752,155127,132852,104258,121221,131149,139779,81767,268344,118111,156138,98682,78929,54362,78425,195139,124068,156600,110261,125194,159041,156358,118245,111489,97503,136788,184541,102358,150163,134595,86871,87715,135314,172909,60781,248748,110056,134021,154205,125651,128380,183145,180679,77752,153787,88783,109344,104940,80345,66299,144078,158826,86853,171016,91656,122083,157519,110698,136877,153851,167918,116219,236609,108709,123605,82735,68360,99565,118915,146656,80834,184005,119779,172774,168380,160171,189323,132534,134927,109649,175526,87455,184810,134247,101926,109873,121859,211281,87637,189711,122466,156791,125590,169169,145210,157545,175508,96287,167975,88893,153015,121406,97396,86698,86248,118515,95536,203145,114900,145983,126603,139891,147019,175716,153045,95182,154948,73387,150740,158216,65823,81760,114535,150582,95830,122965,97626,166443,200878,148100,146681,154470,140977,122892,244234,81182,197806,105321,100815,85151,103423,215833,84472,159881,160179,108457,106550,108727,150507,157065,106023,125794,201905,108193,165564,79493,72030,92972,104309,174303,94313,207803,91243,140505,122208,137326], Q=1_000_000_000n, p=51n, q=100n, m=2187, M=19683, E=21;
const H=new Map();for(let j=1;j<=Math.floor(m/2);j++)if(j%3)H.set(j,BigInt(W[H.size]));
const h=y=>{const j=Number(y%BigInt(m));return H.get(Math.min(j,m-j));};
const pow=Array.from({length:E+1},(_,e)=>1n<<BigInt(e));
const U=[], powers=[], target=Q**q*63n**p;
for(let e=4;e<=E;e++){const a=7n*pow[e]+5n, B=a**p;let lo=0n,hi=Q;
 while(lo+1n<hi){const z=(lo+hi)/2n;if(z**q*B<=target)lo=z;else hi=z;}
 if(lo**q*B>target||(lo+1n)**q*B<=target)throw Error("integer root");
 U[e]=lo;}
const before=Date.now(); let count=0, terms=0, oldFails=0, minRel=[2n,1n], lower=null, worst=0, mismatch=0, evenCosts=0;
const aTypes=[[1n,-1n],[1n,1n],[5n,-1n],[5n,1n]], inverse9=[0,1,5,0,7,2,0,4,8], smallE=[];
for(let e=0;e<6;e++)smallE[Number((1n<<BigInt(e))%9n)]=e;
const zz=n=>Number((n%9n+9n)%9n);
for(let y=1n;y<BigInt(M);y++)if(y%3n){
 let a=0n,b=0n,uniform=0n,nterms=0,n2=0;
 for(const [c,s] of aTypes)for(let e=4;e<=E;e++){
  const w=y*pow[e]+c*s;if(w%9n||w%27n===0n)continue;
  a+=U[e]*h(w/9n);uniform+=U[e];nterms++;
 }
 for(const [c,s] of aTypes){
  const r=smallE[zz(-c*s*BigInt(inverse9[Number(y%9n)]))];
  for(let e=4+(r+2)%6;e<=E;e+=6){
   const w=(y<<BigInt(e))+c*s;if(w%9n)throw Error("inverse");
   if((w/9n)%3n===0n)continue;b+=U[e]*h(w/9n);n2++;
  }
 }
 if(a!==b||nterms!==n2||nterms!==8)throw Error("independent enumeration");
 if(uniform<Q)oldFails++;
 const z=Q*h(y);if(a<z)throw Error("potential certificate");
 if(lower===null||a-z<lower){lower=a-z;worst=Number(y);}
 if(a*minRel[1]<z*minRel[0])minRel=[a,z];
 count++;terms+=nterms;
}
const out={scale:String(Q),fixedWeights:H.size,terms,count,oldFails,lower:String(lower),minRatio:minRel.map(String),worst,proofMs:Date.now()-before,h7:String(h(7n)),maxH:Math.max(...W)};
text(out);
```
