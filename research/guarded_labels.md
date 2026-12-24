# Separated wire labels under the false timeout claim

24 December 2026. **Conditional structural results. P versus NP remains open.** This note assumes the timing, verification and insertion lemmas from the project. Section 2 gives a finite statement with a separate algorithmic cost analysis. The new application of the learning argument is to the replies of a purported counterhistory, where no underlying true assignment is available.

## 1. Statement and conventions

Keep [U3671, Section 9](../latex/Counterexamples/Counterexamples.tex), [U3698, Sections 1–2](../latex/History_U3671/History.tex), [U3700](history_jobs.md) and the game in [Memory and adaptive challenges, Section 3](timeout_game.md). Let $G$ consist of the initial pins and deterministic gate definitions of the completed region, with no final unit. Its physical horizon is $H=2^{cn}$. The terminal timeout bit is $z$. Under $\mathrm P=\mathrm{NP}$ at all sufficiently late lengths the actual history has $z=1$, and even the cheapest allowed timeout proof costs at least $2^{\delta n}$ for a fixed $\delta>0$.

Write $W_r(b,L;S)$ if the responder can survive $r$ disclosed rounds starting from $z=b$ and the labeled list $L$. Each announcement is a circuit specifying an adaptive sequence of at most $S$ affine probes. Its full description is bounded by $S$. All earlier answers remain binding. The rejection tests are inconsistency, an exposed false clause, or a private historical proof from $G$ excluding a sublist of the observations and pins. Private fragments have at most $H^2$ ranks and description and local budgets $S$. Use exact syntax for sublists. Initial pins are tested too. The responder sees a whole announcement before choosing that round's answer string. Later announcements can depend arbitrarily on earlier rounds.

**Theorem 1.** Assume $\mathrm P=\mathrm{NP}$. For every fixed $r$, there is $\eta>0$ such that for $k=2^{\lfloor\eta n\rfloor}$ and all sufficiently large $n$ one can select record wires $a_1,\ldots,a_k$ and $b_1,\ldots,b_k$ in $2k$ pairwise disjoint time intervals, each at least $k$ layers long with gaps of at least $k$ layers. Put $A=(a_i)$, $B=(b_i)$ and $P=(a_i\oplus b_i)$. The same lists work for every $y\in\{0,1\}^k$ in all four tests

$$
W_r(0,A=y;k),\qquad W_r(1,B=y;k),\qquad
W_r(0,P=y;k),\qquad W_r(1,P=y;k).
$$

Each test starts a separate interaction. In particular the same parity observations can be fixed before choosing the terminal bit. The first test transfers separated wire shattering to the false guard. The last two do not assert that the same individual wires are shattered on both sides.

The assertion also holds for any fixed polynomial $k\ge n$ at that smaller scale. For fixed $r$ the lists can be found uniformly in time polynomial in $n+k$ under equality. There is no assertion of polynomial time in $n$ for the exponential list. Section 6 gives an extension to more rounds.

**Change from the earlier result.** [The previous Theorem 4](timeout_game.md) relied on the true labels of one full history to pass a test. Under $z=0$ a true starting word is unavailable. Instead, one disclosed challenge forces a partial function with large interpolation cost. That function supports the hybrid argument without completing it to a whole history. Two further disclosures synchronize parity questions. In contrast, [the earlier dual VC result](affine_cover.md) concerned arbitrary raw assignments exhibiting membership patterns in exclusions.

## 2. Forcing a hard partial function

Consider any inconsistent system of local constraints on bits indexed by short addresses. A candidate is a total Boolean function on the addresses. Suppose that $m$-bit strings decode a family of candidates. Duplicate descriptions count separately. The responder must answer consistently and satisfy each challenged local constraint in full.

**Lemma 2 (finite challenge).** A single adaptive program can force a violation or a partial answer function having no candidate extension, with at most $4m$ challenged constraints for $m\ge1$. If addressing, testing and candidate evaluation are polynomial time and addresses have polynomial length, the program has a uniform polynomial-time implementation with a fixed polynomial-hierarchy oracle. Under equality it has a uniform polynomial-size ordinary circuit.

*Proof.* Keep implicitly the codes consistent with the recorded answers. At each address compare the counts for zero and one, selecting a bit supported by at least a fifth of the remaining codes. This defines one total prediction function for the current prefix. Find a constraint it violates and request its entire tuple. Every legal response differs from one of the predicted bits and therefore removes at least a fifth of the codes. Stop also when there are none. Since $2^m(4/5)^{4m}<1$, the claim follows.

