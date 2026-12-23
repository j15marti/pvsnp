# One-sided acceptance from actual gates, and a hard single link

23 December 2026. **Scoped unconditional compilers, conditional obstruction. P versus NP remains open.**

[U3671](../latex/Counterexamples/Counterexamples.tex) enumerates clocked SAT programs and eliminates candidates using explicit finite tests. It specifies no particular correct source program. Even on the equality branch we do not know which code wins. We keep that choice unchanged. This note separates a derivation from a specified gate interface from a claim about every possible winner.

Use the historical rule of [U3698, Sections 1–2](../latex/History_U3671/History.tex). A fragment starts with the supplied actual gate equivalences, input facts and any expressly listed hypotheses. Each derived row is a Boolean predicate of affine forms. Choose extra probes before answers. Every nonempty failing fiber must force a single earlier failure throughout that fiber. The earlier ID can depend on the answers. Charge the common row decoder, unary width and probe bounds, all coefficient circuits and each local response as in U3669. A fragment is not a new physical gate. When transferred to U3671 all wires must already be available in the completed region and all ranks must fit the [U3700 schedule](history_jobs.md).

## 1. A gate implementation that permits direct acceptance

Consider an ordinary circuit that emits a trace of $P$ clause records, each of width at most $k$ over $m$ variables. Record fields are actual wires. A separate checker in the circuit permits a NO only if the active final record is empty and every checked step is legal. Use the following precise interface.

* Each active line is an input clause or the resolvent of two active, strictly earlier lines on the indicated opposite pivot literals. The child can be a weakening. Inactive lines cannot serve as parents. Use padded, explicit, canonically sorted literal lists.
* Input and parent reads use binary multiplexers from actual records, with invalid addresses rejected. There are $M$ input clauses. An input step checks equality to the fetched input clause. A resolution step checks the pivot and inclusion of all remaining literals from both parents. All local checks, including range checks, use a regular circuit of size polynomial in $u=k\lceil\log_2(2m+2)\rceil+\lceil\log_2(P+M+2)\rceil$. A balanced AND collects their results and the final condition. Its value is the NO bit, or a necessary condition for NO enforced by an AND gate with any further test. The YES bit is its complement in the total two-answer convention (the complement of the actual NO bit).
* On guard $E$, a supplied witness $w$ satisfies every input clause. More precisely the required starting rows, for each input position $i$ and each possible list $C$, are
  $E\land(Q_i=C)\Rightarrow C(w)$.
  Obtain these as earlier conclusions in an application. The guard and each $w_j$ are charged historical predicates with common decoder and individual width and size at most $s$. A list address costs $O(u)$ even if there are exponentially many lists.

**Theorem 1.** This interface derives $E\Rightarrow\mathrm{YES}$ in $O(P+\log(P+M+2))$ additional ranks and description and local budgets polynomial in $u+s$ and the gate layout decoder size. The proof does not assume short circuits predicting the selected pivots, parent IDs, clause contents or internal computation of the trace producer.

**Proof.** Put $F=E\land\mathrm{NO}$. Propagate $F$ down the checking AND tree to obtain every guarded local pass bit, the final active flag and emptiness. A failed implication exposes a failed earlier implication or a bad AND definition by observing its two inputs and output.

For each read port, possible address $a$ and bit position, derive that on address $a$ its output equals the corresponding source bit. Start at the selected leaf and propagate the equality along its path, always guarded by the entire address. A failure exposes the preceding equality or a violated mux definition by reading the local gate wires. Other branches need no value prediction. All such paths run in parallel. Canonical binary routing gives a decoder polynomial in $u$. The same method works for fixed field permutations and padding.

At rank for line $j$, add all rows

$$
 F\land\mathrm{active}_j\land(R_j=C)\Rightarrow C(w).
$$

