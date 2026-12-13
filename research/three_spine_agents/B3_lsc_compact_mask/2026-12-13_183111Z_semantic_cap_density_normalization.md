# B3: Semantic cap-density normalization for NO-only complete-stream controllers
UTC run identifier 2026-12-13 18:31:11. P versus NP OPEN. Unconditional implication excluding a specified controller contract, not an unrestricted lower bound or controller construction.

## 1. Intake and load-bearing target
Read AGENTS.md, current README and registry (targeted entries and tail through U2234); opened original U2007/08, U2010, U2047, U2129, U2189, U2206, U2221 and latest B2 U2234, earlier U2220. Checked pnp README and research/coordination/CURRENT_HANDOFF.md (M49-RCC, raw cache; not ordinary MCSP lower bound). U2221 forces near-linear *padded* dense-query mass on genuine FALSE sources, but a large declared cap can hide a constant table. Replace that width by a clipped genuine minimum circuit complexity, without assuming that the controller can determine the complexity or acquire the short circuit. This is an existential verifier construction with exact capped local evaluation and a one-sided guard, not an ordinary fast normalization algorithm. U2234 handles a complementary acquired lane partition; no compact address-order mask is used here.

Original sources:
- U2007/08 https://github.com/j15marti/pvsnp/blob/f573fca3e9f72764b3cb44a2e2ee45872121d978/research/three_spine_agents/B3_lsc_compact_mask/2026-12-13_042759Z_mergeable_mask_state_and_parity.md
- U2010 https://github.com/j15marti/pvsnp/blob/6f0b03f81c68c934a578c076a2d814753c08e50f/research/three_spine_agents/B4_lsc_resource_transfer/2026-12-13_042947Z_certificate_defect_aggregate_quotient.md
- U2047 https://github.com/j15marti/pvsnp/blob/57f67d2a7b2dbb9b1744f28826c1253322fbd7c9/research/three_spine_agents/B1_lsc_conditional_synthesis/2026-12-13_062128Z_fractional_cap_complete_stream_bootstrap.md
- U2129 https://github.com/j15marti/pvsnp/blob/d277a75cf1138bb985515e5178d8c1a2dd71fd5a/research/three_spine_agents/B1_lsc_conditional_synthesis/2026-12-13_111826Z_signed_dead_prefix_recursive_bootstrap.md
- U2189 https://github.com/j15marti/pvsnp/blob/59c03b022b17ba19d7e06b28997c3390c764ad56/research/three_spine_agents/B3_lsc_compact_mask/2026-12-13_152614Z_node_local_signed_checkpoint_tree.md
- U2206 https://github.com/j15marti/pvsnp/blob/5cbde7f1272aa585fc14ca2e01098ce3b079d5fc/research/three_spine_agents/B3_lsc_compact_mask/2026-12-13_162741Z_weighted_phase_boundary_tree.md
- U2221 https://github.com/j15marti/pvsnp/blob/70db606db0497130e27c0e1893282ba78534861c/research/three_spine_agents/B3_lsc_compact_mask/2026-12-13_172421Z_no_only_volume_density.md
- U2234 https://github.com/j15marti/pvsnp/blob/f6b3ad4654b6e711325063d3d9b00da8bf7ec09f/research/three_spine_agents/B2_lsc_direct_lower_bound/2026-12-13_182251Z_partitioned_rank_shuffle_merge.md
- pnp https://github.com/j15marti/pnp/blob/main/research/coordination/CURRENT_HANDOFF.md

Primary literature checked: McKay–Murray–Williams, STOC 2019, https://people.csail.mit.edu/rrw/MCSP-MKTP-stoc19.pdf PDF page index 7 screenshot, Stream-Merge and Theorems 1.2/4.1; FLMV https://lance.fortnow.com/papers/files/tst.pdf page index 4 screenshot, proof of Theorem 2.1; Williams https://people.csail.mit.edu/rrw/automated-lbs.pdf page index 20 screenshot, Theorem 5.2; Chen et al https://doi.org/10.4230/LIPIcs.ITCS.2020.70 primary publisher abstract on locality. Classical cap monotonicity, averaging, counting and checkpointing credited. Targeted review, not full archive recertification.

