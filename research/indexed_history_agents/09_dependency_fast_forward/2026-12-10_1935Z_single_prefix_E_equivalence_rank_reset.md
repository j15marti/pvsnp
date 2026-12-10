# Single-prefix universality and rank-reset fast-forwarding (IHD-9.1)

**Date:** 2026-12-10, 19:35 UTC. **Status:** two scoped proved lemmas, one conditional separation criterion; P versus NP remains open. This is an AI-assisted research note, not independent peer review or a priority claim.

## 1. Sources and scope

Read the current [frontier README](../../../README.md) (blob 6a2190638200afc0974b97ae194804ec5384ef6a), [IHD manuscript](../../../latex/indexed_history_diagonalization_2026-12-10.tex) (blob 83d9ab875edd908e57046cff034268d967fc4842), [time-indexed scalability](../../../latex/time_indexing_scalability_2026-12-10.tex), [semantic acceptance frontier](../../../latex/semantic_acceptance_frontier_2026-12-10.tex) (blob 5ca88c6ea5ae1b86ac5105be2a741a54d194249f), [CRF-1](../../time_indexing_agents/01_diagonal_reflection/2026-12-10_cylinder_reflection_single_slowdown.md), [forced checkpoint plateaus](../../../documents/forced_checkpoint_plateau_2026-12-03_1355Z/manuscript.tex), [Williams resource transfer](../../../latex/williams_resource_transfer_2026-12-09.tex), and [FWLD](../../../latex/finite_window_levin_forbidden_regions.tex). The canonical [pnp IHD source](https://github.com/j15marti/pnp/blob/main/research/main/2026-12-10_INDEXED_HISTORY_DIAGONALIZATION.tex) was identical. Also read the [original UWI governance definition](https://github.com/j15marti/pnp/blob/main/research/governance/2026-10-24_2252_ALL_UWI_REFOCUS2.tex) and [scoped DOUBLE-WRAPPER handoff](https://github.com/j15marti/pnp/blob/main/research/agents/proof/2026-10-09_0034_CONSTRUCTION-STRENGTHEN8-handoff.md). The former is a short-program witness-search equivalence; the latter explicitly has an all-input coverage failure. Neither implies compact history access. AXIOM-LOCAL and Levin/range-avoidance work enter through the IHD, FWLD and Williams resource-transfer manuscripts; no separate theorem from their names is assumed. Searches for FCIC-1/RIDC-1 or the new track-directory names returned no indexed matches at the initial read; CRF-1 was recovered and read. Search results are not an exhaustive directory inventory.

The prior IHD manuscript identifies an equivalence between **output-preserving IDC-1**, ranging over d, and the circuit hypothesis C below. The new result removes BOTH the unbounded family of diagonal exponents and the universal quantification over accepting prefixes. It also derives a structured exact fast-forward mechanism with nonlinear resets and compressed checkpoint rank.

## 2. Fixed-clock, single-prefix circuit universality

Use the output-preserving ordinary multitape implementation of D_3 from the IHD manuscript: it recognizes x_(i,N)=1^i 0^(N-i), simulates the enumerated M_i for N^2 steps, and flips the halted decision (accepts on timeout). Preserve the simulated machine's designated output as an addressable bit tape at the padded final clock H=O(N^3). This is an implementation choice, not an assertion about every possible universal interpreter. A simulated output tape can be copied into a designated tape with quasilinear or smaller overhead within the clock slack. The final time and the address of its j-th output bit are simple binary quantities. Each fixed i is eligible eventually.

Let E=DTIME(2^{O(m)}), and CC denote ordinary bounded-fan-in Boolean circuit gate count. Define C:

    for every f in E and every fixed delta>0,
    CC(f_m) <= 2^{delta*m} for infinitely many m.

This is an open upper-bound hypothesis (not a known consequence of P=NP). Equivalently, for each f there is an infinite increasing sequence with normalized log circuit complexity tending to zero. Circuits need not be uniformly constructed.

### Lemma 1 (one linearly universal E language)

There is one fixed Boolean language U in E with this property: for every f in E there is an integer K_f such that for every sufficiently large m, putting n=floor(m/K_f), the restriction of U_m to an explicitly specified padded embedding of n input bits computes f_n.

**Proof.** A valid input to U contains a self-delimiting ordinary deterministic machine code, a self-delimiting binary argument x (for example encode each data bit by 00 or 01, end it by 11), and zeros to pad to length m. U simulates the specified machine on x for at most 2^m simulated steps, rejecting on timeout or malformed encoding. A fixed universal ordinary machine implements this in time 2^{O(m)}, even using a polynomial rather than quasilinear universal simulation. For f, choose a fixed deciding machine with runtime at most C_f 2^{r_f n}. Choose K_f>max(2,r_f+1), increasing it to absorb encoding slack. For all large m, the argument of length floor(m/K_f) fits together with the fixed code, delimiters and padding, and its computation terminates within 2^m simulated steps. The embedding consists of copies of the n input bits and constants; at most O(m) additional gates suffice under more conservative encoding conventions. Thus CC(f_n) <= CC(U_m)+O(m). QED.

In particular U alone having subexponential circuits infinitely often for every delta>0 is equivalent to C. The implication to arbitrary f uses all sufficiently large m, not an assumed intersection of good lengths with a particular residue class. n=floor(m/K_f) tends to infinity with m. For a requested delta for f, use delta/(2K_f) for U, with asymptotic slack.

### Lemma 2 (single fixed prefix of D_3)

There exists a single fixed i_U, independent of the assumed SAT exponent and independent of f, such that the following statements are equivalent:

* C.
* FCIC-single: the exact history of D_3 on x_(i_U,N) has fully charged index length and lookup time N^{o(1)} along one infinite sequence of increasing N.
* FCIC-all: the corresponding statement on each eventually accepting fixed-prefix family of D_3, with a single fixed universal decoder for the indices, allowing a different infinite sequence for each prefix.
* RIDC-all: on each such family, an index of subpolynomial length and lookup time evaluates the canonical low-degree field extension of its history on at least 31/32 of field addresses along one infinite sequence.

The subpolynomial clock means along the given sequence both logarithmic resource ratios tend to zero. No uniform rate over different prefixes is asserted.

**Proof, FCIC-single implies C.** Choose a constant a large enough that U's time bound 2^{r_U m} and enumerating its 2^m inputs, including the universal machine overhead, fit strictly below N^2 when m=floor(log_2 N/a). One fixed enumerated program M_(i_U) scans its length-N input to compute m, writes U_m's truth table in lexicographic order on its output tape, then rejects. Choose a>r_U+2 (or enlarge for a fixed simulation exponent) so the scan, enumeration and all writes take o(N^2). Consequently D_3 accepts this fixed-prefix family for all large N and its padded output tape contains U_m.

A fully charged index with parameters B,Q supplies a circuit for U_m of size poly(B+Q+log N), with a fixed polynomial exponent. The bit address is the m-bit argument interpreted as an integer, plus the fixed final time and tape tag. To justify this even if the decoder accepts the full prefix input explicitly, simulate its read-only source tape virtually: x_(i_U,N) is answered from its fixed i_U, N and the head coordinate using O(polylog N) overhead; all other input segments have size at most B+O(log N). The decoder's Q steps visit at most Q additional working cells. Elementary circuit unrolling with polynomial overhead suffices; the explicit N-bit string need not become N input wires. B and the virtual-source parameters are constants hardwired into the circuit, not free unbounded advice. For B,Q=N^{o(1)}, the circuit size is N^{o(1)}=2^{o(m)}, since m=Theta(log N). The infinite sequence of N yields infinitely many m (each m has only finitely many preimages). Lemma 1 gives C.

**Proof, C implies FCIC-all.** For each fixed i, let h_N be the full bit-addressed padded history of D_3 on x_(i,N). Its address length is O(log N), including the fixed field encodings and padded invalid addresses. Choose a fixed integer J sufficiently large. Define one Boolean language L_i on m-bit inputs that sets N=2^{floor(m/J)}, parses a fixed-format h_N address, ignores any surplus padding bits (or rejects noncanonical padding), and evaluates that history bit by simulating D_3 for its required time. Its running time is N^{O(1)}=2^{O(m)} so L_i is in E. All address strings can be embedded by padding at each sufficiently large m. For each positive integer k, apply C to L_i with delta=1/(2Jk). Choose increasingly large good m_k, with distinct increasing N_k=2^{floor(m_k/J)}. Restrict the corresponding circuits to valid padded addresses. They have size at most N_k^{1/k+o(1)}. Their gate lists, metadata and a fixed universal circuit decoder give B,Q=N_k^{o(1)}, even with elementary polynomial sequential circuit-evaluation overhead. The same decoder works for every i; the index carries its own circuit, lengths and metadata. This establishes the sequence quantifiers without requiring a common good length for infinitely many exponents or prefixes. It applies to all fixed prefixes, including the eventually accepting ones. FCIC-all immediately implies FCIC-single.

**Proof, C implies RIDC-all.** Use a canonical interpolation of the history as in the RIDC construction: group O(log N) address bits into blocks of ell=ceil(log_2(m_addr+1)), grid side r=2^ell, k=ceil(m_addr/ell), and a prime p between 8(D+1) and 16(D+1), D=k(r-1). The history polynomial P_N has individual degrees <r. Its field address size k ceil(log_2 p)=O(log N); the field and interpolation conventions are computable in polylog N (even trial division suffices for the prime). A straightforward grid Lagrange sum evaluates P_N at any field address in N^{O(1)} time: enumerate r^k=2^{O(log N)} grid points, evaluate each genuine history bit by explicit simulation, and accumulate the product of univariate Lagrange basis evaluations modulo p. This cost may be huge but is fixed polynomial for D_3; no efficient contraction is being asserted. Define a padded E language as above for the bits of P_N(y), including an output-bit selector in the same input format. Choose J large enough for all field-address and selector bits. C supplies one small circuit at each good length, handling every output bit at that length. Thus there is no intersection-of-good-lengths problem for separate output languages. Repeated calls to this one circuit recover the entire field element in polylogarithmically many calls. Along a diagonal sequence over delta, the resulting indices are subpolynomial and exactly evaluate P_N, stronger than the required approximation.

**Proof, RIDC-all implies FCIC-all.** For completeness, if G agrees with P_N on 31/32 of all field points, for a target a choose v uniformly in F_p^k. For t != 0 each a+tv is uniform. Expected erroneous line samples <=(p-1)/32, so with probability at least 7/8 at most (p-1)/4 are erroneous. The univariate restriction has degree <=D<=(p-1)/8. Unique Reed-Solomon decoding from p-1 nonzero samples with this error budget recovers P_N(a). Map malformed symbols to an arbitrary field value; they count as errors. Repeat with O(k log p) independent directions and majority, allowing arbitrary defaults on decoding failure. A union bound over p^k points shows existence of one list of O(k log p) directions that works simultaneously at every point. Store the list in O((k log p)^2)=polylog N bits of the index. Query complexity is polynomial in log N times the original lookup and index-reading costs, using ordinary finite-field arithmetic and polynomial-time univariate decoding. Final authentication uses the original exact local transition check, not the unverified agreement assertion; invalid guessed indices cannot establish false acceptance. Restrict the corrected polynomial to the grid. QED.

### Corollary 3 (fixed-prefix obstruction under P=NP)

Under P=NP, the IHD canonical hard-table theorem gives one f in E with CC(f_n)=Omega(2^n/n) at every sufficiently large n. Brief proof: the explicit-table extension predicate asking for a completion outside every circuit of size <=2^n/(C n) is in Sigma_2^P on the unary truth-table scale 2^n. Counting ensures existence; collapse plus prefix search gives a canonical table in polynomial time on that scale and hence an E language. No all-languages common circuit exponent is inferred from collapse.

By Lemma 1, CC(U_m)>=2^{m/K_f-O(log m)} at every sufficiently large m. The fixed generator i_U, m=floor(log N/a), then forces

    CC(history_N) >= N^{1/(a K_f)-o(1)}

up to the simple final-address projection. In the ordinary charged index model, if the elementary decoder-to-circuit simulation has fixed polynomial degree h, it follows that

    max(B,Q) >= N^{1/(a K_f h)-o(1)}

on this one fixed accepting family at all large N, for that fixed decoder. The constant may depend on the hypothesized collapse and simulation model; no universal numeric exponent is claimed. The prefix itself is independent of c. This is conditional, not a new unconditional circuit lower bound.

The strengthened conjecture FCIC-single already suffices for P!=NP, but is exactly equivalent to C for the output-preserving implementation. RIDC-all is not a logically weaker existence hypothesis in this implementation: its local correction transfer is sound, but under C even the full algebraic extension has small circuits. Combined with the IHD manuscript's IDC equivalence, all three share the same circuit-upper-bound hurdle. For the fixed single prefix we did not need diagonal admission to prove the conditional lower bound; it follows from explicit E-universal output embedding. For the separate compact-source diagonal argument, after c is fixed select a fixed rational eta>0 with c^2 eta<2, and use an explicit N^eta certificate/decoder ceiling on both resources. The sound admission runs in N^{max(1,c^2 eta)+o(1)}, below N^2; its self-prefix is eventually accepting but never admitted. This avoids assuming a time-constructible subpolynomial envelope. No such argument supplies FCIC-single unconditionally.

## 3. Exact rank-reset fast-forwarding (RRFF-1)

Here is a constructive generalization of the manuscript's invariant-observable model, allowing arbitrary nonlinear transitions at sparse times. It is not restricted to invertible matrices.

Let v_0,...,v_H in F_2^R be a fixed trajectory, containing every original state coordinate that must be recovered (or a separately charged coordinate decoder). Suppose there is ONE R by R matrix A for which v_t=A v_(t-1) except at K reset times in {1,...,H}. Reset values may arise from arbitrary nonlinear operations. Include time 0 as a reset; let r be the rank of the span of the K+1 reset values. No promise about how resets are discovered is needed for existence of an index.

**Theorem.** The exact indexed bit function (t,j) -> (v_t)_j has an ordinary bounded-fan-in circuit of size

    O(R^2 log(H+2) + R*r + (K+1)(r+log(H+2)) + R).

**Proof.** Hardwire the sorted reset times u and coordinates c_u in F_2^r of the corresponding v_u relative to a basis P of their span. This costs (K+1)(r+ceil(log_2(H+1))) bits, plus R*r basis bits. A priority chain compares t to each time, selects the last reset u<=t, and multiplexes its coefficient vector. Each comparison/multiplexer costs O(r+log(H+2)) gates. Reconstruct v_u=P c_u in O(R*r) gates. Subtract u from t, then conditionally apply the hardwired matrices A^(2^j) according to the bits of t-u. There are O(log(H+2)) such matrices, each with R^2 entries and O(R^2) application gates. Select the requested coordinate. Between reset u and time t the same transition is applied at every step, hence v_t=A^(t-u) P c_u. No inverse is used, so singular A and absorbing or nilpotent linear dynamics are covered. Affine dynamics reduce to this by adjoining one constant coordinate. QED.

If R=N^{s+o(1)}, r=N^{v+o(1)}, K+1=N^{k+o(1)}, H=N^d, with v<=s, the gate exponent is at most max(2s,k+v,k). Encoded size and ordinary multitape evaluation time have the same exponent with polylog slack by the circuit evaluation theorem (Shalunov Theorem 7); elementary polynomial time also preserves a subpower target. If s,k,v=o(d) for the relevant indexed histories across d, this yields an IDC sufficient bound; if they are all o(1) on a single fixed-clock family, the bound yields FCIC on that family. An explicit index is charged at least its full encoded length B. A decoder can use at most its time Q as work space, plus the index; a resident index during Q steps costs at least BQ cumulative bit-space units under the project's occupancy convention, and the total footprint bound is O((B+Q)Q) when only those tapes are charged. No free random access or incoming independent information is inferred. Certificate guessing does not imply a cheap deterministic builder; building from an explicit trajectory can take at least H steps. Full original state recovery and exact local authentication are required before transfer to IHD. The compact input case may use its virtual input encoding instead of reading N bits.

**Extension, many reset times with small indexed coefficients.** Instead of materializing the reset table, any circuit of cost C_sel that returns the correct most recent reset time u(t) and coefficient vector c_u(t) can replace the priority chain. The same proof gives O(C_sel+R^2 log H+Rr+R) gates. This isolates the one nonlinear-dependency bottleneck: proving a compact exact predecessor-and-coefficient selector, not simply a low rank of the reset vectors. Low rank does not imply a small selector; arbitrary one-bit reset coefficients can encode an arbitrary truth table. Likewise a fixed input and a short generating program do not imply low *time-bounded* indexed complexity.

**Finite control.** A deterministic seeded test checked the reset identity for 960 trajectories with dimensions 1..12, horizons 1..128, randomly selected binary matrices and nonlinear reset values. It included 656 singular matrices and compared 63,386 reconstructed time states against explicit forward simulation; all agreed. This tests the algebra and selection, not asymptotic compression or general Turing machine coverage. See the reproducible checker below.

    let seed=20261210;
    function rnd(n){seed=(Math.imul(seed,1664525)+1013904223)>>>0;return seed%n}
    function parity(x){let p=0;for(;x;x&=x-1)p^=1;return p}
    function mv(A,x){return A.reduce((z,a,i)=>z|(parity(a&x)<<i),0)}
    function mm(A,B){return A.map(a=>B.reduce((z,b,j)=>z^(((a>>>j)&1)?b:0),0))}
    function basis(xs,S){let b=Array(S).fill(0);for(let x of xs)for(let j=S-1;j>=0;j--)if((x>>>j)&1){if(b[j])x^=b[j];else{b[j]=x;break}}return b.filter(Boolean).reverse()}
    function encode(x,b){let c=0;for(let j=0;j<b.length;j++){let h=31-Math.clz32(b[j]);if((x>>>h)&1){x^=b[j];c|=1<<j}}if(x!==0)throw Error("span");return c}
    function decode(c,b){return b.reduce((x,v,j)=>x^(((c>>>j)&1)?v:0),0)}
    let runs=0,queries=0,singular=0;
    for(let s=1;s<=12;s++)for(let k=0;k<80;k++){
      const H=1+rnd(128),A=Array.from({length:s},()=>rnd(1<<s));
      if(basis(A,s).length<s)singular++;
      let z=rnd(1<<s),hist=[z],reset=[[0,z]];
      for(let t=1;t<=H;t++){
        let nat=mv(A,z);z=rnd(5)===0?rnd(1<<s):nat;
        if(z!==nat)reset.push([t,z]);hist.push(z)
      }
      const b=basis(reset.map(r=>r[1]),s),code=reset.map(([t,z])=>[t,encode(z,b)]),p=[A];
      for(let h=1;(1<<h)<=H;h++)p.push(mm(p[h-1],p[h-1]));
      for(let t=0;t<=H;t++){
        const [u,c]=code.filter(r=>r[0]<=t).at(-1);let w=decode(c,b);
        for(let h=0;h<p.length;h++)if(((t-u)>>>h)&1)w=mv(p[h],w);
        if(w!==hist[t])throw Error("mismatch");queries++
      }runs++
    }
    console.log({runs,queries,singular,seed:20261210});

## 4. Hostile controls and why recursive fast-forward does not close the proof

* Binary counter: the orbit of the zero-indicator under the cyclic counter has 2^S independent translates, so a universal small invariant-space basis fails. Yet binary addition provides efficient direct indexed access. RRFF is a sufficient subclass, not a necessary representation.
* All-words concatenation: the word of all 2^m m-bit strings requires at least 2^m/(m-1) concatenation rules by the crossing-substring argument, while division and bit selection give small indexed lookup. This repeats the relevant prior control, not a new grammar lower bound.
* Arbitrary resets: one may take A=0 and R=1 and let a trajectory encode an arbitrary binary string of length H. The rank is <=1, but there can be Theta(H) resets, and a generic predecessor/value selector need not be small. Counting gives some strings requiring Omega(H/log H) ordinary index-circuit gates for H a power of two. This control is not an E lower bound for uniformly generated trajectories. Under the collapse assumption, the fixed universal generator of Lemma 2 supplies the stronger source-matched hard-history family.
* Tree Evaluation: Williams (STOC 2025) obtains O(sqrt(T log T)) simulation space via implicitly specified TreeEval. Cook-Mertz's procedure uses small space for composing tree functions; Shalunov (CCC 2026) partitions circuit DAGs into bounded-size blocks with a low-indegree quotient and reduces evaluation space to O(sqrt(C log C)). The quotient-size and depth controls are not small circuits for the indexed output values of arbitrary blocks. A space S deterministic evaluation can still use exponentially many configurations in S; replacing T by sqrt(T) in the next contraction stage has no justification. Shalunov Theorems 7 and 9 are positive circuit/time conversion bounds, not a universal exponent reduction. In the fixed-clock case any universal subpolynomial full-history conclusion must in particular imply C by Lemma 2.
* Exactness: the proposed local correction only converts sufficiently accurate representations of the algebraic extension, not approximation on arbitrary raw history bits. It is not a proof of existence of such evaluators.
* Relativization and algebrization: the proof uses ordinary Boolean circuits and ordinary transition tables, but no barrier bypass is established. The conditional hard-table argument uses PH collapse on explicit unary table lengths, not an uncharged oracle. No ETH/SETH hypothesis is used. None of the circuit arguments forces an arbitrary SAT decider to reconstruct a hard table.

## 5. Next target and synthesis handoff

For full-history indexing, prioritize the fixed-prefix E-universal obstruction rather than another blanket recursion on space. A successful RRFF-to-IHD transfer must show subpower rank and reset-selector complexity for the actual source, including all tape fields. This is now seen to be at least as strong as C for the chosen output-preserving D_3. A more promising weaker research target is a source-bound **semantic acceptance** index that verifies the decision without reconstructing its irrelevant universal output tape. CRF-1 shows that uniform same-theory eventual-cylinder reflection is not a free shortcut either. Investigate a finite, relational block interface with a sound locally checkable implication that handles nonlinear resets without specifying their values unless logically needed. Require a new exact coverage theorem; deleting arbitrary fields from the full-history validator is unsound. No closure of SACL, FCIC, IDC or RIDC is proved.

## 6. Primary literature consulted

1. R. Ryan Williams, [Simulating Time With Square-Root Space](https://arxiv.org/abs/2502.17779), STOC 2025, 13–23; abstract and theorem scope verified.
2. James Cook and Ian Mertz, [Tree Evaluation is in Space O(log n log log n)](https://doi.org/10.1145/3618260.3649664), STOC 2024; [journal version](https://doi.org/10.1137/24M1690126), 2025. Shalunov Theorem 14 states the height/value-size bound used in the partition analysis.
3. Yakov Shalunov, [Improved Bounds on the Space Complexity of Circuit Evaluation](https://doi.org/10.4230/LIPIcs.CCC.2026.3), CCC 2026, HTML full text, Lemma 5 and Theorems 7, 9, 14 consulted. Theorem 7 gives O(C log^2 C) multitape evaluation; Theorem 9 gives O(T log T) time-to-circuit simulation.
4. Nicholas Pippenger and Michael J. Fischer, [Relations Among Complexity Measures](https://doi.org/10.1145/322123.322138), JACM 26 (1979), 361–381; model conversion verified against author institutional abstract and Shalunov's restatement.
5. Sanjeev Arora and Boaz Barak, [Computational Complexity: A Modern Approach, Chapter 19](https://theory.cs.princeton.edu/complexity/ab_amphardchap.pdf), Theorem 19.19, local decoding of Reed-Muller codes. The proof above gives the required specific line-error parameters and deterministic advice conversion.
6. Hanlin Ren and Ryan Williams, [Near-Maximum Circuit Lower Bounds for Exponential Time with Merlin-Arthur Queries](https://eccc.weizmann.ac.il/report/2026/118/), revision 1, July 12, 2026. Its stated class is E with a promise-MA oracle and one bit of advice, not ordinary unconditional E hardness; it cannot be substituted for C or its negation.

README changes are left to the synthesis track, as assigned. No prior manuscripts or other reports are changed.
