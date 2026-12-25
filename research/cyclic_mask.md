# Cyclic clique masks, preparation cost and a full-image test

24 December 2026, Pacific time. [Finite checks](check_cyclic_mask.js).

Here one proposed mask determines the forbidden edges that test that same mask. A solver is free to choose the entire witness. In particular it can choose the bits that enter the challenge computation. We give a two-sided estimate for preparation, an additive gate bound and a countercontrol for interpreting image rank. These are scoped results, with no class separation or literature priority claim.

## U3783. A witness-dependent repair with many solutions and sparse affine sections

Use binary arithmetic. Let H be a graph with u nonempty independent parts and s vertices in a fixed layout. The underlying child task is to return one transversal clique, with no NO obligations. Use s <= N^(1/3) and an N-bit string Z. Introduce a center, h pairs and t triples. These are new parts, each independent internally. Join every two distinct parts completely except that the original H edges between old parts are unchanged. The target K=u+1+h+t requires one vertex per part. Write W for the full membership mask, w=s+1+2h+3t. There are no free hidden variables outside that mask.

Fix a deterministic polynomial-time binary affine extractor E on M=N+w bits with b=4t output bits, error eps on every uniform affine source of dimension at least h. The parameters below give examples. Interpret E(Z,W) as an integer modulo 3^t, with t base-three digits d_i. Delete the edge from the center to option d_i of triple i, simultaneously for all i. Accept just when W is a K-clique after these deletions. This is an ordinary polynomial-time predicate. It evaluates the submitted W once and solves no implicit equation during verification.

This changes [U3779](edge_repair.md): here the deletions depend on the answer and we ask for **one** mask. In the [active GCR-7 convention](reversible_guard.md), for ell >= max(w,K) join 2 ell-K universal vertices forming a clique, then add isolates to reach 3 ell active vertices and ell inactive vertices outside. Every 2 ell-clique uses the added universal vertices and projects to K old vertices. The extractor uses the unpadded mask. This is an implicit witness-dependent verifier, not ordinary clique on a supplied edited adjacency matrix. The literal five-bit OTR-4-v2 realization uses [U3758](otr4_matrix_prefix.md) with raw affine opcode pins, free W sites, a NAND verifier and the final self-NAND acceptance test. Its full repairs project to W. Size and internal wire count of the compiled frame can be much larger than N.

Put

    rho = (2/3)^t,   e = eps + 3^t / 2^(4t),
    l = rho-e,       a = rho+e,      d = h+2t.

Assume l>0, a<1/2 and d<=N.

1. Fix H, a child solution, Z and even the choices of all t colors. Between l and a of the 2^h pair completions, as fractions, are valid. In particular every child solution extends at every Z. Conversely a valid mask always projects to a child solution.
2. For fixed H, on **every** affine flat of dimension at least d in the joint (Z,W) space, the accepting fraction is at most a.

For the first claim the complementary pairs make an affine h-flat at fixed colors. Uniform b bits reduced modulo 3^t differ from uniform residues in total variation at most 3^t/2^b. Exactly 2^t residues avoid the specified colors. Apply extraction. For the second claim, partition the flat by the first two membership bits of every triple. Nonempty cells are affine of dimension at least h. Valid masks in each cell must have a fixed color tuple, since the third bit is determined for a one-hot triple. If a pair of bits is malformed no assignment can pass that triple. Ignoring the remaining validity conditions only increases the upper bound. Apply the same estimate cell by cell. No conditioning on the mask already being a clique is used.

The decision language is NP-complete. Reduce 3-SAT to the graph of literal occurrences, one part per clause with edges between compatible occurrences in different clauses. Take N polynomially large in the graph size and Z=0. The two implications above prove correctness. Finite small sizes can be avoided by fixed padding. This is standard SAT hardness transferred to the verifier. The extracted challenges alone do not establish hardness of any fixed-H family.

### Parameters and sources

The proofs use only ordinary affine extraction. In each regime M<=2N eventually. Padding by zeros preserves dimension and truncation cannot increase statistical distance.

