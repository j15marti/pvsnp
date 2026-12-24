# GCR-7 deletion audits with at most one missing class

[Checks](one_hole_check.py) · [Provenance](one_hole.csv) · [Marked cell compiler](audit_cut.md) · [Forced-bit profile](grid7.md)

Unconditional classifications. No separation or priority claim. We separate auditing the fixed answer 1 from generating answers correctly.

## First-use classes

Use the external run of AC1 with m designated cells in order, indexed from 0. Supply an initial matching. Delete each mark regardless of the predicted answer. Each pre-deletion query reports membership in its mark via the four-probe GCR-7 profile. A prediction is wrong only if a nonempty current family unanimously forces the other bit. A deterministic polynomial-time predictor may see the whole schedule and retain arbitrary state, but has no oracle feedback on whether it was correct.

Class j consists of initial matchings whose first used mark is j. Class m avoids all marks. Let S be the occupied classes and M=max S. Before step i the live classes are exactly j≥i. For M<m, an answer sequence a therefore makes exactly

$$
[ a_M=0 ]+\sum_{0\le i<M,\, i\notin S}[a_i=1]
$$

errors. Indeed at M the bit is forced one. Earlier, a missing class forces zero and a present class allows both answers. Later there is no promise. If M=m omit the first term. This holds even with arbitrary internal reuse.

Every polynomially bounded NP-defined score family with a known feasible score zero can be realized. Verify the proposed score j and its certificate and expose Boolean wires y_i=[j≤i]. Compile by AC1, marking the central triple of each designated bit's ON choice. The cycle forces that choice exactly for a true bit and the seven-edge gadget preserves it. Thus the marked positions used on a matching are precisely the suffix from j onward. All marks are vertex-disjoint. Gate descriptions, threshold wires and the board are polynomial in verifier size and m. The supplied score-zero certificate extends to a concrete initial matching. Provide it by a fixed construction independent of any unknown feasibility answers.

## Auditing all ones is Θ₂^P-complete

The language asks if the predictor returning one at every step makes any genuine error. Membership holds even for an explicit polynomial-time answer generator without correctness feedback: compute the answers, then ask all class-occupancy questions in parallel. Each is NP by supplying a matching. Apply the formula. We use the parallel NP definition of Θ₂^P, equivalent to logarithmically many adaptive queries by Buss and Hay ([formalization](https://www.cslib.io/cslib-frontier/CslibFrontier/Computability/Complexity/Classes/Oracle/ParallelNP.html)).

For hardness let Y be the unknown set of yes answers to n parallel SAT queries and f the polynomial-time final Boolean computation on that set. Guess a subset U and supply satisfying assignments for its members. Exactly U⊆Y are feasible. Set k=|U|. Permit as scores

* every integer from 0 through 2k,
* 2k+2,
* 2k+1 only when f(U)=0.

Take m=2n+3. Zero with empty U is always available. Only U=Y reaches the maximum cardinality, so M=2|Y|+2. All scores through M−2 occur. Smaller subsets cannot reach M−1. Hence M−1 is missing exactly when f(Y)=1. The all-ones predictor is correct at the final live step. It makes exactly f(Y) errors, with the only possible error immediately before that step. This proves hardness even on these restricted images. Membership is for the ordinary unrestricted language, without charging a separate promise-recognition test.

In contrast, all zeros always makes exactly one error on these images. Changing to the fixed pattern zero at odd indices and one at even indices avoids **all** errors on the reduction images since M is even. Thus a hard audit can coexist with a trivial competing predictor on exactly the same inputs.

## Removing the parity shortcut

Broaden the family to all three-step runs with class zero present, class three absent, and at most one missing class below M, which if missing must be M−1. A uniform polynomial-time predictor correct on this promise exists iff P=NP.

For each SAT search prefix, give score zero unconditionally, score one iff an extension with next bit one exists, and score two iff an extension with next bit zero exists. Compile with three marks. All four patterns meet the promise. Read the predictor's answer at index 1 after simulating its own first answer. Score zero has been removed. If exactly one branch extends, membership at index 1 equals its bit. If both extend, either bit works. If neither extends no prediction guarantee is needed. Thus sequential reconstruction followed by verification decides SAT. Each new board is a new invocation, with a known initial matching even on UNSAT sources. This charges one polynomial simulation and board compilation per variable, with no assumption about sharing. Conversely under P=NP test existence of a live matching containing the mark and answer accordingly. This also explains why an error-free predictor cannot simply rely on the supplied starting witness.

For a concrete pair defeating **schedule-only** predictors use S={0,1} and S={0,2}. The middle bit must be 1 and 0 respectively. A solver inspecting the board can distinguish these particular examples. The equivalence does not force such an error for a general solver.

## Scope

The maximum cardinality trick is the classical parallel-query simulation adapted to exact score occupancy. Compare [Krentel](https://www.sciencedirect.com/science/article/pii/0022000088900396) and [Wagner-style exact-value arguments](https://www.jucs.org/jucs_12_5/completenes_in_the_boolean/jucs_12_05_0551_0578_rothe.pdf). Our finite checks test the score logic, not an asymptotic lower bound. The earlier compiler has separate finite tests. The transcript and prefix arguments provide no nonrelativizing or nonalgebrizing step. A polynomial-time solver under the equality assumption survives every one of these audits. A universal failure theorem still needs an independent bound on selection using the explicit board.