One must avoid choosing probes after reading the parent IDs. For that reason insert an intermediate rank for all branches of the local check, indexed by the two proposed parent IDs, input ID and pivot (unused fields are padded). Each intermediate row has the same conclusion with these extra equalities in the antecedent, including the step type. For a fixed branch, probe the explicit source records at those fixed addresses, the read outputs, all wires of this local step checker, and the witness forms for the displayed child literals and pivot. Use sentinel padding on invalid addresses. The local checker must range-check both literal indices and record addresses. On a failing fiber:

1. A failed read equality, local gate, or guarded pass condition is an earlier failure. With these correct, an invalid branch cannot pass.
2. For an input line the corresponding input satisfaction row fails.
3. Otherwise every nonpivot parent literal carried into the child is false. The observed pivot value falsifies one of the opposite pivot literals, so one concrete earlier parent satisfaction row fails. Its ID includes its observed list. All its needed witness bits are fixed by the child and pivot observations.

To remove the branch guards in the following rank, observe the branch fields. One intermediate row then fails throughout the fiber. This costs two ranks per line. At the end the empty clause is false, contradicting the guarded final conditions if $F$ holds. A last gate check gives the desired implication. All observation lists are fixed per row. True padding, arithmetic on fields, and the affine dependency test have polynomial cost. No checker gate is supplied as a free oracle.

This also gives a literal acceptance link for a restricted child known to supply a satisfying assignment to the parent under its guard. Apply the theorem with the child condition included in $E$. In the last-NO application a verified witness for the original query would instead bypass all child invocations.

**Limit.** This is a one-sided soundness statement. A machine that always answers YES trivially meets it. No polynomial bound on resolutions of arbitrary unsatisfiable queries is assumed. The trained program may have no such checker. A machine-code implementation must justify its connection to the displayed gates within the same budget. Merely being able to run an external proof checker is insufficient.

## 2. Restricting an affine proof without hiding parity work

**Lemma 2.** In a historical fragment substitute each old wire by zero, one or a surviving coordinate. Suppose the list of old wires mapped to one and the preimage list of each surviving coordinate have polynomial size and ordinary polynomial-cost enumerators in the charged parameters. Suppose each initial clause after substitution is a tautology or an available initial clause. Then the restricted conclusion has a fragment of the same rank bound at polynomial overhead.

**Proof.** The new coefficient at a coordinate is the XOR of the old coefficients on its preimages. Toggle the offset by the XOR on the one list. Translate all probes the same way. A new fiber maps into the original fiber with those answers. Any earlier failure there persists, and an initial tautology cannot be the designated failure on a nonempty fiber. Recompute affine dependency witnesses for the restricted forms. For a simple conclusion written using extra constant or duplicate forms, keep its original form slots and Boolean predicate, or use one extra rank to infer the syntactically simplified row by observing those slots. This last normalization is separate from the rank-preserving substitution.

The sparse hypotheses matter. Fixing exponentially many wires to one may require a parity computation over an indexed set. A short circuit for each summand does not supply that computation.

## 3. One hard parent–child link with an explicit witness

Choose a padded version of prefix 3-SAT. At lengths $N=2^n$ use a first bit $q$ requesting the additional restriction $x_0=0$ when set. Other fields encode triples of literals, with the all-zero body describing repetitions of $(\neg x_0\lor\neg x_0\lor\neg x_0)$. For example use $n$ address bits and a sign bit per literal (zero negative), as many complete triples as fit, and ignored trailing padding. Ordinary 3-SAT embeds with polynomial padding, using a fixed tautology whenever extra triples are needed. Other lengths may be rejected. The two special queries $(0,0^{N-1})$ and $(1,0^{N-1})$ have the same explicit all-zero assignment. The latter is the former with one satisfying restriction.

Let $G$ and $z$ be exactly the completed region and timeout output of U3698, without the terminal assertion. These are indexed deterministic gates of size $2^{O(n)}$, hence polynomial in $N$. Let $C$ be any regular clocked implementation of a decision circuit for the padded problem if available. Write $b$ for the OR of all body bits. Construct the following actual circuit:

