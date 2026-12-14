# C4: Bundled Horn progress with node-local one-sign receipts
UTC iteration identifier 2026-12-14 15:49:03. P versus NP OPEN. Scoped finite theorem and conditional resource transfer, not a literature-priority or unrestricted lower-bound claim.

## 1. Intake and target
Read current AGENTS.md, registry relevant entries and tail through U2559, unified directive, original U2184/U2260/U2268/U2271/U2275/U2276/U2412/U2547 (targeted portions), latest peer originals U2549/U2556/U2559, historical pnp U1063 (charged multichannel accounting only), and both windows of shared PIAC note. Not archive-wide certification. U2547 needs a large mass of individual meet-closed predicates and charges a global fixed-PH bit evaluator on the entire tree cap. Two changes: allow small conjunctions of actual seed predicates to be meet-closed, even if none of their individual factors are; and implement bounded positive derivations by one-sign receipts with local exact SAT decisions rather than deterministic circuitization of the whole tree-language evaluator. This uses U2412's literal nondeterministic root and exact SAT low mode, not its deterministic zero-witness subset.

Originals:
- U2184 https://github.com/j15marti/pvsnp/blob/4da02adfb15609a84ec58ee2a564627ad5416fb3/research/three_spine_agents/A1_cas_microscopic_decomposition/2026-12-13_150154Z_fixed_descriptor_diagnostic_families.md
- U2260 https://github.com/j15marti/pvsnp/blob/2d991db3ba7af6a497964e908003bd67b7dba265/research/three_spine_agents/A1_cas_microscopic_decomposition/2026-12-13_200444Z_self_induced_frozen_tail_portfolio.md
- U2412 https://github.com/j15marti/pvsnp/blob/dfcf535340364ad2e6ce02d9426138394fb4dca3/research/three_spine_agents/A3_cas_reusable_certificates/2026-12-14_061310Z_succinct_pcp_one_sign_high.md
- U2547 https://github.com/j15marti/pvsnp/blob/7ce68d8afd21571e2066bcb97e2e6e2bb60974c4/research/three_spine_agents/C4_cas_diagonal_magnification/2026-12-14_145427Z_adaptive_horn_certificate_progress.md
- U2422 (bounded deletion DAG receipts, distinct rule): registry statement reviewed for comparison only.
- U2556 https://github.com/j15marti/pvsnp/blob/516b61ca9eb2fcbafac591f8a1e87df1d4721406/research/three_spine_agents/B4_lsc_resource_transfer/2026-12-14_153228Z_cross_descriptor_root_bank.md
- pnp U1063 https://github.com/j15marti/pnp/blob/1e0c15a2c4c360dfa27c2c3e66a19bfe46e0486d/research/agents/lspv-3/2026-10-04_1635_LSPV-3_MULTICHANNEL1.tex
- PIAC https://chatgpt.com/library?file_id=libfile_f2dc972e8d588191b8bdcb1d757ba404&account_id=personal

Primary literature: Williams, Towards NEXP versus BPP?, https://people.csail.mit.edu/rrw/nexp-v-bpp.pdf, Theorem 3 (BGH+05), PDF pages 3-4 visually verified: source-correct microscopic PCP, not compact root acquisition. Dowling-Gallier, Linear-time algorithms for testing satisfiability of propositional Horn formulae, https://doi.org/10.1016/0743-1066(84)90014-1 (original article excerpt and bibliographic record checked, not full text); classical Horn implication closure credited. Proof below self-contained.

## 2. Bundle certificate-progress theorem (unconditional finite statement)
Let actual finite Boolean seed predicates F_s have weights mu_s summing to one, adaptive query cap h, and a common reference P* satisfying every seed allowed for rule generation. For perfect reference allow all seeds; otherwise a fixed common filter must select only reference-satisfied seeds. Optional common pins agree with P* and are removed from the free coordinates. Use ORIGINAL positive polarity (no arbitrary sign reversal for the one-sign realization below).

For any nonempty bundle U of at most l allowed seeds let G_U=AND_(s in U) F_s on the pinned free coordinate set. Every G_U is satisfiable by P*. Define X_0=empty; X_(t+1)=X_t union all heads j for which some such U and A subset X_t, |A|<=b, satisfy G_U AND A=1 is nonempty and entails j=1. Take b=h, or an independently proved upper bound for rejecting certificate width of individual seeds. Do NOT require every bundle to be meet-closed; all entailments are valid, and preserve X_t subset support(P*). There is no need to identify or authenticate Horn bundles during rule generation.

