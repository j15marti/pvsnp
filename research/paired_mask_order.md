# Gatewise order certificates for SAT pin relaxation

23 December 2026. This note proves a scoped historical proof compiler and an unconditional limitation on its uniform use. The original U3671 timeout certificate remains open.

## 1. Encoding and proof interface

Fix a 3-CNF body \(F\). Use a pair of permission bits \(a_{i,0},a_{i,1}\) for each variable \(i\). An assignment \(w\) is allowed by \(a\) when \(a_{i,w_i}=1\) for all \(i\). The decision problem asks whether such a \(w\) satisfies \(F\). An ordinary implementation appends the two fixed slots

\[
(a_{i,0}\lor x_i)\quad\text{and}\quad(a_{i,1}\lor\neg x_i),
\]

where the permissions are supplied constants in each query. A slot becomes either a unit constraint or a tautology. Fixed copying of literals and repetition pad slots to width three. The body, number of slots and field locations are independent of how many variables are pinned. All masks equal to one recover ordinary 3-SAT. A child mask is coordinatewise at most its parent mask.

Consider two actual completed calls of a common bounded-fan-in circuit on these masks. A decoder supplies corresponding gate, input and rank addresses. The layout, initialization, clock and common inputs are accounted for by the decoder and guarded input rows. The two physical calls may occur at different times. Write a pair of corresponding wire values in the order (child, parent). Let \(E\) be a common guarded predicate. We use the historical row rule of [U3698](../latex/History_U3671/History.tex), with actual gate equivalences available among the rank-zero rows. The row and response costs include all affine coefficients, guard forms, probe lists and dependency data.

## 2. A certificate across different queries

**Theorem 1.** Assign each gate \(v\) a relation \(R_v\subseteq\{0,1\}^{2}\) on its two wire values. Assume the input relations have already been derived under \(E\). At a binary gate \(v=g(u,w)\), require the containment

\[
 \{(g(a,b),g(a',b')):(a,a')\in R_u,\ (b,b')\in R_w\}
 \ \subseteq\ R_v .
\]

The analogous unary condition applies. At the output require \(R_v\subseteq\{00,01,11\}\). Then \(E\land Y_C\Rightarrow Y_P\) has a historical proof. It needs the common gate and relation decoder, at most four extra gate-wire probes per binary gate beyond the guard and row forms, and at most one rank per gate level plus one final rank after the input rows. Description and response budgets are polynomial in the charged decoder and guarded input-row budgets.

**Proof.** In topological order insert \(E\Rightarrow (v_C,v_P)\in R_v\). This is a Boolean predicate of ordinary wire observations and the guard forms. In a failing fiber the guard and the two output bits are fixed. As extra probes read both operands in both calls. If a gate equivalence fails, the observed bits identify a specific violated initial truth-table clause. Otherwise, containment implies that some observed operand pair violates its prior relation. Pick the first such operand. Its earlier row fails on the entire fiber. At the output, the two observed bits on a failure of \(E\land Y_C\Rightarrow Y_P\) are \(10\), which the proved relation excludes. The decoder computes all row IDs from the gate and its rank. This accounts for the description of the relation assignment and does not pay separately to list every row. \(\square\)

For AND and OR the relation \(00,01,11\) propagates when both operands satisfy it. NOT reverses the order. XOR with a common operand fixed to zero preserves the other operand's order, and a common operand fixed to one reverses it. With a common operand of unknown value one can split into two guarded jobs if that bit is available. XOR of two merely ordered operands need not preserve order. For example the pairs \(01\) and \(11\) give the output pair \(10\).

This construction compares distinct mask queries and requires no sampling of suffixes or ANF degree bound. It is a separate certificate from [U3710](../latex/xor_sat_links/XORLinks.tex). It applies across two frontier depths when both endpoint invocations already have the stated common permission-mask layout. For a child OR bank, establish the link from each leaf call to the actual parent and join up the actual child OR tree as in the synchronized-links proof. Only completed calls enter that join.

## 3. Uniform comparison has the cost of monotone computation

**Theorem 2.** Fix the body and initialization. In the scheme of Theorem 1 suppose all varying primary inputs are permission bits with the increasing relation \(U=\{00,01,11\}\). Fix every other primary input to a constant. If there is one assignment of relations whose local containments hold and whose output relation is contained in \(U\), the circuit computes a function of the permission bits with an AND/OR circuit of size linear in its gate count. The allowed relations can be arbitrary subsets of \(\{0,1\}^{2}\).

**Proof.** Evaluate both copies at the same permission assignment. By containment, for every \(v\) and every permission assignment \(a\), the pair \((v(a),v(a))\) belongs to \(R_v\). Hence a wire with one missing diagonal is constant as a function of the permissions. In making the monotone circuit, replace it by that constant. For local arguments about a gate, restrict the relations of all such constant operands to their actual diagonal singleton. This can only strengthen a containment.

