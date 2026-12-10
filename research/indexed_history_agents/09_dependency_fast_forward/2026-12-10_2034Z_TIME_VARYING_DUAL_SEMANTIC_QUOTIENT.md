# TDQ-1: time-varying dual quotients for exact semantic acceptance

December 10, 2026, 20:34 UTC. Dependency fast-forward track, iteration 2. **Status: proved scoped structural and authenticated-admission theorems, exact finite verification, conditional IHD transfer; P versus NP remains open.** This is a finite-field, discrete-time application of invariant-subspace ideas, not a priority claim about exact lumping.

## 1. Intake and change of objective

Read root README (blob 9700c7e96aed4e1ff681c33860e03ba47382be32), [IHD](../../../latex/indexed_history_diagonalization_2026-12-10.tex) (83d9ab875edd908e57046cff034268d967fc4842, confirmed identical to the [pnp manuscript](https://github.com/j15marti/pnp/blob/main/research/main/2026-12-10_INDEXED_HISTORY_DIAGONALIZATION.tex)), [charged time indexing](../../../latex/time_indexing_scalability_2026-12-10.tex) (9adda406d3e199c095258ccfcbb69630498dfd5f), and [semantic acceptance](../../../latex/semantic_acceptance_frontier_2026-12-10.tex) (5ca88c6ea5ae1b86ac5105be2a741a54d194249f). Retrieved [DSA-1](../../time_indexing_agents/02_epsilon_contraction/2026-12-10_discounted_separator_amplification.md), [CRF-1](../../time_indexing_agents/01_diagonal_reflection/2026-12-10_cylinder_reflection_single_slowdown.md), [EPD-1](../12_synthesis_audit/2026-12-10_2001Z_EFFECTIVE_PORTFOLIO_DIAGONAL.md), [EDA-1](../11_admission_shortcut/2026-12-10_1952Z_EXACT_DEGREE_ADMISSION_AND_SUBCUBE_BARRIER.md), [DLU-1](../10_circuit_hardness/2026-12-10_1945Z_DENSE_LENGTH_UNIVERSALITY_SEMANTIC_INDEX.md), and [our preceding rank-reset report](2026-12-10_1935Z_single_prefix_E_equivalence_rank_reset.md). Full-history contraction retains the E-wide circuit-easiness obstruction; predicting acceptance jointly over binary lengths can also inherit that obstruction (DLU-1). The new goal is a sound partial admission for a single source and length, without computing all of its state or even a joint predictor. The earlier local-forcing certificate is insufficient for relational cancellation of correlated signals.

Cross-read actual pnp [UWI-1](https://github.com/j15marti/pnp/blob/main/research/governance/2026-10-24_2252_ALL_UWI_REFOCUS2.tex), [DOUBLE-WRAPPER guarded pivot](https://github.com/j15marti/pnp/blob/main/research/agents/proof/2026-10-09_0034_CONSTRUCTION-STRENGTHEN8-handoff.md), [RCA](https://github.com/j15marti/pnp/blob/main/research/agents/nonrelativizing/2026-12-04_2300Z_RANGE_CHECKPOINT_AVOIDANCE.md), [Levin matching](../../../latex/levin_matching_reflection.tex) and [FWLD](../../../latex/semantic_coverage_fwld.tex). UWI-1 requires common-source witness acquisition; the wrapper has a demonstrated failure of hereditary coverage; RCA charges configuration size and fixed alternation. AXIOM-LOCAL was recovered as the source-binding concept in IHD, not an independently proved general contraction theorem. No root README or other track changes.

Primary literature: the recent Williams and Shalunov simulation results are space upper bounds, not time-index contraction [1,2]. Cook–Mertz TreeEval similarly controls workspace and supplies no general fast-forwarding theorem [3]. Exact constrained lumping of nonlinear differential equations by invariant row-space closure is a relevant mathematical analogue [4]; its theorem is about continuous polynomial ODEs, not finite Boolean dynamics or time-bounded acceptance. We prove the discrete finite-field statements below directly.

## 2. Model: trusted source, observable dynamics, hidden nonlinear channels

All arithmetic below is over F_2. Fix source and horizon H, and a genuine deterministic state evolution of width R:

    x_(t+1) = A_t x_t + B_t phi_t(C_t x_t) + J_t psi_t(x_t),   0 <= t < H.

A_t is R x R, C_t is m x R, B_t is R x l, J_t is R x h. Here phi_t maps m bits to l bits and is a trusted, evaluable Boolean computation; psi_t maps R bits to h bits and may be arbitrary and expensive. Its values will not be queried by the certificate. The final decision is L x_H for one trusted row L. Constants may be handled by a fixed extra coordinate. Initial x_0 is trusted.

The factorization must be the actual source transition, with its exact initial and final semantics; it cannot be a guessed substitute. It can be a stipulated source class or the result of an independently proved exact ordinary-machine compiler. A guessed decomposition of an arbitrary machine has no authority. In particular, this model is not claimed to supply an efficient decomposition for D_d. Source encodings, including time dependence and dimensions, must be given by a uniform ordinary deterministic procedure. The relevant dimensions and H are bounded by fixed powers of original N, so coordinates have O(log N) bits. For compact-prefix source verification the description (N,i) must suffice; otherwise charge explicit source access.

Consider indexed time-dependent linear projections P_t of r rows (zero padding is allowed), along with quotient matrices M_t (r x r), D_t (r x l), E_t (m x r), final row lambda (1 x r), and indexed r-bit quotient trajectory w_t. The following identities are the exact certificate obligations:

    P_(t+1) A_t = M_t P_t                     (linear propagation)
    C_t = E_t P_t                             (visible nonlinear inputs)
    P_(t+1) B_t = D_t                         (visible nonlinear effects)
    P_(t+1) J_t = 0                           (hidden channel annihilation)
    L = lambda P_H                           (final observable)
    w_0 = P_0 x_0
    w_(t+1) = M_t w_t + D_t phi_t(E_t w_t)
    lambda w_H = 1.

**Theorem TDQ-1A (sound exact partial semantic acceptance).** Every index satisfying these identities proves that the genuine source accepts. It need not recover any x_t, or any psi_t(x_t), or even define an inverse from w_t to x_t.

Proof: w_0=P_0 x_0. If w_t=P_t x_t, applying P_(t+1) to the trusted transition, then using the first four identities, gives P_(t+1)x_(t+1)=M_t w_t+D_t phi_t(E_t w_t)=w_(t+1). Induction yields w_H=P_H x_H and Lx_H=lambda w_H=1. No rank promise, probabilistic soundness, algebraic oracle or unverified agreement hypothesis is used. If a purported index fails any obligation, reject that certificate. In particular a fraudulent index cannot substitute a different source or omit a hidden channel without annihilating it. QED.

The meaningful change from IHD-9.1 is the ability to discard arbitrary nonlinear dynamics, even when their values are highly complex, provided their effect on the accepted observable is annihilated. This is an exact relational invariant, not a pointwise value assignment or a claim that hidden outputs are easy to reconstruct.

## 3. Exact minimal backward row-space theorem

Let K_H=span{L}. Recursively define row subspaces

    K_t = span(rows(C_t) union {u A_t : u in K_(t+1)}).

Write r_t=dim K_t. No approximation is involved.

**Theorem TDQ-1B (minimality and feasibility).** For the given visible/hidden partition, every system of matrices satisfying the first five identities has K_t contained in row(P_t). Such a system exists, of minimum maximum row rank max_t r_t, if and only if

    K_(t+1) J_t = 0 for every t < H.

The notation K J=0 means every row vector in K annihilates every column of J. This is an exact characterization of the stated factorization obligations, not of every possible linear quotient exploiting cancellations between the chosen channels.

Proof: backwards induction. The final identity puts L in row(P_H). If K_(t+1) is contained in row(P_(t+1)), then K_(t+1) A_t is contained in row(P_(t+1) A_t), which is contained in row(P_t) by the first identity. C_t rows are also contained by the second. Hence K_t is contained in row(P_t). The fourth identity gives the necessary annihilation property. Conversely choose P_t with rows a basis of K_t and pad by zero rows to r=max_t r_t. The recurrence permits coefficient matrices M_t and E_t expressing each required row; choose D_t=P_(t+1) B_t and lambda expressing L in row(P_H). Annihilation gives the fourth identity. Use the genuine projected trajectory to fill w. This proves feasibility and minimum maximum rank. QED.

For constant A the explicit subspace is the span of L A^(H-t) and rows of C_s A^(s-t) for t <= s < H. Only the final observable is required, not all earlier output values. If C_t has no rows, every K_t has dimension at most one even when the usual static invariant row space has rank R. For general time-dependent A use ordered products A_(s-1)...A_t in that statement.

**Important limitation:** computing these row spaces explicitly may cost at least H steps or much more; the theorem does not give an efficient uniform compiler, an inexpensive index for the bases, or an inexpensive quotient trajectory. The rank minimum is merely a structural characterization. Once the minimal subspaces have been reached, repeated contraction within this class cannot reduce their ranks further. A second quotient can be composed into P_t, but it must preserve the original observation constraints or independently annihilate the removed nonlinear effects; its encoded matrix entries and decoder costs cannot be assumed to contract geometrically.

## 4. Rank-one dual certificate, eliminating the entire state history

In the special case with no visible nonlinear channels, one may use a single indexed covector p_t satisfying

    p_H = L,
    p_t = p_(t+1) A_t,
    p_(t+1) J_t = 0.

Then p_(t+1)x_(t+1)=p_t x_t for all t, so the decision is exactly p_0 x_0. No w index is needed at all. The equality holds for all states, independently of the values of the hidden functions.

For a constant A and no hidden terms, p_t=L A^(H-t) always exists. This is not a proof that its coordinates have low indexed complexity. However, for a cyclic permutation A, the covector is simply a moving coordinate selector; its entry is computable in poly(log H+log R) bit time from t,j,H and R. A static row-invariant quotient containing L=e_1 has dimension R because the cyclic shifts of e_1 form a basis. Take x_0=e_1 and H a multiple of R. Acceptance is true and the rank-one time-varying certificate is polylogarithmically indexable, despite the maximal static rank. Thus time-varying contraction strictly improves the static invariant-space criterion for acceptance.

A nonlinear cancellation example: write x=(u,v,z), A acting as identity on u,v and zero on the z block; one hidden column is (1,1,0,...,0) multiplying an arbitrary scalar psi_0(x), and the remaining hidden columns are the unit vectors of the z block, carrying arbitrary Boolean update functions. Set L=(1,1,0,...,0), u_0=1, v_0=0. Then p_t=L for all t proves acceptance without computing any hidden value, even if z is the workspace/output of a difficult computation. In particular, requiring reconstruction of arbitrary hidden outputs is unnecessary for this certificate scheme. If a hidden column is changed to (1,0,0,...,0), annihilation fails; the verifier cannot simply ignore that now-visible perturbation. Conditional on P=NP, hard-table-producing hidden dynamics can make full-history indexing expensive on appropriate lengths, while the displayed certificate remains small for the factored source. The existence of this example does not give small certificates for a self-diagonalizing source.

## 5. Fully charged indexed authentication and conditional transfer

Use ordinary multitape bit-time. Let a single fixed uniform clocked decoder for guessed I return all entries of P_t,M_t,D_t,E_t,w_t,lambda. I has encoded length B, including every auxiliary representation. Q bounds one decoder call, including computation and address handling. To avoid any assumption of free sequential access, use Q'=B+Q+poly(log N) as a per-call upper bound, including rescanning/copying I and compact source if necessary.

Assume the trusted source supplies complete sparse column lists of A_t,B_t,J_t with at most sigma entries per column, entry access to C_t,L, a sparse initial-state support of at most sigma0 entries, and all dimensions/guards. Let U bound the relevant per-check source retrieval (including the entire needed support list); G bound the actual charged time to extract and evaluate phi_t on its explicit m-bit argument and obtain its l-bit output. No need to evaluate psi_t. Source list validity is guaranteed only by the actual source encoder, not by a guessed I. If source columns are dense use the real full list length in sigma; if initial state is dense charge its explicit weighted evaluation rather than treating it as sparse.

Choose a universal violation address specifying an identity, time, row and column, with guards for all index and dimension bounds. To check (P_(t+1) A_t)_(a,j), sum at most sigma queried P entries from the trusted A column. The corresponding (M_t P_t)_(a,j) sums r products of entries. Hidden/visible effects use the same sparse column rule. C_t=E_t P_t and L=lambda P_H are checked entrywise with r summands. A quotient transition row needs w_t, one row of M_t, all m*r entries of E_t to compute its argument, a charged phi_t evaluation, and one row of D_t (l entries). Initial and final checks use the charged support and quotient bits. Reject malformed/time-out index replies. Each violated condition has one such challenge; conversely absence of violations proves every identity in Theorem A.

Thus a conservative local deterministic time ceiling is

    W = soft-O(U + G + (r(m+1) + l + sigma + sigma0 + 1) Q').

Here soft-O only hides polylogarithms in N and fixed source/model constants; the repeated-query factor is explicit. Sequential operations on the small intermediate vectors are included, with G denoting actual evaluation time, not an uncharged circuit oracle. The rank-one dual case removes phi_t, w_t and all quotient coefficient lookups, reducing W to soft-O(U+(sigma+sigma0+1)Q'). For the cyclic shift and paired-update example, sparse source and coordinate access are polylogarithmic whenever the trusted compact representation admits those lists and initial support; the huge number of columns is addressed universally, not scanned.

The complete predicate is existence of a bounded I followed by absence of any violation. If B,Q,U,G and the expression W are bounded by fixed rational clocks N^a (slack allowed), the source is compact, and ordinary SAT has deterministic exponent c, use quasilinear Cook–Levin nondeterminism elimination twice. The source is first parsed from the N-bit prefix input; only (N,i) and the clock parameters enter the inner computation. The resulting **sound deterministic admission** costs

    N^(max(1,c^2*a)+o(1)).

To be precise, choose fixed positive rational a and slack after fixing c, d, and the charged certificate bounds. The verifier is an ordinary fixed machine with explicit timeouts; no uniform N^o(1) envelope or inference of a rate from infinitely-often existence. For general explicit sources the N cost must instead appear inside the relevant slowdown, as in IHD. For a sound index family on D_d, if max(1,c^2*a)<d-1 then diagonalization forces an eventually accepting self-prefix on which this admission rejects at all sufficiently large lengths. For a fixed d=3, coverage of every eventually accepting prefix infinitely often by such certificates with resources N^o(1) would suffice, choosing a rational a>0 with c^2*a<2. A single uniform scheme or an effective externally sound portfolio as in EPD-1 must be used. This is a semantic acceptance sufficient condition, not proof of FCIC (which demands all physical history fields) or RIDC. It avoids the E-universal output-recovery implication precisely because it does not reconstruct output fields.

Space, CM, communication, circuit costs: the local deterministic checker uses at most O(W+B) bits including its index, and at most O(W(W+B)) cumulative occupied bit-space units under the convention that the index is resident for the run. Each of the indicated queries is charged; no memory or information-transfer lower bound for arbitrary SAT deciders follows. On ordinary tapes, a W-step fixed checker gives an ordinary Boolean circuit of soft-O(W) gates by standard time-to-circuit simulation after fixing source/index where appropriate [2,5]; no arbitrary-unit RAM operations are assumed. SAT simulation time bounds its own workspace and cumulative occupancy similarly, but a small-space SAT simulation is not asserted. Explicit construction of I is not charged in the existential certificate argument; if deterministic construction is required, account for it separately. Direct enumeration of all identity entries may take polynomial-in-R,H time and is not claimed to be a one-slowdown admission. No nonrelativization or nonalgebrization bypass is established.

## 6. Exhaustive finite check

The following reproducible JavaScript exhaustively checks width R=2 and two time steps. It enumerates every pair of 2x2 matrices, both scalar visible observation rows, both hidden columns, and every nonzero final observation row. It compares the minimal backwards subspace criterion against every chain of subspaces satisfying the structural identities, and directly checks cancellation of every hidden scalar bit for every possible state and visible additive vector in each feasible minimal chain. Results:

    cases: 196608
    feasible: 43008
    infeasible: 153600
    feasible row-space chains: 153792
    direct hidden-cancellation checks: 5898240
    discrepancies: 0

This checks Theorem B's finite combinatorics and the core cancellation equality, not asymptotic index size, actual machine coverage or full verifier implementation.

    const all=[1,3,5,9,15]; // bitmask of row vectors, zero included
    function dot(a,b){return ((a&b)^((a&b)>>1))&1}
    function mul(u,A){return ((u&1)?(A&3):0)^((u&2)?(A>>2):0)}
    function spanadd(S,u){let T=S;for(let v=0;v<4;v++)if(S>>v&1)T|=1<<(v^u);return T}
    function pull(S,A,C){let T=spanadd(1,C);for(let u=0;u<4;u++)if(S>>u&1)T=spanadd(T,mul(u,A));return T}
    function kills(S,b){for(let u=0;u<4;u++)if((S>>u&1)&&dot(u,b))return false;return true}
    function subset(S,T){return (S&T)===S}
    let cases=0,feasible=0,infeasible=0,chains=0,checks=0;
    for(let A0=0;A0<16;A0++)for(let A1=0;A1<16;A1++)
    for(let C0=0;C0<4;C0++)for(let C1=0;C1<4;C1++)
    for(let b0=0;b0<4;b0++)for(let b1=0;b1<4;b1++)
    for(let L=1;L<4;L++){
      const K2=spanadd(1,L),K1=pull(K2,A1,C1),K0=pull(K1,A0,C0),
        ok=kills(K2,b1)&&kills(K1,b0);cases++;
      let any=false;
      for(const S2 of all)if(subset(K2,S2)&&kills(S2,b1))
      for(const S1 of all)if(subset(pull(S2,A1,C1),S1)&&kills(S1,b0))
      for(const S0 of all)if(subset(pull(S1,A0,C0),S0)){
        any=true;chains++;
        if(!subset(K2,S2)||!subset(K1,S1)||!subset(K0,S0))throw Error("minimality");
      }
      if(any!==ok)throw Error("feasibility");
      if(ok){feasible++;
        for(const [Knext,A,b] of [[K1,A0,b0],[K2,A1,b1]])
        for(let u=0;u<4;u++)if(Knext>>u&1)
        for(let x=0;x<4;x++)for(let v=0;v<4;v++)for(let h=0;h<2;h++){
          const ax=dot(A&3,x)|(dot(A>>2,x)<<1),y=ax^v^(h?b:0);
          if(dot(u,y)!==(dot(mul(u,A),x)^dot(u,v)))throw Error("hidden contribution");
          checks++;
        }
      }else infeasible++;
    }
    console.log({cases,feasible,infeasible,chains,checks});

## 7. Hostile controls, what remains open, and handoff

* **All visible state coordinates:** set C_t=identity. Then K_t has full rank R at every active time, regardless of the actual orbit, the final bit, or the complexity of phi_t. A representation of arbitrary deterministic Boolean updates using C=identity and all channels visible provides no compression. This rules out deriving the necessary rank contraction from the existence of an algebraic factorization alone. A smaller reachable-state-dependent relational proof might exist, but does not satisfy the all-state factorization criterion automatically.
* **Hidden channel cannot be silently discarded:** already for R=1, L=1 and J_(H-1)=1, the required annihilation is impossible. If hidden nonlinear updates affect the observable, they must be handled explicitly or cancelled by a different sound relational invariant.
* **Binary counter:** direct arithmetic fast-forwarding is easy for the counter, yet a representation marking all nonlinear carry inputs visible can have large K_t. The previous counter control against small static Koopman spans still stands; width/rank is not a necessary measure of arbitrary index complexity.
* **All-words grammar:** the previous concatenation-substring lower bound coexists with cheap address arithmetic. TDQ does not imply a small ordinary grammar or reconstruct a hard output; it can certify a decision invariant without generating that output. Do not infer a universal grammar contraction.
* **Rank versus index:** arbitrary time-varying coefficients can encode difficult sequences even if row-space rank is one. Conversely the cyclic shift shows that large static rank does not force large time-dependent rank. Low rank does not by itself prove a low-size or low-query index for the moving basis.
* **Semantic vs uniform joint prediction:** the certificate is for an individual compact source and length, not an arbitrary advice bit claiming acceptance and not one circuit predicting across all binary lengths. EPD-1 prohibits universal subcritical coverage under collapse even for an effective portfolio. TDQ gives a sound member, not the coverage premise.
* **No square-root iteration:** Williams and Shalunov reduce space, not the dependency observation rank or the charged local checker exponent. Their bounds do not make the matrix identities or indexed bases inexpensive for arbitrary sources. The raw separator recurrence obstruction in DSA-1 remains applicable to its separate model.

**Next concrete target:** construct a faithful compact decomposition for the actual diagonal source's broadcast/head-marker transition (EDA-1), with a time-varying *source-bound* certificate that only observes final acceptance and provably cancels or abstracts irrelevant updates. One may try to introduce reachable-state relations allowing correlated nonlinear channels to cancel even when global row-space annihilation fails. Such relations require their own exact inductive proof with bounded verification cost; assuming reachability or using the actual final decision in the quotient without source binding is circular. The required new theorem is indexed low-width coverage on the diagonal accepting families, not another formal quotient recurrence. No universal FCIC/IDC/RIDC, SACL, or P-versus-NP closure is established.

## References

1. R. Ryan Williams, [Simulating Time With Square-Root Space](https://doi.org/10.1145/3717823.3718225), STOC 2025, 13–23; [institutional abstract](https://hdl.handle.net/1721.1/164608).
2. Yakov Shalunov, [Improved Bounds on the Space Complexity of Circuit Evaluation](https://drops.dagstuhl.de/storage/00lipics/lipics-vol383-ccc2026/html/LIPIcs.CCC.2026.3/LIPIcs.CCC.2026.3.html), CCC 2026. Space bound O(sqrt(C log C)); Theorems 7 and 9 restate circuit/time conversions.
3. James Cook and Ian Mertz, [Tree Evaluation is in Space O(log n log log n)](https://doi.org/10.1137/24M1690126), SIAM Journal on Computing, 2025 (STOC 2024).
4. Alexey Ovchinnikov, Isabel Cristina Perez Verona, Gleb Pogudin, Mirco Tribastone, [CLUE: exact maximal reduction of kinetic models by constrained lumping of differential equations](https://doi.org/10.1093/bioinformatics/btab010), Bioinformatics 37(12), 2021, 1732–1738. The invariant row-space method motivates the above finite-field construction; no complexity transfer from ODEs is invoked.
5. N. Pippenger and M. J. Fischer, [Relations Among Complexity Measures](https://doi.org/10.1145/322123.322138), JACM 26 (1979), 361–381; Schnorr/Cook quasilinear SAT reductions as cited and used in IHD.

Root README integration remains assigned to synthesis. Independent mathematical review pending.
