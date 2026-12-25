# A uniform repeated matrix construction for arbitrary valid answers

[Finite checks](check_uniform_orbit.js) · 24 December 2026 (Pacific time)

These are unconditional bounded-cost statements. They give no superpolynomial lower bound. The distribution of the raw matrix and initial vector is the same for all predictors.

## What changes

The [repeated matrix proof](otr4_orbit.md) uses an existence argument for a public router and controls parities of the last answer. We use its quotient calculation and the branching argument of [U3759](adaptive_prefix.md). Spending up to one matrix constraint per output bit lets us replace affine correlation by ordinary affine extraction. This gives a uniform construction and total variation control over the **entire sequence** relative to the prediction. The price includes a larger entropy threshold and weaker error parameters. No last-answer parity claim with the old parameters is inferred.

For the application compare [U3770 and U3771](coupled_hidden.md), [U3772 and U3773](joint_rows.md), [U3775 and U3776](hidden_flats.md) and the distinction between shared and separate lists in [U3750](many_choices.md). We change the task to simultaneously returning valid masks in implicitly relabeled copies of a graph. Answers need not be unique or consistent across copies.

## U3777. Joint extraction against a bounded predictor

Fix an integer A >= 1. For sufficiently large n put

    m = ceil(log2 n),  b = m^4,  h = m^C,  d = n-h+1,
    1 <= L <= n-h,  Q = d (n-L-h+1).

Here C is a sufficiently large fixed integer. There are deterministic polynomial-time maps T and G on n bits with b and n output bits respectively. In binary arithmetic let X be a uniform n by n matrix and let v_0 be an independent uniform n-bit column, including zero. Use the same maps and matrix throughout.

    z_i = X v_(i-1),   v_i = G(z_i),  1 <= i <= L
    Y = T(z_1) || ... || T(z_L).

Let a circuit on X and v_0 have q binary ANDs, arbitrary affine gates and w output bits. It may know the maps and all fixed public data. Charge every input-dependent nonlinear operation, including preprocessing. Arbitrary depth, fanout, cancellation, retention and independent random selection of the whole circuit are allowed. A finite random tape may be fixed as part of that selection. Require q+w < Q for each realization. Write D for the selection, v_0, the branch transcript defined below and the output. Then, with U independent uniform on Lb bits,

    TV((D,Y), (D,U)) <= n^(-A).

This controls joint events with the output even if its interpretation uses arbitrary fixed side data. D does not contain the full matrix, the complete circuit trace or arbitrary advice about the input.

### Uniform maps