For each eligible actual seed s select ONE fixed bundle U_s containing s whose conjunction IS meet-closed. Fix ANY accepting certificate C_s^U for P* in that conjunction, e.g. the union of its reference actual query paths. Thus |C_s^U|<=l*h. Put lambda=sum eligible mu_s and Cbar=sum eligible mu_s |C_s^U intersect support(P*)|.

For every t with F_s(X_t)=0 at eligible s, G_U_s(X_t)=0. The actual rejecting certificate T of F_s(X_t) is a rejecting certificate of G_U_s and has width <=b, NOT l*h. Let A be its positive positions. The meet Y of the nonempty set of G_U_s-accepting assignments extending A=1 is accepting by meet closure and extends A, with Y<=P*. Every positive in Y is a rule head with body A. If Y has no missing positive of C_s^U, define W equal to P* on C_s^U and X_t elsewhere. G_U_s(W)=1 by certificate. Then W AND Y agrees with X_t on the actual rejecting certificate T: positive bits from A agree, zero bits outside C_s^U have W=0, zero bits inside have Y=0 by hypothesis. It must reject, contradicting closure. Therefore a previously missing positive of the SAME bundle certificate is added. Monotone progress implies at most |C_s^U intersect support(P*)| failures of that actual seed across all rounds. Weighted average over 0..D gives one common round t with
 Score(X_t) >= lambda-Cbar/(D+1).
In particular lambda>=3/4, D=12*l*h suffices for score>=11/16>2/3. Individual predicates need not be meet-closed, and no map s->U_s is supplied to the decoder. The rejecting-body width does not grow with bundle size; accepting-certificate width does. The bundle hypothesis is a sufficient structural condition, not inferred from satisfiability.

## 3. Node-local one-sign receipt construction
Retain literal U2412 V on binary descriptor m, physical high length M=m^(A+o(1)); local seed/address/query widths and paid local replay time polylog M. Common physical circuit K supplies pins and optional allowed-seed filter. K is hardwired into a root B (or trivial under perfect reference). For one proposed rule record (bundle U, body A, head j), make two fully explicit ordinary SAT queries: does a static assignment extending pins and A accept every listed seed, and does one also have j=0? Guess the actual answer transcripts of all listed seeds; replay actual V, enforce consistency at every shared/repeated reached address and against pins, body and head. Unreached addresses can be freely extended consistently. These tests are NP on COMPLETE explicit input (including all l seed records and b body addresses); ordinary SAT reduction includes physical encoding and all auxiliary variables. No enumeration of hypothetical all-path scopes. Rule is legal iff first SAT yes, second SAT no and all filter/domain checks pass. In marked collapse both decisions are deterministic ordinary; no need to test meet closure for rule generation. In absence of collapse the explicit bounded-tree membership language is fixed Sigma2P (guess tree and positive accepting witnesses, universally exclude head-zero counterwitnesses).

Let J=sum_{i=0}^D max(1,b)^i be a physical upper cap on number of nodes, or an enlarged integer cap. Build a fixed b-ary tree skeleton (for b=0 allow only empty bodies), padded to depth D. A witness w contains one activity bit and full rule record per node. For chosen hardwired round t<=D require root active and its head equal requested free address, every active node at depth<=t-1, body of active node exactly matched by heads of active children in fixed distinct child slots; all other children inactive, no active descendant of inactive node; depth t-1 active nodes must have empty body. For t=0 no free positive is recognized. A shorter derivation is allowed to end before deepest level. At every active node execute the two local SAT decisions and domain checks above. Output AND of all checks. For pinned addresses output the pinned bit directly, with legal ignored witness. Induction on height proves exists w B(j,w)=1 exactly for the pinned-and-X_t assignment. No arbitrary polarity restoration: complementing an existential positive derivation would require deciding its nonexistence, which this receipt construction does not implement. Deterministic U2547 route retains signed applicability.

Fix actual ordinary SAT algorithm and its full query exponent p>=1, and a finite actual local evaluator circuitization/encoding exponent a_loc>=1 on explicit rule input, INCLUDING ordinary query generation, both SAT decisions and filter/pin evaluation, before choosing fractional resource scales. Standard polynomial-time to Boolean circuit simulation can be used locally; enlarge a_loc for serialization/physical construction if used. Let d0 bound the exponent of the complete rule input: max of K length, l full seed slots, b body slots, descriptor and actual local replay/circuit parameter widths; in microscopic regime b<=h=polylog M and polylog l, d0=exponent K (or 0 for trivial K). If J<=M^(j0+o(1)), local circuit replication once per fixed tree slot, direct parent/child wiring and AND aggregation give
 |B| <= M^(j0+a_loc*d0+o(1)),
 |w| <= M^(j0+d0+o(1)).
