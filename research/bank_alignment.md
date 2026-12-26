# When a reduction to a missed-bank audit must generate hitting tapes

26 December 2026. Unconditional reduction properties for a specified verifier. No separation, average-case hardness or priority claim. This develops the two-mode SAT-tag construction from the project's 26 December tape-bank audit. The distinction between hitting tapes for a single machine and a general generator is important. Compare [Buhrman and Fortnow, section 2](https://lance.fortnow.com/papers/files/rpvsbpp.pdf).

## U3909. Exact equivalence at the prescribed lengths

Let $A(u,r)$ be any fixed polynomial-time predicate, $|u|=m\ge1$, with polynomial-time computable, polynomially bounded tape length $q(m)$. Assume every input has accepting fraction zero or at least one half. Write $L_A$ for the inputs with some accepting tape. Use a padded NP-complete CNF encoding $Y$ with $m$-bit assignment fields and an efficiently constructible NO word $y_m$ at each length. For example reserve initial 0 for rejection, and use initial 1 followed by a formula with variable renumbering. Malformed formulas reject.

At length $n=2m+1$, inputs are $(b,u,a)$ with two $m$-bit fields and tape $(r,z)$ with $|z|=m$.

* Mode 0 accepts exactly when $a=0^m$ and $A(u,r)=1$.
* Mode 1 accepts exactly when $a$ satisfies $u$ and $z\ne u$.

Call this verifier $V$. Reject at all other lengths with one dummy tape bit. The gap is preserved since $1-2^{-m}\ge1/2$. For $t=2n+3=4m+5$, a legal bank has $t$ tapes. Define $\mathrm{Bad}_V$ on $(1^n,H)$ to mean there exists an input of length $n$ accepted by some tape and missed by all tapes in the bank. Reject malformed bank instances. The audit is in NP by guessing the input and one accepting tape. All bank entries are explicit.

The following two statements are equivalent.

1. There is a deterministic polynomial-time many-one reduction from $Y$ to $\mathrm{Bad}_V$ that maps every length-$m$ word to a **legal** bank instance at parameter $n=2m+1$.
2. On $1^m$ a deterministic polynomial-time generator produces $t$ tapes of $A$ hitting every length-$m$ YES input simultaneously. Repetitions are allowed.

**Proof.** Run the reduction on $y_m$. Its bank is legal and outside the audit language. For each $u\in L_A$ the input $(0,u,0^m)$ must be hit. Project away each tag, yielding the generator. This direction uses no assumptions on how the reduction chooses its tags. Conversely, attach the given source word $y$ as the identical tag on every generated tape. No mode-0 YES input is missed. A mode-1 YES input is missed exactly when its formula field equals $y$, which is possible precisely for $y\in Y$. This is the required reduction.

The usual randomized mapping attaches $y$ to independent uniform tapes. It never fails on a satisfiable formula and fails on a NO word with probability at most $2^{m-t}$ by a union bound. Its error need not be checked by the reduction.

**Random-bit obstruction.** In fact, suppose an algorithm on $y_m$ has just one seed giving a legal bank outside the audit language at the required parameter, at every sufficiently large $m$. If the algorithm takes polynomial time and uses $O(\log m)$ random bits, enumerate all seeds, ignore malformed or misaligned outputs and collect every projected tape. This polynomial list hits every length-$m$ YES input of $A$. Evaluate $A$ on the entire list and OR the answers, handling finitely many exceptions separately. This decides $L_A$ in P without identifying which seed worked. The same argument covers any polynomial-time enumerable list of candidate banks. The resulting list may exceed $t$, so this argument alone does not give statement 2 with the exact list length. The converse from $L_A\in P$ to efficient hitting tapes is not assumed.

## U3910. What happens when the lengths are separated

For any such $A$, construct a new verifier $V'$ which agrees with $V$ on the odd lengths. At even length $2m$ use just $(u,a)$ and the mode-1 test with tape $z$ of length $m$. Handle length zero separately. Then $L_{V'}$ is in RP and includes $L_A$ by the explicit mode-0 embedding. The gap holds on all inputs. The audit $\mathrm{Bad}_{V'}$ is unconditionally NP-complete by ordinary deterministic many-one reductions. Map $y$ to the even length with every tape equal to $y$. An accepted input is missed exactly when its satisfying assignment certifies $y$. The output is always well formed and uses polynomial space and time. The odd-length equivalence of U3909 still holds.

Thus deterministic NP-completeness of a verifier's global audit can coexist with a completely separate obstruction to hitting its hard lengths. There is no inference that $L_A$ is hard from the audit alone. The even-length construction is for a modified verifier, not a deterministic reduction to the original odd-length audit. Sending known NO words to malformed bank strings would also invalidate the projection proof. These are exact scope conditions. Nothing here separates P, RP or NP or crosses the oracle barriers.
