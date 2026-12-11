# Independent Williams and GCCM-1 audit
December 11, 2026. Read-only audit for the diagonal-reflection iteration.

## Result and scope

The exact positive-space certificate at \(c=623/500\), \(\epsilon=623/1000\) passes independent rational evaluation. The general time-space product statement must use \(\varphi\), not \(2\cos(\pi/7)\). Neither the certificate nor a space simulation closes P versus NP. The proposed deterministic CMG-1 slowdown still needs a charged virtual-input proof; the registered one-sided checkpoint results use a different mechanism.

Intake included the repository AGENTS.md, the current unconditional registry and its corrections audit, and original proofs for U0499, U1407, U1460–U1461, and U1558–U1559. Original U1407 and 1912Z audits still contain the incorrect general \(2\cos(\pi/7)\) product statement. The 2112Z point-checkpoint note corrects it. This correction is to the literature audit, not an identified failure of the separate one-sided checkpoint argument.

## 1. Established SAT time-space statements

In the ordinary random-access time-space model used in [1], with explicit formula length \(n\), the subpolynomial-space result excludes simultaneous
\[
T(n)=n^{c+o(1)},\quad S(n)=n^{o(1)},\quad c<2\cos(\pi/7)=1.8019377358\ldots .
\]
For general polynomial time and space, [1, Theorem 4.11] gives
\[
T(n)S(n)=\Omega(n^{\varphi-\delta})\quad\text{for every }\delta>0,
\]
hence \(t+s\ge\varphi\) at exponent scale. Section 4.5, footnote 9 explicitly retracts the earlier general-product claim with exponent 1.801. Positive-space exclusions stronger than the product theorem must be justified by an actual matched pair, such as the next certificate. These statements concern one algorithm meeting both bounds. Infinitely-often lower-bound conventions and constructibility are retained.

## 2. Exact Buss–Williams master criterion and certificate

