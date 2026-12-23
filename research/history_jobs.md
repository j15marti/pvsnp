# Independent proofs for the last NO in U3671

23 December 2026. **Conditional separation criterion. P versus NP is open.** Theorem 1 is an unconditional compiler with an explicit validity-circuit charge. Theorem 2 uses P = NP to eliminate that extra premise. Sections 3 and 4 describe what would suffice on the original program and where the construction stops.

## 1. Overlapping intervals for private proofs

Use [U3669 and U3671](../latex/Counterexamples/Counterexamples.tex), in particular the deterministic program in Section 9, and [U3698](../latex/History_U3671/History.tex), Sections 1 and 2. Keep the original SAT training, doubling loop, printer, modes, final query and external cap. No new gate variables are added.

Let $G$ be the deterministic definitions and initial pins of the completed region $|x|\le 2H-t$ of U3698, without the last unit $z=1$. Deterministic choices are fixed. A row is a Boolean test of a bounded list of affine forms over $\mathbb F_2$ on this region. A fragment derives a designated row by the U3698 rule. Before seeing answers, choose extra affine probes per row. On every nonempty fiber of its own forms and those probes on which it fails, one strictly earlier row must fail everywhere. Give the outer description and each local response separate bounds, charging address widths, circuits, unary list sizes, wiring, coefficients and dependency witnesses as in U3669. The response need not be selected by the outer circuit.

A single ordinary circuit of cost at most $S$ decodes a job name of length at most $S$ into a padding tag or

* a required row $R_j$, with one distinguished job for $z=1$,
* an integer interval $(a_j,b_j]$ with $0\le a_j<b_j\le H^2$.

Use fixed-width names including any length fields. A primitive row description has explicit Boolean syntax and coefficient access by charged circuit. The target comparison uses canonical syntax, or equality of all specified coefficients checked universally. Windows may overlap. No job may assume a job whose **end** exceeds its own **start**.

A candidate string $p$ for job $j$ describes a fragment with at most $b_j-a_j$ ranks deriving $R_j$ from $G$ and any earlier job conclusions with $b_i\le a_j$. It may cite those rows by name, never their purported proofs. Pad to finish exactly at $b_j$. Limit each description and response to $S$ bits, with shorter strings framed. Write $V(j,p)$ for validity of this local derivation. This checks the referenced *statements* against the common circuit. It makes no recursive validity calls.

**Theorem 1 (union by address).** Suppose each job has at least one valid candidate. Suppose a circuit $F$ of length $B$ accepts some candidate per job and accepts only valid candidates. Then the frozen tableau has

$$
J_2(n)\le \operatorname{poly}(n+S+B).
$$

Neither the number of names nor the number of accepted candidates multiplies this bound.

**Proof.** Use the exact tuple (job, candidate string, local rank, row) as an address. Insert true padding when the job is absent, the rank is out of range or $F$ rejects. Otherwise run a universal circuit on the embedded description, translating local rank $r$ into $a_j+r$. Universal evaluation of a serialized circuit of size $S$ costs polynomial in $S$ including routing. This is one decoder receiving the candidate as input. An address field of $S$ bits is charged in full.

An internal response refers to the same candidate at an earlier translated rank. A response citing an earlier job $i$ can append **any** accepted string for $i$ and point to its designated conclusion at $b_i$. Existence is enough because this choice belongs to the local response. The earlier row is identical on the whole fiber, and its rank is strictly smaller even when $b_i=a_j$. Extra index bits and renewed affine dependency witnesses are polynomially bounded. No circular reference is possible. Retain all completed ranks. The distinguished conclusion is present by coverage. Apply U3698's exterior insertion schedule to this single ranked array, then release auxiliaries at the original endpoint. This proves the claim.

The hypothesis on $F$ is real. Including every syntactically well-formed string would insert invalid claims. Hashing candidate names cannot validate a claim.

## 2. The consequence on the stabilized branch

**Theorem 2 (no supplied proof selector or validity circuit).** If for infinitely many lengths on the eventual-timeout branch the jobs above have $S=2^{o(n)}$ and each has some private valid fragment, then P differs from NP. The statement means that eventual timeout implies the indicated coverage. Infinite early halts already refute equality by U3671.

**Proof.** Assume equality. Given the layout parameters, the full job decoder, unary $S$, name and candidate, $V$ has a fixed polynomial hierarchy test. The U3698 Lemma 1 test universally challenges a rank and row, guesses probes, universally challenges answers, then guesses a dependency response and checks it universally. For a job axiom, the verifier reads its row and end time from the decoder and checks the inequality. It never asks for a proof of that axiom. Equality of coefficient accessors can be tested by a column challenge. The number of quantifier blocks does not grow with any interval length or nesting depth.