All complete port widths, index serialization, local subcircuits, padded activity flags, and hardwired K are charged. No arbitrary dynamic pointer access. A full deterministic evaluator of the tree language on its entire unary J is not used; exponent j0 is multiplied by 1, not a global polynomial exponent. This is a different sufficient ledger, not a guaranteed improvement for every actual evaluator and d0.

## 4. Marked collapse and actual original-source transfer
ASSUME P=NP. First fix actual ordinary explicit QBF2 and Circuit-SAT algorithms and all their finite exponents as above. U2412 obtains actual fixed V by E-time source descriptor decision followed by the efficient PCP theorem (Williams Theorem 3); no PH membership on binary descriptor assumed. The original U2184 decoder and constants remain fixed. Choose a rational rho only after those algorithms/exponents, with strict
 j0+a_loc*d0 < rho < min(delta/A,1/p).
Here p includes actual exact SAT time on the complete explicit encoded B with pinned address, not just the local input. If lambda-Cbar/(D+1)>=2/3 on the actual V, the static one-sign B is winning under literal U2412 H with its original affine generators and receipt matrix. Choose fixed caps and finite cutoff. Root v consists of B and full generators. Universal u consists of translation y, all hypothetical shifted amplified adaptive transcripts and every claimed-one witness. R_H validates mandatory syntax/caps, replays genuine V, accepts on genuine immediate acceptance or failed claimed-one authentication; otherwise z selects an actual reached zero and supplies a legal positive B witness. These are literal U2412 checks. First-difference proof and affine cover yield family soundness for every root, including malicious B. Full first-tape, universal and branch exponents f=kappa=alpha=rho with slack, not merely native workspace; all polylog many B evaluations and witnesses counted. Af<beta and A*kappa<delta follow.

Use the actual U2412 EXACT SAT low, not deterministic-only zero-witness low: reject off exact normalized complement-H code and finite small-length cutoff; on actual u perform mandatory/immediate checks, else OR exact SAT answers on actual B(j,w) for each reached claimed-zero address. Each query is a physical copy of B with actual address pins, full witness ports and paid encoding; polynomial-log number of copies. This is equivalent to exists z R_H even for malicious roots, and uses empty common c, q=p*rho<1, e=max(delta,Aq)<A. Charge original padded v of floor(m^delta) bits, query buffers, parsing, failed checks and ordinary source access separately as required. The actual low code is fixed before progression selection; if earlier reports used a different deterministic-only low, their progression cannot be substituted. In U2184 choose j*=nu_2(m) encoding this L and exact ordinary complement H. The fixed code and padded tapes fit U2184 clocks with strict slack; U2260 gives D'=exists v L<=H<=1-D', so D'=H=0 on that positive-density progression. Q1 genuinely FALSE there. If the bundled coverage and strict caps hold there, a winning B exists, forcing H=1 and D'=1. No new source or independently normalized code is used. Exact raw lift if needed uses universal equality of length and each selected actual source bit as U2184, merging the equality challenge with actual u; no full input scan or extra block. It is not necessary in descriptor-family proof.

Attempt acquisition: finding a bundle of capped size l containing a specified seed whose conjunction is meet-closed is a fixed PH predicate on complete physical unary l and K. A closure counterreceipt guesses two accepting joint replays and a rejecting replay of their meet for a member, with common assignments on all reached addresses; nonemptiness has a joint replay. Collapse gives efficient bounded search, but does not imply existence for any required seed. The needed weighted bundle coverage and tree exponent remain open. END MARKED CONTRADICTION.

## 5. Strict examples and countertest
On one 3-bit group take F={100,010,001}, G={100,011,111}. Neither is meet-closed in original polarity, and their intersection is singleton 100. Neither entails any positive under empty body, but their two-seed conjunction entails first bit with empty body. Independent copies in arbitrarily many private address groups give zero individually meet-closed mass yet full two-bundle coverage and perfect score after one round. A fixed common reference exists. This is a strict finite structural improvement over U2547, not a lower bound against its other polarity/pin variants. Also b=h rather than l*h reduces the full tree skeleton relative to treating conjunction as an arbitrary l*h-query factor.

