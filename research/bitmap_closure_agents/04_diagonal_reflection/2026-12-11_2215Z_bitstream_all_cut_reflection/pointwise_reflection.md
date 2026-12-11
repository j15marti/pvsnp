# Pointwise consistency reflection and the canonical coverage gap

December 11, 2026. Secondary backup audit supporting the diagonal/reflection lane. Status: a scoped corollary extending the conclusion format in U1576, a rigorous repair of a formalization issue, and an unresolved quantitative source-coverage premise. No P versus NP separation is established.

## 1. Sources and selected proof spine

Read the supplied latest AGENTS.md, README, unconditional registry through U1576, relevant corrections-audit scope, and the original PACD/CO-SACL, EPD, ABRM, cold-cone, NESD and HLCR notes. The strongest defensible route among these is

\[
\text{independent canonical source coverage}
\Longrightarrow \text{ABRM ordinary admission}
\Longrightarrow \text{PACD/NESD contradiction under NP=coNP}.
\]

The checked source is the actual PACD co-source, not an independently supplied succinct circuit. Fix an integer \(d\ge3\) before taking \(N\to\infty\). On valid input \(x\), \(C_d(x)=1\) means that the encoded nondeterministic machine has no accepting branch on the entire original \(x\) within \(H=N^{d-1}\) native steps. U1570 supplies a fixed outer interpreter \(J\), code \(q\), that parses the second code \(p\) and simulates \(M_p\) on the entire original input. Write

\[
X_{p,N}=\{qpy:|qpy|=N\}.
\]

Codes are self-delimiting, their finite lengths are eventually eligible, and fixed-machine normalization and interpretation have charged quasilinear overhead. The model is a uniform fixed finite-alphabet multitape machine with sequential read-only input, ordinary local tape operations, and no oracle or advice. [1,2]

For a source-bound ABRM certificate, let \(Q\) contain the original input, complete shared witness, source binding, preprocessing, all addressed-read authentication, and all emitted residual lengths. Under NP=coNP choose one fixed explicit Circuit-UNSAT verifier of exponent \(\gamma\) before choosing \(d\). ABRM gives

\[
T=\widetilde O\!\left(Q+\sum_i\min\{D_i,2^{r_i}L_i,L_i^\gamma\}\right).
\]

If \(Q\le N^{\alpha+o(1)}\), \(\sum_iL_i\le Q\), and \(\max_iL_i\le N^{\lambda+o(1)}\), the all-collapse choice has

\[
T\le N^{\alpha+(\gamma-1)\lambda+o(1)}.
\]

The first two arrows above are proved conditional implications. What is not proved is that an effectively available, sound source-bound scheme covers the final admission's own eventual accepting slice with this exponent strictly below \(d-1\). One projected external input at infinitely many lengths in each eventual accepting slice suffices for the NESD contradiction. Proof multiplicity does not count as projected source coverage. [1-5]

## 2. Audit of U1575: consistency really is enough

For fixed \(d,p\), HLCR uses the compact arithmetic sentence

\[
\Phi(d,p,N)\equiv\forall x\in X_{p,N}\;C_d(x).
\]

Its syntax has length \(O_{d,p}(\log N)\) with the specified finite arithmetization and binary numerals. This is a compact arithmetic description of an extremely large finite computation problem. It is not an ordinary propositional encoding of that size.

Fix a consistent effective theory \(T\supseteq\mathrm{PA}\) with a deterministic proof checker taking \(O((|\pi|+|\Phi|)^k)\) ordinary time. The machine \(A\) in U1575 accepts iff it finds a checked \(T\)-proof of \(\Phi(d,p,N)\) of length at most \(N^b\). Its code \(p^*\) is the second code in the source. If \(\max(1,kb)<d-1\), its paid execution fits into the native source horizon for all sufficiently large \(N\).

An actual accepted proof gives \(T\vdash\Phi(d,p^*,N)\). The actual accepting source trace on the same original input is a concrete finite witness against this sentence, so \(\mathrm{PA}\vdash\neg\Phi(d,p^*,N)\). Therefore consistency suffices to rule out acceptance. No assumption that all \(T\)-theorems are true is needed. The PA proof of the concrete counterexample can be arbitrarily long: its existence is used metatheoretically, and the admission algorithm does not construct it. Every true finite \(\Phi\) still has some exhaustive PA proof. U1575 does not bound that proof, and P=NP does not supply the missing bound. [6]

