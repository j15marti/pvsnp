# A square-root lower bound for residual groups in universal SAT search audits

24 December 2026. Unconditional for the encoding and cost model below. This obstructs the proposed JMCAR-10 subpolynomial compression route. No separation or priority claim.

## Strict growth by one fresh product

At length N >= 2 set b = floor(log2 N). Parse floor(N/(3(b+1))) three-literal clauses, each literal having one sign and b index bits. Ignore trailing bits. Allow repetitions. All indices 0 through 2^b-1 are legal. Output one assignment bit per index. This is ordinary padded 3-CNF search. Any formula on m clauses after renumbering fits in O((m+1) log(m+2)) bits by adding tautologies. The decision language is NP-complete.

Let s(N) be the minimum binary AND count of any circuit producing a valid assignment on every satisfiable input, arbitrary elsewhere. All affine maps over GF(2), constants, fan-out and wiring are free. Full cancellation and redesign are allowed.

**Lemma.** For all sufficiently large N and 2 <= L <= N/4, s(N) >= s(L)+1.

The slots at N accommodate all L slots and five extra clauses. Indeed x/(1+log2 x) is increasing for x >= 2, and the L slot count is at most L/(3 log2 L). There are at least three fresh indices. Copy the old slots, zero-extending indices. On three fresh variables X,Y,Z use two repeated-literal unit clauses forcing X=u and Y=v via their signs and the three clauses for Z=X AND Y. Fill remaining slots by tautologies. This is an affine substitution in the old input and u,v.

In a topological affine/AND normal form consider the first AND having an operand with nonzero u or v coefficient. Such a gate must exist because at any fixed satisfiable old input the Z output is uv. Earlier ANDs are independent of u,v. Set the other fresh bit to zero and solve for the chosen fresh bit to make this operand zero. The substitution uses only old inputs and already computed gates, with free affine wiring. Delete the gate and recover a valid old assignment for every satisfiable old input. This proves the lemma even when the deleted gate fed arbitrarily many descendants. In particular s(N)>0 eventually.

## Universal audits and elimination

Fix any total surjection from d-bit strings D onto all normalized search circuits of cost below s(N). A universal auditor outputs a formula X(D) and valid witness Y(D) such that the decoded circuit fails on X(D). Such a finite auditor exists by minimality. Any selector valid throughout the range of X needs at least s(N) ANDs: otherwise apply the auditor to a description of that selector. This remains true of the auditor projection of a joint DAG with other outputs.

For completeness, linearize each auditor AND as a triple (u,v,t) with t=uv. The two operand equations per gate and the challenge output equations are affine in D and the triples, as are Y's outputs. Eliminate D by Gaussian elimination. On a given challenge x in range, the remaining equations are Bq=h(x) on the concatenated triples q, with h affine. Retain independent coefficient rows only: discarded dependencies hold on the right because x is in range. Every solution respecting the products lifts by affine back substitution (free variables zero) to a real evaluation by acyclicity, hence to a valid witness.

For group i let S_i be the four possible column contributions to Bq, including zero. For any subset J of groups put U=span of their contributions. Suppose U has a basis of contributions drawn from distinct groups of J. This includes the empty set and every J minimizing

    number of groups outside J + dim U.

Indeed for each H contained in a minimizing J, dim span(S_H) + |J minus H| >= dim U. The independent partial transversal formula (Rado/Perfect, or vector and partition matroid intersection) gives the required basis. Here S_H denotes the union of the indicated sets.

Project modulo U, retaining p outside groups. The quotient equation has at most 3p independent rows since each group has three columns and its four states span all three local coordinates. Solve for all outside triples, including their product bits. Subtract their contributions from h(x). The remainder lies in U. Expand in its chosen basis and multiply each representative's constant triple by the corresponding coefficient, setting unused inside groups to zero. This is affine and respects all products. Thus p=0 is impossible when s(N)>0.

## Packing the inversion formula

**Theorem.** Every such auditor and every admissible J leave p = Omega(sqrt(N)) groups, at every sufficiently large N.

The quotient has at most 3p linear equations on 3p bits plus p product constraints. Implement the fixed linear map in O(p^2/log(p+2)) binary XOR gates by splitting inputs into blocks of max(1,floor(log2 p)) bits, precomputing every subset XOR within each block by extending smaller subsets, then combining one wire per block per row. Both stages meet the claimed bound. This is the classical Lupanov blocking argument.

Encode each XOR by four clauses and each product by three. Constrain row outputs by repeated-literal units with signs affine in x. Constants can use a fixed unit. The formula has O(p^2/log(p+2)) variables and clauses, so fits the exact slot encoding at some L <= C(p+1)^2 for an absolute C, including index bits. The entire input map is affine, since the skeleton is fixed. A minimum length-L selector supplies the outside triples on every challenge in range. The preceding affine lift gives a selector on that range, so

    s(N) <= s(L).

Strict growth forces L > N/4. This proves the bound. In fact any affine reduction with affine output recovery (also allowing the original challenge as side input) to one shorter SAT search call obeys the same length obstruction.

For other encodings the same packing argument gives L >= N at strict record lengths of their own search complexity, provided their template construction and recovery are affine and permit this packing. No transfer to all lengths of arbitrary encodings is claimed.

## Scope and checks

The proof charges one eliminated AND only once, with no per-use charge. The N-bit problem is static. No construction time, description size or full Boolean gate upper bound follows from free affine maps. Polynomial-time SAT would give polynomial-size auditors, with no subpolynomial bound on p. The proposed compression cannot follow just from minimizing an auditor at any fixed length. Deriving it under P=NP would already require a contradiction with this unconditional theorem. No nonrelativizing or nonalgebrizing separation follows.

For a numerical check, at N=4096 there are 105 slots, versus 31 at L=1024. The extra five slots leave 69 tautologies. The elimination proof works also when the earlier gates used in the fresh-bit substitution compute nonlinear functions of the old formula.

References: [linear circuit blocking](https://pmc.ncbi.nlm.nih.gov/articles/PMC5432968/), [matroid intersection and Rado's theorem](https://page.math.tu-berlin.de/~felsner/Lehre/SemMatS/Literatur/Schrijver-41%3AMatIntersection.pdf). Related project control: [adaptive products](adaptive_products.md).
