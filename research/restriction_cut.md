# Adaptive local SAT challenges under shared restriction states

23 December 2026. Scoped unconditional result. The amplification counts distinct failed equations and fresh challenges against a list of cached keys. It does not lower-bound unrestricted computation. [Finite check](restriction_cut_check.py).

## 1. L5 and L6. The game

Use Circuit-SAT on an explicit circuit F with n named input bits. A single partial assignment ρ in {*,0,1}^n names a state, regardless of which order assigned its bits. An arbitrary Boolean table D(ρ) purports to answer whether a completion satisfies F. The table may be computed on demand by any shared program. For every free i the required equation is

    D(ρ) = D(ρ with i=0) OR D(ρ with i=1).

The key is (ρ,i). At depth n require exact evaluation of F. A violation is checkable with three calls and O(n) additional work for explicit states. Use the ternary rank of ρ and the index i for collision-free naming. Semantically equivalent states with different assigned sets are distinct keys. No charge for evaluating a key is inferred from its identity.

Fix 0 <= d <= floor((n-1)/2). Say the boundary is clean if terminal answers are correct and every equation at parent depth j outside [d,n-1-d] holds. The upper boundary in the tree near the root is a substantive promise. Exact terminal evaluation alone does not imply it.

## 2. L7 for individual equation keys

**Theorem.** If the root answer is wrong and the boundary is clean, the table violates at least

    K = n binom(n-1,d)

distinct equations, even when all orders share the same table. At least binom(n,d) distinct parent states are involved. Both minima are sharp. More precisely, if e_j counts failed equations at depth j then

    sum_j e_j / (n binom(n-1,j)) >= 1.

**Proof.** Choose any permutation of the variables. If the root is a false negative, follow one fixed satisfying assignment. Until a failure occurs, a reported zero forces both child reports to be zero. The terminal report must be one. If the root is a false positive, follow any reported one child until neither child reports one. Such a failure must occur because every terminal is zero. In either case the first failing key exists.

For a fixed key at depth j its assigned set must be the first j variables in some order and its split variable must come next. At most j!(n-j-1)! permutations can be charged to it, regardless of branch choices. Divide by n! and sum. The smallest denominator in the permitted band is K. Each parent accounts for at most n-d keys, giving the parent bound.

For equality take F identically zero and report one exactly at depths at most d **and** with every assigned bit zero. Each earlier one has a zero-setting continuation and an earlier zero cannot regain a one. Exactly the all-zero partial assignment on each d-set fails at every free split. For the opposite polarity take F true only on the all-zero input and report one exactly on compatible states deeper than d. The same keys fail. QED.

For d=floor(log2 n) the count is n^Θ(log n), by the elementary binomial bounds. For central d it is Θ(sqrt(n) 2^n). With d=0 only n failures are guaranteed. Exact terminal evaluation and even exact evaluation of the last d levels do not exclude this linear example with the failure at the root.

## 3. Adaptive avoidance without expanding the permutation tree

Project a key to (assigned set, next variable), forgetting all assigned values. Let H be any explicit list of previously challenged projected keys in the band. Give a key at level j weight 1/(n binom(n-1,j)). If the sum of weights is below one, a fresh failure can be forced even if the solver replaces its entire table between rounds, provided each round has a fixed wrong-root, clean-boundary table for the same F.

Construct a permutation avoiding H by conditional expectations. Given prefix set T of size t, a past step has known hit status. A future entry (S,i) with |S|=j>=t has conditional hit probability zero unless T is contained in S. Otherwise it is

    (j-t)! (n-j-1)! / (n-t)!.

Average the expected number of hits over possible next variables. Choose a minimizer, preserving expectation below one. At completion the integer hit count is zero. This takes O(n² (|H|+1)) entry inspections with polynomial bit cost, using factorials of O(n log n) bits. No search over n! orders is necessary.

Follow Section 2 on this permutation. The false-negative construction requires a witness, which a planted-instance generator can retain. On an UNSAT instance with a reported one no witness is needed. At most 2n+1 calls suffice given the root, with a terminal check if necessary. Consequently the first K rounds can each exhibit a previously unseen projected failure even under adaptive table replacement. The list and the calls belong to the challenger. The proof gives no inexpensive universal procedure to identify the wrong root.

## 4. Why unrestricted amplification fails here

The sharp examples have polynomial-size uniform circuits. Count assigned bits, compare with d, and test whether any assigned bit is one. All exponentially many failures have a single short description. On the constant-zero example a single replacement by constant zero repairs every failure and the root. Thus the game resists literal key reuse while allowing wholesale semantic repair.

There is an additional exact obstruction. To detect a false positive on a known UNSAT input one permutation suffices. To detect a false negative with a supplied witness one permutation also suffices. Counting all failures does not require a decision procedure to visit them. Without the boundary promise an incorrect table can concentrate all errors at the root even on an arbitrary F by using exact answers below it and flipping the root. A correct solver has no failures at all.

[U3696, Sections 3–5](present_edges.md) counts support of true rejection traces of exact circuits. Its quantifier is incompatible with treating the wrong tables here as exact solvers. Multiplying that support by K is unjustified. A separation still needs an independent reason a clocked solver must err or pay for distinct work within a single execution. This counting proof uses only the restriction tree and terminal truth values. It works unchanged for oracle predicates with terminal access and gives no nonrelativizing or nonalgebrizing separation.

## 5. Finite verification

The checker enumerates every subset of the Boolean lattice containing the empty set and excluding the full set through n=4. It checks the minimum directed outgoing cut under the clean-boundary restriction. These cuts model the all-zero-path construction with arbitrary marked subsets. The checker also tests the avoidance algorithm through exhaustion of K rounds on that construction. It does not enumerate general ternary tables.