The code \(p^*\) depends on \(T,d,b\) and on the actual checker. Adding a sound reflection rule changes the machine and therefore changes \(p^*\). Certifying the old slice does not certify the new self-slice. The optional theorem-enumeration mode in U1575 is valid for the same reason: any fixed proof of an eventual statement is eventually enumerated, and its instantiation at the actual \(N\) gives one of the contradictory concrete theorems. This uses one fixed combined machine, not a different machine selected after seeing its own slice.

## 3. Pointwise consistency-reflection corollary

### Statement

Fix the source and ordinary model above, a consistent effective \(T\supseteq\mathrm{PA}\), and one uniform ordinary nondeterministic checker \(K\). Suppose every branch of \(K\) has actual paid time \(N^{u+o(1)}\), for a fixed \(1\le u<d-1\). Assume only the following syntactic provenance property:

> If \(K\) accepts \(x\), the accepted exact receipt establishes \(T\vdash C_d(\bar x)\), for that complete original input and the exact native source definition.

The receipt may be a conventional proof, a soundly expandable inference DAG, or any fixed cold kernel whose accepted conclusion is provable in \(T\). All source IDs, parent identities, scopes, guards, kernel rules and acquisition must be checked or included in the paid computation. Hashes can index candidate records but do not establish this property by themselves.

The simplest direct PACD form takes \(p^*\) to be the common-model code of this actual final \(K\) and uses the single-prefix cylinder

\[
Y_{p^*,N}=\{p^*y:|p^*y|=N\}.
\]

Then there is \(N_1\) such that, for every \(N\ge N_1\) and every \(x\in Y_{p^*,N}\),

\[
K(x)\text{ has no accepting branch},\qquad C_d(x)=1.
\]

### Proof

The strict exponent gap absorbs fixed clock and normalization overhead. Consequently any accepting \(K\)-branch on \(x\in Y_{p^*,N}\), for sufficiently large \(N\), is a concrete accepting native branch of the encoded source on that very \(x\) within \(H\).

Assume such a branch exists. The provenance property yields \(T\vdash C_d(\bar x)\). The concrete bounded accepting trace yields \(\mathrm{PA}\vdash\neg C_d(\bar x)\), and hence \(T\vdash\neg C_d(\bar x)\). This contradicts consistency of \(T\). Thus no branch exists. Since the encoded source machine is \(K\), its absence gives \(C_d(x)=1\). QED.

For the nested version used by U1576 and the portfolio construction below, replace \(Y_{p^*,N}\) by \(X_{p^*,N}\). The fixed interpreter \(J\) simulates the same accepting \(K\)-branch on the whole original \(x\). Its quasilinear overhead is absorbed by the same strict exponent gap, giving a concrete accepting \(J\)-trace within \(H\). The preceding consistency argument then applies unchanged. Neither formulation asserts consistency of PA; the theorem is explicitly scoped to a consistent \(T\) as a mathematical hypothesis.

This is a direct consistency-reflection corollary of the mechanism behind U0465, U1570 and U1576, not a new hierarchy principle. U1576's stated whole-cylinder conclusion \(T\vdash\Phi\) is stronger than necessary. The pointwise conclusion \(T\vdash C_d(\bar x)\) suffices. The weakening is strict away from the diagonal: an admission can correctly accept one true input in a slice that also contains a false input, without proving that the whole slice is true.

The same result can also be understood through finite refutability. If any concrete \(C_d(\bar x)\) is false, PA proves its negation. A consistent extension of PA cannot prove that false concrete source assertion. Thus the provenance property already gives semantic soundness for these exact finite assertions, even when arbitrary unrelated \(T\)-theorems are not assumed sound.

### Exact proof-DAG sufficient condition

