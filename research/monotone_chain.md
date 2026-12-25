# Choosing one feasible block with few negations

25 December 2026. [Finite checks](check_monotone_chain.js). Unconditional restricted circuit theorems. No P versus NP separation or claim of literature priority.

## U3805. Randomized selection with arbitrary answers on NO

Use positive input pins, constants, binary AND/OR, and at most $r$ unary NOTs. Allow arbitrary depth, sharing, redesign, and an input-independent distribution over entire circuits, each of size at most $s$. Put $R=2^r$. All preprocessing of input pins counts.

Let $f$ be a nonconstant monotone Boolean function on $m$ bits. Take $h\ge2$ independent input blocks. On any input with exactly one feasible block ($f=1$), output its one-hot index. More generally allow any output word with monotone marker tests $M_i$ on it. When only block $j$ is feasible, success must imply $M_j=1$ and all other markers zero. Put $P_0=0$ and $P_j=\bigvee_{i\le j}M_i$, with each prefix test of size at most $d$. For one-hot output take the markers to be the output wires. No correctness on all-NO inputs is assumed.

Write $L$ for the minimum monotone binary circuit size of $f$. For $0<\epsilon<1$ let $T=\lceil 100(m+1)/\epsilon^2\rceil$, $S=s+d+2r+4$. If $L>TS+2T^2$, worst-case success $p$ on unique-feasible-block inputs satisfies

$$
p\le \frac{R(h-1)+1}{h^2}+\frac{h-1}{h}\epsilon.
$$

In fact one distribution of static YES inputs works against all such circuits. The conclusion also holds with $L$ the minimum monotone separator size for specified nonempty YES and NO subsets of $f$, using $0^m$ as an additional infeasible filler and $1^m$ as an additional feasible probe. Require correctness on the probes too.

