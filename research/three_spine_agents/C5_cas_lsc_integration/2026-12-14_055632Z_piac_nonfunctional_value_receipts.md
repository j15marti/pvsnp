# C5: PIAC nonfunctional value receipts for the actual sampled high and a local high alternative
UTC run identifier 2026-12-14 05:56:32. P versus NP OPEN. Unconditional scoped compiler implication; no source protocol or compact receipt acquisition asserted. No priority claim.

## Intake and target
Read current AGENTS.md, targeted README, relevant unconditional.txt entries and corrections and tail through U2408; original U2184, U2260, U2268, U2271 (relevant theorem portions), U2402, U2406, U2407, coordination, pnp U1063, and full library PIAC note libfile_f2dc972e8d588191b8bdcb1d757ba404. U2275/U2276 and U2401/03–05/08 reviewed in index; not all independently recertified. U2406 needs one common circuit for selecting a shift, causal strategy, and injection into accepting leaves. U2407 needs functional prefix receipts. Replace these by a nonfunctional relation certifying LOWER BOUNDS on actual sampled continuation values. This gives a low admission for literal U2402 H+ and independently a different exact high with a same-high low. No substitution of matrices in a frozen-tail argument.

## 1. Model
Keep exact U2184 Q1(m), M=m^(A+o(1)), binary m, indexed actual source bit decoder, fixed A>1, 0<delta<beta<1, actual code enumeration. Assume a fixed uniform ordinary source-correct public-coin NO gap protocol as in U2402, with fixed r random rounds, full physical leaf/path bound N=M^(h+o(1)), forward sample counts B_i from the original adversarial covers, independent list tape of R=sum B_i*l_i=M^(rho+o(1)) bits, L=product B_i polynomial in M and threshold b=ceil(L/2). T=soft-O(N L+R+1)=M^(nu+o(1)). All physical input ports, code, challenge widths, setup, cap computations, routing, buffers and actual source reads paid. No free optimized value oracle. H+ has root g of d=ceil(log2(R+1)) R-bit generators, universal u of R bits, final choice t (d-bit coefficients) and complete causal sampled strategy. Actual list a=u XOR sum t_i*g_i. Its matrix W tests threshold on that list. U2402 proves soundness on every TRUE and completeness on required FALSEs using forward-sampling concentration and shift cover, not arbitrary favorable lists. Original H+ f=nu,kappa=alpha=rho. This result uses the independent-list version.