One concrete way to establish the syntactic provenance premise is a finite ancestor-closed DAG of exact records. Each record binds its complete source, arithmetic claim, guard/scope, inference-rule version and checked parent identities. Leaves are checked T-theorems. At a derived node with parent claims \(\varphi_1,\ldots,\varphi_r\) and conclusion \(\varphi\), the accepted rule must establish the T-provable implication \((\bigwedge_i\varphi_i)\Rightarrow\varphi\), with actual substitutions and guards retained. Parent ranks strictly decrease. Induction on rank then establishes a finite T-proof of every record's claim, including the final exact \(C_d(\bar x)\).

Hashes select candidate records only. Each reused parent is compared with its actual canonical payload and identity before applying its inference. Equality of digests without equality of source, conclusion, scope and checked ancestry does not justify that induction. A proof of \(G\Rightarrow F\) remains conditional on \(G\); an exact match does not license dropping \(G\). An arbitrary asserted implication is not a registered proof rule. The complete cold ancestor slice, source bytes, lookup, collision resolution, substitutions and each check are included in the runtime cap. The metatheoretic expanded T-proof need not be emitted by the admission algorithm, so no expansion-size upper bound is silently assumed. This is elementary proof composition, with no priority claim.

### Encoding and cost correction

Unlike compact \(\Phi(d,p,N)\), a sentence naming the full \(N\)-bit input \(x\) normally has \(O(N)\) syntax. With only the generic \(k\)-exponent proof-checker bound above, checking a proof of length at most \(N^b\) therefore costs at most

\[
\widetilde O\big((N+N^b)^k\big)=N^{k\max(1,b)+o(1)}.
\]

The sufficient direct proof-length cutoff is \(k\max(1,b)<d-1\), not the compact-sentence expression \(\max(1,kb)<d-1\). A separately proved faster streaming proof checker can improve the actual cost; no such improvement is assumed here. In conventional proof encodings whose proof includes its complete conclusion, \(b<1\) is in any event too small to store an arbitrary pointwise conclusion.

## 4. Effective portfolios with pointwise T-proved implications

Fix rational \(1\le u<v<d-1\). Let \(E\) be an effective enumerator of records \((p,B,N_0,\pi)\), where \(B\) is an ordinary nondeterministic machine and \(\pi\) is checked as a \(T\)-proof of the exact scoped assertion

\[
\forall N\ge N_0\;\forall x\in X_{p,N}:
\big(\operatorname{Acc}_B(x)\Rightarrow C_d(x)\big).
\tag{P}
\]

Here \(\operatorname{Acc}_B(x)\) means existence of a genuine finite accepting run. It is not a promise that an arbitrary purported transcript is valid. The formula and receipt bind \(B,p,d,N_0\) exactly. The enumerator may have arbitrary finite delays, and records and proof lengths may vary. An invalid proof is rejected. No machine that is merely believed to be sound is silently added.

Construct a single ordinary machine \(A\): parse the two prefixes and \(N\); nondeterministically choose a finite enumeration stage and matching record; check its proof of (P), scope and threshold; simulate one accepting \(B\)-branch on the complete original \(x\); reject on timeout. Cap the entire actual computation, including enumeration, proof parsing/checking and simulation, at \(N^{v+o(1)}\) with enough fixed slack below \(d-1\).

On an accepted branch, the concrete \(B\)-run and the elementary input facts have PA proofs. Combining them with (P) gives \(T\vdash C_d(\bar x)\). Section 3 applies to \(A\). Its fixed code \(p^*\) defines an eventually entirely accepted nested slice, on which \(A\) never accepts.

Now fix any emitted record with \(p=p^*\). Its enumeration delay, code and implication proof have fixed finite cost independent of \(N\). If its \(B\) had an accepting run on such an input of length \(N^{u+o(1)}\) at arbitrarily large lengths, that run plus the fixed enumeration and proof-checking work would fit the \(N^v\) cap eventually. This would make \(A\) accept. Thus every fixed such candidate eventually has no accepting run within that budget. Thresholds may depend on the record; the self-slice is common.

This repairs the whole-cylinder restriction in the stated U1576 specialization argument. It does not make every semantically sound verifier provably sound in one fixed theory. No efficient proof search is inferred from the existence of a proof. The proof is only a finite constant for a fixed emitted record; a different length-dependent proof is not free.

