# OTR-345 with three sets of cross-length constraints

Unconditional construction and search equivalence. No separation claim. [Executable checks](check_otr_cycle.py). Compare [OTR-3 balance](otr_balance.md). A layer is all consecutive windows of one length. A pair retains both within-length families and the corresponding cross-length tables. Every table is a Boolean predicate on its two windows, interpreted on locally consistent cells.

## Construction

Take any map F on m bits with F_i(x)=f_i(x_j,x_k), where the two sources can repeat and f_i is an arbitrary binary Boolean function. Use n=9m bits, m>=1. Block i in order is

    x_i p_i 0 y_i q_i 0 z_i 0 0

The zeros are required markers. Every table requires all markers in its two windows to be zero. For each length separately enforce p_i=x_j and q_i=x_k. To implement either equality, choose one window of that length containing each endpoint. If these coincide, pair that window with any other distinct window of that length. Conjoin rules assigned to the same table. Every length alone covers all positions and enforces all copy rules.

Use the following additional constraints once per block. Starts are one-based within that block.

| Family | First window | Second window | Predicate |
|---|---|---|---|
| 34 | length 3 at 1 | length 4 at 4 | x_i=y_i |
| 45 | length 4 at 4 | length 5 at 5 | y_i=z_i |
| 35 | length 3 at 5 | length 5 at 1 | z_i=f_i(p_i,q_i) |

Every table is nonconstant on realizable entries. Each window contains a marker so a rejection exists. Each same-length table accepts all-zero payload. Each cross table has at most one added rule, satisfiable with markers zero. The marker checks are deliberately redundant. Nonconstancy does not imply indispensability.

## Counts

After the common layout checks there are exactly 2^(3m) strings parametrized by x,y,z. Any one cross family leaves exactly 2^(2m), even for a noninjective F. Any two leave exactly 2^m. In fact every x has exactly one extension under any two. For 34+45 use y=z=x. For 34+35 use y=x,z=F(x). For 45+35 use y=z=F(x). With all three the remaining strings correspond bijectively to fixed points x=F(x). In particular F constant w gives a unique string but the 35 tables reveal w immediately.

## Putting arbitrary computation in the last consistency test

Given an acyclic fan-in two Boolean circuit C on u input bits with one output, use one coordinate per input and gate and two extra coordinates t,s. On input coordinates use identity. On gate coordinates use the original local gate functions on their source coordinates. If o denotes the output coordinate set

    F_t = (NOT o) AND (NOT s)
    F_s = t

At a fixed point the gate values are uniquely determined by the inputs. If o=0 then t=NOT t is impossible. If o=1 the unique extension has t=s=0. Thus the OTR witness count equals exactly the number of satisfying assignments of C, including zero. Constants and unary gates ignore unused ports. The explicit encoding has quadratic size in m. This gives NP-completeness without a uniqueness promise and a parsimonious transfer on unique instances.

## RP consequence

A polynomial randomized witness finder succeeding with probability at least 1/2 on every uniquely satisfiable instance of this layout would give RP=NP. Apply Valiant–Vazirani isolation to SAT, represent each resulting verifier by a circuit with no extra free inputs, then use the construction. Independently repeat polynomially many times and verify all outputs. On NO there is never a valid witness, and on YES an isolated solution occurs with inverse-polynomial probability. No guarantee on multiple-solution instances is needed. Conversely RP=NP gives search by amplified prefix decision and verification. Thus the universal recovery question on this layout already has the full difficulty of RP versus NP. See [isolation theorem](https://cs-people.bu.edu/mbun/courses/535_F26/lectures/lec18.pdf).

Counting completions measures logical freedom. It does not hide the local functions or limit how a solver uses the entire input. In particular the full circuit can be evaluated on a guessed input by a shared forward pass. No time lower bound for finding that input follows.

## Exact privacy for a random target, and its limit

For a fixed target w choose independent uniform m-bit a,b and set c=w XOR a XOR b. Use the same layout with fixed copy wiring independent of w. Replace 34 by y=x XOR a, 45 by z=y XOR b, and 35 by z=c. These are local bit tests. The 35 predicate may instead be z=c XOR p XOR q with p=q=x_i enforced by copies. All counts persist. Each two of the three cross families have exactly the same distribution for every target w because any two of a,b,c are uniform independent. Even unbounded computation on those tables alone has success at most 2^(-m) for uniform w. But the whole input reveals all shares by constant-size table lookups per block, and a fixed XOR circuit recovers w. The unique full string is then immediate. This is information-theoretic hiding for a restricted view and a counterexample to inferring time hardness from it.