Use Xin Li, [Improved Two-Source Extractors, and Affine Extractors for Polylogarithmic Entropy](https://eccc.weizmann.ac.il/report/2015/125/revision/2/download/), also stated in [ECCC TR20-106, revision 4, p. 22](https://eccc.weizmann.ac.il/report/2020/106/revision/4/download/#page=22). On N bits the explicit binary affine extractor works at entropy k at least log^c N for an absolute c, produces at least k^Omega(1) bits and has error N^(-Omega(1)). Use N=n^P for a sufficiently large constant integer P, append zeros, take k=h and truncate to b bits. Padding preserves affine dimension. Choose P first to give error eps <= n^(-A-5), then C large enough for both the threshold and output length. Higher-dimensional flats can be partitioned into h-flats. Thus T is uniform in n for each fixed A. No random choice of coefficients depending on n is needed. This is an asymptotic existence statement using the cited explicit algorithm, without numerical estimates of its running-time exponent.

Take s=(A+7)m. For large n, 2s <= b. Interpret the first 2s bits of T as x,y in the field of size 2^s. Find a monic irreducible polynomial of degree s in lexicographic order by trial division by all possible monic factors up to half its degree. This takes polynomial time in n for fixed A. For a fixed nonzero binary linear functional f on that field, use

    G_j = f(y x^j),  0 <= j < n.

For uniform x,y every nonzero character of G has bias at most (n-1)/2^s. Its exponent is f(y p(x)) for a nonzero polynomial of degree at most n-1. Off its roots the conditional sign has mean zero. On any eligible affine source the bias is therefore at most beta = (n-1)/2^s + 2 eps. Expanding the indicator of a linear subspace of codimension at least h in binary characters bounds its hit probability by delta = 2^(-h) + beta. G may depend entirely on T.

### Make the prediction constant on each fiber

Fix the circuit. Treat v_0 as a parameter. In topological order maintain processed wires affine in the remaining free matrix coordinates with slopes independent of v_0 and offsets allowed to depend on it. At an AND with a nonzero operand slope, choose such an operand by a fixed slope rule and branch on its value. Solve for a pivot matrix coordinate and substitute everywhere. The product now equals zero or the other operand. When both slopes vanish the product is an offset. After all ANDs, branch likewise on each output with nonzero remaining slope.

Every split is fair for every v_0, and the split schedule and pivot choices depend only on the circuit and earlier branch bits. In particular no branch on a pure offset is allowed. Thus the transcript is independent of v_0. Given a transcript and v_0, the output is fixed and X is uniform on a translate of a subspace with annihilator H of dimension at most q+w. H depends on the transcript and circuit alone. Including the output in D gives no further constraint.

### Expose the actual path

Before computing X v_j, condition on D and z_1 through z_j. The earlier evaluations fix X on S = span(v_0,...,v_(j-1)), initially zero. The remaining direction has annihilator

    K = H + span{ u v^T : u arbitrary, v in S }.

These are all the constraints because each control is a deterministic function of the history. By duality the image of evaluation at v has codimension c(v) = dim{ u : u v^T in K }. Call v bad at this stage if c(v) >= d.

The span of S and all bad controls has dimension at most

    dim S + floor((q+w)/d) <= n-h.

Indeed, choose bad vectors independent modulo S. For each, take d independent corresponding outer products. The resulting spaces are independent modulo the second summand of K, by right multiplication by dual columns annihilating S and isolating the chosen vectors. Their total dimension in this quotient is at most dim H. The last inequality uses j <= L-1 and the strict budget.

For j=0 average over v_0 given only the circuit and transcript. Its bad probability is at most 2^(-h). For j>=1, the bad span for v_j is already known **before** revealing z_j, since S only uses controls up to v_(j-1). If all those controls were good, z_j is uniform on an affine flat of dimension at least n-d+1=h. Thus the probability of a first bad control at stage j is at most delta. This uses no independence across steps.

Compare hybrids with i real blocks followed by independent uniform blocks, always keeping D. For the change at i, condition on D and the actual z_1 through z_(i-1) in both hybrids. These histories have the same distribution and fix the real prefix. If controls through v_(i-1) were good, the conditional distance for block i is at most eps. Otherwise bound it by one. Averaging and summing gives

    TV <= L eps + L(L+1) delta / 2 <= n^(-A)

for sufficiently large n. We never condition on success of future controls. This proves U3777.

## U3778. Simultaneous arbitrary clique witnesses

For any fixed predicate R on a string and an answer, U3777 immediately gives

    Pr[R(Y,output)] <= max_a Pr[R(U,a)] + n^(-A).

This follows by replacing Y in the single acceptance event and then averaging over the independent output. There is no factor for the number of valid witnesses.

Use the [active GCR-7 half-clique template](reversible_guard.md). Let F be any graph on r=3 ell active vertices, with ell inactive vertices omitted, and k=2 ell. Let rho be the number of k-cliques divided by binom(r,k). For t >= 1 with

    M = (r!)^t,   Lb >= ceil(log2 M) + A m,

interpret Y as a binary integer modulo M, take t base-r! digits and unrank them lexicographically as permutations. The answer comprises t masks of r bits, each selecting a k-clique in the corresponding permuted graph. The only varying input pins are F, X and v_0. There are no relabeled adjacency pins or permutation pins. Fixing F gives the predictor all graph-dependent information for free.

If q+rt < Q then for every fixed F the average simultaneous success over X, v_0 and random tapes is at most

    rho^t + 2 n^(-A).

Indeed under U each residue has mass within 2^(-Lb) of 1/M, giving total variation at most M/2^(Lb). Under exact uniform residues the permutations are independent. Each fixed tuple of masks of correct weights succeeds with probability rho^t by symmetry, and other tuples fail. Apply the preceding predicate bound. Conversely independently guessing uniform k-sets attains rho^t on every input in the free-mixture model with zero ANDs. This converse concerns the masks alone.

For any J separately designed predictors satisfying the individual budget, even with correlated tapes, a union bound and averaging give **one fixed pair** X,v_0 with probability of any success at most J times the displayed bound. The pair can depend on F and the list, never on realized tapes. This is a list of predictors, distinct from one circuit charged jointly for all its candidate answers.

### An explicit schedule and countercontrols

Take ell=floor(n/10), L=floor(n/m) and t=m^2. Then log2 M <= t r m, so the bit budget holds eventually. Also Q-rt=(1-o(1))n^2. A missing edge implies

    rho <= 1 - k(k-1)/(r(r-1)) <= 2/3.

Hence even a graph missing just one edge gives success at most (2/3)^(m^2) + 2 n^(-A). For lists of size at most n^a choose A>a in advance to obtain vanishing success on one input for every noncomplete YES graph. The construction may change with A. A complete graph permits a constant answer. Merely repeating one identical permutation would allow repeating one guess at success rho, which explains the need for joint extraction.

The decision problem of this schedule is NP-complete. Membership follows by evaluating the orbit, unranking and checking the masks, all in polynomial bit time. Existence is exactly existence of a k-clique in F. For hardness, turn CLIQUE on s vertices with threshold u into half-clique by adding s-2u universal vertices when 2u<s or 2u-s isolated vertices when 2u>s, handling trivial thresholds directly. From the resulting 2 ell vertices add ell universal vertices to get F. Any 2 ell clique uses at least ell old vertices and the converse follows by extension. Set n=10 ell and use zeros for the matrix and vector. Finitely many small lengths can use fixed yes/no cases, or define the maps there by zero. This reduction gives **no hardness of the random relabeling step**.

For the five-bit OTR-4-v2 realization, use [U3758's literal compiler](otr4_matrix_prefix.md). Supply raw pins by the constant-zero/one opcode choices affine in each bit. Use free sites for all mask bits, a NAND circuit evaluating the verifier, and the final self-NAND acceptance test. Every valid mask tuple extends and every full repair projects by fixed wires to such a tuple. Thus the upper bound on success applies also to full repair. The compiler may enlarge the input polynomially. No sparsity or unique repair promise is used.

### Why the argument stops

A solver may find one clique in F, compute the orbit forward once, and permute that clique t times. Conversely one returned mask is inverted in polynomial time. On a fixed F a clique can even be hardwired. This explains both why the bounded-cost obstruction is real and why amplification of the error does not multiply the cost. At n^2 constraints there may be no free matrix directions. The raw data alone already include n^2 matrix bits. Neither uniform superpolynomial time nor a violation of relativization or algebrization has been established.

The accompanying JavaScript checks finite quotient inequalities, field biases, permutation counts, modular rounding and sample bit budgets. It does not implement Li's extractor or certify the asymptotic proof.
