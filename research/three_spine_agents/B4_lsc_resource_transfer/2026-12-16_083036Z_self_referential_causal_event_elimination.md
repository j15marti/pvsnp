# B4: Exact causal event elimination for independent-switch universal rejection

SELF-REFERENTIAL ALGEBRAIC CERTIFICATES 2026-12-15; B4 CAS original scale transfer (6b1ca40c91e4819195a650c93faeaba6); subsequent iteration, reference intake 2026-12-16 08:30:36 UTC. P versus NP OPEN. Scoped unconditional algorithm, not a literature priority claim.

## Intake and comparison
Read AGENTS.md, both README openings, index tail through U3116, U3103 original proof, pnp CM_Forbidden_Region_Status_2026-11-22.md and pvsnp latex/semantic_coverage_fwld.tex Oracle-Levin proposition. Past context retrieval recovered U3115, U3100, U3103, U3088 and earlier parity/causal representations. Historical corpus not fully recertified. Actual proof passages (not only titles) inspected from all 15 streams. Repository commit timestamps UTC Dec 16:
A1 08:07:18 8ea2540b U3110 quadratic bank;
A2 08:21:18 41c60885 U3114 graded transfer;
A3 08:08:44 b6641dfb U3111 period cuts, refresh 941171f6 08:09:08;
A4 08:17:17 c115c353 U3112 critical rank;
A5 08:22:20 9aa61fbb U3115 singular dyadic scan;
B1 08:21:04 81fd7e2f U3113 functional graphs;
B2 08:26:38 9b7a93cf U3116 product-downsets;
B3 07:31:07 36002320 U3102 XOR cut gluing;
B4 07:35:31 3d6466d0 U3103;
B5 07:41:25 d08616d9 U3104 affine blocking;
C1 07:47:30 d2ce2d50 U3105 chronological quotient;
C2 07:52:21 f45d4246 U3106 support downsets;
C3 07:56:23 b9b56988 U3107 adaptive polynomial deltas;
C4 08:00:17 e2d82bf2 U3109 trellis, refresh f295649e 08:01:44;
C5 07:56:47 7578e4a6 U3108 shared-witness quotient.
All inside reference rolling hour, B3 age 59m29s at reference intake (not necessarily still inside at publication); commit links https://github.com/j15marti/pvsnp/commit/PREFIX. Separate task listing and per-task run metadata retrieved for all 15; separate completed result bodies not independently read. Peer excerpts not full independent proof recertification.

A5 U3115 proves exact dyadic products even for singular baselines and deterministic affine rejection. B1 U3113 projects rank-one edits in a partial-functional graph. C2 U3106 supplies a causal polynomial support family, C1/C4/C5 handle arbitrary local relations with bounded causal/shared witness width; A3/A4 show that high width can be irrelevant for decision. A1/B2 test low-degree/factored nonlinear identities; A2/C3 retain shared adaptive controllers via quantified checks. B3 XOR gluing and B5 point-only tests retain different restrictions. Here avoid flags altogether for sparse independent rank-one switches over arbitrary shared A, with exact elimination of deterministic paths before Boolean path reachability. Credit U3103/U3115/U3113/U3106 and classical read-once white-box PIT. No universal source compiler.

## 1. Matched diagonal and H*
Fixed finite-instruction charged bit-addressed RAM; immutable x=<e,1^m>, N=|x|, g=max(2,integer log* N), B=N^g; Q_e(x) iff e accepts some legal witness length <=B within B actual native steps. Timeout rejects. D_B=1-Q_e. If V is sound on every accepted within-cap witness on every x, Q_V(x_V)=0 and D_B(x_V)=1: acceptance contradicts soundness on the identical input. Completeness there would contradict the definition. In particular D_B not in NP unconditionally: any polynomial verifier with enforced polynomial time and length bounds eventually fits B on all sufficiently padded self-encodings. This does not separate P from NP because Q_B is not known in NP (indeed Q_B in NP under P=NP would imply contradiction). Padding to explicit B creates a different input; it does not provide a B-subclock solution. Under H=P=NP, PH=P, NP=coNP=P; fixed polynomial search and explicit bounded circuit synthesis follow, padding gives E=NE, EXP=NEXP. Meyer (Williams ICM survey Theorem 5.5) gives EXP not subset P/poly, hence NEXP not subset P/poly. Direct proof of stronger E hard table: on 2^m-bit truth table scale a fixed PH predicate chooses lexicographically first table not computed by any size c*2^m/m bounded fan-in circuit (counting gives existence for small fixed c), using polynomial-size explicit quantifiers and prefix queries. Under H total 2^O(m); hard ordinary bit-access functions, not short negative certificates. No exact counting, arbitrary growing PH or fixed-exponent compiler inferred.