## 2. Semantic density theorem (unconditional implication)
Retain exactly U2221's fixed uniform deterministic all-input ordinary robust existential-first QBF2 controller G, with only exact complete MCSP DECISION services, arity n_i, table length N_i=2^n_i, declared cap 0<=g_i<=N_i, AND/OR binary, NOT unary, free constant wires and counted gates. Every actual stream emits every distinct address and label exactly once and closes, arbitrary order, adaptive concurrency, nonrestartability. All physical emissions, opening, closing, routing, initialization, response handling and failed work charged. Bounded O(log m)-bit word random access with polylog bit overhead in the FLMV-compatible model. At a node physical original input m, all-input native time m^(p+o(1)), p>=1 fixed; all-input padded physical cap D_i<=m^(delta+o(1)), fixed delta<1, with D_i the U2221 robust compiler envelope and n_i=O(log m). On genuine FALSE paths alone native time m^(t+o(1)), complete writable bits m^(s+o(1)), live handles m^(kappa+o(1)). All bounds uniform on the indicated domains and on actual compiled children.

For each genuine complete table f_i, define c_i=CC(f_i), minimum number of ordinary gates, and
  h_i=min(g_i,c_i), W_i=1+n_i+h_i.
W_i is a semantic clipped size proxy, not a physical oracle query and not an assumed computable quantity. Physical short record width is soft-O(W_i), as shown below. The padded D_i still bounds the actual NO-child compilation and coarse bootstrap; it is not simply deleted.

Fix A>p/(1-delta), beta>0, theta>t-1, q0<1. Put B=floor(m^beta), classify a genuine occurrence as light iff h_i<=B; otherwise heavy. Define dense semantic mass
  B_sem(m,x)=sum_{i: h_i>B and N_i<W_i m^theta} W_i.
If every sufficiently large genuine FALSE input has B_sem<=m^(q0+o(1)), then an ordinary exact Sigma2 verifier for FALSE robust QBF2 has branch exponent (up to fixed positive slack)
  E=max((t+A beta+max(s,kappa+beta))/2, q0, t-theta).
E<1 therefore excludes G by opposite-polarity hierarchy. In contrast to U2221 this requires neither a padded dense mass bound nor efficient computation of h_i. In particular, any G with strict t+max(s,kappa)<2 must have a near-linear mass of genuine intrinsically high-circuit-complexity tables on infinitely many actual FALSE trajectories. All claims conditional on the existence of G; no unconditional construction of hard truth tables in an explicit low-complexity language.

### Proof: coarse exact seed and truncated local solver
Use U2221 Stage I / U2047's ordinary buffered exact block-merge bootstrap with original cap, charged physical children of soft-O(D_i) and O~(N_i) children per stream. All-input polynomial p and fractional delta yield a fixed ordinary exact R of time O(m^A0) for some p/(1-delta)<A0<A. Child compiler independent of the eventual clock. Physical sorting, storage, finite exact bases, failed searches and output charged. No strict space bound in this coarse stage. It is a conditional existence proof given G, not free access.

For a local occurrence, set g'=min(g_i,B). Evaluate the actual entire table at cap g' with the same exact buffered solver using R. Each explicit decision child has soft-O(n_i+g'+1) physical bits; total reserved work soft-O(N_i*(n_i+g'+2)^A), hence N_i*m^(A beta+o(1)). Return YES if reduced-cap solver says YES; return NO only if g'=g_i and reduced-cap solver says NO; otherwise return FAIL and reject the proof branch. Exact monotonicity: any nonfailure answer is the correct original-cap answer; this local solver succeeds on all actual light streams, even ones with arbitrarily large declared cap. Proof: if g_i<=B use exact original cap, and otherwise h_i<=B iff c_i<=B, in which case the answer is YES. A reduced-cap NO alone cannot justify original-cap NO.

