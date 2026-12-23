# First failed links with exact terminals and a common polynomial clock

23 December 2026. **Unconditional characterization and exact delay construction. P versus NP remains open.** [GCR §§8–12](gcr_search/GCR_search.tex) already proves the unrestricted mass and first-error equivalences. This note imposes the checked witness interface from the [U3671 historical-link proposal](history_jobs.md), fixes one polynomial clock for the entire delayed family, and identifies the first failed link exactly. It also proves eventual domination by every computable description-size bound in the equality case.

## 1. Normalized candidates

Encode a width-at-most-three CNF with densely numbered variables, a two-bit state (unset, zero or one) per variable, and a zero padding suffix. Use a self-delimiting source prefix. Assigning one unset variable changes only one state field. Take the fixed parent consisting of the unit formula (x₁) with x₁ unset and the child with x₁ set to one. From some fixed length N₀ onward these two queries exist at every length by zero padding. Require N₀ as the minimum legal length for all queries.

A fixed wrapper evaluates every fully assigned query directly. On partial queries it runs a payload p and checks every proposed witness against the formula and the prefix. Only a valid witness produces YES. Reject malformed inputs and treat any payload timeout as NO. Use a common payload clock (N+|p|+2)^k at input length N and exponent k. Interpreter, parsing and verification overhead is polynomial with a fixed exponent. For each fixed k, this is a uniformly clocked class of polynomial-time candidates.

A failed link is a parent/child pair, at the same physical length, with parent NO and child YES. Define e(p) as the first wrong-answer length and e_link(p) as the first failed-link length, with infinity if the event never occurs.

**Lemma 1.** For every candidate, e(p)=e_link(p). A false NO with a supplied satisfying witness yields a failed link in at most ⌈log₂ r⌉ internal answer probes when r≥1 variables remain unset and the endpoint answers are known.

A checked child witness satisfies the parent. Conversely, follow any witness of a rejected query to its fully assigned terminal, whose answer must be YES. This same-length path has an oriented NO-to-YES edge. Maintain an interval with those oriented endpoints and bisect it. No monotonicity of intermediate answers is required. The implementation pays for forming the queries, running the candidate, and checking each reply. This is the single-probe case of the existing [oriented-link search](history_jobs.md#4-sharp-tradeoff-for-locating-a-failed-link). The new equality concerns globally normalized candidates and physical first-error lengths.

## 2. Exact first-link delays under equality

**Theorem 2.** If P=NP, there is one fixed exponent k and an effective compilation of ordinary programs a into normalized candidates Dₐ at that exponent. If a halts in T(a) steps of a fixed universal interpreter on blank input, then

```text
e(Dₐ) = e_link(Dₐ) = max(N₀,T(a)).
```

Both values are infinite if a does not halt. Description overhead is polynomial in |a|.

Under equality, fix one correct polynomial-time witness program for the padded query language, using the standard SAT decision-to-witness implication. On a partial query of length N, Dₐ simulates a for N universal steps. If it sees a halt it returns no witness. Otherwise it invokes the fixed witness program. The terminal evaluator and YES verification remain in the wrapper. A universal interpreter given a as data has one polynomial bound for N steps, in N+|a|. Adding the fixed witness program therefore fits one common exponent, with slack for small lengths. The description stores a and fixed code, with at most polynomial compilation overhead.

Before max(N₀,T(a)) every legal answer is correct. At the threshold the padded one-variable parent is rejected, and its child is accepted by the independent terminal check. If a never halts there is no deviation from the correct witness program. This proves both first-error identities. The fixed complete witness program is used only under the equality hypothesis.

## 3. Quantitative classification

For fixed k let Eₖ(s) be the maximum finite e(p) over payloads of description length at most s in that normalized class, with zero for an empty maximum. The identical function results from counting first failed links.

**Theorem 3.** If P≠NP, Eₖ is computable for every fixed k. If P=NP, for every sufficiently large fixed k the function Eₖ eventually strictly exceeds every total computable function. At such a k, global link validity on candidate codes is Π⁰₁-complete and Eₖ has Turing degree 0′.

Under separation every payload makes an error, since a correct payload would decide an NP-complete language in polynomial time. Search for a verified false NO for each payload in the finite size class. All searches terminate, giving the maximum.

Under equality, take any total computable f. For each s, hardwire binary s into a fixed program that computes f(s), waits for more than f(s) interpreter steps and halts. Its code length is polynomial in log(s+2), even with ordinary transition-table compilation. The polynomial-overhead Dₐ has length at most s for every sufficiently large s. By Theorem 2 its finite first failed link is beyond f(s). The same programs fit any larger adequate clock.

An invalid link is computably enumerable by testing finite inputs and verifying the actual outputs. Theorem 2 reduces nonhalting to global validity, giving completeness. A halting oracle decides which of the finitely many candidates have an error, after which an ordinary finite search finds the lengths. Conversely Eₖ allows one to test a candidate through Eₖ(|p|) and decide global validity. This proves the degree claim.

In particular, under equality a computable invariant of the candidate code and a computable function of that invariant cannot universally bound finite first-link lengths. Otherwise take their composite's maximum over each finite size class. This obstruction grants full access to source code. It does not concern a bound proved for one specially selected implementation.

**Survival mass.** GCR §10 already gives the binary-digit proof for all clocked programs. The proof persists with this fixed-clock checked wrapper. Order syntactically distinct codes effectively, with padding, and use weights 2⁻ⁱ. Under equality the correct and incorrect index sets are both infinite. The limiting real has their correctness digits and is non-dyadic. Approximating it computes its digits, by refining until the interval excludes the relevant dyadic boundaries. Conversely a halting oracle decides its digits. For a length-ordered enumeration let J(s) be the last index with code length at most s. A strict convergence guarantee of error below 2⁻ᴶ⁽ˢ⁾ cannot hold before Eₖ(s), because any still pending error among those codes contributes at least 2⁻ᴶ⁽ˢ⁾.

## 4. What the direct closure attempt leaves open

The [Gutfreund–Shaltiel–Ta-Shma refuter direction](https://doi.org/10.1007/s00037-007-0235-8) and Lemma 1 help localize errors after a hardness or witness premise. They do not give a satisfying rejected query on the designated U3671 run under equality.

A proposed shortcut was to derive a computable checkpoint for every finite first link, or to enumerate certificates for all programs whose links are globally valid. Under the equality assumption Theorems 2 and 3 block those universal steps even with independently checked terminals. This is about recognition of global validity by program code. It is compatible with efficient proofs of individually selected finite jobs, and it does not exclude cheap proofs for the actual trained solver. In that narrower setting [U3701](solver_link.md) proves acceptance from a specific checker interface and U3702 shows why semantic correctness alone pays for no such interface.

To close the original proof one still needs an ordinary-code property of the **actual** trained implementation that produces the relevant guarded jobs within the original Mode 2 budget, or a different implication that forces a false NO. The checked wrapper and a short indexed description of the history do not supply it.

The construction works relative to an oracle as well. Apply it to an oracle verifier with a fixed-length partial-witness interface and an explicit padded one-variable test branch. The ordinary collapse-oracle test survives. For the PSPACE-complete Aaronson–Wigderson collapse pair, a polynomial-time machine with the base oracle can also evaluate the standard low-degree extension in polynomial oracle time, since the extension lies in PSPACE. Neither comparison establishes a barrier escape. A nonrelativizing and nonalgebrizing step would have to occur in the separate, missing implication about the actual computation.