## 2. Exact literal source
Over GF(2), dimension d, L>=1 stages, one explicitly supplied d-square A (possibly singular). For each event i supply t_i in [0,L), column u_i, row v_i^T and type c_i: either 1 (deterministic edit), or a fresh independent legal bit w_i. Events sorted by time, all at same time read the old state:
s_(t+1)=A s_t + sum_(i:t_i=t) u_i c_i v_i^T s_t.
Fixed s0, terminal accept iff f=ell^T s_L+c0=1. All fresh bits independent, no additional shared constraints, one legal witness length equal to #switches, all other lengths reject. For use on actual native x require authentication of grammar, exact mapping, legal lengths, initial state, terminal and absence or faithful encoding of early acceptance, conservative all-runs bound <=B (sufficient; otherwise refuse). Setup G includes every source read/generation, authentication and timing cost. No assumption arbitrary e admits this literal grammar. Dense factor lists and all addresses charged. A_t=A+sum deterministic u_i v_i^T need not commute or be invertible.

## 3. Exact causal projection and deterministic elimination
Set y_i=c_i v_i^T s_(t_i). By expansion of the baseline recurrence,
alpha_i=v_i^T A^(t_i)s0,
M_ij=v_i^T A^(t_i-t_j-1)u_j if t_j<t_i, zero otherwise;
beta_i=ell^T A^(L-t_i-1)u_i;
gamma=c0+ell^T A^L s0.
Then y_i=c_i(alpha_i+sum_j M_ij y_j) and f=gamma+beta y. M strictly lower triangular, including no same-time edges. This is exact for singular A and all legal w, by induction, not a free oracle for coefficients.

Partition D deterministic and S switch events, retaining order within each. Let K=(I+M_DD)^(-1), unit lower triangular. In characteristic two
y_D=K(alpha_D+M_DS y_S).
Eliminate before testing paths:
a=alpha_S+M_SD K alpha_D,
H=M_SS+M_SD K M_DS,
b=beta_S+beta_D K M_DS,
c=gamma+beta_D K alpha_D.
Then y_S=diag(w)(a+H y_S), f=c+b y_S. Each nonzero term of H is strictly earlier-to-later: triangular inverse is a finite sum of powers, each term is a chronological deterministic path. This algebra handles all deterministic cancellations. Naive reachability treating deterministic paths as disjunctions is false: two identical deterministic updates at one stage cancel over GF(2), even though each gives a graph path.

## 4. Exact path test
Induction expands f as a multilinear polynomial in distinct w_i. Each increasing nonempty ordered vertex subset (i1,...,ik) has coefficient a_i1 H_i2,i1 ... H_ik,i(k-1) b_ik. There is exactly one possible ordered path for that subset, so no cancellation between distinct reduced paths; deterministic path multiplicity has already been XOR-eliminated. The empty coefficient is c. Multilinear polynomials over GF(2) are unique as functions on the Boolean cube (Mobius inversion). Thus f identically zero iff c=0 and there is no directed path from a nonzero a coordinate to a nonzero b coordinate using H edges; paths of length zero on one vertex allowed. Compute Boolean reachability in O(h^2), h=#events. No guessed flag, no rank cap, no inverses of source transitions, no random identity testing. An accepting assignment is not needed for soundness; if a path exists, its nonzero ANF coefficient implies existence, not necessarily that simply setting its vertices to one is a witness. Optional extraction by restricting w and repeating exact identity tests, with extra cost not counted in negative verifier.