For a listed YES record, use an actual legal variable-length circuit code with at most g_i gates (not g_i slots); check syntax, actual gate count, arity and header cap, all physical addresses. An existential completeness witness may choose a minimum circuit but no verifier needs to prove minimality. This costs soft-O(W_i). For a listed NO use U2129's P,i,b, genuine lex-dead-prefix predicate HIT at full original cap g_i, exact physically compiled FALSE child. Here h_i=g_i, so the full original cap record and child cost soft-O(W_i). All NO children FALSE, no semantic child needed for YES. The emitted observations may be arbitrary order: a universally selected actual emission is checked against the fixed record, restricted to addresses <=i for NO and all addresses for YES. Legal exact source compilation checked independently. No fake mask, no replay of an arbitrary partial observation set.

### Proof: endogenous classification without a free complexity oracle
Unlike U2206's fixed header eligibility rule, the light/forced class in this theorem depends on the actual table. In the existential proof tree, for each listed stream store an immutable light/forced flag; unlisted streams are by definition treated as light. The flag is not an oracle response and is not supplied to G. For listed light streams require the cheap record bound: a YES record uses at most B gates; a NO record is allowed only if g_i<=B. For listed forced streams allow either legal sign certificate of its paid actual length. No minimum assertion is needed on a forced record. Reserve the known cap-g' local work in dummy ticks immediately before every light reply (listed or unlisted), counting the pending handle live. The flag is accessible at opening from the fixed sorted bank by actual ordinal. It determines only the augmented replay clock; dummy ticks do not change the underlying G state or its actual input/emissions. Reservations for unlisted streams are always paid; no unlisted stream can cross a checkpoint. Exact local solver is executed within its interval; full buffers, seen bits, sorting, output and cleanup paid by reservation. For listed streams dummy reservations may span intervals; no full buffer stored at boundaries. Force a malformed or failed local call to reject, never return an original-cap NO from a smaller-cap failure. The native controller receives only the claimed signed reply, not this flag.

Completeness selects flags from the genuine completed native tables first, then chooses the common checkpoint phase for that augmented genuine run; keep every heavy record and each crossing light record. Omitted streams then have precisely the same augmented reservation as in the chosen genuine run. There is no circular dependence on the chosen phase and no prediction of the future by G. Soundness need not require that every malicious classification agrees with h_i: every passing local answer is exact; every listed sign has the independent exact source check. A first incorrect reply on the concatenated provisional native path contradicts these tests, because all preceding replies genuine and all actual labels of the just-closed table therefore genuine. Full endpoint configurations, ordinals, stream protocol, bank links, and all caps checked; selected interval and emission checks cannot use new existential choices after the universal branch is selected.

### Proof: automatic semantic width and occupancy bounds
On the genuine FALSE path augmented time exponent a=t+A beta, native state exponent sigma=max(s,kappa). A light record has width soft-O(B+n_i)=m^(beta+o(1)); at most m^(kappa+o(1)) live light streams. For integer lifetimes tau_i including reserved work, sum_light W_i tau_i <=m^(a+kappa+beta+o(1)). For checkpoint period m^z, common phase averaging U2206 selects one bank with light crossing mass <=m^(a+kappa+beta-z+o(1)). Genuine heavy but sparse occurrences have W_i<=N_i*m^(-theta); charged total native volume <=m^(t+o(1)), so their total W_i<=m^(t-theta+o(1)). Dense heavy mass is B_sem. Polylog overhead covers all unpadded code routing, exact child compilation, metadata, counters and word widths. Choose b=max(s,kappa+beta), z=(a+b)/2 (or rational with strict slack); E<1 implies z<1. Native checkpoint mass a-z+sigma and light crossing mass a+kappa+beta-z <= z. Required total immutable bank and immediate physical child length mass have exponent q=max(a+kappa+beta-z,q0,t-theta,0)<=E. Both individual child lengths and sum charged. At every genuinely FALSE node of size m, the full existential tree mass H(m) obeys H(m)<=m^(E+o(1))+sum H(m_j) for actual FALSE children, sum m_j<=m^(q+o(1)). Choose fixed e strictly between E and 1. Each positive integer child length m_j has m_j^e<=m_j; strict strong induction gives H(m)=O(m^e), finite exact base costs absorbed. Use U2189/U2206 node-local native checkpoint banks: a universal branch selects a node/link/structural check, one interval or one actual emission. Whole paid tape, all scratch, exact child sources and construction, selected replay work and reserved local evaluations fit m^(e+o(1)). Clock every branch, reject malformed/overflowing guesses. Same proof works even when large certificate width exceeds native space because record checking is a separate branch task. No uncharged per-emission evaluation of a large circuit. Strong length induction proves soundness on ALL inputs, completeness only on genuine FALSE inputs and their FALSE children. Thus ordinary Sigma2 NO and dual Pi2 TRUE with exponent <1. Robust bit-local quasilinear reduction (Williams Thm5.2) transfers to Sigma2TIME[n] subset Pi2TIME[o(n)], contrary to FLMV Thm2.1. Not a deterministic time-space lower bound applied to alternation. QED.