* Mask every input to $C$ by $b$. Implement its gates so the masked copy outputs $c=b\land C(q,\mathrm{body})$ and **all** its internal wires vanish when $b=0$. For AND and OR use the masked inputs. For NOT use the binary gate $b\land\neg x$ on a masked input $x$, with no separate NOT wire. Use $b$ for a masked one and zero for a masked zero. Treat these binary gates by their truth-table clauses.
* Independently evaluate $G$. Set $t=q\lor z$, $g=t\land\neg b$ (one binary gate) and $Y=c\lor g$.

Use fixed input pins, binary deterministic equivalences, no surplus free bits and no unlisted constants. The special-case equation is independent of any guesses about the SAT solver. On a nonzero body the result is $C$. On the zero body the child always accepts, and the parent returns exactly $z$.

**Theorem 3 (unconditional reduction).** A historical fragment of budget $K$ and depth at most $H^2$ deriving the link $Y_{\rm child}\Rightarrow Y_{\rm parent}$ from the pinned definitions of both runs gives

$$
 J_2(n)\le\operatorname{poly}(n+K).
$$

This includes two disjoint copies of the computation, with the regular address convention above. It concerns the historical rule, not arbitrary proof systems or an arbitrary ordering of Mode 2.

**Proof.** Identify corresponding region wires of both copies with one copy of $G$. Send all masked solver, body and OR tree wires to zero. Parent $q$ is zero and child $q$ is one. Map parent $t,g,Y$ to $z$ and child $t,g,Y$ to one. Every extra gate is now tautologically correct. Each region wire has two preimages apart from the three extra copies of $z$. Only four coordinates are mapped to one. All addresses are regular. Apply Lemma 2. The link reduces to $z=1$. Use U3698 Theorem 2 with a single fragment and one final normalization rank. This returns to the original timeout tableau without modifying its program.

**Corollary 4 (conditional obstruction).** Under P = NP there are two correct polynomial-time uniform polynomial-size solver families for this same language, agreeing everywhere, for which this particular link admits a polynomial-in-$n$ historical proof in one implementation but needs $2^{\Omega(n)}$ budget at the stated depth in the other.

**Proof.** Choose $C$ by unrolling a fixed polynomial-time algorithm with the ordinary regularly indexed tableau convention. Under equality U3671 gives $z=1$ for every sufficiently large $n$. Patch the finitely many smaller lengths by the correct algorithm. The hard solver is now correct. A small link proof would violate Theorem 3 and U3671's eventual exponential bound. For the easy implementation use a constant one in place of $z$ on the special branch. Prove $b=0$ up the balanced OR tree from the input pins, then propagate $t=g=Y=1$ in the parent. These are indexed local gate implications of depth $O(n)$ and cost polynomial in $n$. Correctness on all bodies is the same. The uniformity here is polynomial time in the physical input length $N$, and the particular layout permits local decoding in polynomial time in $n$.

The lower bound is exponential in the address length, only a positive power in the physical length. This is a reduction using the existing hard output. It is no independent proof of hardness of SAT. The inserted region is essential to the exhibited parent circuit's output on the special input, yet a semantics-preserving optimizer could replace it by a constant under equality. Neither family is claimed to be the trained winner.

## 4. Consequence for the proposed route

The gate argument in Section 1 checks an actual NO mechanism. A general shortcut from correctness, a simple witness and syntactically adjacent restrictions alone encounters Section 3. The hard circuit is deliberately constructed. A successful proof must explain why the designated program has exploitable structure or pay for a certified replacement on its real queries. Equality of two answers as mathematical functions does not pay for that replacement. The [U3700](history_jobs.md) joining theorem still applies after those links are supplied.

Neither construction proves that the required witness is available on the event guard. On the stabilized branch an early halt is impossible. A noncircular derivation must authenticate the guarded statements rather than relying on the absence of the event. No nonrelativizing or nonalgebrizing separation follows.

[Finite controls](solver_link_check.py) exercise the masked gates, paired substitution, a bounded-width resolution step and the need to expose the pivot. They do not simulate the hypothetical trained winner.