Hostile control: A=I, s0=e2, ell=e1, two switches I+w E12 in succession. Reusing the SAME w makes output identically zero; replacing them by independent w1,w2 makes f=w1+w2, nonzero. Independence essential. For a higher-rank switched matrix controlled by one bit, scalar splitting repeats a variable, and path uniqueness fails; no claim of completeness. U3103 remains useful for many more coordinate switch records where event-bank size grows.

## 5. Charged dyadic pair-bank acquisition
Let h=#all rank-one events; D0=d+h+1; ell0=ceil(log2(L+1)). Precompute A^(2^j) by squaring, j<ell0. For any batch of <=O(h+1) vectors with individual nonnegative exponents <=L, compute A^k u by repeatedly multiplying the subbank selected by each binary exponent bit by A^(2^j); row version via transpose. Each subbank fits square padded size O(D0), deterministic O(D0^omega ell0) operations, omega=log2 7. Compute alpha,beta,gamma by such batches.

For M use dyadic time interval tree, splitting until singleton time slots. At split m, earlier event j left and later event i right:
M_ij=(v_i^T A^(t_i-m))(A^(m-t_j-1)u_j).
Both exponents nonnegative; every strict time pair belongs to exactly one split. At each depth form one packed row bank of all right events and column bank of all left events; total <=h each. Compute one full packed product and keep only matching split rectangles (discard others); pay all padded entries and routing. At most ell0 levels, only occupied intervals stored. Variable-power batches take O(D0^omega ell0) per depth; thus total arithmetic O(D0^omega ell0^2). No d^3 time-indexed matrix materialization. Exact triangular solve K times [alpha_D,M_DS] via block triangular inverse recursion: inverse of [L 0; C R] is [L^-1 0; R^-1 C L^-1 R^-1] in GF(2), with bottom-left more precisely R^-1 C L^-1 (bottom-right R^-1). Recursive halves and Strassen give O(D0^omega) including the matrix products. Form contracted arrays, scan path graph. Empty D/S handled directly. Explicit h^2 bank storage, powers O(d^2 ell0), recursion scratch O(D0^2). Bit-address operations and addresses of polynomial-in-B length paid in soft-O; actual extra model simulation multiplier L_access>=1 separately charged. Internal power-of-two matrix padding does not change encoded x or its clock.

T <= G + soft-O(N + L_access*(I+(d+h+1)^omega log^2(L+1))),
S <= G_space + resident source + O~(N+(d+h+1)^2+d^2 log(L+1)).
I includes actual record volume, factor reads, routing and output; no uncharged source or controller. Witness length zero, verifier checks empty receipt and no other accepting branches. All malformed/unsupported/time-cap failures reject. Finite-instruction bit RAM, not assumed tape simulation. When log L=O(log B), d+h=B^(u+o(1)), L_access=B^(q+o(1)), sufficient q+omega*u<1 and G+L_access I=o(B). At d,h=O(B^(1/3+o(1))), q=0, T=G+B^0.935785+o(1) in exponent notation, working bits B^2/3+o(1) apart from setup/source. Need actual all-runs native clock: naive dense stage code costs O~(Ld^2+dh), choose d,L below balanced boundary by sufficient log factors or authenticate a cheaper implementation. No changed N. Compared with U3103 0.967892 and guessed d^2 flag, faster with h=O(d), arbitrary shared possibly singular A and noncommuting edits, empty receipt. Not dominance: U3103 can scan up to O~(d^2) sparse switch records in some cases; h=d^2 makes this explicit pair bank cost at least h^2. At a+q+lambda=1 no automatic saving; actual event cost must obey displayed strict inequality. Equal exponent with extra logs not sufficient.

## 6. Joint proof DAG and resource ledger
H -> H* [proved]; H -> explicit PH optimization [proved]; H* -> ordinary canonical E hard table [proved under H]; authenticated literal independent switches -> exact negative test [unconditional]; stated strict cost caps -> subclock [scoped unconditional]; H -> suitable source representation on x_V + sound globally capped V [OPEN]; if obtained -> contradiction by diagonal [proved]. Win-win: representation affordable and applies to own input gives contradiction; outside grammar/expensive branch only refutes this compiler's coverage. Hard table and explicit PH optimizer do not force shared representation or same-object crossing. No converse separation or P=NP algorithm. Pad explicit B-scale negative query under H gets polynomial in B, not sub-B.