## 3. Necessary population of genuinely hard tables
If G meets all-input p,delta and strict FALSE t+max(s,kappa)<2, fix A as above, sufficiently small beta>0 giving t+A beta+max(s,kappa+beta)<2, and theta>t-1. For every q0<1 there are arbitrarily large genuine FALSE inputs where B_sem>m^q0. Otherwise the theorem excludes G. Taking a sequence approaching q0=1, and binning log_m W_i in intervals of width 1/loglog m (subpower many), one bin carries m^(1-o(1)) mass. Take a convergent subsequence of its exponents gamma in [beta,delta]. It contains >=m^(1-gamma-o(1)) occurrences with W_i=m^(gamma+o(1)), N_i<=m^(gamma+theta+o(1)), and h_i=m^(gamma+o(1)) because n_i=O(log m), gamma>0. Each individual actual truth table satisfies
  CC(f_i)>=m^(gamma-o(1))>=N_i^(gamma/(gamma+theta)-o(1)).
Also g_i>=m^(gamma-o(1)), so these cannot be constant or otherwise small-circuit tables with padded large cap. Since g_i<=N_i, the logarithms of N_i and m are comparable along this subsequence. This is genuine circuit complexity relative to each table's length (exponential in its arity), but conditional on G, occurrence population not distinct tables, and no explicit uniformly generated hard function family or decision-essential query lower bound. The table may encode raw source bits. If all actual emitted tables have uniform subpower minimum circuit complexity, all streams are eventually light, even with large declared cap; exclusion follows. This genuinely weakens U2221's padded-cap premise.

Example p=2, delta=.8, t=1.4, s=kappa=.5, A=10.1, beta=.005, theta=.45, q0=.9 gives a=1.4505, b=.505, E=.97775<1. U2221's serialized M^.4 copies of constant zero with padded cap M^.8 and N~M^.85 have padded dense mass M^1.2 but no heavy semantic occurrence. The new proof excludes an all-input controller with this kind of inflation provided remaining genuine semantic dense mass is sublinear. Example is a schedule calibration, not an actual controller.

## 4. Hostile tests, limitations and counterexamples
(1) Omitting FAIL guard unsound: n=1, free constants and positive projection at cap 0, f=NOT x, g=1, B=0. Reduced answer NO, original YES. (2) If use light flags as trusted semantic facts without exact local or signed source checks, false answers can be hidden. The proof explicitly does neither. (3) No automatic sublinear semantic mass from native resource bounds: for n large let N=2^n, m=N^2, g=floor(N/(100 n)). Count legal topological AND/OR/NOT circuits of at most g gates by (g+1)(n+g+2)[3(n+g+2)^2]^g; its base-two logarithm < N for large n. Some N-bit table f therefore has CC(f)>g. A read-only m-bit payload containing f permits floor(m^.6) copies, cap g, via counters and direct actual source reads in soft-O(m^1.1) work, O(log m) bits and one live stream; W=Theta(N/n), so for theta=.45 all heavy copies are dense (N/W=O(n)), semantic mass m^(1.1-o(1)). This is a counting-based hostile schedule, not an exact controller for QBF2 or an explicit uniform hard language. Repeating the same table also shows why mass does not imply distinct hard functions or semantic decision-essentiality. Source labels fully emitted, no free data. This is a genuine limitation of using just volume/concurrency and no assumption about semantic compression of raw input. (4) The first existential tree must include the flags for listed streams and retain exact child source; never allow a per-interval replacement certificate.