For the cost, the counts are #P functions of the explicit prefix, address and parameters. [Stockmeyer's constant-factor approximation](https://doi.org/10.1137/0214060) gives deterministic polynomial-hierarchy computation. Use factor two on each count and detect zero exactly by existence. The larger estimate has true count at least one quarter of the other, hence at least one fifth of the total. Fix the implementation and tie rule, so all predictions at this prefix form one assignment. A violated constraint exists by inconsistency. Find an index by prefix search using one further existential test over this fixed procedure. The implementation receives previously observed bits as data. It does not recursively invoke a predictor for the preceding prefix. Unroll and pad the bounded loop. This uses the same learning principle as [CVE-OHD, OHD-1](sequential_handoffs/2026-12-06_CVE_OHD_online_halving_diagonal.md). The finite shrinkage argument itself also works with exact majorities and unrestricted running time. $\square$

**Application to records.** Use the constant-arity system on record bits given by initialization, local transitions with deterministic choices fixed, and the terminal test requiring zero. It is inconsistent on the eventual-timeout branch. A predicted record assignment violating a transition identifies one cell and one layer. Ask for the relevant records and all internal gate wires and choice pins of that local test. A surviving transcript satisfies the transition since every defining clause is exposed. Do the same for a pin or terminal test. Only record values are used to filter the candidates. The terminal condition is enforced using the initial $z=0$ pin.

Let $M$ be a circuit gate bound. Use padded descriptions of length $m=\operatorname{poly}(n+M)$ covering all ordinary fan-in-two Boolean circuits of size at most $M$ on the record address. Map malformed strings to a constant. For each challenged record also request the entire backward cone of radius $R$, including all intermediate wires and initial pins if reached. This can be appended to the same announcement. The number of wires per cone is $O((R+1)^2)$ and indexing is polynomial in $n+R$. The completed region is closed under predecessors. We may ignore cone answers during filtering. The transcript must nevertheless be consistent with them.

Write $T$ for the partial function on the original challenged record addresses and $T^+$ for its extension on the queried cones. Each surviving reply gives

$$
\operatorname{size}(T)>M,\qquad T^+\supseteq T,
$$

where size is minimum gate count of an interpolating address circuit, unrestricted outside the stated domain. Nothing here says that computing the whole vector of replies costs more than the size of the disclosed program. In particular a table of all recorded pairs suffices for lookup.

## 3. Paying for the larger first announcement

Fix $r$. Let $M=2^{\lfloor\gamma n\rfloor}$ with sufficiently small constant $\gamma>0$, then choose $\eta$ much smaller. Set $R=256k^2$. The first program and the two additional batches in Section 5 have lengths, description costs and replay times bounded by a fixed polynomial in $n+M+R$. Choose a common enlarged budget $S_*$ and batch limit this large, also sufficient to embed all later budget-$k$ announcements by padding. Large address lists are charged. The game starts with only $z=0$.

Under equality, the responder wins $r+3$ rounds at this enlarged scale. Here is the quantitative justification, since [the previously stated false-guard theorem](timeout_game.md) specified polynomial budgets. For fixed rounds, the terminal proof test and game recursion lie at fixed hierarchy depth. A winning challenger would have a policy of size polynomial in $n+S_*$. As in the previous Theorem 3, pool all valid private fragments in the first $H^2$ ranks and insert the negations of answer prefixes in reverse depth order. Each next observation is fixed by its prefix. At a rejected leaf the corresponding sublist, violated clause or empty fiber suffices. The root concludes $z=1$. Extra ranks are at most $(r+3)S_*+1$. The decoder, candidate addresses, proof validity, policy, and local witness costs together give $J_2\le(n+S_*)^{O_r(1)}$. Choose $\gamma$ so that these ranks fit $H$ and the latter bound is below $2^{\delta n}$, then decrease $\eta$ as necessary. This contradicts U3671. There is no use of a size-$k$ program to eliminate circuits of size bigger than $k$.

Fix one winning first response to the program of Section 2. Its $T,T^+$ are now fixed before drawing any samples. For the true guard take the full true record function $F$. Its size exceeds $M$ after reducing $\gamma$ if necessary. Otherwise literal chronological replay indexed by this lookup, with constant neighborhoods and gate checks, would give $J_2\le\operatorname{poly}(n+M)$, again contradicting U3671. This is the lookup argument of the previous Theorem 4.

## 4. Finding separated intervals for partial data