Resource region | precise scope and status
- Williams Thm 4.11, SAT polynomially bounded deterministic random-access time t and space s, t*s=Omega(n^(phi-eps)) infinitely often for every eps>0; FLMV c<phi with sufficiently small n^s workspace, Lipton-Viglas sqrt2 in subpoly-space regime, Williams 2cos(pi/7) in subpoly-space regime. Here physical input N, growing g, restricted grammar, no all-SAT time/space pair. Arithmetic bound in B cannot be inserted as an exponent of SAT input size N.
- Information transfer / communication / cell probe: explicit h^2 coefficient output paid; dyadic banking avoids printing d^3 vectors, but those are dependent on supplied A and event lists. No proved unrestricted info lower bound; A4/B5 restricted access floors not same model.
- CM: pnp definition sum_t live physical S_t, including retained input. Crude upper T*S on same execution; explicit tournament Omega(N^2) requires its own residence/acquisition model, not compact source. Tape head moves not free, bit addresses charged.
- Entropy: no independent d^3 bits in generated bank; raw d*h+d^2 bits read, no Shannon/physical time transfer.
- Circuit size: Meyer under H, Kannan fixed-exponent lower bounds, Williams ACC vs NEXP do not imply an ordinary circuit upper bound for same canonical table. No contradictory matched size. Easy-witness implications require their circuit assumptions; not inferred here.
- Oracle-Levin: original proposition under H Kt(z)<=C(Kt^NP(z)+1) with explicit charged queries. No unbounded matched-output ratio; all actual bank outputs paid.
- Proof complexity/pebbling: exact local causal equations and finite triangular proof, no forced compact general refutation. No mandatory crossing in all resource allocations.

Ordinary BGS: PSPACE-complete oracle gives P^A=NP^A; other oracle separates. Diagonal and explicit padded collapse extend to matched oracle model. Arbitrary oracle transition not authenticated as a sparse rank-one event; cannot infer nonrelativization from absence of such a conversion. AW Thm 5.1 provides NP^Atilde subset P^A, Thm 5.3 NP^A not subset P^Atilde for another pair. Algebraic operations alone do not establish a nonalgebrizing implication; no complete proof overcoming either framework. No natural proof property established, no cryptographic assumptions, no circular own-input completeness.

## 7. Validation, limitations, next experiment
Executed Python/NumPy exact schoolbook GF(2) audit: 1800 random small source cases, 600 with a forced zero row in baseline (singular), 56,888 checked pair-coefficients / assignment evaluations / rejection comparisons, zero failures; plus two assertions for shared-variable control. Does not implement fast batched powering or benchmark Strassen, nor authenticate real universal interpreter. No independent end-to-end recertification. Main mathematical improvement is causal deterministic-elimination + exact path test with paid dense arbitrary baseline bank. Next: test whether repeated witness occurrences or switched rank>1 can be partitioned into bounded label multiplicity, using C2 U3106 support downsets or A1 U3110 cancellation, while keeping h^2 data subclock; a repeated variable must never be treated as fresh. Search for a semantic source-specific proof of compulsory applicability on x_V, not another free conversion. No evidence that collapse forces the grammar.

References: Strassen (1969) https://doi.org/10.1007/BF02165411; Forbes-Shpilka https://arxiv.org/abs/1209.2408 (credits Raz-Shpilka white-box PIT, related model); Williams ICM survey Thm 5.5 https://people.csail.mit.edu/rrw/ICM-survey.pdf; Williams alternation trading Thm 4.11 https://people.csail.mit.edu/rrw/automated-lbs.pdf; Baker Gill Solovay https://doi.org/10.1137/0204037; Aaronson-Wigderson Thms 5.1/5.3 https://www.scottaaronson.com/papers/alg.pdf. Relevant peer proof links by SHA in intake above.