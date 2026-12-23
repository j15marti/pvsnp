# When partial witnesses disagree at an AND gate

Scoped unconditional results. No separation of P from NP. The graph size is r, m = binom(r,2), k = floor(r^(1/4)), k >= 3. Graphs are ordered by edge inclusion. Circuit size charges binary gates, with constants and input literals free.

## 1. A matching family whose core passes the fractional test

[U3685, Theorem C and Sections 5–6](transversal_traces/README.md) identifies an escape for the earlier tests by solving the fractional problem on the exposed core. Here even the core has a common half-integral solution. The free coordinates independently switch one triple each. Integral decision on the resulting subcube is exactly k-CLIQUE.

Use vertex bits S and one bit z_e per possible edge. Include

    ¬S_i OR ¬S_j OR z_ij

for each pair. Require at least k selected vertices by encoding T(i,j) meaning at least j of the first i are selected. Set T(i,0) true, T(0,j) false for j>0 and require T(r,k). For positive i,j impose

    T(i,j) = T(i-1,j) OR (S_i AND T(i-1,j-1)).

Use one clause excluding each false truth-table row of each equation. Add two fresh positive literals w,v to every clause including boundary conditions. For each a in {w,v} add two unguarded clauses (¬a OR u_a), (¬a OR ¬u_a) with private u_a. These force both guards false. Impose z_e <= y_e externally for graph bits y. Integer feasibility is exactly clique existence by induction on i and by choosing z=y in the forward construction.

Let R be the total occurrences and q the clause count. Both are O(r²). For each variable with s occurrences, use cyclic indices i modulo s, private first and second part vertices A_i,B_i, and two third part tokens C(i,0),C(i,1). Variable names are implicit. Include for b=0,1

    (A_i, B_((i+b) mod s), C(i,1-b)).

At the first occurrence of each z_e switch the b=1 triple by y_e. Add a private pair of first and second vertices per clause with triples to the token of each occurrence's satisfying value. Finally add R-q private pairs, each joined to every token. Side length is 2R. All coordinates have deterministic indices by lexicographic edge order, recurrence order and occurrence order. A sparse specification or the full tensor is polynomial. No hash equality is needed.

Coverage of each B forces adjacent choices equal, also consistent when s=1. The remaining tokens encode the assignment. Clause pairs can be covered exactly when each clause has a true occurrence, with no reuse across clauses. The last pairs absorb the remainder. This proves both directions.

Give the four guard and helper variables marginal 1/2 and all others marginal zero for value 1. Weight ring choices by their marginals. Each token has remaining capacity equal to its value's marginal. Each guarded clause takes half from each guard, each unguarded clause takes half from each literal. The remaining token capacities sum to R-q. Split into halves and allocate two halves per final pair, combining duplicates. This fractional perfect matching uses no switch and works even on the empty graph.

The fixed exponent retains NP-hardness. From an n-vertex instance with target t in [2,n], n>=3, add n-t mutually adjacent vertices joined to every original vertex, then isolates to r=n^4. A clique of size n exists precisely for original YES. Membership in NP follows from the matching certificate. The input can simply be the graph indexing the template. For full tensors with canonical labels one can regenerate and compare the template after reading the switches. No recognition claim about arbitrary permutations is needed. The guards can be simplified logically. This only defeats the stated fractional test.

## 2. One gate resists every small monotone correction

Let L be the exact monotone size of this graph function F. By [Błasiok and Meierhöfer, Hardness of clique approximation for monotone circuits](https://arxiv.org/abs/2501.09545), L >= r^(Ω(k)) in this range (k² <= r^(1-δ)/log r for δ=1/4 eventually). Only the exact lower bound is needed.

Put B = floor(L/(2(m+1))). There is one distribution μ on maximal NO graphs such that every monotone circuit of size at most B accepting all YES accepts at least half of μ. Otherwise finite minimax applied to rejection yields a mixture of such circuits rejecting every maximal NO with probability greater than half. AND together m+1 independent samples. The union bound over at most 2^m graphs gives positive probability of rejecting every maximal NO, hence every NO. Size at most (m+1)B+m is below L for large r. The distribution is existential and independent of the solver.

Take any exact binary AND/OR DAG with signed leaves computing F, including a matching solver after substitution. Complemented gates can be expanded into dual pairs with at most twice the size. Let S count internal gates after expansion. For a gate g define

    U_g(y) = OR over x contained in y of g(x).
    E_g = {y : U_a(y)=U_b(y)=1 and U_g(y)=0} for g = a AND b.

These are semantic sets. No algorithm for computing them is assumed. A permitted correction D_g is any monotone circuit satisfying D_g >= U_g. It misses a conflict if it outputs 1 there.

**Theorem.** For 2S < B, some AND g has, for every permitted correction of size at most floor((B-2S)/S),

    μ(E_g intersect {D_g=1}) >= 1/(2S).

More generally any joint monotone DAG supplying all corrections with at most B-2S gates leaves a union of missed conflicts of measure at least 1/2.

**Proof.** Replace negative leaves by 1 and keep positive leaves and constants. OR takes the OR of simulated children. AND takes their AND intersected with D_g. The result dominates U_g at every gate, since a common witness works for both children. At any graph outside the union it equals U_g by induction. OR commutes with the existential quantifier. At AND the only extra case is precisely E_g and the correction removes it. At the root U=F by monotonicity. The simulation uses S original binary gates and at most S extra intersections. Thus the simulated size is at most B. The distribution lemma proves the union claim. If each gate had some correction below the stated error, combining those choices would contradict the union claim by the union bound. This proves the gate quantifier order.

A mask h with U_g(h)=0 can remove all subgraphs of h by requiring an edge outside h. Thus the theorem includes lists of such masks at cost at most m+1 gates each, even with h allowed to be a YES graph. For polynomial S the resistant gate survives r^(Ω(k)) masks. The probability guarantee is absolute under μ.

## 3. Adaptive choice and its limit

Suppose on each NO a selector chooses an index for a monotone circuit of size at most d accepting every YES and rejecting this NO. This includes dynamically chosen simulations above when d includes all their gates. Even a selector with unlimited computation must spread its output over many indices. For J=floor(B/(d+1)) >= 1 any J indices have mass at most half, by intersecting their circuits and using the distribution lemma. Outside the J most probable indices each probability is at most 1/J. Hence Shannon entropy is at least (log2 J)/2 bits. This holds for any countable encoding including variable length names. For polynomial d this bound gives Ω(k log r) bits, which polynomial storage can afford. An explicit selector can always name the input NO and use the clause requiring an edge outside it.

## 4. Why an expensive correction does not imply an expensive gate

Let a recognize the empty graph or exactly the edges of a single k-clique with all other vertices isolated. Let b test nonemptiness. Both have polynomial circuits by counting nonisolated vertices and checking all pairs among them. At g=a AND b the hull is F, while both child hulls accept every nonempty graph. Thus every permitted size-B correction misses at least half of μ at this particular polynomial-size subcircuit.

Even a monotone output can use this gate essentially. OR g with the test for more than binom(k,2) edges. On the threshold layer g decides the answer. This output has polynomial monotone circuits too. In the signed test for g replace every negative edge literal by the monotone test that at least binom(k,2) other edges are present. This is exact on the layer. Intersect the replacement with the lower threshold and OR the strict upper threshold. All thresholds have polynomial monotone circuits by the recurrence in Section 1.

The missing step is to charge unavoidable work in the original signed computation despite alternate representations and sharing. The control disproves a universal polynomial conversion from small signed gates to small corrections. The monotone simulation gives no general time lower bound and establishes neither barrier crossing.