The following calculation applies to $T$ with $T^+$, and to $F$ with itself. Put $B_0=M^{1/2}$, $B_1=M^{1/3}$. Circuit costs are measured only on specified addresses in a time interval. Pad the time axis to a power of two with no obligations outside the horizon.

Start with the original data $T$ or $F$. Split every nonsingleton dyadic interval with cost above $B_0$. If a singleton at time $t$ has cost above $B_0$, then each preceding layer within distance $R$ must have cost above $B_1$ on the **extended** data. In fact a circuit for such a layer would supply all needed predecessors at any specified center at time $t$ by $O(R+1)$ calls. The local cone has $O((R+1)^2)$ gates. Its equations were exposed, so the resulting answer is correct at every specified center. The cost $O((R+1)(B_1+n)+(R+1)^2)$ is below $B_0$ for sufficiently small $\eta$. If $t\le R$, initialization gives the same contradiction directly. Hence one may use $8k$ alternating blocks of length $k$ from the preceding layers.

Otherwise all leaves cost at most $B_0$. A time-bit switch joins two children with constant gate overhead. There must be at least $(M-B_0)/(B_0+O(1))$ split nodes. Every split node has a minimal split descendant, allowing itself. There are $O(n)$ levels, so at one level there are $\Omega(M^{1/2}/n^2)$ minimal split nodes. Discard a possible interval crossing the padding boundary. If necessary group them into aligned blocks of size the next power of two at least $k$, dropping a partial block at the end. At most $2k$ of the smaller intervals go into each block. Taking alternate occupied blocks leaves at least $8k$ hard intervals of common length at least $k$, with gaps at least $k$. This case uses just the original data. The argument needs $k^2 n^2=o(M^{1/2})$, allowed by the scale choice.

From the two lists of $8k$ intervals take $k$ from the list with shorter common width. Discard from the other list any interval meeting a chosen interval enlarged by $k$ layers to each side. Each enlargement has length at most three times the longer width and the longer intervals have gaps at least their width, so at most three are discarded per choice. There remain at least $k$ on the other side. Call the resulting partial data on the false side $f_0$ and on the true side $f_1$. Both are fixed before sampling.

## 5. One list of parity probes for both guards

Set $h=\lceil\log_2(8k)\rceil$, $q=kh$, $\epsilon=1/(64q)$. Draw $h$ addresses independently in each of the selected intervals on each side, from laws chosen below. Pair the two lists by position. Write the addresses as $u_j,v_j$, false side first.

For each interval there is a law on its specified addresses under which no predictor of size $(n+q)^p$ has success above $1/2+\epsilon$ for the corresponding label function. Choose the fixed exponent $p$ large enough for two copies of any small-game test below and address wiring, then $\eta$ small enough. Otherwise finite minimax and majority sampling produce an exact circuit on that interval with $O(n/\epsilon^2)$ voters, of cost below $B_1$. Indeed there are only $2^{O(n)}$ addresses. The circuits extend off the partial domain arbitrarily. No sampler or description of the hard laws is used by the verifier.

Consider four tests, each using the **smaller** game $W_r$ with budget $k$. Their starting lists of $q$ pins are explicit and charged separately as in the game. The first two use raw labels and the last two use parity labels.

| Guard | Probe at position $j$ | Starting answer |
|---|---|---|
| 0 | $u_j$ | $f_0(u_j)$ |
| 1 | $v_j$ | $f_1(v_j)$ |
| 0 | $u_j\oplus v_j$ | $f_0(u_j)\oplus c_j$ |
| 1 | $u_j\oplus v_j$ | $f_1(u_j)\oplus f_1(v_j)$ |

Here a wire name in a parity denotes its value. In the final row $f_1$ is understood as the full true lookup $F$ even off the selected intervals.

**Why all four tests accept.** For guard zero the first batch fixed $T^+$. In the next enlarged round ask just the $v$-list and obtain a winning vector $c$. Fix the choice as a function of the entire $v$-list and the fixed first transcript, independently of the $u$-draws. In the next round ask all the displayed parity questions. Consistency forces the answers in the third row. This last round matters because the proof test uses syntactic sublists. For guard one the real history supplies the answers. In all cases deletion of surplus observations preserves winning: simulate the longer game privately, pad later announcements, and copy the relevant answers. A small rejected sublist would also reject the longer transcript. This simulation proves existence. The small-game test never receives the large transcript or its strategy.

