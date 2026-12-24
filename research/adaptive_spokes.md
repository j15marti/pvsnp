# Adaptive spokes, a terminal rank test and quadratic pruning

[Executable tests](adaptive_spokes.py) · [Previous paired-spoke attack](yes_adversary.md). Unconditional structural improvement. No separation or priority claim.

An arbitrary supplied XOR-AND circuit on the edge pins must return any clique of size at least k on YES inputs. No behavior is required on NO. Affine maps and reuse are free. Let d=n-k>=2 and k>d+2. A single deterministic polynomial-time adversary finds a graph with an explicit clique and invalid answer or reduces the circuit by at least d+1 ANDs to an (n-1,k) candidate. Every child failure lifts even for incorrect parents.

## Pair after seeing the circuit

Delete the last vertex w. Split the others into U of size k-2 and B of size d+1. Keep **all** spokes wB independent. While at least two remain, normalize each operand as an affine expression in pins and earlier product wires. At the first product involving any free spoke in an operand, solve that operand to zero for one such spoke, substitute globally including in saved graph outputs, and delete the product. All earlier products are independent of free spokes. Every unpivoted spoke remains literally a free input.

If stalled, choose any two free spokes wp,wr. Compare settings 10 and 01, all other free spokes zero, on each of two backgrounds.

1. Complete a fixed k-set outside w, all other ordinary pins zero. Degree at most d+1<k-1 excludes w. The answer is fixed.
2. Complete U and join it to w,p,r. Other ordinary pins are zero. Outside U the graph is a star plus isolates. A k-clique needs all U and two adjacent vertices joined to U. The unique answer includes w and the chosen leaf.

The output difference between the two settings is constant across backgrounds at a stall, contradicting membership of p. Evaluate the four graphs and return a failing one. The test tolerates arbitrary values on previously pivoted spokes. Otherwise d products have been removed.

## One more charge from overlapping YES graphs

Set the last free spoke wp to one. Take two other distinct B vertices r,z. Complete U and join U to p,r,z. Join w to all U except that three incidences are a,b,1+a+b over F2. Set pz=1+a, rz=1+b. Other ordinary pins are zero. Spokes to B other than p can be arbitrary.

At 11 the outside graph is a star and U with w,p is a clique. Every answer contains w. At each other corner exactly two U incidences of w are missing. The outside clique number is at most three since removing w leaves a substar and isolates. Any clique through w therefore has size at most (k-4)+3=k-1. A clique avoiding w exists using U with z and p or r. Thus membership of w equals ab, even when the pivoted spokes change between tests. Four evaluations either exhibit failure or certify a product coefficient by affine parity.

Zero all wU edges, retaining the graph reconstruction wires **before** rewriting. The outside graph is free. Degree excludes w. In the w output expression solve its latest product to force zero, substitute in later gates and drop that output. Do not simplify away the wire labels before this rewrite. Given a child failure, embed its graph using the saved wires. If the original w answer is one, the parent failed by degree. If zero, the rewrite was exact on this input and the child failure transfers. The known clique persists. This justifies recursive lifting without any correctness assumption.

## Terminal tests still work with k-1 gates

At n=k+1 evaluate the complete graph minus two or three edges incident to each center. The unique witness omits that center. If all pass, consider any parity of membership outputs affine on the test set. Comparing each two-edge deletion with a three-edge extension at the same center forces every input coefficient to vanish. The parity must be constant across centers, so its coefficient vector is constant. Conversely the all-ones parity is constant. Thus the outputs have rank n-1=k modulo affine functions on these tests. Fewer than k ANDs cannot pass, regardless of cancellation. Enumerating failures is polynomial.

The executable uses the stronger [terminal star kernel](terminal_star_kernel.md) from the parallel GCR-7 track. It cancels the last k-1 products by a parity of k marked outputs on the complete graph. On a chosen marked center in that parity, enforce even missing-edge weight and fix one operand per remaining prefix gate to its value at zero. For s<2k-3 this leaves two independent directions. Their three nonzero combinations must flip the parity from its value at zero, impossible for an affine function. The star test and the rank test are alternatives and are never added together.

For n=3l,k=2l,l>=3 the combined guaranteed attack budget is

$$
2k-4+\sum_{d=2}^{l}(d+1)=(l^2+11l-12)/2.
$$

The minimum correct count is at least one greater. For comparison the previous guaranteed attack budget was floor(l²/4)+l-1.

## A computable size-dependent term

At a successful step let h=s-d-1 be the remaining count before extra pruning. Scan these products in order, substituting eliminated outputs. Treat inputs and kept earlier products as formal Boolean pins. Expand each operand product into affine terms and a row of square-free quadratic coefficients. Reduce the row against earlier kept rows while tracking the affine correction. A dependent row computes an affine combination of earlier wires. Keep an independent row as a new formal pin. Every replacement holds identically, including on incorrect circuits. The implementation does not require computing functional rank. If r rows survive the exact additional saving is h-r. Equivalently if, after substitutions, all the rows use a common space of dimension at most D, at least max(0,h-D) extra gates disappear. Later pins can enlarge that space. This is a testable condition, not a universal bound on D.

Along successful steps let alpha_i=(h_i-r_i)/h_i for positive h_i. For a path still above the terminal threshold, its surviving size is at most the starting size times the product of (1-alpha_i). Thus the adversary also wins if the accumulated negative log survival exceeds log(s_start/(2k-3)). If a stage runs out of gates, the YES tests force failure. These statements give no lower bound on alpha_i for arbitrary solvers. For example a chain multiplying successive independent input bits retains a distinct formal quadratic row at every gate. That example is not a clique solver.

All records use polynomially many explicit wires and masks. Lifting evaluates one record per stage. An explicitly unrolled polynomial-clock computation including memory access is eligible. The algorithm runs in polynomial time in the supplied description, with no common claim about compilation cost for unknown clocks. The unconditional budget is linear in adjacency length. General superpolynomial contraction and both oracle barrier escapes remain open.
