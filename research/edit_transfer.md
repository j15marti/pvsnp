# Conditional witness descriptions under edits to arbitrary edges

Unconditional transfer lemma and an equivalence, no separation claim. [Checks](check_edit_transfer.py). Compare the [padding menu](population.md), where free bits reside in an isolated component. Here every edge position may change, including the edges encoding the problem.

## Graph construction

Use the GCR-7 graph convention of 3b vertices and threshold 2b. For an integer r >= 0 set t=2r+1 and B=bt+r. Replace each vertex by a clique of t copies, joining groups completely precisely for original edges. Add 3r universal vertices. Call the center C(G). It has 3B vertices and threshold 2B.

For **every** graph H within r edge toggles of the center, G is YES iff H is YES. Given G and any valid witness in H, one can recover a witness in G deterministically in polynomial time without knowing the edit list.

Proof. A base witness lifts to 2bt+3r vertices. Remove one endpoint for each deleted internal edge. At least 2bt+2r=2B remain. Conversely discard all added universal vertices from a witness in H. Compare surviving pairs against the center reconstructed from G. Remove one endpoint for each pair absent in the center. There are at most r such pairs, since they were inserted by the edits. The remaining clique of copies has size at least

$$2B-3r-r=2bt-2r=(2b-1)t+1.$$

Project distinct groups to the base. At least 2b groups remain and they form a clique. All steps are polynomial, even when the witness depends arbitrarily on the corruption.

## A quantitative transfer

Fix a polynomial-overhead universal machine, plain binary descriptions, base bit length m and target bit length n. Write C_k(H) for the minimum description length of any valid witness conditional on H under clock n^k, infinity if no program succeeds. Suppose r=r(m) is polynomially bounded and polynomial-time computable. A program q given G produces H within the radius in m^a time. If a program p produces a witness on H within n^k steps, a wrapper runs q then p then the projection. For lengths at most polynomial in m there exists a fixed d depending on the clocks, encoding and radius rule such that, for all large m,

$$C_d(G)\le |q|+|p|+O(\log(|q|+2))+O(1).$$

Encode q with a self-delimiting length and use the rest for p. The wrapper need not reconstruct any internal computation twice. For logarithmically short q and p one can instead enumerate all pairs in polynomial time and verify. This yields a constant description at a larger fixed exponent. The same enumeration works for any uniformly polynomial-time list of polynomially many neighbors.

## Full balls versus accessible neighbors

For every **fixed** r, the following is equivalent to P differing from NP. For each k there are arbitrarily large YES base graphs G for which every H in the full radius-r ball has C_k(H) greater than floor(log2 n).

Indeed the ball has at most (r+1)n^r elements. Eventual coverage of even one neighbor per YES base by even one short program gives a polynomial solver by enumerating all neighbors and programs, projecting and verifying, with a finite exception table. Conversely a polynomial solver fits some fixed clock on all large inputs. Taking arbitrary constant description cutoffs instead of floor(log2 n), universally quantified over cutoffs, gives the same equivalence.

For growing polynomial r, the same equivalence holds with balls restricted to neighbors produced by programs q of length at most floor(log2 m) in m^a steps, universally quantified over fixed a and k (always include the center). Reject invalid outputs. Enumeration remains polynomial. This permits even many changes chosen after analyzing G. It does not cover unrestricted long edit lists. In particular a neighborhood of size superpolynomial cannot be searched by this enumeration within a fixed polynomial bound.

## Fixed-clock warning

Checking a supplied clique uses one fixed polynomial independently of k. Directly certifying that all short solvers failed by simulation uses a polynomial whose exponent depends on k. Robust projection solves neither this cost issue nor the existence of a base with high C_d. An easy base solver can ignore edits, read a representative per group on the center, and solve centers. For a full robust decoder on corrupted inputs one may use majority on t squared cross edges per group pair, solve the reconstructed base and repair the lifted clique. Thus hardness cannot come solely from the corruption. These arguments provide no nonrelativizing or nonalgebrizing separation.

## A counterexample to unrestricted persistence at growing radius

Take r=b. Every YES center has a neighbor at distance exactly b solved by the same fixed polynomial program. Choose exactly 2b base witness vertices. Of the 3b added universals, reserve the first as a marker. For each of the b excluded base vertices i delete the edge between the marker and the first copy of i. The reader recovers b from B=2b^2+2b, reads these adjacencies and takes all copies of the indicated 2b groups plus all added vertices. No deleted edge is internal. This succeeds even if the original base was hard. It disproves the full-ball assertion for this radius rule, unconditionally, at a sufficiently large fixed clock. The writer was given the witness. A cheap uniform writer on all YES bases would itself solve the search problem by composition.

More generally for any fixed positive integer h use r=ceil(b/h) and t=2r+1. At sufficiently large b there are at least r times 2^(3h) distinct edges between the added universal vertices. Partition that many in lexicographic order into r blocks of 2^(3h) edges. Encode the 3b membership bits padded to 3hr bits in chunks of 3h by deleting one indicated edge per block. The reader recovers b from strictly increasing B(b), decodes the membership vector and repairs the lifted clique by dropping one endpoint per deletion. This also works with h=floor(log2 b/4) for large b since 2^(3h) <= b^(3/4) and r is of order b/log b. For this last rule B(b) may cease to be increasing. Try all b up to B consistent with the rule, verify and return the first valid answer. Thus even O(b/log b) arbitrary toggles suffice. This scale is optimal up to constants for encoding **all** 2b-subsets of a fixed complete base by edit patterns at polynomial size, since the number of patterns is at most (r+1)n^r and binom(3b,2b) is exponential in b. That counting statement concerns transmission of a prescribed subset, not finding any witness.