Under equality this **one fixed language** has a polynomial-time decider. Hardwire the common input to its standard circuit simulation, obtaining $F=V$ with $B=\operatorname{poly}(n+S)$. This is analysis of a witness for the existing semantic checker. It does not give an oracle to the embedded machine. Theorem 1 gives $J_2(n)\le(n+S)^d$ for a fixed sufficiently large $d$. U3671 forces $C(n+2J_2(n))^a>2^n$ at all late lengths for fixed $a,C$, contradiction. The exponent pays for the original response printer as well.

**Scale of the change.** The explicit multiplexer of U3698 Theorem 2 pays for the sum of the selected descriptions. Here $2^S$ simultaneous obligations can have unrelated local solutions, and even a chain of $H$ jobs can use $H$ ranks apiece. For a finite example of the accounting, take $H=2^n$ and $S=n^3$. The roster has room for $2^{n^3}$ job names, with $n$ bits sufficient for a zero-based stage number. The job *statements and times* still need a common small circuit. There is no claim of a strict separation of minimum proof sizes for the fixed instance. An already indexed fragment also fits as one job.

**Adversarial form.** Under equality some $\delta>0$ works at every sufficiently large length. Every well-formed roster within $S=\lfloor 2^{\delta n}\rfloor$ has at least one job without a valid private proof within its window and budget. Choose $\delta$ sufficiently small relative to $ad$. Moreover that job can be located in polynomial time in $n+S$ under equality by prefix search for a name satisfying $\forall p\,\neg V(j,p)$. This does not identify the right roster.

## 3. Applying the rule to a false NO

The only possible early halt in U3671 follows a NO to an explicit error query $Q$. If this halt occurs, there exists a satisfying assignment to $Q$. This observation suggests testing only the direction of SAT self-reduction needed for a false negative.

Here is a precise sufficient interface. All expressions used as rows must be ordinary charged predicates on the existing region. Use a short indexed family of possible halt events $E_j$. Supply a final job deriving $z=1$ from $G$ and the exclusions $\neg E_j$. The job must cover the full timeout flag, including clock and cleanup. It can use all potential halt positions. A partial trial that has not generated a halt needs no assertion about its eventual answer, but the absence of a halt before cutoff still needs proof.

For one event abbreviate $E=E_j$. Use bit predicates $w_1,\ldots,w_m$ for a proposed satisfying assignment of its query. Let $B_i$ represent a proposed YES answer after the first $i$ chosen bits. Allow padding to a fixed length with inert variables. Require private derivations of the following rows.

1. $E\Rightarrow\neg B_0$, linking the actual recorded answer to the root.
2. $E\Rightarrow B_m$, justifying the accepting leaf.
3. For each $0\le i<m$ and $c\in\{0,1\}$,
   $$ E\land(w_{i+1}=c)\land B_{i+1}\ \Rightarrow\ B_i. $$

The second item can use separately proved satisfaction of each clause on $w$ and a checked link to the leaf. For instance, a fragment deriving the leaf from those clause rows can be a separate job. All component predicates, including any guard and child choice, must have a common charged decoder. If a hypothetical solver call is absent from the tableau, it has no free output wire. Its surrogate needs explicit forms and a proof of the required links. The semantics of a correct SAT decider do not automatically give those proofs.

**Parallel contraction.** Prove the two endpoint rows and all edge rows in parallel from $G$ when independent. Derive $E\land B_{i+1}\Rightarrow B_i$ by exposing the chosen bit. Join neighboring intervals by deriving $E\land B_k\Rightarrow B_i$ from the two links through $B_l$ for $i<l<k$. Observe the middle predicate's forms. On a failed conclusion either value forces one premise to fail throughout that fiber. Include the same guard and endpoint forms syntactically. Duplicate slots or use union lists. This takes $\lceil\log_2 m\rceil$ balanced ranks, carrying odd leftovers, and two more ranks suffice to derive $\neg E$ via the endpoints. For $m=0$ use the endpoints directly. Canonical level and position indices compute the clipped intervals by binary arithmetic. With simultaneous edge proofs of duration $D$, the event costs at most

$$
D+3+\lceil\log_2\max(1,m)\rceil
$$

ranks before the final collection job. Charge any earlier prerequisite stages separately. The longest scheduled completion must fit $H^2$. A query of length $2^{O(n)}$ has short indices, but this fact gives no short decoder for the bits.

More generally, a one-sided link across an unchosen alternative is unnecessary. A single witnessed path suffices. The resulting proof is sound even if the proposed $B_i$ are inaccurate on other histories. The scheme is a sufficient implication calculus, not a certification of the solver on arbitrary SAT instances.

## 4. Sharp tradeoff for locating a failed link