Fix m,g,u,t. Represent the actual finite sampled causal game as a rooted tree of full legal histories, with:
- MAX nodes (prior complete history, choose one actual next prover word); successor has that word appended. The child may not inspect future random challenges.
- SUM nodes (same prior history, nonempty interval of positions in the next sample list). Split a nonsingleton interval into its two adjacent nonempty halves. Singleton interval appends that selected position and advances. No new prover choice before the singleton random position is determined.
- Route nodes with a unique child.
- Terminal node immediately before the final prover word, value 1 iff an actual legal last reply makes the original leaf verifier accept, 0 otherwise.
There is no need to enumerate this tree. Node IDs contain full previous prover words, sampled positions, phase and interval endpoints; all actual random values recovered from g,u,t and positions. Mandatory parsing rejects illegal records. Identical seeds may be position-labelled as in U2402, whose optimum is unchanged by duplicate labels (identical subgames have equal maxima); no unrestricted per-leaf earlier response.
Integer value V(n) counts the maximum number of accepting descendant sample paths: max at MAX, sum at binary SUM, equality at routes, 0/1 at terminal. Prover choices do not multiply leaf count. Each node has a uniform computable cap on remaining sample paths (at most L); counts use O(log L) bits. Finite descending rank given by remaining rounds, phase and interval depth. Root value is L times actual optimum on that list. This is classical stochastic SAT max/average semantics in integer counts, not a new game-value theory (Littman–Majercik–Pitassi, Section 1.2.1, primary PDF p3 image verified https://static.aminer.org/pdf/PDF/001/301/452/stochastic_boolean_satisfiability.pdf).

## 2. Local value-receipt theorem (unconditional implication)
One physical common ordinary nondeterministic Boolean circuit C, chosen before u, represents a relation S(u,t,n,s) iff exists xi C(u,t,n,s,xi)=1, with actual serialized size <=M^(d_c+o(1)). Include complete record and witness ports in d_c. Only legal positive integer scores s<=cap(n) count; score zero is always implicitly supported and needs no receipt. No functionality or totality demand, no output of a chosen policy or accepting-leaf injection. For every u require:
ROOT: there exist legal t, s>=b, and receipt xi for root.
CLOSURE: for every t and every genuine supported positive score at a legal node n, there exist:
 MAX: one legal next message and a supported child score >=s;
 SUM: one supported score per actual binary child, sum >=s;
 ROUTE: a supported successor score >=s;
 TERMINAL: a genuine accepting last reply (positive score here is necessarily 1).
All positive child scores require actual C witnesses, zero implicit. The same C and t are used throughout each local check. Legal optional out-of-range challenges can pass only after mandatory validation. No free existential choice after the low universal block: each local existential test is compiled to an explicit ordinary SAT query or paid equivalent exact direct test.

Soundness even for malicious C: induct on the finite descending tree rank. Every supported score <=V(n), since each local closure supplies the indicated lower bound on actual children; terminal checked on authentic source. Sum children share the exact same preceding history and represent disjoint random positions, so their existential continuations can be combined causally. MAX chooses one word before all subsequent sample choices. Multiple supported scores and multiple possible receipts are harmless: every one is sound. Thus ROOT implies V(root)>=b for some t for each u. This is the ACTUAL frozen H+ tail. Conversely if that tail wins, an unrestricted finite C can represent all true score lower bounds for every u,t,node (even for losing t). Finite truth tables suffice, not a compact bound. Exact lower-bound relations obey closure by finite maximization and additive decomposition. Hence unrestricted common certificates exist iff the actual frozen tail wins; capped acquisition not established.

The earlier-message dependencies matter. If one moves a MAX below a SUM, the game 'guess one future uniform bit' changes from value 1/2 to 1. The TRUE selector (selected U2184 low code always accepts) permits a uniform sound partial NO protocol restricted to that slice in which Merlin guesses two future bits; actual optimum 1/4, illegal per-leaf guess gives 1. Our full history and node phases forbid this. Dropping either sum child can falsely prove a root threshold from one accepted leaf; dropping terminal check permits invented positive labels. These controls do not rule out other semantic algorithms.

## 3. Literal same-H+ low and new high
Low for original H+: exists C forall(u,tag,t,node,s,xi) with deterministic exact matrix. Mandatory parse source/complement code and caps; ROOT tag decides the one explicit existential root receipt query; CLOSURE tag passes if legal record is not actually supported by supplied xi, otherwise evaluates the corresponding exact local existential query. Every real record and genuine receipt witness selectable. For MAX/SUM/ROUTE, form a constant number of copies of actual C with child record fields wired, plus exact physical word and count comparisons. Prior history and u,t fixed, new MAX message bits unknown. No source oracle gates. Generate all selected-list context with paid soft-O(R+1) work, full actual leaf/source access separately charged. Let j bound the full explicit local root/internal query encoding exponent (j<=d_c+o(1) with quasilinear literal copying, record ports already in d_c). Let ell bound the actual terminal existential check by a fixed ordinary exact deterministic algorithm; e.g. ell=p*j_term for a fully explicit terminal SAT query, or a direct paid enumeration if final word is logarithmic and the actual resulting total work fits ell. If final word length is constant, ell<=h. Do not infer small ell from collapse. Fixed ordinary SAT bit-time exponent p>=1 precedes any scale choice. One low branch pays only a constant number of selected local queries, never the full game, and
 q=max(d_c,rho,h,p*j,ell).
On low scale e=max(delta,A*q). Same branch workspace at most soft-O(time), cumulative mutable-bit footprint at most (T_branch+1)(S_branch+1) under that definition, not circuit moves. H+ itself retains f=nu and first tape rho; cannot insert the following smaller clock into H+.

New fixed high H_val (separate code and progression): first existential tape (g,C), universal tag and record as above, last existential tape supplies the corresponding root/internal/terminal receipts instead of running SAT. Deterministic matrix:
  mandatory_validate(m,g,C,actual caps)
  if ROOT: validate t, s>=b and C(root,s,xi)
  if CLOSURE:
     validate selected u,t,node and score format
     if illegal optional record or C(record,xi)==0: pass
     else if MAX: validate one actual next word and child score receipt
     else if SUM: validate both actual child scores/receipts and their sum
     else if ROUTE: validate successor score receipt
     else if TERMINAL: evaluate original leaf verifier with actual last reply
All branches totalized with reject on mandatory cap failure. Root and closure challenges include the same actual universal u; no need for per-u C. Last existential witnesses can be inconsistent across unrelated local queries; induction proves genuine optimal lower bounds. No sampling in this final verifier. If H_val accepts, literal H+ accepts, so H_val sound on every genuine TRUE. Coverage on required FALSE iff some winning g has a common capped C. Conversely with unrestricted C exactly H+. With full node/receipt widths included in d_c and terminal path bound h,
 f_val=max(d_c,rho,h), kappa_val=max(d_c,rho), alpha_val=max(d_c,rho)
up to subpowers. The exact SAME H_val low has empty extra certificate: freeze (g,C), actual universal tag/record; reproduce mandatory tests and evaluate its actual existential receipt/terminal predicate with the preceding paid local queries. Its q is the same max above, no alteration of the high matrix. Thus U2260 applies to this new pair if Af_val<beta, A*kappa_val<delta, q<1. This is a direct route into high acquisition on the actual source, not only a local special-case theorem. The C acquisition is still a new premise. Example of purely hypothetical budgets: h=.70, rho=.14, d_c=.15, j=.15, ell=.70, p=5; three sample-count exponents .12 each imply nu=1.06, so old H+ fails the high clock. New f=.70,kappa=alpha=.15,q=.75, A=1.21,beta=.98,delta=.61 yields Af=.847, A*kappa=.1815, e=.9075. No actual protocol or bank with this profile is proved. The maximum path cost can dominate its physical transcript width, which is counted in d_c, so the example is a budget illustration only.

Comparison: U2406 deterministic policy+injection can avoid p entirely, but requires functional response and injection circuits. The lower-bound relation here permits multiple receipts and no injection or policy output; it pays p on local explicit queries. U2407 pathwise functional receipts have uniqueness tests; removing those tests there is unsound, whereas retaining exact MAX-before-SUM closure here proves soundness without uniqueness. U2408's literal sample-support floor remains valid; this construction does not shrink the sample list support or assert that bad sparse sampling is good. It avoids enumerating all sampled leaves on a high checking branch by universally authenticating a relation; compact relation acquisition is the necessary cost.

## 4. Marked contradiction attempt
Assume P=NP. Fix actual ordinary exact SAT/QBF2 and any needed fixed-PH implementations, with their actual time exponents p and circuit exponent a on full explicit encodings, before choosing fractional scales. First attempt to acquire C by compiling the language 'sampled subtree optimum >= s' for actual history, shift and challenge. On an explicit polynomial sampled subtree, existential causal strategy witnesses and integer threshold check put it in NP at that explicit scale. A fixed SAT circuit of exponent a can recognize exact scores if the complete physical subtree SAT template length J and the query-generation circuit size G are charged. One capped padded template covering all node types gives deterministic C of size soft-O(G+J^a) if those bounds are actually proved; no exact #SAT needed. But the root template may have full size M^nu, and mere P=NP gives no subunit J or G. Replacing that root with an assumed small threshold query simply assumes the needed acquisition. The exact baseline QBF2 decider on full source likewise costs at least M in the explicit generation implementation. Therefore neither the source gap protocol nor its compact value-receipt relation follows from this argument. End marked contradiction.

The separate nonuniform canonical PIAC implication a E(k)<k remains valid under its hypotheses and does not give a uniform protocol for Q1. No source-identity or scaling bridge from that different hard family has been proved. The next smallest target on this route is a uniform source-correct gap protocol for Q1 and a compact ONE common lower-bound relation on the true sampled games, including ROOT, under the fixed p and physical caps. In particular seek an independently authenticated small sufficient root threshold relation; cheap suffix queries alone do not establish it.

## 5. Executed finite audit
Enumerated all Boolean leaf assignments and all positive-score support subsets for both 7-node binary game types SUM(MAX,MAX) and MAX(SUM,SUM), score 0 implicit. 20,480 cases; zero false accepting closed relations and zero failures of the exact lower-bound relation; 654 losing cases pass the weakened checker deleting SUM requirements; 116 winning valid cases have multiple supported scores at some node. Reproduction (JavaScript):
```js
let cases=0,falseAccept=0,exactFailures=0,losingWithoutSum=0,multiSupportedWin=0;
for(const kind of ["summax","maxsum"]){
 let cap=kind==="summax"?[2,1,1,1,1,1,1]:[2,2,2,1,1,1,1];
 let sumNode=i=>kind==="summax"?i===0:i===1||i===2;
 let bits=cap.reduce((a,b)=>a+b,0);
 for(let a=0;a<16;a++){
  let vals=Array(7).fill(0);for(let i=3;i<7;i++)vals[i]=(a>>(i-3))&1;
  for(let i=2;i>=0;i--)vals[i]=sumNode(i)?vals[2*i+1]+vals[2*i+2]:Math.max(vals[2*i+1],vals[2*i+2]);
  for(let mask=0;mask<(1<<bits);mask++){
   let S=[],off=0;for(let i=0;i<7;i++){let s=[0];for(let v=1;v<=cap[i];v++)if((mask>>(off+v-1))&1)s.push(v);off+=cap[i];S.push(s)}
   let root=S[0].includes(2),valid=true,weak=true;
   for(let i=0;i<7;i++)for(let v of S[i])if(v){
    let good=i>=3?v<=vals[i]:sumNode(i)?S[2*i+1].some(x=>S[2*i+2].some(y=>x+y>=v)):Math.max(...S[2*i+1],...S[2*i+2])>=v;
    if(!good)valid=false;if(!good&&!(i<3&&sumNode(i)))weak=false;
   }
   if(root&&valid&&vals[0]<2)falseAccept++;
   if(root&&weak&&vals[0]<2)losingWithoutSum++;
   if(root&&valid&&S.some(s=>s.length>=3))multiSupportedWin++;
   if(S.every((s,i)=>s.length===vals[i]+1&&s.every((x,j)=>x===j))&&(!valid||root!==(vals[0]>=2)))exactFailures++;
   cases++;
  }
 }
}
console.log({cases,falseAccept,exactFailures,losingWithoutSum,multiSupportedWin});
```
Finite mathematical checks, not native compiler benchmark or verification of asymptotic acquisition.

## 6. Sources and barriers
U2184 https://github.com/j15marti/pvsnp/blob/4da02adfb15609a84ec58ee2a564627ad5416fb3/research/three_spine_agents/A1_cas_microscopic_decomposition/2026-12-13_150154Z_fixed_descriptor_diagnostic_families.md
U2260 https://github.com/j15marti/pvsnp/blob/2d991db3ba7af6a497964e908003bd67b7dba265/research/three_spine_agents/A1_cas_microscopic_decomposition/2026-12-13_200444Z_self_induced_frozen_tail_portfolio.md
U2268 https://github.com/j15marti/pvsnp/commit/a45028e338330f343c71024f991490550969664c
U2271 https://github.com/j15marti/pvsnp/commit/e611977e7d66d6b00850c40f9a75e8abcbef26fd
U2402 https://github.com/j15marti/pvsnp/commit/70dc780afb5add988594617498fff2584f7aa405
U2406 https://github.com/j15marti/pvsnp/commit/57c521357ec53b801d37a04f995db7512a42019f
U2407 https://github.com/j15marti/pvsnp/commit/3b68a4a8a2346e9d96c5b279047d74326e5ba8cc
U2408 https://github.com/j15marti/pvsnp/commit/7825472a60286dc34fd3bf2b693ca97516476e79
pnp U1063 https://github.com/j15marti/pnp/blob/1e0c15a2c4c360dfa27c2c3e66a19bfe46e0486d/research/agents/lspv-3/2026-10-04_1635_LSPV-3_MULTICHANNEL1.tex (explicit channel accounting only).
Shared PIAC https://chatgpt.com/library?file_id=libfile_f2dc972e8d588191b8bdcb1d757ba404&account_id=personal
Babai–Moran Arthur-Merlin Games 1988 DOI 10.1016/0022-0002(88)90028-1 (bibliographic record verified).
Finite game induction and local SAT compilation preserve semantics in matched relativized models with appropriate oracle costs; no demonstrated relativization or algebrization bypass. No natural property useful against unrestricted circuits derived. No deterministic FLMV/Williams exclusion inferred from alternating bounds. No ETH/SETH, free oracle, cryptographic hardness or exact counting assumption. No unrestricted lower bound or separation. Independent full-chain review required; both original acquisition edges remain open.
