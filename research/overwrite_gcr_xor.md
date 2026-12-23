# Output-driven overwrites on the GCR signed chain

23 December 2026. **Unconditional control and an exact adaptive observation bound. P versus NP remains open.** We combine the unary-horizon overwrite model with the signed chain in GCR-SAT v4, Sections 2, 5–7. The construction charges the formula, all auxiliary wires and the full schedule. It permits arbitrary retention and sharing in any solver. There is a separate lower bound for a specified observation interface.

## 1. Exact overwrites with no new independent witness bits

Let H(x,w) be a background relation, where x is the explicit instance and w is its witness. On the forced-bit promise H has at least one witness and all witnesses agree on B(x). Fix r≥1 and anchor tᵣ to that bit. Leave t₀ through tᵣ₋₁ free in the background and define

```text
δᵢ = tᵢ₋₁ XOR tᵢ
Cᵢ = [δᵢ = zᵢ],     i = 1,...,r.
```

These are the selected clauses of the signed chain. With all clauses present δ=z. A relaxed assignment can have δ≠z. The terminal target will be t₀.

Keep two mutable register rows R₀ and R₁, initially the tags 0 and 1 arranged so the index of the smaller tag is tᵣ. At round j, let p be the smaller-tag index. Compute y=p XOR δⱼ. This output determines the first overwrite address. Overwrite row y with tag 2j. In the next step find the row with tag 2j and overwrite the *other* row with tag 2j+1. The physical schedule has 2r steps, encoded in unary. Every step changes its designated row. Both rows are overwritten every round and the output chooses their order. At the end of round j the smaller-tag index is

```text
pⱼ = tᵣ XOR δ₁ XOR ... XOR δⱼ.
```

The final index is t₀ for every relaxed witness. The visible state has lost the old tag ordering. For j≥2 different processed δ-strings with the same parity reach the same state, once the fixed round counter is accounted for. This loss concerns the visible registers. It does not constrain a solver's private memory.

Treat the trace as deterministic gate definitions in the background and extend each old witness uniquely. Supply δ from the witness's adjacent chain bits, not from new independent bits. This detail matters: using z instead in the relaxed verifier and requiring agreement with t₀ would silently reimpose a constraint. The trace can use O(log(r+2))-bit tag wires and fixed Boolean comparators. Each bit can be represented by a two-value variable. A Boolean truth-table clause translates into a unit comparison comparing the sum of its literal indicators to one. The domain values and Boolean menus can use the independent {1,2} anchors of GCR-SAT v4 Section 5. This is a polynomial encoding, not an asserted fine-grained bound for a stricter arithmetic grammar.

The decision version checks that the final index equals a specified bit. With z=0 and anchor tᵣ=1, this accepts exactly when the original background has a witness. Taking a 3-SAT background gives NP-hardness. An explicit witness and a replay of the polynomial horizon give NP membership. Nonterminal validity and forced-bit prediction retain the usual satisfiability promise when used below.

## 2. Exact adaptive cancellation, including what XOR can reveal

For each fixed x and a fixed witness w of the original background, the map from the r free t-bits to δ is a bijection: reconstruct tᵢ₋₁ backwards from tᵢ and δᵢ. Thus under the uniform distribution on relaxed witnesses δ is uniform and independent of w. The uniquely determined overwrite trace does not change this distribution. For each J properly contained in [r], conditioning on δⱼ=zⱼ for j in J leaves at least one unconstrained parity bit. The two terminal counts are both 2^(r−|J|−1) times the number of background witnesses. This retains the original exact signed cancellation with mandatory feedback-driven overwrites.

**Adaptive observation theorem.** A controller may inspect previously selected observations, retain them, use arbitrary nonlinear computation and adaptively request affine functions of δ over F₂. For a reachable transcript let A have the chosen coefficient rows. If the all-ones vector is outside the row span of A, the conditional terminal bit is exactly balanced. If it is in the span, the transcript determines the terminal bit relative to the fixed background anchor. When the anchor is known and probes have support at most b≥1, the exact worst-case number of probes for better-than-fair success with a strict worst-case cap is ⌈r/b⌉. With unrestricted affine probes the answer needs one probe.

