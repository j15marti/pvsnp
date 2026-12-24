# GCR-7 on simultaneous grids

[Two-grid reduction](forest_overlap.md) · [Checks](grid7_check.py) · [Ledger](grid7_index.csv)

This applies GCR-SAT v7, Mixed queries and coupled overwrites, construction guide 07, pp. 1, 12 and 18–19. It is a specialization, not a change to v7. The [prior forced-bit search argument](gcr_search/GCR_search.tex) motivates the last section. No unrestricted separation or priority claim.

## Profile and actual trace

Use an n by n board with a row permutation L(i,·) for each i and an availability mask. Bits X_ij select enabled cells exactly once in each row, column and symbol L(i,j). This is the NP-complete simultaneous-grid problem in the linked reduction. Use menu {1,2} for 1+X_ij, equality of each group sum to n+1, and equality to 1 on disabled encoded cells. All sums here are ordinary integers. A prefix can impose extra cell prohibitions. Linear-size binary counters or explicitly written sums suffice with polynomial index cost.

For public affine probes b_j(X) over GF(2), take two independent free witness bits r_j,s_j per round. Initialize c=0. With the previous state frozen, write R=r_j XOR c, S=s_j. At base 00 with unit masks, use

$$G_j(p,q)=Rp+Sq+(b_j(X)+R+S)pq$$

over GF(2). The address bits are R,S,b_j+R+S. Commit once using table (0,1,1,0,1,0,0,1), in ascending address order. The new c is b_j(X). The last c is reported, with no extra final checks. One accepting witness supplies the entire trace. The same matching admits four addresses per round, with the previous output affecting the next address. Every chosen compatible address history can be realized by choosing the masks recursively.

**Shortcut.** The final answer bypasses all earlier rounds. Even recovering the whole vector of b_j from X costs only a polynomial number of XORs for explicitly listed masks. The construction deliberately tests how much the mixed address itself forces. It does not require a solver to use that address. In particular this is the mixed-query profile, not a lower bound for the separate coupled-register benchmark. The prime execution ledger is external.

## Exactly how many false candidates survive all affine promises?

For nonempty matching set W define a survivor as a Boolean candidate Y giving the correct value for every affine form constant on W. These are precisely the points of aff(W) over GF(2). Translate by one witness. The surviving differences are the double orthogonal complement of the span of all witness differences. Thus even adaptive choice of forced affine tests on the unchanged W cannot separate these points. This concerns candidate evaluations. A predictor on unpromised questions need not evaluate any common candidate.

Use n=4b and b disjoint order-four XOR squares. Inside each block L(i,j)=i XOR j in local coordinates, with separate symbol sets. Disable cross-block cells and extend each row to a permutation on the unused symbols. Then

$$ |W|=8^b,\qquad |\mathrm{aff}(W)|=64^b,\qquad
\#\text{invalid survivors}=64^b-8^b.$$

**Proof.** Every permutation of the four two-bit words has the form j=Ai+t because the 6 invertible matrices times 4 translations exhaust 24 permutations. A transversal also needs I+A invertible. Exactly two such matrices exist, the two 3-cycles on nonzero vectors. Write these as A and A², with A+A²=I. Each family of four translates partitions the cells. Each translate in one family meets each translate in the other in one cell since A+A² is invertible. A linear dependence between their eight incidence vectors therefore forces the two coefficients at each intersection to agree, so all eight coefficients agree. The only nonzero relation is their total sum. It has even weight, hence the affine dimension is 6. For products, vary one block at a time to span the direct sum of the difference spaces. This proves the counts even for affine queries mixing all blocks and free mask bits (free bits factor out).

## Degree two is sufficient for candidate consistency

For any nonempty two-grid instance the forced affine equations include group parity one and all disabled cells zero. Add forced products X_e X_f=0 for each distinct pair sharing a row, column or symbol. Every group has at most one selected cell and odd parity, hence exactly one. This describes W exactly for candidate evaluations. At most 3n binom(n,2) pair tests suffice, and each product can be the mixed difference of G(p,q)=pq X_e X_f. Together with the example, degree two is sharp for this task. This does not make a predictor supply a jointly consistent candidate. All these known forced values can be returned without finding one.

**Sharing check.** The block family itself has an easy solution: use the same fixed linear map A in each block with zero translation. One can evaluate every promised terminal query on this witness. Exponential survivor counts cannot be charged as computational work. The result is a bound on information from affine identities alone.

## Turning a failed search into a forced error

For an arbitrary grid, retain the current mask and process one row at a time. Split its remaining columns as evenly as possible into two parts. Query the parity of the selected cells in the first part through the profile above. Keep that part on answer 1, otherwise keep the second. Whenever the mask has a solution, both answers are safe if both parts extend, and the only safe answer is forced otherwise. Each mask change is a new instance. The procedure needs at most n ceil(log₂ n) predictions, followed by full verification. An empty initial row gives immediate rejection.

For any total candidate predictor (including arbitrary behavior off promise), a failed reconstruction on a satisfiable board has a first step losing the last extension. At that step every witness forces the opposite answer. To locate it given the full correct extension-status sequence is immediate. Computing that sequence for an arbitrary failed candidate is not free. In particular an original witness might have been discarded earlier while other extensions survived.

A polynomial-size predictor yields polynomial-size decision circuits by unrolling, with all mask updates, query construction and verification charged. For uniform polynomial-time predictors the equivalent decision consequence is P=NP. Conversely under P=NP we can find a witness by self-reduction and evaluate the declared trace. The nonuniform converse uses polynomial-size decision circuits and the same self-reduction. With bounded fan-in and polynomial exposed inputs and reports, the v7 canonical cost 3T+2D remains polynomial for these constructions. No lower bound follows from counting separate calls to a hypothetical optimum. The new issue would be forcing the first bad mask change despite an arbitrary globally consistent selector. No nonrelativizing or nonalgebrizing separation follows.