Countertest: append one mandatory independent exactly-one-of-three constraint on three common fresh proof addresses to every actual seed of a source-correct V. Perfect completeness retained and soundness cannot increase. For any nonempty bundle with a satisfiable old conjunction, fix one accepting old assignment. All three exactly-one tuples on fresh addresses remain possible, while their appropriate meet is not; no such bundle is meet-closed in original polarity (nor under any common polarity, as U2547). With all original fresh addresses unpinned no bundle coverage at all, even allowing arbitrarily many seeds. Pins can escape. This is a separately augmented verifier, not literal V or its code progression. Thus PCP locality/perfect completeness/qualitative collapse search do not by themselves imply unpinned bundle coverage. No claim that actual V necessarily fails.

## 6. Separate PIAC implication
If a source-correct PCP for the canonical PIAC hard-function language has the stated bundled coverage and node-local receipt exponent b(k)=j0(k)+a_loc*d0(k), a paid one-round protocol commits the complete B before coins and evaluates its static proof bits by the fixed ordinary SAT evaluator on actual address-pinned B. Full verifier circuitization/generation cost charged with fixed exponent a_eval>=p (enlarge for complete branch circuits). Soundness for arbitrary B follows from static proof semantics; coverage supplies completeness. W_1 exponent b(k), complete branch exponent a_eval*b(k), hence audited PIAC compilation E(k)<=(a_eval+1)b(k). Strict a(a_eval+1)b(k)<k suffices for canonical circuit contradiction. No actual canonical-source bundled coverage or crossing proved; no nonuniform lists imported into CAS.

## 7. Executed finite experiment
Python enumerated all pairs of nonempty 3-bit Boolean relations and each common reference. All bundles of one or two factors permitted for entailment. For each factor choose a fixed eligible bundle with shortest accepting certificate (if any). Exact minimum accepting certificates enumerated on the 3-bit cube. Five rounds of all-positive-body closure (b=3, so whole X suffices). Counts: 131072 pair/reference cases; 177864 eligible factor/reference cases; 10930 pair/reference cases with both factors non-Horn but meet-closed intersection; 54648 charged rejection events; zero progress or reference containment or failure-budget violations. This tests the finite theorem, not the SAT evaluator or asymptotic source coverage. Reproduction:
```python
from functools import reduce
A=range(8)
sets={r:[x for x in A if r>>x&1] for r in range(1,256)}
meet={r:all(r>>(x&y)&1 for x in xs for y in xs) for r,xs in sets.items()}
cert={(r,p):min((c for c in A if all((x&c)!=(p&c) or r>>x&1 for x in A)),key=lambda c:(c.bit_count(),c)) for r,xs in sets.items() for p in xs}
imp={(r,x):reduce(int.__and__,[y for y in xs if y&x==x],7) if any(y&x==x for y in xs) else 0 for r,xs in sets.items() for x in A}
count=eligible=failchecks=bad=bothnon=0
for r in sets:
 for s in sets:
  t=r&s
  if not t: continue
  fs=(r,s)
  for p in sets[t]:
   count+=1
   chosen=[min((b for b in (f,t) if meet[b]),key=lambda b:cert[b,p].bit_count(),default=None) for f in fs]
   eligible+=sum(b is not None for b in chosen)
   bothnon+=int(not meet[r] and not meet[s] and meet[t])
   x=0; failures=[0,0]
   for rd in range(5):
    nx=x
    for b in (r,s,t): nx|=imp[b,x]
    bad+=int(bool(nx&~p))
    for i,(f,b) in enumerate(zip(fs,chosen)):
     if b is not None and not (f>>x&1):
      failures[i]+=1; failchecks+=1
      bad+=int(not bool(nx&~x&cert[b,p]&p))
    x=nx
   for i,b in enumerate(chosen):
    if b is not None: bad+=int(failures[i]>(cert[b,p]&p).bit_count())
print(count,eligible,bothnon,failchecks,bad)
```

## 8. Remaining edge and next target
Acquire, on the actual U2412 V, a common pin/filter bank of subcritical physical size and small conjunction bundles whose covered weighted mass is >=2/3 plus progress allowance, with J and local-query caps as above. Examine genuine PCP chart constraints rather than assume every PCP is Horn after grouping. No new lower bound on general proof circuits; no bypass of relativization, Natural Proofs or algebrization established. Keep P versus NP OPEN.