**Proof.** Fix the controller's coins and a reachable transcript. Query addresses, coefficient rows and offsets are determined by previous answers. The inputs giving this transcript are exactly the nonempty affine fiber of the displayed equations. If the all-ones vector is absent from the span, the kernel contains a vector having odd parity. Translation by this vector pairs opposite terminal bits within the fiber. If present, a linear combination of the observed answers computes parity. Fewer than ⌈r/b⌉ probes cannot collectively cover all r coordinates, so no transcript then has the all-ones row in its span. Averaging over fixed coins preserves the fair-guess bound under uniform δ, which upper-bounds worst-case success. For the upper bound query the parities of a partition into groups of at most b, then add them. The unrestricted case is one such group. ∎

This test permits adaptive **choices** of probes based on the transcript. Granting an unobserved terminal or overwrite address as side information changes the observation model. In particular a solver that is already given a computed tag can read the encoded parity. No formula-reading lower bound follows from the assignment-space fiber calculation.

## 3. A circuit with arbitrary sharing can keep every version

On every full instance the update sequence uses the public vector z. A circuit may evaluate B once, keep every prefix parity pⱼ, and supply each address and tag version from the corresponding parity. Each completed pair of tags has fixed high bits and low bits pⱼ and its complement. After only the first write of round j, the high bits in either row are selected between two fixed tags, so each is constant, pⱼ, or its complement. The low bit of row zero is pⱼ₋₁pⱼ and the low bit of row one is (1⊕pⱼ₋₁)(1⊕pⱼ). Over F₂ the second product is the first product plus an affine function. One shared product suffices per round. The complete trace uses one evaluation of B and O(r) additional ordinary binary gates, with O(r log(r+2)) output positions and their indexing charged separately.

**Exact trace cost.** With independent public z and a constant anchor, the minimum number of AND gates for outputting the complete trace, with XOR and fan-out free, is r−1. If the anchor is an additional independent input, the minimum is r. These bounds permit arbitrary sharing across all stages and arbitrary retention.

For the lower bound, change coordinates from z to (p₁,…,pᵣ) when the anchor is constant, or from (p₀,z) to (p₀,p₁,…,pᵣ) when it is variable. Both are affine bijections on the independent inputs. The intermediate low bits of row zero include the distinct quadratic monomials pⱼ₋₁pⱼ for j≥2 in the first case and for j≥1 in the second. The monomials are linearly independent modulo affine functions by uniqueness of multilinear Boolean polynomials. With s AND gates, all output functions of a XOR–AND circuit lie in the linear span of the s AND-output functions and affine functions. This follows by induction over the gate list since every non-AND gate is affine in earlier wires. Their dimension modulo affine functions is at most s. This yields the matching lower bounds, and the first product is affine when p₀ is constant.

For the terminal bit the free-affine XOR–AND measure is exact:

```text
MC(B(x) XOR parity(z)) = MC(B).
```

The upper bound shares B. If every sign vector is allowed, set z=0 for the lower bound. If no fresh varying input is wanted, take zⱼ to be affine functions of the already present input coordinates. Then the terminal bit differs from B by an affine function of those same coordinates, and applying that affine change twice gives the same equality. Exact relaxation counts still hold for every fixed x and its fixed sign vector. This covers both arbitrary retention and arbitrary circuit sharing. The equality is the GCR-SAT v4 chain mechanism applied to the actual overwritten trajectory.

The construction rules out a transfer from exact cancellation plus mandatory output-dependent erasure alone to superpolynomial circuit size. The background core still contributes its own cost. For a trivial anchor there is an explicit linear-gate terminal circuit, with zero ANDs in the free-affine measure, despite the complete cancellation and the convergence of distinct histories. The scope is the stated composition. Other nonlinear payloads can introduce new computations. A useful lower-bound claim about such a payload must prove its cost in the unrestricted shared circuit or machine model. Positional provenance can use the exact round, row and field IDs and supplies no such extra premise.

## 4. Connection to the GCR error route

The adaptive calculation above is over relaxed witnesses. GCR's forced-predictor error is tested on explicit inputs, as in [GCR search §§4–6](gcr_search/GCR_search.tex). In the wrapped family, a predictor can reuse B and evaluate the public sign parity. To derive a false NO on the actual [U3671](../latex/Counterexamples/Counterexamples.tex) run, one still needs a genuine explicit rejected satisfiable query or a charged finite proof about that selected implementation. The overwrite interface and its cancellation identity supply neither. These scoped statements establish no nonrelativizing or nonalgebrizing separation.