The no-common-gap version follows by EPD's stronger actual native clock. If the fixed \(J\)-simulation overhead is bounded by \(C(N+t)\log^c(N+t)\), choose a sufficiently larger polylogarithmic divisor and implement a fully charged cap \(H/\log^{c+2}N\), with any clocking overhead absorbed by further logarithmic slack. Then \(J\) still observes every accepted branch within \(H\), while every fixed candidate of exponent strictly below \(d-1\) eventually fits. This is the U0629 clock refinement, not an extrapolation from a fixed exponent. [2,3]

## 5. A repair that stops short of source coverage

The absence of a fixed PA proof of an arbitrary solver's soundness is not, by itself, the decisive issue. Under an assumed correct uniform Circuit-UNSAT algorithm, one can form \(T=\mathrm{PA}+\mathrm{Sound}(U)\), where \(\mathrm{Sound}(U)\) is one exact true arithmetic assertion about that fixed solver. This is a finite addition, so it does not change ordinary proof verification by more than fixed encoding overhead. The standard natural numbers satisfy the additional true axiom, hence the resulting theory is consistent. No claim is made that PA itself proves it.

For a fixed source-bound kernel whose elementary logical implications are formalizable in PA, this axiom permits T-proofs of the compiled admission's scoped soundness. It can therefore supply the proof-certified enumeration required in Section 4 for that kernel family. This is a valid conditional repair of formalization. Adding uncomputably selected correctness axioms for an arbitrary infinite collection is not part of this repair.

The missing quantitative implication remains:

\[
\mathrm{NP}=\mathrm{coNP}\ \Longrightarrow\
\text{independent effective coverage of every eventual accepted source slice}
\]

with a fixed admitted member satisfying

\[
\alpha(d)+(\gamma-1)\lambda(d)<d-1
\]

on the original external-input scale. The collapse gives polynomial certificates in the length of an explicit propositional instance. It does not assert a small source-bound residual decomposition or a small cold proof ancestry for a succinctly specified native computation. Cook and Reckhow's equivalence uses explicit tautology length. Reflection principles and stronger theory axioms are a separate issue, not an automatic short-proof theorem. [7,8]

For the uncompressed construction, a native horizon \(H=N^{d-1}\) is expanded into a bounded computation instance on that scale, with the actual model conversion charged. Even granting a favorable quasilinear encoding \(L=\widetilde O(H)\), a polynomial \(L^\gamma\) verifier has exponent \(\gamma(d-1)\). The fact that the source descriptor is short does not change this exponent. Replacing the large test by constant-arity local constraints also does not give source coverage: global absence of a consistent accepting assignment is not the conjunction of the individual local constraints' unsatisfiability.

The first invalid inference in the strongest attempted closure is consequently the step from efficient checking of each given, authentic residual to existence of a globally source-bound residual family meeting the joint budget on the final admission's own slice. None of U1570, U1571, U1575 or U1576 proves that existence. They make the source and quantifier requirements more precise and rule out circular self-coverage arguments.

## 6. Relation to signed DAGs, fresh bits and charged resources

A signed DAG or an exact hash ledger can implement the pointwise provenance premise when each accepted node has a checked source-scoped inference and its complete relevant ancestry is paid. Repeated variables and shared hubs must retain one value for each genuine source label. A backward suffix predicate or state-dependent multiplier may justify an exact zero invariant in its stated transition model. The conclusion used here is actual universal rejection; parity cancellation of accepting paths is insufficient. Nothing in this proof constructs small signed invariants for every source.

Independent stream bits do not bypass the conclusion when they are ordinary finitely many nondeterministic choices and every accepted run must establish the exact claim. Such choices are included in \(K\)'s accepting branches. A fresh bit can select a different valid proof, but cannot make a false source assertion provable in a consistent T. A protocol with allowed probabilistic false acceptance, an external oracle, or an uncharged trusted stream does not satisfy this theorem's premise and needs its own model and transfer argument.

For the strict-cap checker, with all components on the same execution, take

\[
R=(T,W,S,M,Q,I,A,R_{\rm rand},O).
\]