Every remaining wire relation contains both diagonals. The possible relations are equality, \(U\), its reverse \(D\), and the full relation. After specializing any constant operands, a gate with equality output is independent of any operand with a nonequality relation. Indeed, any allowed off-diagonal operand pair compares that input at zero and one, and the other operand may take either available diagonal. Containment in equality then requires the same result for both settings of the first operand. Equality wires therefore depend only on equality predecessors and constants. No varying primary input is an equality wire, so all equality wires are constant.

At a gate with output relation \(U\) or \(D\), an operand with the full relation is irrelevant. Keeping other operands diagonal, its two orientations would otherwise force opposite comparisons. Discard such operands and substitute the constant equality inputs. Orient each remaining down wire by complementing its value, and orient each up wire by retaining its value. In these oriented values, containment for comparisons that change only one operand says that each gate function is coordinatewise nondecreasing on all its remaining inputs. A nondecreasing Boolean function of at most two inputs is a constant, projection, AND or OR. Implement the oriented gate accordingly. Full-relation gates are never needed to build ordered wires after the irrelevant operands have been removed. The output is up, or constant if its relation has no off-diagonals. Primary mask wires keep their original orientation. This gives the monotone circuit with linear overhead. \(\square\)

## 4. A polynomial-time control with an exponential cost for the uniform scheme

On an \(m\)-by-\(m\) bipartite graph use variables \(x_{ij}\) for selected edges. Use a single body \(F_m\) containing the exactly-one constraints for every row and column. Encode each at-most-one requirement with the usual pair clauses. Encode each at-least-one requirement by a chain of OR gates with their width-three definitions and a required true output. This yields a fixed polynomial-length 3-CNF. Any auxiliary permission is one. For each \(x_{ij}\), set \(a_{ij,0}=1\) and \(a_{ij,1}=e_{ij}\), where \(e\) is the graph's adjacency matrix. The enabled formula is satisfiable exactly when the graph has a perfect matching. Thus its decision function has ordinary polynomial-size circuits by bipartite matching.

After specializing the constant rails, Theorem 2 would turn any circuit with a uniform comparison into a monotone circuit for bipartite perfect matching at linear overhead. The lower bound of [Cavalar, Göös, Riazanov, Sofronova and Sokolov, Theorem 1](https://eccc.weizmann.ac.il/report/2025/102/) therefore requires \(2^{m^{1/3-o(1)}}\) gates for the uniform scheme. The fixed formula body can be highly regular and the mask decision problem can already lie in P.

An NP-complete control also fits the same interface. Require exactly \(k\) selected vertices \(s_i\) in a fixed 3-CNF using a polynomial-size counting circuit and its Tseitin definitions. For each pair add \(\neg s_i\lor\neg s_j\lor x_{ij}\) and use the same edge permission rails. The result asks for a \(k\)-clique. With \(k=\lfloor m^{1/4}\rfloor\), the bound of [Cavalar, Kumar and Rossman](https://doi.org/10.1007/s00453-022-01000-3) gives \(m^{\Omega(k)}\) monotone gates for this family. The matching control is enough to rule out a universally polynomial implementation of the scheme and isolates the cost of the proof interface from the problem's membership in P.

## 5. Relevance to the frozen clock

Theorem 1 permits different relations on different guarded histories. Theorem 2 applies only to one annotation covering all ordered permission pairs by independent local containments. It gives no lower bound on guarded fragments that use correlations between operands, switch comparisons on authenticated bits, or reason about other actual wires.

In a U3700 job, an event-specific fragment could use this freedom. It would need a charged decoder for the local comparisons and initial pin relations, actual calls implementing that mask layout, and enough time before the original cap. A guarded equality or a permitted XOR phase can be processed without re-evaluating a bank once those prerequisites hold. Gate IDs and exact mask keys supply provenance. The gate truth tables and earlier guarded input rows establish the comparisons.

The frozen program of [U3671](../latex/Counterexamples/Counterexamples.tex), Section 9, runs a trained program on its own explicit counterexample query. Its definition does not supply the normalized paired calls. The actual root answer remains an independent obligation. Replacing the trained program by a new mask solver changes the recorded history and does not yield a certificate for the old answer. To use this route on the original clock, the decoder must identify supported relations on the actual completed region or derive a charged link from that region to a surrogate. Neither comparison theorem establishes such a link or a nonrelativizing or nonalgebrizing separation.

Finite checks covered all 54,000 choices of binary Boolean truth table and three nonempty relations in the local containment rule. Among the accepted containments, the checks included 384 oriented unary slices. The equivalence of the fixed matching body and the graph decision was checked on all 530 bipartite graphs with one through three vertices per side.
