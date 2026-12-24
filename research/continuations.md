# SAT witness algorithms and their circuits at the same cut

24 December 2026. Unconditional statements for explicitly specified interfaces. [Finite checks](check_continuations.py). No separation of complexity classes is claimed.

## 1. What a correct continuation must preserve

Fix a length N and a finite collection X of satisfiable 3-CNF inputs at that length with m named assignment bits. On NO inputs the selector may output anything. For each x write W(x) for all valid assignments. A deterministic algorithm with a fixed clock can be unrolled to an ordinary Boolean circuit. At a time boundary include the live state, all persistent storage still accessible, and all raw input bits available to be read again. At the matching circuit cut include all bypasses. The execution cost and the size of its unrolling describe the same computation and cannot be added as independent lower bounds.

Suppose h(x) is all the information the remaining computation can observe before it acts, with every subsequent external answer determined by this information. For every attained value u the exact condition for an unrestricted deterministic decoder is

    intersection of W(x) over all x in X with h(x)=u is nonempty.

Necessity follows by taking the one output of the decoder on u. For sufficiency choose one common witness per nonempty fiber. This says nothing about the cost of that choice. In particular h(x)=x makes the condition automatic. Pairwise witness overlap misses a real issue. On two assignment bits consider the sets {01,10}, {10,11}, {01,11}. They are realized by XOR, a unit on the first bit and a unit on the second bit, respectively. Every pair intersects but there is no common assignment.

We will keep the cost of the decoder. Count binary AND gates over F2 with arbitrary affine operations, constants and fan-out free, as in [U3655](../latex/HC69/HC69.tex) and [U3733](rank_budget.md). An unrestricted polynomial-size ordinary Boolean circuit converts into this basis with polynomial overhead. Conversely the topological coefficient description of s products on N inputs with m affine outputs has polynomial length in N+s+m. This makes the basis sufficient for polynomial-size questions while keeping time, uniformity and AND count separate.

## 2. One test set for all continuations from a common space

Take any Boolean signals h_1,...,h_r on X. They may be highly nonlinear and need not be independent. Let V be the span of these functions and 1 over F2. Count any additionally accessible raw input bits among the h_i. For d>=0 put

    H_d(V) = span of pointwise products of at most d members of V, including 1.

It depends only on V. With r chosen minimally (dim V minus one), its dimension is at most B(r,d) = sum_{i=0}^{min(r,d)} binom(r,i) by Boolean idempotence. Let C be the set of distinct signed clauses that can occur in X. Use one fixed canonical ordering, allowing repeated literals. Write X_c for the inputs in X containing clause c.

**Theorem 1.** For every q>=0 there is a single subset T of X of size at most

    min( |X|, sum_{c in C} dim(H_{q+3}(V) restricted to X_c) )
    <= min( |X|, |C| B(r,q+3) ).

For every choice of a signal subspace W contained in V, every circuit fed signals in W, with at most q new binary ANDs and arbitrary affine gates, passes the witness test on T if and only if it passes on X. The circuit may choose any valid witness, share all products across assignment bits, and have arbitrary fan-out and cancellations. A failure on X entails a failure of the same signed clause on a member of T. For each fixed q this is a polynomial bound in r and m because |C|<=1+2m+(2m)^2+(2m)^3.

**Proof.** On X_c the violation bit of c is the product of at most three falsified-literal indicators. Each is affine in the available signals and all q product outputs. A product of j such affine expressions belongs to H_{q+j}(V). To see this, expand in the last product gate, replace every positive power of its value by one copy, and substitute its two affine operands. The terms without that gate have at most j affine factors in the preceding system. The other terms have at most j-1 old factors and the two operands, hence at most j+1. Induct on the number of gates, with the zero-gate case immediate. This is the shared-product degree argument of [U3713](cut_density.md), applied to the verifier clause. In particular the budget q is charged only once, even if all three literals use all the gates.