This develops the independent-copy idea of [Cruz, TR26-361](https://eccc.weizmann.ac.il/report/2026/361/) for exact scalar disjunction. See also [Kardeş, TR26-354](https://eccc.weizmann.ac.il/report/2026/354/) on near-optimal negation lower bounds. The question here is which block to return, with no decision bit or appended verifier, even on unreliable random tapes. We use the negation inputs of [U3802](selection_chains.md), [rank sum](../latex/rank_sum.tex) and [NTF-1](https://github.com/j15marti/pnp/blob/bb49be4eda0e084e6b486ed138598ed0eb595968/research/agents/nonrelativizing/2026-12-06_ATC_M49_NTF_NEGATION_TRACE_FORK.md).

### One pair of distributions

There exist distributions $\mu_+,\mu_-$ supported on the respective YES and NO sets such that every monotone test $H$ of size at most $S$ satisfies

$$
\mathbb E_+ H-\mathbb E_- H\le\epsilon.
$$

Otherwise apply finite minimax to the payoff $H(x)-H(y)$ against YES/NO pairs. Some mixture of tests has mean on every YES exceeding its mean on every NO by more than $\epsilon$. Sample $T$ independent tests. By Hoeffding and a union bound, with positive probability the sample means are within $\epsilon/3$ of the means simultaneously on all inputs (failure at most $2^{m+1}\exp(-2T\epsilon^2/9)$). A fixed threshold on their sum separates the sets. The monotone recurrence for at least $k$ successes among the first $i$ tests takes at most $2T^2$ gates in all. This contradicts the size hypothesis. Efficient sampling is unnecessary.

### A potential visible to monotone tests

Fix one circuit. Let $A$ be the integer read from its NOT inputs in topological order, most significant first. On comparable increasing inputs $A$ cannot fall, by the first differing NOT input. At equal $A$, all output wires are nondecreasing. Put $B_j=A+P_j$ with the test applied to the actual output. This is nondecreasing in both input and $j$.

For any constant $0\le b<R$, the test $[B_j>b]$ has monotone size at most $S$. Freeze each NOT output to the complement of the corresponding bit of **b**. Read the resulting monotone NOT-input word $a'$ and frozen test $P'_j$. Compare $(a',P'_j)$ lexicographically to $(b,0)$ for strict superiority. This uses at most $2r+2$ binary gates beyond the frozen circuit and test, by scanning from the low end with AND for a constant one and OR for zero. If $A\ne b$, the first difference with $b$ is preserved by freezing, as every earlier NOT output was correct. If $A=b$, the frozen test is exact. The threshold for $b=R$ is constant zero.

### Accounting along all-NO inputs

Start at $z_0=0$. Form $z_j$ by filling block $j$ of $z_{j-1}$ with a fresh independent $\mu_-$ sample. For the $j$th YES probe instead fill that same empty block with an independent $\mu_+$ sample and stop. At fixed prefix put $b=B_{j-1}(z_{j-1})$. On a successful probe, $B_j>b$. Indeed the transcript cannot fall. If it rises, the new test is one. If unchanged, $P_{j-1}$ must have been zero at the prefix since it is zero at success. In either case the strict inequality follows.

Apply the monotone test just constructed on the varying block. The conditional success probability is at most

$$
\Pr[B_j(z_j)>b\mid z_{j-1}]+\epsilon
\le \mathbb E[B_j(z_j)-b\mid z_{j-1}]+\epsilon.
$$

Summing gives total probe success at most $\mathbb E B_h(z_h)+h\epsilon$. This is a sum of probabilities for separate static inputs. No repeated invocation is charged to the solver.

### The final probe

From $z_h$, independently choose a uniform block and raise it to all ones. If $B_h(z_h)=R$, the transcript is maximal and $P_h=1$. At least one marker is on. It cannot disappear as no further transcript increase is possible. Hence at most one of the $h$ possible final probes can succeed. If two markers are already on, even that one is impossible. With $e=\Pr[B_h(z_h)=R]$, final success is at most $1-e(h-1)/h$, and $\mathbb E B_h(z_h)\le R-1+e$.

Add the $h$ ordinary success probabilities and $h/(h-1)$ times the final one. The $e$ terms cancel. Dividing by $h+h/(h-1)$ proves the bound. This specifies one common mixture of YES probes, independent of the circuit. Average over tapes last. A fixed counterexample input for a given randomized solver follows by averaging. There is no assertion that one input defeats every solver.

**Checks on assumptions.** The first $h$ probes alone give $p\le R/h+\epsilon$. This weaker bound works even for a binary index, numbering blocks by decreasing codes and using monotone output comparisons for the nested prefix tests. The last probe needs persistent individual markers. A comparison alone permits a jump to a larger code. A solver that outputs every marker on every NO input defeats a naive soundness claim about an individual marker. The potential and final probe do not require such soundness.

For scalar OR decision, replace the prefix test by the decision bit $C$. At step $j$ test $[A+C>A(z_{j-1})]$. This dominates $C$ on the YES probe and is at most $C(z_j)+A(z_j)-A(z_{j-1})$ on the NO probe. Thus minimum YES acceptance minus maximum NO acceptance is at most $(R-1)/h+\epsilon$, also for two-sided random error. This distributional version sacrifices the sharp additive gate count of the exact scalar result.

## U3806. A superpolynomial gap at the exact minimum for one-hot selection

Let $h=2^t$, $t\ge2$. Require one feasible block as a one-hot answer whenever at least one is feasible, including when there are several. The minimum NOT count without size restrictions is exactly $t$.

For the lower bound, begin with all blocks feasible. Disable the selected block by setting it to zero, and repeat until just one remains. On each of the $h-1$ steps the valid one-hot answers differ and are incomparable, forcing a strict transcript change. For the upper bound compute every feasibility bit by monotone DNF. The maximum feasible index minus one, with zero default, is a monotone integer in $[0,h-1]$ with monotone threshold tests. As in [U3802](selection_chains.md), generate complemented binary digits high to low with one NOT each. For integer $K$ and bit $i$ negate the monotone test

$$K+\sum_{\ell>i}2^\ell(1-K_\ell)\ge 2^t-2^i.$$

Unary copies and threshold gates implement the test. Pair the resulting upper comparisons with the original lower comparisons for the one-hot answer. The default is harmless on NO.

Now take bipartite perfect matching on side $n=t^3$ per block. By [Rao, Theorem 1, September 2026](https://homes.cs.washington.edu/~anuprao/pubs/matchinglowerbound.pdf), $L=2^{\Omega(\sqrt n)}$ as a lower bound, even against graphs with no matching of size $\lfloor n/2\rfloor$. With $\epsilon=1/(8h)$, $d\le h$ and $r\le t$, the overheads in U3805 apart from the factor $s$ are $2^{O(t)}$. Its hypothesis holds for all $s\le 2^{c\sqrt n}$ for a sufficiently small absolute $c>0$ and large $t$.

* At $r=t$, success is bounded by $1-1/h+1/h^2+(h-1)/(8h^2)<1$. Exact selection at its unrestricted-size minimum therefore needs $2^{\Omega(t^{3/2})}$ gates.
* At $r=t-1$, success is bounded by $1/2-1/(2h)+1/h^2+(h-1)/(8h^2)<1/2$. Randomized success at least half needs at least $t$ NOTs at polynomial size. This does **not** prove that $t$ are insufficient for half success.

These are superpolynomial size requirements in the total $N=hn^2$ raw pins under the respective caps. The exact threshold statement is for the one-hot index, not the task of outputting a complete matching. Matching itself has polynomial-time algorithms. Testing each matrix and returning a feasible index makes a direct counterexample to dropping the NOT cap. The same bounds and exact index minimum hold if each block is feasible when **either** its matching exists **or** its alternative graph on $4h$ vertices contains a half-clique. This adds $O(h^3)$ positive pins, with the matching restriction recovered by empty graphs. For the hardness reduction use $h$ triples and $h$ singletons as in [U3803](selection_chains.md). Each triple offers the literals of one clause with no edges inside it. Put edges between different triples except for contradictory literals. Make the singletons universal and any unused triples unrestricted across parts. A half-clique chooses consistent literals exactly for satisfiable formulas. Take the next power of two above the clause count, disable other blocks, and make the matching matrices empty. This makes feasibility NP-complete. An index alone is not a certificate of feasibility.

## U3807. Full masks and five-bit frames

**GCR-7.** Use $h$ disjoint copies of the [U3798](choice_walk.md) matching layout, each with $2k$ vertices in $k=4n^2$ independent parts. Add $u=2k(h-1)$ universal vertices forming a clique. A clique uses nonuniversal vertices in at most one copy, at most $k$ there. Half the total order is $k+u$, so a valid answer takes every universal vertex and exactly one full transversal. Each copy contains compulsory singleton parts. Use one such vertex per copy as its marker. This realizes U3805 on the actual mask outputs of [U3795](rank_cuts.md) with positive edge pins, no verifier, and no assumption on incorrect tapes. Conversely any feasible block supplies a half-clique. The graph has $O(hn^2)$ vertices and quadratic adjacency length in that order. The inequalities at $t$ and $t-1$ hold for these full answers as necessary bounds only. They give no exact NOT minimum for full masks.

**OTR-4-v2.** Use the five-bit frame model and gates of [U3758](otr4_matrix_prefix.md), with one change to ensure positive physical pins. Create the initial constant one by 00000 on zeros. With zero route and selector, direct operands $(1,1,0)$ referring to those constant values, and field $000x0$, opcode 0000 yields zero and 0001 yields one. This exposes $x$ with one positive physical bit. Use free witness sites for one-hot flags and matching certificates. Check exactly one flag and that its indicated permutation uses present cells. These checks have polynomial-size Boolean circuits. For clarity, 01111 on $(1,1,a)$ selected by $b$ gives NAND of $a,b$. For a free site $i>1$, 01111 on zeros and route $(i,0,1)$ copies its own bit. With verifier output $o$, set $u'=\operatorname{NAND}(o,o)$ and require $v=\operatorname{NAND}(v,u')$. This last site is solvable exactly when the verifier accepts. All fixed gate routes are zero. The three copied registers therefore expose the flags on actual output wires, and every valid choice extends. Frame length, including addresses, is polynomial in $N$. Thus both necessary bounds apply with all solving costs counted. This construction uses a designated verification frame, not an assumption about every OTR layout.

**Boundary.** Binary AND/OR and charged NOT are essential. With both input polarities available one can compute both polarities of every gate by dualization. Even with only positive inputs, the digit construction on the Hamming weight gives all complemented pins in polynomial size with $\lceil\log_2(N+1)\rceil$ NOTs. Compare the sum of the other inputs to the full weight using the monotone lower tests on the former and upper tests on the latter. Thus the gap to this simulation on the matching restriction is $O(\log\log N)$ NOTs. That difference cannot be discarded. The argument proves neither a uniform separation nor a method overcoming relativization or algebrization.
