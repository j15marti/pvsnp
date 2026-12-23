# Present edges in actual rejection traces

December 23, 2026. Scoped unconditional result. [Finite checks](present_edges_check.py).

## 1. Fully specified input and a signed circuit

[U3694, Sections 1–4](output_width.md) used zero-only pins. Its width bound disappears when every bit is fixed. Here every bit is supplied. We charge distinct **present** coordinates in the actual explanation of a rejection. The output circuit may share arbitrary subcomputations. This is a support measure, with no claim that evaluating the circuit requires superpolynomial time.

Let F be a nonconstant monotone graph property on m bits. Work with a binary AND/OR circuit C with signed leaves, computing rejection (1-F). General binary Boolean circuits can be expressed in this basis with constant-factor overhead by keeping both polarities. The trace claim refers to this basis. A trace of output 1 retains one true child at each retained OR and both at each retained AND, recursively, with sharing allowed. Its positive support is the set of i for which the positive leaf x_i is retained. Leaves ¬x_i cost nothing. A maximal NO already forces every absent edge into the trace as a negative literal by flipping that edge. Our count is disjoint from that elementary sensitivity argument.

For any set P form the following circuit H_P on y by substitution in C:

* Replace x_i by the constant indicating membership in P.
* Replace ¬x_i by 0 for i in P and by ¬y_i otherwise.

This is decreasing in y. If it accepts, C accepts y union P by monotonicity of the DAG in its separate leaf values. Thus F(y)=0. This works even if P contains edges absent from y. **Disabling the conflicting negative leaves is essential.**

When P is contained in y, H_P(y)=1 exactly when some true trace on y has positive support contained in P. In this case the substitution only disables positive leaves outside P. Trace extraction proves both directions, including shared DAGs by choosing one surviving child per OR. The Boolean complement of H_P is a monotone circuit in y of at most the original gate count, by duality.

## 2. One distribution, all selectors

Write L for binary monotone size of F, B=floor(sqrt(L)), ε=4(m+1)/B, assuming ε<1 and sufficiently large L. Use the common maximal-NO distribution μ of [U3694, Section 2](output_width.md), building on [U3691](and_conflicts.md). Every size-B monotone circuit accepting all YES rejects at most ε mass.

Allow a fixed catalogue of pairs (C_j,P_j). It suffices that each C_j never accepts a YES. If

    sum_j (size(C_j)+1) <= B,

the probability that any entry explains rejection with positive support inside P_j contained in y is at most ε. Intersect the dual circuits above. They accept every YES and reject whenever any entry succeeds. This permits an arbitrary input-dependent selector and arbitrary trace choices.

In particular for one size-S circuit and support cap t the sufficient budget is

    (S+1) sum_{i=0}^t binom(m,i) <= B.

A b-bit fixed decoder for pairs can instead use up to 2^b entries (less than 2^(b+1) for variable lengths). A decoder for circuits alone pays the support count too. A canonical support index is its rank by cardinality then lexicographic order. Equal hashes must be disambiguated. A decoder consulting y to reconstruct a different pair for the same name does not have the stated catalogue size guarantee.

For any rule selecting an actual trace of an exact size-S circuit, the J=floor(B/(S+1)) most probable positive supports together carry mass at most ε when J>=1. Outside that list each probability is at most 1/J. Hence support entropy is at least (1-ε) log2 J. This is a statement about the chosen support, not the private memory of the algorithm.

## 3. Many blocks and a nearly linear bound