For each c choose a row basis of evaluations of H_{q+3}(V) on X_c and include the corresponding actual inputs in T. If the violation bit vanishes on those rows, linearity makes it vanish throughout X_c. Do this separately for every c. Candidate circuits never enter the choice of basis. Since H_d(W) lies in H_d(V) for W contained in V, this works simultaneously for all the stated choices. The opposite implication follows from T contained in X. This is a low-degree row-span argument, related to polynomial constraint sparsification by [Jansen and Pieterse](https://arxiv.org/abs/1606.03233). No claim of priority for row reduction or the degree inequality is intended.

**Time and circuit interpretation.** Pool the signals from every time cut of a fixed clocked program and every gate of a chosen unrolling, or from a polynomial-size list with polynomial total circuit size. With q fixed the same polynomial-size T then works for every cut, including arbitrary newly synthesized suffixes in the stated budget. The pool is used to build the test. It gives no algorithm free access to a signal it has yet to compute. A cut whose live signals span W must pay for their actual production. Rereads, bypass wires and any external state accessed later belong in the available signals. Raw memory bits can be included for a random access algorithm, charging the addressing logic to the suffix whenever it is computed there.

In particular, let s be the global minimum AND cost for X. If a set of signals in V is computable at cost a and a q-product continuation using those signals passes T, then s<=a+q. Thus every prefix of cost a<s-q of any optimum included in the pool fails to admit **any** such continuation on this same finite test. More generally one may redesign the prefix in any manner, provided its actual available signals on X lie in V. Agreement only on T is insufficient to establish that proviso. A legal reordered execution of independent gates uses the same pool. A new implementation computing functions outside the pool may require a different test.

**Acquisition.** For an explicit finite table use ordinary row reduction. When X is the full length-N satisfiable domain and the list has polynomially many signals that can be evaluated uniformly in polynomial time, for fixed q a polynomial-time algorithm with an NP oracle can construct T. For each c ask whether some satisfiable x containing c has an evaluation row outside the current span. Guess x and an assignment, evaluate the listed signals and the polynomially many monomials, and test linear independence. Retrieve a positive example by prefix search and repeat until no row remains. Each success raises rank. The same construction applies to an additional NP-checkable input promise. The theorem is existential without this oracle. Even after T is supplied, deciding whether some suffix passes it is a separate synthesis problem.

## 3. How large a common test can be on easy problems

**Proposition 2.** Put k=q+3<=r and let X be indexed by all r-bit strings x of Hamming weight k. Encode x in tautological slots whose third literal sign is the data bit, with first two literals a complementary pair. Add the one meaningful clause y_1 OR y_2 OR y_3. Indices and other fields are fixed. Let the available signals be the r signs. A constant witness works on X. Nevertheless every T as in Theorem 1 contains all binom(r,k) inputs.

Indeed for any selected k-set S, split it into three nonempty parts. For each part output the complement of the AND of its bits. Total AND count is k-3=q. The meaningful clause fails precisely if all bits in S are one, which on X isolates a single input. T must contain that input for each S. On the weight-k slice the signs have an affine dependency, so r here counts supplied signs, without minimizing the list. With the one meaningful clause, the lower bound matches the leading term of B(r,q+3) for fixed q. Tautologies may be skipped when forming T.

For k near r/2 this test requirement is exponential although producing one witness costs zero products. The distinction matters for an adversary. Excluding every incorrect candidate by a test set can be expensive even when one correct candidate is immediate.

## 4. What it means for a signal to matter to a witness

Work with an actual correct circuit C, with AND outputs g_i in topological order. Let V_i be the span on X of 1, the inputs and all earlier ANDs. For x in X, flip g_i on **all** its outgoing wires, recompute the full downstream circuit and verify the resulting assignment on x. Let P_i consist of the inputs where this fails. A different valid assignment is accepted. Compare the downstream hybrid in [U1659](three_spine_agents/B5_circuit_proof_audit/2026-12-12_053412Z_reverse_hybrid_observability_substitution.md) and the simultaneous cofactors in [U3654](../latex/shared_selectors_2026-12-22/Selectors.tex). This is the witness-relation version of observability in [logic synthesis](https://arxiv.org/abs/0710.4695). It depends on the actual subsequent gates.

**Lemma 3.** With all other equations fixed, replacing g_i by an affine combination of inputs and earlier signals is possible exactly when g_i restricted to P_i belongs to V_i restricted to P_i. If impossible there is a set E_i of at most dim(V_i)+1 inputs in P_i such that the XOR of every earlier signal and the constant and input columns on E_i vanishes, while the XOR of g_i is one. Every minimum circuit has such a certificate for each AND.

Indeed a replacement either agrees at x or has exactly the effect of flipping the bit. On P_i agreement is mandatory and elsewhere both values are allowed. If the affine fit is inconsistent, select a basis of evaluation rows for V_i on P_i. Some further row has a g_i label inconsistent with its expansion in that basis. This row and the basis rows used give the certificate. A successful replacement in a minimum circuit would save a gate.

**Simultaneous independence.** With one certificate per gate, the matrix with entries sum over x in E_i of g_j(x) modulo two is upper triangular with ones on the diagonal. In particular the incidence rows of the certificates are linearly independent. For any chosen set B of inputs forming a row basis for the constants and raw input functions, there are distinct representatives x_i in E_i outside B. Indeed the incidence rows stay independent after deleting B, since a linear combination supported on B annihilating the affine columns is zero. A nonsingular minor in the remaining columns has a nonzero determinant term, giving the claimed matching. This certifies distinct real inputs where individual gates matter, with all fan-out accounted for. It does not certify simultaneous deletions by composing single-gate tests.

## 5. An exponential obstacle to inferring optimal cost from deletion

**Theorem 4.** There is a family of uniquely satisfiable 3-CNF inputs with a uniform n-1 product witness algorithm and, for every 2<=k<=n, another correct circuit with

    (2^k-k-1) + (n-k)

products. In the latter circuit, replacing any nonempty subset of products simultaneously by arbitrary affine functions of raw inputs and earlier signals, even with free redesign of all final affine outputs, destroys correctness on at least one of four specified inputs depending only on the first deletion. The other products retain their operand equations and are recomputed on the modified signals. The case k=n has exponentially many products in n. The choice k=min(n,ceil(d log_2 n)) for any fixed integer d>=2 gives uniform polynomial implementations of arbitrarily high fixed exponent for the same search problem.

**Instance and short algorithm.** Use n repeated-literal units with signs encoding x in {0,1}^n to force data variables X_i=x_i. Force Z_1=NOT X_1, and for each j>=2 force Z_j=Z_{j-1} AND (NOT X_j). Use the usual two clauses for the first equality and three per product, padding by repeated literals. All formula bits are affine in x. There is exactly one satisfying assignment. In particular Z_n=[x=0]. The direct algorithm emits the successive prefix indicators in n-1 ANDs. This is optimal since Z_n has degree n in x and the degree argument of Section 2 bounds the degree of a single output by one plus its AND count. The formula has O(n) slots and O(n log n) bits with binary indices.

**Larger algorithm.** Through level k compute all prefix indicators p_u=[x_1...x_{j-1}=u] at the entrance to level j. Length-one indicators are free. For each nonzero parent u at level j, compute

    g_{j,u}=p_u x_j.

Obtain g_{j,0}=x_j XOR (XOR over nonzero u of g_{j,u}) for free, since exactly one parent is active. For every parent set p_{u1}=g_{j,u} and p_{u0}=p_u XOR g_{j,u}. Thus the products charged through level k are the sum of 2^(j-1)-1 for j=2,...,k. Use the all-zero prefix indicators for the required Z outputs and switch to the direct chain for levels above k. The construction is algorithmic and all prefix equations use only preceding levels.

**Four-input proof.** First suppose the earliest changed level j is at most k. Pick any deleted product g_{j,u} in that level, with u nonzero. Take the four inputs

    x_{<j} in {0^(j-1), u},    x_j in {0,1},    x_{>j}=0.

On these four rows all raw inputs are affine in two Boolean choices. Every earlier product output is a function of only the first choice. Every unchanged product at level j is zero, since its nonzero parent differs from u. At every later tree level the unchanged products have second factor zero. For later chain levels the unchanged products have second factor one. All replacements are affine in already available values. Induction shows that even a completely new affine readout is affine on this two-dimensional square. Yet Z_n is one on exactly one corner. Its XOR on the four rows is one, while the XOR of every affine response is zero.

If the first changed level j is above k, use any nonzero word u of length j-1 in the same four inputs. All earlier product outputs depend only on the first choice. The sole level-j product has been replaced and each remaining chain multiplication has second factor one. The same contradiction follows. This also shows that for the single-gate version all four rows are pivotal: flipping the chosen tree gate flips the zero-prefix value there, later zero bits preserve the flip, and so does the remaining chain. A single flipped chain value is preserved as well.

The construction resists every nonempty simultaneous deletion in the specified model. Changing the operand equations of the surviving nonlinear gates or synthesizing a new circuit is outside that model. The short algorithm exhibits the saving available through precisely such redesign. The example is a promise family and gives no lower bound on full SAT beyond the ordinary degree restriction.

## 6. The clock and the quantifiers in an adversarial construction

For the full fixed-slot model of [universal SAT audits](audit_groups.md), no single polynomial-time procedure on unary N can list satisfiable length-N challenges **with valid witnesses** that catch every polynomial-time algorithm that is incorrect at that length, even allowing a different eventual threshold for each algorithm. Indeed a polynomial-time algorithm can regenerate the list on input x, copy a verified answer on a match, and emit all zeros off the list. At all sufficiently large lengths the number of distinct formulas forcing the first variable to one exceeds the list size. Use one positive unit and vary the signs of a third literal in the remaining tautological slots, giving 2^Omega(N/log N) choices. The lookup algorithm fails on an omitted formula but passes the entire list. This argument allows the lookup clock to depend on the list generator. It says nothing against a separate adversary for each clock bound, tests selected after seeing the actual circuit, or nonconstructively chosen sets. A list of unlabelled formulas alone also supplies no verified lookup answers.

**One test for a clocked class.** Fix positive integers c,d and q independent of N. At length N, enumerate all deterministic programs of length at most floor(c log_2 N), each stopped after N^d steps with a fixed fallback output. Use a fixed universal machine with polynomial simulation overhead. There are fewer than 2N^c codes. The pooled ordinary unrollings have polynomial total size, including the simulation of their full input and work tapes, so Theorem 1 gives one polynomial-size test for all their cuts and all q-product continuations from those cuts. The degree of the polynomial may depend on c,d,q. This includes every fixed program eventually at that clock, and covers new affine mixtures of computed signals even if the mixtures have no short uniform description. For the full SAT domain the test can be generated with labels using the NP oracle above. Under P=NP this acquisition would be polynomial for each fixed clock bound. The lookup argument forbids moving to a single polynomial-time labelled generator valid across all clocks. It provides no contradiction for the separate fixed-clock generators.

For a compatible next step, let V contain the current available functions including raw inputs. A q-product continuation exists precisely if there is a sequence of q extensions

    V -> V + span{a b},    a,b in V at that step,

after which m elements of the final space satisfy all the formulas jointly. A redundant extension is allowed. This follows by reading the affine operands of each AND, and conversely by implementing each such extension with one AND. Thus a lower bound has to defeat every alternative extension at some stage, even one whose new signals were absent from the initial library. Theorem 1 handles all possible q-step continuations at once for a fixed starting space, but the polynomial sample bound only holds for fixed q and polynomial signal rank. At q comparable to N it may already include every input. Theorem 4 rules out replacing the general extension problem by arbitrary deletions of a single large implementation.

The algorithm and circuit views give two distinct checks on this program. A uniform generator must produce the implementations across all lengths with a fixed polynomial clock. A circuit can reuse an available signal across every later output. The proof does not double-charge those views. A lower bound ruling out polynomial-size circuits at all polynomial exponents on suitable lengths would be stronger than a separation from uniform polynomial-time algorithms. Targeting the latter permits challenges depending on each individual clocked generator. No argument here forces superpolynomial growth against such generators. The linear algebra of the test survives arbitrary initial Boolean features. An unrestricted oracle in the suffix can invalidate the ordinary AND degree count. Neither observation establishes a nonrelativizing or nonalgebrizing separation.

## 7. Checks and context

Run python3 check_continuations.py with assertions enabled. On five-bit cubes the checker tests the ranks of the whole clause polynomial spans under the selected samples for q=0 and q=1 and 511,632 individual products. It verifies 848 isolated failures, 904 four-input pivotal sets, and the affine span obstruction on 6,269 nonempty simultaneous deletion patterns for the three small (n,k) pairs (4,4), (5,4), (6,3). The controls check the mathematical conditions above. They are finite tests, without a formal verification of the asymptotic claims.

Related sources include [U3728](private_rank.md) on the easy-witness spectral control, [U3735](filtered_loss.md) on rank lost before deletion, and [switching coordinates](switching_budget.md) on survival under special restrictions. In implementation terms [Berkeley ABC's resynthesis package](https://github.com/berkeley-abc/abc/blob/master/src/opt/res/resCore.c) distinguishes synthesis of replacements from testing a fixed implementation. [Carmosino, Dang and Jackman](https://arxiv.org/abs/2604.23958) study constructive refutation from specific gate elimination lower bounds. No refuter for arbitrary polynomial-time SAT selectors is supplied here.