For \(c>1>\epsilon\ge0,\ c+\epsilon<2\), [2, Definition 7.1] uses triples \((\mu,\nu,\ell)\) with \(\mu\ge1,\ 0<\nu<1,\ \ell\ge1\). Set
\[
A=(1,c+\epsilon-1,1),\qquad
\rho(\mu,\nu,\ell)=\frac{c(c+\ell\epsilon)\nu}{c+\epsilon}.
\]
The seed is Lemma 7.13. Lemma 7.23 composes two triples by
\[
\mu'=\max(\mu_1,\rho_1\mu_2),\quad
\frac1{\nu'}=\frac1{(c+\epsilon)\mu_1}+\frac1{\rho_1\nu_2},
\quad \ell'=\ell_2+1.
\]
Theorem 9.18 characterizes refutations **within the paper's inference system**: an ABE triple must satisfy both
\[
\rho<1,\qquad c\mu\epsilon<1.
\]
Sufficiency is Lemma 7.12. The max composition implements E followed by B by first replacing \(\mu_2\) with \(\max(\mu_2,\mu_1/\rho_1)\). This is not a characterization of every possible SAT lower-bound proof.

The script reconstructs those operations with exact Python Fraction arithmetic and independently compares the reciprocal formula for \(\nu'\) with printed equation 7.25. Let \(\star\) denote the displayed max composition:
\[
X=A\star A,\quad Y=(X\star X)\star(X\star A),\quad
Z=Y\star Y,\quad V=Z\star Z.
\]
At \(c=623/500,\epsilon=623/1000\), it obtains:

| Certificate | Leaves | \(\ell\) | \(\rho\) | \(c\mu\epsilon\) |
| --- | ---: | ---: | ---: | ---: |
| \(V\) | 28 | 5 | 0.9899154529293223 | 0.8932246881576656 |
| Independent fully expanded tree below | 18 | 4 | 0.9996345313934323 | 0.8862853272417854 |

The 18-leaf tree is
\[
(((((A,A),A),(A,A)),(A,A)),((((((A,A),A),A),(A,A)),(A,A)),((A,A),A))).
\]
Each pair denotes the same max composition. Exact rational numerators and denominators, every named intermediate triple, both gaps from 1, and both trees are in the JSON results. All assertions pass; floating decimals are display only. This checks the concrete published-rule derivation, not a new SAT threshold.

## 3. Circuit-SAT transfers and class restrictions

[3, Theorem 1.1] requires **one superpolynomial savings function** \(s(v)\) and algorithms for **every fixed** polynomial size regime \(v^k\):
\[
\mathrm{CircuitSAT}(v,v^k)\text{ in }2^v\operatorname{poly}(v^k)/s(v)
\quad\Longrightarrow\quad \mathrm{NEXP}\not\subseteq\mathrm{P/poly}.
\]
The permitted algorithm is deterministic or co-nondeterministic, not merely a heuristic or a one-sided randomized experiment. Theorem 1.2 assumes a fixed \(\delta>0\) and time \(O(2^{(1-\delta)v}\operatorname{poly}(g))\) for arbitrary \(g\)-gate circuits; it yields some language in \(E^{NP}\) requiring circuits of size \(2^{\eta v}\), for some \(\eta>0\).

For precision, [3, Theorem 3.2] assumes fixed \(a\ge1\), monotone unbounded \(h(v)\),
\[
v\le B(v)\le O(2^v/(v h(v))),\qquad
\frac{D(v)}{(B(v)+v^8)^a}=\Omega(v^4h(v)),
\]
and co-nondeterministic time \(O(2^v g^a/D(v))\). Its conclusion excludes \(B(v)\)-size universal witness circuits for \(\mathrm{NTIME}(2^v)\).

[4, Theorem 1.3] requires a circuit class containing \(AC^0\), closed under composition, with a sufficiently large fixed polynomial saving \(O(2^v/v^k)\) for every polynomial size exponent. Its ACC algorithm fixes depth \(d\) and modulus \(m>1\): Theorem 4.1 provides \(\epsilon>0,\delta>\epsilon\), depending on \(d,m\), for size \(2^{v^\epsilon}\) in time \(2^{v-\Omega(v^\delta)}\). These are restricted AND/OR/NOT/MOD circuits. No unrestricted circuit conversion is supplied by a signed-DAG representation.

The variables \(v\), gates \(g\), wires, and encoded bit length are separate scales. Emission, admissibility, guards, Tseitin variables, and simulation are charged before comparing a saving. A conversion adding variables can destroy a claimed \(2^v\) saving. None of these circuit conclusions alone proves \(P\ne NP\).

## 4. Current primary space simulations

[5, Theorem 1.1] gives deterministic multitape time \(T(n)\ge n\) simulation in \(O(\sqrt{T\log T})\) work space. [6, Theorem 2] gives direct circuit evaluation in \(O(\sqrt{C\log C})\), for explicit binary-basis circuits with \(C\) gates and at most \(C\) inputs. Read-only input is separate; Definition 11 and Lemma 12 handle topological order and input substitution. The \(O(T\log T)\) uniform circuit conversion leads to \(O(\sqrt T\log T)\), not an improvement over [5]. Neither inclusion preserves the original time bound.

Two newer sources were checked directly:

1. [7, Theorem 1], September 25, 2026, gives \(\widetilde O(T^{2/5})\) work-space bits for one fixed deterministic machine with **one writable head**, finitely many read-only heads, unit movement, supplied binary cap, and a fixed polylog-space symbol accessor on all coordinates within the cap. Output is finite control/halting, not the entire tape. Time is unrestricted. The proof balances \(b+(1+T/b^2)\sqrt b\); the exponent is not a general multitape or time improvement.
2. [8, Theorem 1.1], October 2, 2026, concerns the specified free-input parallel external-memory model. For good constructible \(J,S_e,P,B\), internal memory \(B\ge\log n\), it yields space
\[
O(J\log(P S_e B)+B).
\]
Here \(J\) is I/O rounds, not elementary time; processors have free input access and arbitrary subsets of \(B\) external bits per round. Theorem 1.3 extends circuit evaluation to unbounded fan-in NOT/AND/OR/XOR circuits in \(O(\sqrt{C\log C})\) space, measured in gates despite potentially quadratic wire count.

These are useful theorems in their stated models. Applying them to GCCM requires charging conversion, all internal work, probes, and source access. They give no bound on the simulator's cumulative memory from its space bound alone. One cannot combine the original fast machine's time with a different simulator's space.

The official PDF for [7] was fetched through GitHub after ordinary web retrieval failed. Its 420177 exact bytes match the reported Git blob identity 0891d757e14232c1e84a98004adf8046c59a3a59. SHA-256 is 873c9e2790a66c536fc6d38ab9005c177e2c64d0303b25f214a19a552398daff. Source identification does not replace mathematical checking; Theorem 1, the interface assumptions, and the final proof balance were inspected, but no formal verification of the entire preprint was run.

## 5. GCCM-1 contribution and CMG-1 audit

Use \(R=(T,W,S,M,Q,I,A,R_{\rm rand},O)\) with
\(M=\sum_{\tau=1}^T\max(1,s_\tau)\). For this audit the native model is fixed finite-alphabet tapes with local movement, explicit read-only input length \(n\), constant initial counted workspace, and full serialization of mutable tapes, finite control, head positions, and clocks. A bounded-word variant requires \(w=O(\log n)\) for fixed polynomial clocks and charged addressing/bit conversions. Input reads cost actual steps. Uniform fixed code is not per-input advice.

By U0499's original proof [9], constant local growth gives
\[
T\le M\le T\max(1,S),\quad S^2=O(M+1),\quad M=O(T^2).
\]
Thus \(\max(t,2s)\le m\le t+s,\ s\le t\) at exponent scale. With \(H(u)=\#\{\tau:\max(1,s_\tau)\ge u\}\), exactly \(M=\sum_{u\ge1}H(u)\). The baseline matters if raw occupancy may be zero. These facts do not cover arbitrary address-span conventions, free preloading, or bulk allocation.

Consequently, a compatible total deterministic SAT decider with \(m<1.246\) has \(t<1.246,\ s<.623\), contradicting the exact certificate. This is a scoped same-execution exclusion. The general \(\varphi\) product inequality by itself does not imply \(m\ge\varphi\), because \(m\le t+s\), in the wrong direction for that inference.

ACL-1's minimum full configuration in each complete \(L\)-step block gives total checkpoint bits \(\widetilde O(1+M/L)\) and replay gaps at most \(2L\). A terminal remainder can be replayed to acceptance without storing a potentially large final snapshot. Full-state initialization, restoration, immutable-input binding and actual source access are necessary for the advertised \(\widetilde O(n+M/L+L)\) authentication. Construction of the certificate is existential; the deterministic algorithm is not granted a free method of finding the minimizing checkpoints.

For the CMG-1 candidate, the algebraic interval
\[
c^2<r_0<\frac c{c-1}
\]
exists exactly for \(1<c<\varphi\); the recurrence \(r_{\rm next}=c\max(1,r-1)\) then descends below \(c^2\). The unproved part is the charged slowdown
\[
\mathrm{NTIME}(n^q)\subseteq\mathrm{DCM}(n^{cq+o(1)}),
\]
not that elementary algebra.

A direct accounting counterexample to the **materialize-and-run justification** is decisive: writing an explicit \(L\)-bit formula into locally growing counted work storage already costs \(\Omega(L^2)\) area, since occupancy rises through \(1,\ldots,L\). For \(L=\widetilde\Theta(n^q)\), this is exponent \(2q\), too high when \(c<2\). A streamed write-only output does not by itself become a rereadable SAT input. A virtual formula avoids materialization only after charging source-bit retrieval, previous-witness residency, working accessors, and restoration. The usual time-efficient local Cook–Levin theorem is not automatically a cumulative-memory-preserving deterministic theorem.

U1407 [10] takes a different route: use a **conceptual** accepting run of a sound deterministic partial UNSAT recognizer, existentially guess checkpoints, and verify violations with a time-only nondeterministic local simulation. Its scoped conclusion is
\[
\alpha(m-1)\ge1,
\]
where \(m\) is accepting visited-work CM and \(\alpha\) is accepting time for a separate sound complete UNSAT recognizer, all on the explicit encoding. Taking the same deterministic recognizer gives \(m\ge\varphi\) because \(T\le M\). U1461 and U1559 [11–12] extend to separately defined live or source-relative areas; those quantities must not be silently substituted for physical \(M\). These registered conclusions do not validate the deterministic CMG-1 slowdown or show that collapse supplies small \(m\).

For converted verifiers of time \(V\), a conservative same-run ledger is \(W=\widetilde O(V), S=O(V), M=O(V^2)\), with actual input/witness scans included. Fixed-cut traffic and ordinary symbol probes are charged on that run. Circuits for fixed-choice branches require their own gate and emission accounting; gate count is not \(M\). Mandatory shared demands sum to \(W\ge\sum_jh_j/\kappa\) only after proving compulsory loads with overlap cap \(\kappa\). No universal cap is supplied here.

The remaining transfer is a uniform, independently complete canonical-source admission with charged exponents satisfying the target inequality for arbitrary fixed diagonal scale. Neither independent audit bits, hashes indexing exact records, signed support compression, nor the cited space simulations alone establish that transfer.

## References

[1] Ryan Williams. *Alternation-Trading Proofs, Linear Programming, and Lower Bounds*. Theorem 4.11 and Section 4.5 footnote 9. https://people.csail.mit.edu/rrw/automated-lbs.pdf

[2] Samuel R. Buss and Ryan Williams. *Limits on Alternation-Trading Proofs for Time-Space Lower Bounds*. Definition 7.1, Lemmas 7.12, 7.13, 7.23, Theorem 9.18. https://mathweb.ucsd.edu/~sbuss/ResearchWeb/npProofLimits/paper-journal.pdf

[3] Ryan Williams. *Improving Exhaustive Search Implies Superpolynomial Lower Bounds*. Theorems 1.1, 1.2, 3.2. https://people.csail.mit.edu/rrw/improved-algs-lbs2.pdf

[4] Ryan Williams. *Non-Uniform ACC Circuit Lower Bounds*. Theorems 1.3 and 4.1. https://people.csail.mit.edu/rrw/acc-lbs.pdf

[5] Ryan Williams. *Simulating Time With Square-Root Space*, STOC 2025. https://arxiv.org/html/2502.17779v1

[6] Yakov Shalunov. *Improved Bounds on the Space Complexity of Circuit Evaluation*, CCC 2026. https://drops.dagstuhl.de/storage/00lipics/lipics-vol383-ccc2026/html/LIPIcs.CCC.2026.3/LIPIcs.CCC.2026.3.html

[7] OpenAI. *Simulating One-Tape Time in Two-Fifths-Power Space*, September 25, 2026 preprint. https://github.com/openai/math/blob/main/preprints/Simulating-One-Tape-Time-in-Two-Fifths-Power-Space-September-25-2026/article.pdf

[8] Danil Sibgatullin and Ryan Williams. *Space-Efficient Simulations Beyond Multitape Turing Machines*, ECCC TR26-223, October 2, 2026, full FOCS 2026 version. https://eccc.weizmann.ac.il/report/2026/223/download/

[9] U0499 original proof. https://github.com/j15marti/pvsnp/blob/a96ac60ac83259cb1903fb8373760c5cf00742ee/latex/finite_window_levin_forbidden_regions.tex

[10] U1407 original proof. https://github.com/j15marti/pvsnp/blob/a2a9a3ed5b1344d88a58b42198e482719f579cc2/research/bitmap_closure_agents/06_williams_transfers/2026-12-11_1825Z_one_sided_virtual_checkpoint_CM.md

[11] U1460–U1461 original proof. https://github.com/j15marti/pvsnp/blob/b94b55a7fb83d31f8fae98751b3401f991f2bda2/research/bitmap_closure_agents/06_williams_transfers/2026-12-11_1912Z_live_frontier_virtual_checkpoint.md

[12] U1558–U1559 original proof. https://github.com/j15marti/pvsnp/blob/a51134a9aedbb021021b52e8e16e642b8e9f207e/research/bitmap_closure_agents/06_williams_transfers/2026-12-11_2112Z_source_relative_point_checkpoint.md