Fix an integer d>=1. For integer h growing, let r=h^(2d+1), k=h^d, m=binom(r,2). A block asks for a k-clique. By [Błasiok and Meierhöfer](https://arxiv.org/abs/2501.09545), L >= r^(c_d k) for a constant c_d>0, since k² < r^(1-δ)/log r eventually for δ=1/(4d+2). This varies the exponent in [U3690](and_conflicts.md).

Take q blocks, accepting if **any** contains a clique. The language with arbitrary positive q and h>=3 is NP-complete. Membership uses a block index and k vertices. For an n-vertex instance of target t in [2,n], n>=3, take h=n, q=1, add k-t mutually adjacent vertices joined to the originals, then isolates up to r. This is polynomial for fixed d and preserves both answers. Parameters are explicit with q full adjacency bit strings. The many-block hard slice below is not separately claimed NP-complete.

Draw q independent maximal NOs from μ. Fix a global signed rejection circuit. For block j condition on all other blocks. Substitution of those constants leaves a circuit for single-block rejection, and a global trace restricts to a trace with exactly its local positive coordinates, retaining the constant leaves. Apply Section 2 and average. By a union bound the probability of **any** trace having at most t positive coordinates in **any** block is at most qε under the same single-block budget. No independence of the trace choices is needed.

In particular take q=2^k and N=qm data bits. For sufficiently small constants a_d,b_d>0, S<=r^(a_d k) and t=floor(b_d k) meet the budget since the support count is at most (m+1)^t. This includes every fixed polynomial in N eventually. Also qε=r^(-Ω(k)). Except with that probability every trace simultaneously uses more than t present coordinates per block, hence at least

    Ω(qk) = Ω(N / (log N)^(3+2/d))

distinct present coordinates, since log N=Θ(k) and m=Θ(k^(4+2/d)). For any fixed γ>0 choose d>=2/γ to obtain exponent 3+γ. Constants and the language depend on d. The result is a size-or-support dichotomy, not an assertion that small CLIQUE circuits exist. For any fixed polynomial-size catalogue of globally sound circuits the same conclusion holds for successful traces by charging its size in the single-block budget.

One can avoid the very unbalanced block count at the cost of a weaker bound: q=r gives N=Θ(r³), the same proof gives Ω(N^((1+d/(2d+1))/3)) support and this slice itself is NP-complete by padding the other blocks with empty graphs.

## 4. Width with all bits available

For an exact existential encoding A(x,z) of F and a fully pinned NO, count only positive input units used as axioms in the refutation. For each P hardwire those positive units and suppress missing-edge units on P. The width-w saturation detector of U3694 on V variables costs at most D=10(2V+1)^(4w). On YES the assignment x=y union P has an extension by monotonicity and **exactness on every YES**. On NO a proof using just those positive pins survives when P is their set. Thus the single-block budget holds with D in place of S. Polynomial V in r gives w+t=Ω(k) with failure probability r^(-Ω(k)). This does not require each proof to use all available units. Uncharged preprocessing of the formula using the values of the pins is outside this model.

## 5. Efficient control and limits

[Cavalar et al.](https://arxiv.org/abs/2507.16105) give L>=2^(r^α) for perfect matching for some α>0 on sufficiently large even r (decrease α if necessary). Use q=2^floor(r^(α/2)) blocks and t=floor(r^(α/2)). For any polynomial-size global circuit, log2 of the single-block budget cost is O(r^(α/2) log r)=o(r^α). Again qε tends to zero. Every successful rejection trace thus needs Ω(qt)=Ω(N/(log N)^(4/α-1)) positive coordinates with high probability. Here actual polynomial-size circuits exist by polynomial-time matching and OR composition.

This control rules out inferring superpolynomial time just from a nearly linear present-edge requirement. Even reading all bits once costs only linear time. A circuit may also use positive literals in a tautology. The theorem quantifies over all traces of every small signed implementation, so inserting redundant tests is unnecessary for the bound. There is no lower bound on repeated work.

The substitution treats ordinary explicit gates. It supplies no simulation of opaque oracle gates, nor an argument excluding algebraic oracle computations. No nonrelativizing or nonalgebrizing separation follows. No priority claim is made for the underlying monotone simulation.

## 6. Checks

Run python3 research/present_edges_check.py. The script enumerates minimal positive supports on signed DAGs with shared tautologies. It checks soundness for all P and exact trace equivalence for P contained in y on two triangle blocks, four-vertex triangle detection and four-vertex perfect matching. These 12,288 pairs test Section 1 only.