There is constant bit width, sequential input access, complete ordinary configuration state, and fixed uniform code. Paid capped time and work are \(T,W=\widetilde O(N^v)\), peak counted work memory is at most \(\widetilde O(N^v)\), and cumulative memory is at most \(\widetilde O(N^{2v})\) using \(M=\sum_t\max(1,s_t)\). If the input is also resident in the counted footprint it contributes \(N\) on the same steps and is already within this envelope for \(v\ge1\). Memory traffic and any fixed local tape-cut communication are bounded by the paid execution. External advice and random bits are zero, and the explicit external output is one acceptance bit. Nondeterministic choices, proof bytes, parent comparisons, source parsing, clocks and access logs are charged work and storage. A pointwise T-proof obtained by metatheoretic instantiation is not falsely reported as an efficiently emitted output.

This corollary supplies no additional SAT time-space or CM bound, no native checkpoint speedup, and no new nonrelativizing or nonalgebrizing transfer. Its value is removing an unnecessarily strong conclusion format while retaining exact source binding. The next substantive experiment is to build one real PA-formalizable signed residual kernel and attempt to cover its own final source slice at the displayed ABRM exponent, rather than repeatedly certifying the previous easier source.

## 7. Finite semantic control

The companion `pointwise_consistency_controls.py` exhaustively examined 87,380 pairs of source/admission Boolean masks on one through eight points. On \(m\) points, pointwise soundness permits \(3^m\) mask pairs, whereas the stronger rule that any admission implies the entire slice is true permits only \(2^{m+1}-1\). The distinction is strict for \(m\ge2\). In all cases the additional exact diagonal equation \(C=1-A\), combined with pointwise soundness \(A\le C\), leaves exactly one mask pair: \(A=0\), \(C=1\). Thus the weakening of the conclusion format is real and retains the finite contradictory-pair argument. This experiment does not test arithmetic consistency, the actual native interpreter, or the asymptotic theorem.

## References

[1] U0465, PACD and CO-SACL original: https://github.com/j15marti/pvsnp/blob/a96ac60ac83259cb1903fb8373760c5cf00742ee/research/time_indexing_agents/06_proof_integration/2026-12-10_polarity_aligned_cylinder_diagonal.md .

[2] U1570 and U1571, NESD original: https://github.com/j15marti/pvsnp/blob/47cf6a3e0e5cd3d0aaea88db7ad0ca0dfd38dd4c/research/bitmap_closure_agents/09_adversarial_audit/2026-12-11_2119Z_nested_prefix_effective_specialization.md .

[3] U0629, EPD original: https://github.com/j15marti/pvsnp/blob/a96ac60ac83259cb1903fb8373760c5cf00742ee/research/indexed_history_agents/12_synthesis_audit/2026-12-10_2001Z_EFFECTIVE_PORTFOLIO_DIAGONAL.md .

[4] U0341 and U0342, ABRM original, including its conditional Section 4: https://github.com/j15marti/pvsnp/blob/a96ac60ac83259cb1903fb8373760c5cf00742ee/research/closure_expansion/20_formal_closure_synthesis/2026-12-11_1600Z_adaptive_batched_residual_moment.md .

[5] U1471 and U1472, cold-cone original: https://github.com/j15marti/pvsnp/blob/c9e41150c782cb450677d31fb9474f0c0499afe1/research/closure_expansion/12_source_coverage/2026-12-11_1933Z_cold_ledger_cone_coverage.md .

[6] U1575 and U1576, HLCR original: https://github.com/j15marti/pvsnp/blob/4f101e3974e91510df95a0e51b1be405ac60eda0/research/bitmap_closure_agents/09_adversarial_audit/2026-12-11_2140Z_hash_ledger_consistency_reflection.md .

[7] Stephen A. Cook and Robert A. Reckhow, The Relative Efficiency of Propositional Proof Systems, Journal of Symbolic Logic 44(1), 1979, 36-50, Propositions 1.1 and 1.4. Original author copy: https://www.cs.toronto.edu/~sacook/homepage/cook_reckhow.pdf ; DOI https://doi.org/10.2307/2273702 . Searched this run; primary source confirms the explicit-formula polynomial-proof equivalence with NP=coNP.

[8] Pavel Pudlak, Reflection principles, propositional proof systems, and theories, 2020: https://arxiv.org/abs/2007.14835 . Searched this run; primary paper distinguishes reflection and finite-consistency questions from general polynomial proof-system existence.