**Why replacing the labels is legitimate.** In each row replace the starting answers, one at a time, by independent fair bits. If acceptance decreases by more than $\epsilon$ in one replacement, fix all other draws and auxiliary coins retaining this gap. The variable address is $u_j$ on the false side and $v_j$ on the true side. The two parity rows use a fixed mask after conditioning on the opposite list. On the false side even the full vector $c$ is then fixed. Only its $q$ bits, not a procedure generating them, have to be hardwired. Run the test at both possible values of the one varying label, including its fixed mask. Predict the uniquely accepted value, breaking ties by a fair bit. The advantage is the acceptance decrease, and some constant tie choice does at least as well. This contradicts the hard law. The fixed-round tests have polynomial-size circuits in $n+q$ under equality. They contain no recognition test for membership in $T^+$.

For each test the expected fraction of rejected fair strings is thus at most $q\epsilon=1/64$. For a fixed sample, any family of accepted strings shatters at least as many subsets of positions as it has strings, by the union/intersection induction in [HC65](../latex/HC65/HC65.tex). Consequently a uniformly chosen subset fails to be shattered by at least one of the four families with probability at most $4/64$, averaged over samples. Missing a group has probability at most $k2^{-h}\le1/8$. A common shattered subset meeting every group exists. Select one position per group. Projecting the four winning families to those positions proves Theorem 1. The extensions in the four families may differ.

No search for the laws is required to output the lists. Guess separated intervals and addresses, universally test labels, and check the four small games. Prefix search under equality is polynomial in $n+k$ for fixed $r$. The search returns witnesses to the conclusion and need not certify the intermediate circuit lower bounds.

## 6. More rounds and an explicit remaining target

For $0<\alpha<1$ take $k=2^{\lfloor n^\alpha\rfloor}$ and $r\le c_0\log_2 n$. Let $D>1$ dominate the fixed degree constant of [the game recursion, Lemma 2](timeout_game.md). Choose $c_0>0$ and $\beta$ such that

$$
\alpha+c_0\log_2 D < \beta < 1-c_0\log_2 D .
$$

Use $M=2^{\lfloor n^\beta\rfloor}$. The logarithm of the enlarged policy cost is $O(n^{\beta+c_0\log_2 D})=o(n)$, so the proof assembly still contradicts the timing bound if the responder loses. The logarithm of the smaller testing cost is $O(n^{\alpha+c_0\log_2 D})=o(n^\beta)$. Thus voters built from this test still fit well below $B_1$ in aggregate. The extra three rounds change only constants. Indexing, neighborhood and padding costs satisfy the same estimates. This extension supplies subexponential construction cost, without a polynomial claim for growing $r$.

**Sufficient target.** On infinitely many late lengths of the eventual-timeout branch, for some fixed polynomial $k\ge n$ and fixed $r$, rule out *one* of the four tests at *one* label for every legal pair of separated lists. The failing test and label may depend on the lists. In particular a private proof that eliminates a single label on either parity guard would suffice if available for every such pair at the stated budget. This target remains unproved.

**Controls and limitations.** With the abstract feasible families $(x,0)$ and $(0,y)$ on two blocks, no raw bit varies on both sides. Yet every paired XOR vector is free on both. One cannot infer shared raw-wire freedom just from the common parity conclusion. Similarly, choosing the offset after seeing the varying bit could make every masked bit zero. The order of the second and third enlarged rounds prevents precisely that error.

Switching between the two guards, or between two different initial labelings, can change the entire strategy. A single legal conversation only obliges the responder to remember its own answers. Answering $k$ externally supplied pins can be done by storing $k$ bits plus addresses. A lower bound for static SAT witness selection would still have to make this cost compulsory on the original input scale. The halving step rejects small *address interpolators* of a partial transcript. It does not lower-bound every circuit producing a final witness. Shared gates and arbitrary redesign of these interpolators are allowed.

The proof relies on the project's conditional timing result. For the fixed source, [U3698's oracle test](../latex/History_U3671/History.tex) admits cheap record lookup with an exponential-space complete oracle and the corresponding algebraic extension. No nonrelativizing or nonalgebrizing separation follows. The counting subroutine uses an established approximation theorem. The halving argument is related to [Littlestone's online learning analysis](https://ai.stanford.edu/~pabbeel/depth_qual/littlestone1988.pdf). No priority claim is made.

[Python controls](check_guarded_labels.py) test approximate-majority shrinkage, inconsistent equality chains, projection for pairs of families, masking and interval selection. They do not simulate the hypothetical stabilized solver or formally verify the asymptotic claims.