Here the observer knows $B_0=0,B_m=1$ and the intermediate answer bits are otherwise arbitrary. It must output an **oriented** violated link $i$ with $B_i=0,B_{i+1}=1$. In round $j$ it asks at most $q_j$ affine questions of the answer bits, chosen together after previous rounds. There is no access to the underlying gate definitions in this comparison.

**Proposition 3.** For $m\ge1$ a deterministic strategy exists exactly when

$$
\prod_{j=1}^r(q_j+1)\ge m.
$$

This is an application of the affine single-element recovery argument of [B. Rossman (2021)](https://users.cs.duke.edu/~br148/single-element-recovery.pdf), with the orientation and individual round allowances made explicit. We give the argument to identify precisely what is charged.

**Upper bound.** Divide the current interval into at most $q_j+1$ nearly equal nonempty subintervals. Ask the internal boundary bits. Some consecutive endpoints have values zero and one in that order. Continue there. The remaining length is at most the ceiling of the original length divided by the product so far.

**Lower bound.** Set $x_i=B_i+B_{i+1}$ over $\mathbb F_2$. These vectors fill the odd-parity hyperplane, and the answers are affine functions of $x$ by prefix summation. An oriented answer in particular identifies a coordinate equal to one. For a nonempty remaining affine space $A$ let $\mu(A)$ be the minimum weight of a linear form identically one there. Initially it is $m$, since the all-ones vector is the unique such form.

For a batch with $q$ questions the attainable answers form an affine space of dimension at most $q$. For each attainable answer choose a minimum-weight form equal to one on its fiber. Each chosen form factors on $A$ through an affine function of the batch answers, since it annihilates the direction kernel of the batch on $A$. These functions cannot all vanish at any attainable answer. In affine coordinates on the answer space, the inconsistent system of at most $q$ unknowns has a subsystem of at most $q+1$ equations whose left-hand affine functions sum to one. Indeed their augmented vectors span the constant one vector, so take a basis. The corresponding sum of original forms is one on $A$. Hence some child has measure at least $\mu(A)/(q+1)$. Follow such children. A leaf identifying a coordinate has measure one. This proves the product bound.

**Translation back to proofs.** Combine consecutive subchains in groups of at most $q+1$ by reading the forms of the at most $q$ internal boundary predicates. A failed outer implication fixes the oriented endpoints and the guard. Some earlier subchain fails throughout the refined fiber. For fixed $q\ge1$ this uses $\lceil\log_{q+1}m\rceil$ joining ranks and at most $qw$ extra forms per join when each boundary predicate has width at most $w$. The decoder uses integer arithmetic on the addresses. This is a construction for Mode 2. The lower bound concerns only the answer-bit search. It does not lower-bound arbitrary historical proofs using other wires.

## 5. Where the construction fails to close

The trade is between *depth of aggregation* and *cost of producing the links*. For a path with all predicates explicitly listed, balanced aggregation follows directly from implication composition. The contribution here is the placement on the unchanged tableau, with separate private proofs for succinctly indexed obligations. The table of answers for all restrictions would generally be unaffordable.

Two controls isolate what cannot be dropped.

* A constant-zero answer at every node obeys every internal OR recurrence and still lies about a satisfiable root if the accepting terminal is unchecked. Compare [U2331](three_spine_agents/C2_cas_high_ph_amplification/2026-12-14_004731Z_self_reduction_circuit_high_same_tail.md). Conversely, omit the edge from $i+1$ to $i$ and set all answers through $i$ to zero and all later ones to one. Both endpoint conditions and all remaining links hold under $E=1$.
* Bounded cost polynomial in the explicit query length alone is inadequate. For a query of length $2^{\gamma n}$ a degree-$k$ allowance is $2^{k\gamma n}$. It need not fit the budget in Theorem 2. A direct gate replay can meet a polynomial-in-query-length bound for a clocked invocation given its full initial configuration and still supply no useful saving.

The failure of a proposed certificate guarantees an error witness under a hypothetical early halt. It supplies neither an indexed description of that witness nor local derivations checking the solver's one-sided links on all relevant histories. Proving those uniformly cheap on the actual computations, or finding a different small roster with coverage, remains open. Guessing the final outcome without such proofs is circular.

The union construction uses bounded quantification and ordinary circuit simulation. The implication composition uses only Boolean truth tables. Neither establishes a nonrelativizing or nonalgebrizing step. For the oracle diagnostic see [U3671](../latex/Counterexamples/Counterexamples.tex) and [the historical-row analysis](../latex/History_U3671/History.tex). No unconditional class separation is claimed.

## 6. Finite controls

Run [history_jobs_check.py](history_jobs_check.py) with Python 3. It checks 16,380 answer strings through 12 links, missing-link controls 243 candidate-availability schedules and 162 exact minimax games on at most six links with three batches of zero to two affine observations. These are finite consistency tests, not a solver simulation or a proof of coverage.