* Short masks using older results. For any fixed integer c>=1 take t=c ceil(log2 N), h=ceil(log2 N)^C with C sufficiently large. The affine extractor parameters used in [U3777](uniform_orbit.md), from [Li, ECCC TR15-125 revision 2](https://eccc.weizmann.ac.il/report/2015/125/revision/2/download/) and stated in [TR20-106 revision 4, p. 22](https://eccc.weizmann.ac.il/report/2020/106/revision/4/download/#page=22), give k^Omega(1) output and inverse polynomial error at entropy k above a polylogarithmic threshold. Pad first to N^P for a sufficiently large constant P to get error <= N^(-2c-2), then choose C for the entropy and output requirements. Here e=o(rho). The construction may depend on c.
* Exponential preparation using [Li, ECCC TR10-064](https://eccc.weizmann.ac.il/report/2010/064/). Fix a small rational rate 0<delta<1/20, take h=ceil(delta N) and t=floor(lambda N) for a sufficiently small positive rational lambda<delta. Apply the constant-rate binary affine extractor at rate delta/2 on 2N bits. Linear output and exponentially small error allow 4t output and error <= 2^(-2t). Again e=o(rho). The mask fraction can be made arbitrarily small by choosing delta first, at the cost of changing the constants.
* Additional parameter specialization using the recent [Li and Zhong preprint, Theorem 1.3](https://arxiv.org/abs/2610.02407), without independent verification of its construction. At exponent 1/2 and one tampering the stated entropy threshold is O(M/log M), output floor(sqrt(M)) and error <= 2^(-sqrt(M)). Use the ordinary marginal by dropping a tampered output after a fixed nonzero translation. Take h=ceil(N/sqrt(ceil(log2 N))) and t=floor(sqrt(N)/8). Then w=o(N) and e=o(rho). Neither of the preceding regimes depends on this preprint.

All claims are for sufficiently large sizes in the indicated families.

## U3784. Internal gate dimension, additive transfer and preparation

Let D=N-d+1. Fix a YES core H. Any deterministic XOR/AND circuit on Z with fewer than D binary ANDs succeeds on at most an a fraction of Z, even with H and an optimal core witness hardwired. Mixtures independent of Z obey the same average bound. All affine gates, constants, fan-out, sharing, cancellation, retention and redesign are allowed.

Indeed use the slope splits of [U3759](adaptive_prefix.md) and [U3780](edge_repair.md). In topological order keep wires affine in remaining Z coordinates. Whenever an AND has an operand of nonzero slope, branch on its value, solve for a pivot and substitute in every occurrence, leaving zero or the other operand. An AND whose operands both have zero slope is an offset. On a path of j splits, Z is uniform on an (N-j)-flat and W is affine on it. The **graph** (Z,W(Z)) is an affine flat of dimension N-j because it retains Z. Thus each path with j<D has success at most a. Importantly we need not guess or freeze the h pair choices, the core mask, or all alternative witnesses.

### Rank outside the submitted answer

For fixed H, compare functions on the whole Z cube. For any deterministic circuit with average success greater than a, the dimension of its AND labels modulo affine inputs is at least D. Otherwise remove dependent labels by affine substitution into later gates and outputs, in order, as in the [HC69 gate-rank theorem](../latex/HC69/HC69.tex) and [U2810](https://github.com/j15marti/pvsnp/blob/b3521aeddb99166eb491639c784e0bc7e1400a04/research/three_spine_agents/C4_cas_diagonal_magnification/2026-12-15_085125Z_adaptive_quantified_nonlinear_flag_and_strategy_census.md). This gives a circuit with the same W and fewer than D ANDs. The argument applies to every output simultaneously.

Even after quotienting by the span of **all submitted mask bits** as well, the dimension is at least D-w. For an exact solver it is at least D-h-2t-(s-u), since the one-hot relations eliminate one coordinate per part. The short-mask regimes therefore require N-o(N) independent internal nonlinear functions outside the answer. These are ranks of each solver's own signals. No particular list of functions is prescribed across solvers. The claim concerns the compact mask, not the entire expanded OTR trace.

### Additive statement with a variable core

Let B(p) be minimum maximum AND cost in an input-independent mixture returning a child solution with probability at least p on each YES H in a fixed layout. Assume a nonempty YES domain. If a q-gate mixture for the cyclic task has success at least p>a on uniform Z for **each** such H, then

    q >= D+B(p).

Keep H symbolic in the splits. The slopes and choices depend only on the circuit and preceding split bits. Offsets can be nonlinear in H. The path distribution is common to all H since each split is fair under uniform Z. For every H, the low paths have mean success at most a by the graph argument. If g is the common high mass then p <= (1-g)a+g S_H, giving g>0 and conditional high success S_H>=p. Condition on these high paths and fix remaining coordinates by independent uniform bits. Reconstruct pivots using affine operations on earlier surviving offsets and remaining coordinates. Earlier offsets have zero free slope so there is no cycle. Project the answer to H. This uses at most q-D ANDs, proving the assertion. The bounded generator of [U3782](shared_views.md) applies under its stated sampling and slack hypotheses. Its generator cost remains external.

### Sharp preparation estimate

Allow any L separately designed circuits, each below D, followed by an arbitrarily powerful selector of one **unchanged** answer. Even correlated random tapes independent of Z are allowed. On uniform Z success is at most min(1,L a). Consequently one fixed Z has success at most L a over the tapes. Uniform sampling of Z gives a randomized counterexample procedure for explicit deterministic lists, with failure to find an error at most L a per draw. A YES certificate can be generated from a known child solution by random pair trials in expected at most 1/l trials, which can be expensive. Failure checking itself needs only mask verification on a known YES core.

Conversely for fixed H, preselect a core solution and colors and draw L independent constant pair patterns. On every Z the chance that some candidate works is at least 1-(1-l)^L. Thus the best one-candidate worst-input mixture success lies between l and a, and constant target success costs Theta((3/2)^t) candidates when e=o(rho). For exact deterministic coverage, L >= 1/a is necessary and L=ceil((N+1)ln(2)/l) suffices by a union bound over the 2^N strings. The selection procedure and the storage of a deterministic list are not free computational upper bounds for the search task. A single larger circuit may produce an entirely new candidate.

## U3785. Full output image with no large affine section

For a fixed H set

    Phi_H(Z,W) = Z if the cyclic mask passes, and 0^N otherwise.

This polynomial-time map has image all of F_2^N on YES and {0} on NO. This is a statement about the image as a set, not about coefficients of a linear operator. Compare the [M49 rank-gap countercontrol](https://github.com/j15marti/pnp/blob/main/research/agents/algebraic-sat-contraction/2026-12-06_M49_CBK_RANK_GAP_ADDENDUM.md).

On **any** flat in (Z,W) of dimension >=d where Phi_H is affine, it is identically zero. Otherwise a nonzero affine output coordinate is one at least half the time, contradicting U3783 since a<1/2. In particular a YES instance has no affine right inverse on any output flat of dimension >=d. A right inverse there would be injective with an affine image of the same dimension on which Phi_H has positive rank.

Every nonzero coordinate of Phi_H has Boolean degree at least log2(1/a) by the binary degree-support inequality (compare [U3300](https://github.com/j15marti/pvsnp/blob/f1f3d897482a45a80ae1134a66af8ca188ecdbfb/research/three_spine_agents/B3_lsc_compact_mask/2026-12-17_093238Z_sparse_rank_quadratic_sharpness_and_affine_pivot.md)). For completeness a nonzero polynomial of degree r is one on at least a 2^(-r) fraction: take a variable in a degree-r monomial, then its Boolean derivative has degree r-1, so on every pair with derivative one at least one endpoint is one. Induct from constants. Also every split path of an exact joint Phi circuit containing a nonzero output takes at least M-d+1 gate splits by the same affine-flat argument on the M raw bits.

This distinguishes three readings of a SAT-controlled rank test.

1. Full image versus zero image is easy to realize even by the simpler map (Z,y) -> V(H,y) Z for the ordinary verifier V. With that simpler map, fixing one valid y gives a full affine section. The cyclic example prevents such a section.
2. If the promised image-rank gap instead comes from a polynomial-time evaluable map of constant Boolean degree on polynomially many bits, SAT is in P. Evaluate the map on all inputs of Hamming weight at most the degree, with H fixed. These vectors span the output image linearly since all coefficient vectors are sums of these evaluations by Boolean interpolation. Compute the rank by elimination. For affine hull dimension first subtract the value at zero. See also [U3265](https://github.com/j15marti/pvsnp/blob/f0cd455ed1982cde928c2f7289a3d1dd002db588/research/three_spine_agents/B3_lsc_compact_mask/2026-12-17_072847Z_sparse_rank_gate_graph_projection_annihilators.md).
3. If on YES every proper subspace is escaped with known inverse-polynomial probability under an efficient sampling law and on NO the image span is proper, SAT is in RP: take independent samples in N groups, enough per group to make the chance of no increase from a proper current span at most 1/(2N). Accept only at full rank. For the cyclic map under uniform (Z,W), even reaching any nonzero output has probability at most a.

The map gives no general circuit lower bound beyond the dimension consumed by the splits. The classifier itself runs in polynomial time. If P=NP, ordinary prefix search finds a valid mask in polynomial time. Exponentially large lists of bounded candidates are compatible with this possibility. No oracle-barrier conclusion follows.
