# Negative switches in HALF-CLIQUE and sparse two-matrix covers

[Checks](forest_checks.py) · [Ledger](forest_index.csv) · [Matrix compilation](matrix_cover.md) · [Earlier trace argument](transversal_traces/README.md)

These are unconditional size-versus-support and size-versus-trace tradeoffs. No general size separation or priority claim. The three ingredients are the matching lower bound, a restriction on arbitrarily placed switches, and the orbit covering argument of the earlier trace work.

## Setup

Let r be even, q = binom(r,2), and H ask for a clique of size r/2. This is NP-complete. For k-CLIQUE on n vertices add n universal clique vertices joined to the old graph and 2k isolated vertices. Half the new order is n+k, forcing at least k old vertices. Handle trivial tiny inputs directly. MC01 gives a fixed sparse template for each r, with q optional triples and O(q) total triples, computing COVER(z) = 1 − H(1−z). This is coNP-complete with fixed slots. Use the MC01 threshold verifier or a binary counter. Each optional bit has a distinct position. The bounds below count only these q logical inputs.

Use fan-in two AND/OR circuits in negation normal form, constants allowed, size including leaves, arbitrary sharing. A general AND/OR/NOT circuit supplies both polarities with constant overhead. A true trace keeps both children of a true AND and one true child of a true OR, with choices consistent at shared gates. Dualizing swaps gates and constants, retains literal signs and interchanges accepting and rejecting traces on complementary assignments. We prove statements for H and hence for false COVER traces.

Write L(s) for monotone circuit size of bipartite perfect matching on an s by s Boolean matrix. By [Cavalar, Göös, Riazanov, Sofronova and Sokolov, Theorem 1](https://arxiv.org/abs/2507.16105), log₂ L(s) ≥ s^(1/3−o(1)). For any fixed ε>0 put s = ceil((log₂ r)^(3+ε)), h = s². Then L(s) dominates every fixed power of r. All statements use sufficiently large r.

## 1. Any large set of endpoints supplies an adversarial restriction

Let E be a set of graph positions touching at least 2h vertices. Choose a spanning tree in each nontrivial component. Bipartition the forest and select h vertices from its larger side. Each selected leaf chooses one tree neighbor on the other side as center. Retain just these h edges. Their centers may coincide, but leaves are distinct and disjoint from centers. This needs only a graph traversal.

Index leaves by (i,j) in [s]². The h retained bits are the matching inputs. Fix the c distinct centers to form a clique. Join each leaf to every center except that its own center adjacency remains the corresponding variable. Two leaves are adjacent exactly when their indices differ in both coordinates. Thus at most s leaves fit, and reaching c+s vertices requires all centers plus a perfect matching of available leaves. This is exact even for a single common center and for h disjoint edges.

Add r/2−c−s mutually adjacent padding vertices joined to the block. Isolate the rest. The active construction occupies r/2+h−s vertices, at most r. No relabeling circuit or duplicated variable is needed.

**Global conclusion.** In any circuit of size below L(s), the positions absent as negative labels are confined to fewer than 2h graph vertices. Otherwise the restriction above leaves a monotone matching circuit. In particular a polynomial-size circuit uses negatively at least

$$q-\binom{2h-1}{2}=q-O((\log r)^{12+4\epsilon})$$

distinct labels. This improves the earlier global MC04 count on a different, NP-complete threshold family. It does not lower-bound the number of NOT gates.

## 2. Many independent tests on a single trace

Choose b disjoint vertex blocks, each carrying a star forest of h variable positions as above. Any shapes work when b ≤ floor(r/(4h)). Complete each block as in section 1 and join every pair of blocks completely. Pad by r/2−sum(c_i+s) universal vertices and isolate remaining vertices. Both budgets fit since each c_i ≤ h and h ≥ s. Clique numbers add under complete join. On this restriction H is the AND of b independent matching predicates.

Independently choose a uniform permutation matrix in each block. Let C have size S. Then

$$
\Pr[\exists\text{ accepting trace missing all negative labels of some block}]
\le \frac{b(S+2)(2+\ln(s!))}{L(s)}
$$

(up to an absolute factor for constants). Here only the variable forest edges count.

Fix one block and condition on all other permutations. Substitute every fixed bit, then replace every negative literal of the remaining matching inputs by false. This monotone circuit accepts only perfect-matching YES instances since decreasing leaf values cannot raise the output. Every accepting trace avoiding those negative literals survives. Let p be the fraction of permutation matrices accepted. If p>0, OR together ceil((1+ln(s!))/p) independently column-permuted copies. The expected number of missed permutations is at most exp(−1), so some such OR accepts all permutations. Monotonicity extends acceptance to every graph containing one, and soundness persists. Comparing size with L(s) gives the displayed estimate after averaging and a union bound. No union over traces is needed.

Thus for any polynomial-size correct circuit the failure probability is smaller than every inverse polynomial. Choosing b maximal forces Ω(r/(log r)^(6+2ε)) distinct negative labels together on **every** accepting trace of a typical sampled input. The distribution depends on the chosen blocks, not on the circuit. The exceptional inputs can depend on the circuit. This is weaker in count than section 1 but stronger in simultaneity. These are structured inputs with fixed scaffolding, not uniformly random bare half-cliques.

## 3. How far can this method go?

**An exact polynomial-time control on the same restrictions.** On the block family, compute matching in each block by augmenting paths and AND the answers. An implementation can discard each processed block, retain a running bit and stop after the first failure. A straightforward array implementation takes O(b s³) time and O(s²) reusable working words on extracted matrices, plus reading the layout and original input if needed. At most s augmentations per block suffice, each found by a graph search. Unrolling gives polynomial-size circuits. The very same trace bound applies to these circuits on the product inputs.

**A global control with programmable data positions.** Supply q data bits and a separate Boolean program matrix P with h rows and q columns. Define the h matching inputs by OR over j of P_ij AND data_j. This is monotone and in P even for invalid selectors. For any h chosen data positions a fixed one-hot program routes them to matching. Consequently all but fewer than h data bits must occur negatively in any polynomial-size NNF by the same restriction. This control charges hq program bits and does not claim the result for all its input positions. MC01 applies to this monotone control too.

**A converse under the contradiction assumption.** Given any polynomial-size circuit for H, select a set J of O(log r) labels. For each assignment a to J specialize the circuit and AND it with the positive inputs in J set to one by a. OR these terms over a. The result is exact by monotonicity, since it tests all a below the actual J-input including the actual assignment. Cost O(2^|J| (S+|J|+1)). Thus under P=NP even arbitrary logarithmic sets can be removed from negative support. A proposed lower bound forbidding even that much removal would already need additional ideas.

**Barrier ledger.** The projection uses explicit vertices and the matching bound uses a restricted gate basis. Neither gives an unrestricted lower bound with or without oracle gates. The argument has no demonstrated nonrelativizing or nonalgebrizing separation step. To beat the controls one would need to charge computation across different layouts after allowing the solver to recognize and contract any single matching layout. The expression for an arbitrary layout does not imply that a solver builds a separate circuit per layout.

The finite checks cover all labeled six-vertex graphs for forest extraction and all 64 switch assignments for each of three forest shapes in a 2 by 3 matching analogue. They do not check asymptotic bounds.
