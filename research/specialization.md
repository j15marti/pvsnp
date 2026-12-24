# GCR-7 | A fixed specialization still contains every smaller ternary instance

Unconditional restriction lemma. Compare [ternary contraction](universal_pair_contraction.md), [paired preparation](paired_preparation.md) and [lists](list_clique.md). No priority or separation claim.

## Statement

Use n variables with values 0,1,2 and independent Boolean pins forbidding each value pair at distinct positions. This includes graph 3-coloring by forbidding equal colors along each edge. Optional unary bans work too. Zero is the unconstrained YES input.

Run a deterministic strategy selector at zero. Charge p binary ANDs, q binary branch tests and l additional bits defining the specialized program or wiring that must stay fixed. Other operations on data are affine over the binary field. Count all control channels, including addresses if they affect program choice. Unroll the observed branch only. Retained data need not be fixed. Free raw access and all affine preprocessing are allowed.

There is an explicitly computable rank a <= p+q+l such that one and the same selected branch and specialization, with all retained data affine, contains a **single affine embedding of the entire problem on at least n−a variables**. The bound has content for a<n. This construction works in polynomial time in the supplied trace and pin dimensions. Every child instance is satisfiable iff its image is, and every witness projects. Every failed child witness on a YES input gives a parent failure.

## Freeze and then compensate

At each visited product freeze its first operand at the observed bit by one homogeneous equation on the input, using earlier affine expressions. The product is then affine. Similarly impose the observed value of each branch test and of each bit of the specialization. The resulting matrix A has rank a, and on its kernel the same control path is taken, the specialization is identical and retained data are affine by induction. This is a sufficient restriction, not necessarily the largest fiber.

Keep a set of active variables, initially all, and independent pivot columns of A, initially none. While some ban involving only active variables has a column outside the pivot span, select that column and retire one involved variable. Record a safe value for this variable different from the value appearing in its selected ban. Each retirement adds an independent column and no variable is retired twice. Thus at least n−a remain. Extra variables can be retired without pivots if desired.

At termination give every active-only ban its own arbitrary child bit. Their columns are in the pivot span. Cancel their total syndrome using the selected pivot bits, linear functions of all child bits obtained by Gaussian elimination. Set every other pin to zero. This injective linear map lands in ker A. Each pivot ban is disabled by its own retired variable's safe assignment, even when its other endpoint was retired later. Thus all child witnesses extend simultaneously by the same fixed retired values. Conversely the active constraints are literally the original child instance. This proves both directions, including NO.

## What universal correctness buys

A correct full solver must use its zero-input specialization successfully on the entire embedded domain. With a fixed XOR-AND suffix the remaining AND count is at least W(n−a), the unrestricted minimum for the smaller task, since the pin embedding and retained data are affine. Adaptive suffix algorithms instead give simulations with polynomial overhead. Any shared list of candidates projects as a list, without having to choose a single winning index in advance.

If a uniform polynomial-time selector has a <= n−n^epsilon for some fixed positive epsilon at every sufficiently large n, then an efficient uniform solver for the zero branch alone on its promised inputs suffices for P=NP. Given m variables, choose a polynomial n large enough that n^epsilon >= m, use the same branch construction and project. Finite exceptions can be hardwired. For a >= n there is no guaranteed surviving variable. The construction does not force a polynomial selector to have small rank.

## Why a simple change of selector blocks the universal claim

An unrestricted solver can test whether all bans are zero first. Its zero branch is trivial and has no nonzero input. A chain of OR gates or sequential pin tests implements that special case with linear overhead in pin count. It may then delegate all other inputs to the original solver. Thus even global correctness cannot force the branch containing the zero instance to be hard without a budget restriction. This does not say the other branch is easy.

The parameter a is a rank of imposed equations, not a lower bound on the cost of all possible selectors. Reapplying the lemma to successive restricted phases spends variable dimensions. It yields no superpolynomial amplification or oracle-barrier escape.

[Finite checks](check_specialization.py) compare projected and original solution sets on 720 small cases, 445 YES and 275 NO.
