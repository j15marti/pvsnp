# Feedback consistency with adaptive reuse

## Scope and construction

This is a Boolean core for the proposed OTR-4-v2 merger. The precise interface used here combines OTR-4C local records and the routed frame in [the v4 note](otr4.md). No claim about other versions of the syntax is required.

Over F2 take an invertible h by h matrix M. With fixed target t and free h-bit words u,x,y impose

    Mx + y = t + q(u).

For example q_i(u) is a mux selected by u_i between two different products of other coordinates, choosing distinct pairs per row for h large. These addresses can be irregular. Every subset of j output equations has exactly 2^(3h-j) solutions by solving for the corresponding y bits. All solutions can be found parametrically by choosing u,x freely. In particular each fixed u gives a uniform distribution on 2^h valid pairs. Alternatively pin x,y and u as input data. This gives a decision family with both outcomes. Measure the decision circuit on these logical input bits, after substituting the pins. With a single free target and all words existential the decision is trivial.

For explicit feedback use free identity wires (double negation cycles), NAND evaluation, and one wire per test satisfying z_i = NOR(pass_i,z_i), implemented with acyclic intermediate gates given z_i. Passing forces zero, failing has no fixed point. NAND uses field 00000 with duplicated operand choices. For the v4 routing convention put zeros at 0,1 and before each odd data row as in the linked compiler. Field 11111 on three identical operands gives zero by the exactly-two table. Induction forces all padding zero and every data route contributes zero. If a fixed weight on logical rows is needed, append one negation per data wire, also padded, counting the equal copies appropriately. This embedding assumes repeated pins and those two constant opcode fields. It neutralizes the extra route. The dense matrix costs O(h^2 log h) bits with explicit addresses. The lower bound below is on the projected relation or pinned decision, never on the time required to return one witness.

## All cuts

Put H=[M I] and D=ceil(2 sqrt(h)). There exist invertible M such that every p by p submatrix has rank at least p-D. For a uniform matrix, deficiency at least D requires a choice of p-D spanning columns with the others in their span, probability at most 2^(h-D^2) for p>=D. Union over at most 4^h choices. Invertibility has probability product over i=1..h of (1-2^-i), at least 1/4 by separating the first factor and using the union bound on the rest. This proves existence for sufficiently large h.

For any m columns of H, rank is at least min(m,h)-D. For m=h project away the selected identity columns and use the square bound. Delete or add columns for other sizes. For S of size between 2h/3 and 4h/3, complement T, put

    k(S) = rank H_S + rank H_T - h >= 2h/3 - 2D.

On uniform valid pairs at fixed u,t the partial syndrome H_S w_S is uniform on an affine space of dimension k(S), by intersecting the two images after translation. Each attainable syndrome has equal fiber size by linearity.

## Adaptive context bound

Consider any sound fan-in-two AND/OR DAG with negations at leaves on the 2h bits w=(x,y). Sharing is unrestricted. Assume smooth ORs (same syntactic support on each child), enforceable with tautologies at polynomial overhead. Measure the following property on the resulting circuit. A nonempty sound root uses every bit since H has no zero column.

On an accepting input follow a true OR child and the larger-support AND child until first reaching support at most 4h/3. This gate g is balanced since an AND child chosen this way has at least half the parent support. For its support S, freeze outside bits to their current values. The conjunction of all sibling requirements at AND steps on this path is a function C on S. It is true on the current inside assignment. Whenever g and C are both true, the root accepts by propagation. This works even for reconverging gates.

Call the path cheap at degree d if C agrees on the accepting set of g with a multilinear F2 polynomial of degree at most d. In particular d distinct reread bits suffice, and the bits may vary by path and input. Affine dependencies may involve arbitrarily many bits.

For each different partial syndrome served cheaply through g choose one representative and its polynomial. On the representative inside assignments the evaluation matrix is the identity. Indeed a cross entry of one would combine a different syndrome with the frozen outside bits and cause a false acceptance. Hence the number of such syndromes is at most the dimension of degree-d polynomials on S. For L gates the probability of acceptance with any cheap balanced path is at most

    L * sum_{i=0}^d binom(floor(4h/3),i) * 2^(-2h/3+2D).

Use the union bound over gates, never over paths. This holds for each sound random tape and hence in expectation. At d=floor(h/16) the binomial sum is at most 2^(0.37h) for large h by the standard binomial bound (em/d)^d with m=floor(4h/3). Thus polynomial size and pointwise RP success imply that on at least 1/2-o(1) of uniform valid input/tape pairs the circuit accepts and every such path has an expensive context. The same conclusion holds on some single valid input over tapes. If all accepting inputs have a cheap path, size is exponential for constant average success. Decomposable ANDs give d=0. This extends the usual balanced rectangle argument by allowing path-dependent polynomial tests.

## Why this does not separate classes

The predicate has an O(h^2) Boolean circuit by direct matrix evaluation. Fixing any polynomial size solver, choose u first and then a valid pair minimizing its cheap acceptance probability by averaging. No efficient selection is asserted. The theorem forces high context degree on successful computations, but one AND chain can already have linear degree. Even exact high context rank can arise from compact equality checks. There is no proved superpolynomial cost of producing these contexts simultaneously. Furthermore the existence argument for M need not generate a uniform sequence. Matrices can be supplied explicitly as instance data.

Related method: de Colnet and Mengel, [JAIR paper on Tseitin formulas](https://repositum.tuwien.at/bitstream/20.500.12708/193032/1/De%20Colnet-2023-Journal%20of%20Artificial%20Intelligence%20Research-vor.pdf). [Small checks](check_otr4_v2_cut.py) enumerate balanced cut minima for sampled invertible matrices, check graph membership and unit-vector isolation. They do not test the asymptotic theorem.
