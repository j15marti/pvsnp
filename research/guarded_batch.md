# Fixed-prefix guarded edits and the number of editable GCR-7 rows

24 December 2026. Scoped results in the reversible [U3710](one_pin.md) interface. A single initial lane p is pinned to zero. Terminal parity must be one. Gate lists are explicit. Each native row is a local NOT, CNOT, or Toffoli. The constructions use no fixed workspace bits. Compare [U3716](internal_edit.md), where one native NOT is enough when the common prefix is allowed to depend on the formula.

## A single common prefix for every source formula at a size

Fix an integer n and list all possible normalized clauses on n Boolean variables with widths from one to three. Use a descriptor u with one inclusion bit per clause and a validity bit. Its length M is O(n³). Let V(u,x) require the validity bit to be one and each included clause to accept x. It is a uniform CNF with clauses of width at most four. A given 3-CNF is put into this format by relabelling its variables and setting the corresponding inclusion bits. The reduction charges the full padded descriptor and the explicit native rows. No tasks are hidden in an operation label.

Use the borrowed-workspace compiler of U3710 to implement A as p←p XOR zV(u,x), leaving the selector z, descriptor, witness lanes and all borrowed lanes unchanged. The formula for this toggle adds one unit clause on z. The compiler applies to width-four clauses by the same De Morgan construction with at most two AND levels per clause. Any additional layout padding just adds free lanes. Use a separately compiled guard E_0 that toggles z iff u=0. Routing the target to z and restoring workspace uses the reversible gates of U3710. The common suffix is A inverse followed by an affine parity gather G, which makes terminal parity equal to the value of p entering G.

For the selected public descriptor d, perform at the cut

    E_0, J_d, E_0, J_d inverse.

For each bit d_i, the corresponding row of J_d is a NOT on u_i if d_i=1 and a NOT on a dummy lane otherwise. The guard is independent of the dummy lane, which it may use as restored borrowed workspace. There is always a native NOT in every slot. The two J lists are paired so the dummy and descriptor return to their original values. At d=0, J_0 commutes with E_0 since it changes only the dummy. The two guards cancel exactly, giving a certified base NO. For general d the cut operation toggles z by [u=0] XOR [u=d].

The full terminal parity is

    p XOR V(u,x)([u=0] XOR [u=d])
      = p XOR V(u,x)[u=d].

The first equality follows by evaluating the forward prefix and the inverse suffix on the two selector values. The second follows from the validity bit and is valid also at d=0. For each d with validity one, the edited circuit is YES iff the corresponding CNF is satisfiable. Its witnesses are exactly u=d, satisfying x, and arbitrary selector and workspace with the original pin p=0. In particular, the witness sets for distinct descriptors are disjoint, regardless of solver reuse. Every satisfying x extends efficiently. Verification is polynomial by forward simulation, and the backward characterization localizes any accepted witness to the descriptor fiber. This is an NP-complete family with one common prefix and suffix for all n-variable formulas. The only changed native rows, relative to the common base at that size, are exactly twice the Hamming weight of d. The base also uses the same row count as the edited instances.

The guard is a state-dependent flip, so U3716's global translation period subspace does not classify this batch. The full cut change still has an explicit polynomial-size circuit. A solver can decode the public edit slots, recover the original CNF, solve it directly and reuse the compiler for every challenge. No construction here forces expensive preprocessing. A uniform polynomial-time setup followed by a uniform polynomial-time online solver for this family would imply P=NP. If the setup has arbitrary running time but leaves only polynomially many bits and the online solver is uniform and polynomial, the retained state serves as advice and would imply NP⊆P/poly. In the advice statement, allow one setup state for each relevant n under the polynomial length bound and charge the entire advice string.

The inclusion bitmap makes the first proof local to each clause. An alternative uses O(m log(n+1)) descriptor bits for m padded clause slots, using a validity bit and three signed addresses per clause. Redundant slots can be tautologies. For each address, a polynomial-size Boolean formula takes the OR over i in [n] of the address-equals-i test AND the requested literal of x_i. It returns zero for an invalid address. If malformed descriptors need to be excluded, also require each address to be in range. The complete verifier has AND depth O(log(n+m)) after balancing its AND and OR trees. The borrowed-bit construction of U3710 therefore still gives polynomial native size. This variant bounds the edit count by O(m log(n+1)) for every descriptor, with no change to the cut identity.

## How a small number of altered native rows limits a fixed-template language

Suppose there is a canonical encoding with no free padding or ledger fields. For each size parameter s at most B, the encoding admits at most polynomially many public templates, each with polynomially many row slots and polynomially many possible native rows as replacements, all bounds measured as functions of B. The size parameter is bounded by the length of the encoding. For example, charge explicit rows and width. Restrict a valid instance of length at most B to at most e(B) changed rows, with e an explicitly bounded nondecreasing budget. The number of distinct possible YES strings of length at most B is at most

    (B+2)^O(e(B)+1),

by choosing a template, edit locations and replacement rows. Count distinct strings, including any edit description metadata. A canonical ordered edit list works as well as a canonical dense row encoding. This argument does not extend to a giant row alphabet, arbitrary template descriptions, or uncharged free provenance fields.

If e is constant, this is sparse. By [Mahaney's theorem](https://arxiv.org/abs/1610.05825), a polynomial-time many-one NP-hardness proof for such a language would imply P=NP. In particular one cannot freely combine the varying-prefix one-native-edit reduction of U3716 with a single fixed base at each charged size and retain the same unconditional NP-hardness classification without resolving P versus NP.

The sparse-set pruning argument gives a quantitative form. Suppose SAT has a polynomial-time many-one reduction f to the restricted language. For SAT inputs of length n, take a polynomial B(n) bounding the images of the restricted subformulas and of disjunctions of pairs of those formulas. Keep a list of partial assignments expanded by one variable at a time. It is sufficient to retain a list on which the existence of a satisfying completion agrees with that of the whole current list. If there are more than t+1 candidates, where t bounds all YES strings up to length B(n), choose one residual formula L_1. Compute f(L_1 OR L_i) for t+1 other residuals. Equal images for L_i and L_j permit dropping one of those two. Either L_1 is satisfiable and retained, or both residuals have the same satisfiability value. If all images are distinct, at least one is NO and hence L_1 is unsatisfiable, so drop L_1. This process does not evaluate membership in the target language. Continue to full assignments and evaluate directly. It takes (t+1)^O(1) times a polynomial in n, with t=(B(n)+2)^O(e(B(n))+1). Thus O(log B) changed rows would give a quasipolynomial SAT algorithm if that restriction were many-one NP-hard. This is a reduction consequence, with no unconditional time lower bound or hardness hypothesis.

## Scope and checks

Building forward constructs a fixed public verifier and many disjoint witness fibers. Building backward recovers a source satisfying assignment from any valid initialization. The fixed-prefix family escapes the affine-translation classification using an equality-controlled flip, while the sparse count limits attempts to replace its descriptor by constantly many native edits. The pruning proof uses standard self-reducibility and counting. The circuit construction is explicit but no nonrelativizing or nonalgebrizing separation follows.

Use the exact public template identity and ordered edit list for provenance. Resolve any hash collisions by verifying the whole key. No hash property or provenance update is assigned a lower-bound role.

[Finite checks](guarded_batch_check.py) compare eight descriptors over all 32,768 complete initial states of a small native template, including the all-zero cancelling edit and a valid contradictory descriptor. They test the formula for terminal parity and disjointness of the accepting fibers.