Executed exact finite checks in Python (ordinary free constant/source wires, AND/OR/NOT, enumerate reachable sets of available wire functions up to 3 gates). Across n=1,2,3, all 276 complete truth tables and all g,B in {0,1,2,3}, 4416 reduced-cap checks: nonfailure always equals true original cap answer; success iff min(CC(f),g)<=B. 146 instances with g>B were successfully accepted by the reduced cap; 302 original-YES instances with g>B and reduced-NO would be falsely rejected by ungated substitution. Here CC>3 represented by 4, sufficient for tested caps. Independently sampled 1000 interval families with arbitrary positive widths (seed 2235), evaluated all 15506 integer phases; exact weighted crossing identity and minimum-phase bound, zero discrepancies. Finite checks test semantics and arithmetic, not hypothetical asymptotic controller existence.

Reproduction:
```python
from itertools import product
import random
def mincomplex(n,kmax):
    N=1<<n; mask=(1<<N)-1
    ins=[sum(((x>>(n-1-j))&1)<<x for x in range(N)) for j in range(n)]
    base=frozenset([0,mask,*ins]); states={base}; dist={x:0 for x in base}
    for k in range(1,kmax+1):
        nxt=set()
        for s in states:
            vals={mask^a for a in s}|{a&b for a in s for b in s}|{a|b for a in s for b in s}
            for a in vals-s:
                dist.setdefault(a,k); nxt.add(s|{a})
        states=nxt
    return dist
tests=controls=bad=0
for n in [1,2,3]:
    cc=mincomplex(n,3); N=1<<n
    for f in range(1<<N):
        c=cc.get(f,4)
        for g,b in product(range(4),repeat=2):
            reduced=c<=min(g,b)
            ans=True if reduced else (False if g<=b else None)
            assert ans is None or ans==(c<=g)
            assert (ans is not None)==(min(c,g)<=b)
            if g>b and not reduced and c<=g: bad+=1
            if g>b and reduced: controls+=1
            tests+=1
assert (tests,controls,bad)==(4416,146,302)
rng=random.Random(2235); phase_tests=0
for _ in range(1000):
    h=rng.randint(1,30)
    intervals=[(rng.randrange(100),rng.randint(1,60),rng.randint(1,20)) for _ in range(rng.randint(1,30))]
    masses=[sum(w for start,length,w in intervals if (phase-start)%h<length) for phase in range(h)]
    assert sum(masses)==sum(w*min(h,length) for start,length,w in intervals)
    assert min(masses)*h<=sum(masses)
    phase_tests+=h
assert phase_tests==15506
```

## 5. Closure and next smallest target
MARKED CONTRADICTION: assume P=NP. Fix actual ordinary polynomial implementations of fixed PH languages before choosing parameters. This does not bound ordinary circuit size of arbitrary complete table emitted from a raw source, or supply the required FALSE-efficient controller. If collapse supplies one exact all-input controller meeting the unchanged all-input p,delta and strict FALSE-only t+max(s,kappa)<2, together with sublinear semantic dense mass (or a sufficient complementary certified fallback), the theorem contradicts hierarchy. END MARKED CONTRADICTION. No derivation of the needed controller or semantic coverage established.

Relativization: cap monotonicity, counting, flags and checkpoint averaging are combinatorial and do not bypass relativization; the ordinary explicit gate/wire compiler and robust ordinary QBF2 transfer retain their stated model. U2207/U2222 delayed-collapse countermodels remain relevant, no claimed bypass. Natural proofs: no constructive large useful circuit-hardness property supplied; hard-table counting only nonconstructive, no cryptographic assumptions. Algebrization: no separation of algebraic oracles; no exact counting inferred from collapse. Locality: respects MMW and Chen et al; no unconditional lower bound for ordinary complete-table MCSP or small-PH-oracle computations. No ETH/SETH. The exact open edge is source-correct decision-essential contraction under collapse for genuine FALSE inputs with the semantic mass bound, or a complementary strict-moment fallback on the high-complexity dense population. Merely decreasing padded cap, counting occurrences or promising easy source tables does not close it. Prioritize actual source/controller acquisition rather than more restricted record refinements. P versus NP OPEN.
