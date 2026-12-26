# Cyclic lookup equations with independent and paired offsets

26 December 2026. [Small exhaustive checks](check_cyclic_offsets.py). Unconditional results in the stated model. No class separation or priority claim.

[U3904–U3908](feedback_addresses.md) permit forward evaluation. Here an address can read later answers and its own answer. The issue is whether every old witness still extends. For scalar Boolean lookups with independent address offsets this requirement forces an efficient evaluation order after a linear change of variables. The proof needs neither convergence of the original update rule nor monotonicity. Pairing external control occurrences changes the complexity of checking the requirement, even when solving any particular lookup instance is easy.

## U3911. An exact criterion for extending every offset

Use binary addition throughout. Fix a core witness and absorb any known witness shifts into the offsets. At $t$ sites let $X_i=\mathbb F_2^{r_i}$, $r_i\ge 1$, and $X=\bigoplus_i X_i$. Supply **explicit** truth tables $f_i:X_i\to\mathbb F_2$, linear maps $H_i:\mathbb F_2^t\to X_i$, and any fixed polarity vector $p$. Stack the $H_i$ into $H$ and put $f(a)_i=f_i(a_i)$. The equations are
$$
 a=u+Hw,\qquad w=p+f(a).
$$
The tables and wiring remain fixed while $u$ ranges over **all** $X$. There is no prior constraint on $w$. We ask if each $u$ has an extension. Nonzero witness shifts pose no difficulty for this quantifier. An existential choice of a different witness for each offset is a different question.

Compute the local linear structures
$$
 P_i=\{d:f_i(x+d)+f_i(x)\text{ is constant over }x\}.
$$
These directions form a subspace and their constant values give a linear functional, by adding two successive differences. Extend it arbitrarily to a linear functional $\ell_i$ on $X_i$. Choose a quotient map $Q_i$ with kernel $P_i$. Then
$$
 f_i(x)=\ell_i(x)+g_i(Q_i x).
$$
The residual table has no nonzero constant derivative, since any such derivative would lift to another member of $P_i$. This uses the elementary linear-structure definition for Boolean functions. The zero-dimensional quotient is allowed.

Write $\ell$ for the block map to the $t$ scalars and $B=I+\ell H$. If $B$ is invertible draw $j\to i$ exactly when $Q_iH_i B^{-1}e_j\ne0$, counting self-loops.

**Theorem.** Every offset has an extension if and only if $B$ is invertible and this graph is acyclic. In that event all extensions are unique and a solution is computable in polynomial time in the explicit description length. The verdict is independent of the choice of extensions of the local functionals and of the fixed polarity.

**Step 1. Count addresses.** For any proposed $a$ the corresponding offset must be
$$
 U(a)=a+H(p+f(a)).
$$
For each $u$ its preimages correspond bijectively to solutions. Equal finite cardinalities make universal existence equivalent to absence of a collision. A collision is equivalent to a nonzero $d\in\mathbb F_2^t$ and choices of $a_i$ such that
$$
 f_i(a_i+H_i d)+f_i(a_i)=d_i\quad\text{for every }i .
$$
Indeed the colliding addresses differ by $Hd$ and their output vectors differ by $d$. Conversely these equations imply $Hd\ne0$ and equal offsets. For each nonconstant binary derivative either difference bit is attainable. The base addresses may be chosen independently. The precise feasibility test for $d$ is therefore
$$
 (Bd)_i=0\quad\text{whenever } Q_iH_i d=0. \tag{1}
$$
A nonzero kernel vector of $B$ immediately satisfies (1).

**Step 2. Test the transformed graph.** With $B$ invertible put $v=Bd$. Condition (1) asks for a nonempty support of $v$ such that $Q_iH_iB^{-1}v\ne0$ for every $i$ in that support. Each such vertex must have an incoming neighbor in the support, forcing a directed cycle. Conversely take a shortest directed cycle. Each of its vertices has exactly one incoming edge from the cycle, since any other internal edge gives a shorter cycle. The indicator of this cycle therefore works, without cancellation. This includes cycles of length one. A failed test produces two colliding extensions in polynomial time by scanning the tables for the prescribed differences. Counting guarantees some missing offset. The collision need not be at the missing offset.

**Step 3. Solve.** With $b=Bw$ the equations become
$$
 b_i=p_i+\ell_i(u_i)+g_i(Q_i u_i+Q_i H_i B^{-1} b).
$$
Evaluate in topological order and recover $w=B^{-1}b$, then $a=u+Hw$. Computing the local structures by all differences takes $O(\sum_i 4^{r_i})$ table comparisons plus polynomial indexing overhead. This is polynomial for explicit tables. Linear algebra and graph processing are polynomial too. A circuit-succinct table does not enjoy this estimate.

**Genuine cycle.** With $f_1(x,y)=x+y$ and $f_2(x)=x$, use arguments $(u_{11}+w_1,u_{12}+w_2)$ and $u_{21}+w_1$. The original graph has a two-cycle and a loop. The matrix $B$ has rows $(0,1),(1,1)$ and the quotient graph has no edges. Direct forward substitution in the original graph is unnecessary. Conversely, if *every choice of tables* must work, the original wiring graph itself must be acyclic. On a cycle set each table to copy its predecessor port (for general linear ports use a shortest cycle and project a nonzero predecessor column to one), set other tables constant, and choose offsets making one complement around the cycle. This yields no solution.

## U3912. A sharp missing-offset threshold

For independent uniform $u$ write $\epsilon$ for the fraction with no extension. Either $\epsilon=0$ or
$$
 \epsilon\ge 2^{-1-\sum_i(r_i-1)} .
$$
Indeed fix any nonzero $d$ obtained in Step 1 or 2. At each site at least two base addresses attain the required derivative, since for nonzero shift the two endpoints give the same derivative, and for zero shift every address works. This gives at least $2^t$ good base addresses. Translation by $Hd$ pairs them into disjoint collisions. Removing a duplicate per pair loses at least $2^{t-1}$ images, even if many pairs land at the same offset. Divide by $|X|$.

**Attainment.** Use a directed ring with one predecessor port per site and $r_i-1$ external guard bits there. The table returns the predecessor port times the AND of all its guards, with the empty AND equal to one. If some guard fails, a constant site breaks the ring and gives a unique solution. If all guards pass, the equations are XOR copies around a cycle. Half the predecessor-offset strings have odd total offset plus polarity, giving zero solutions, and half have even total, giving two. This is equality for every positive width profile. Thus very rare failures can coexist with an efficient exact audit. The estimate concerns existence of an extension, not the error rate of a candidate SAT solver.

## U3913. Tied controls and one faulty horizon index

First, a useful extension of U3911. For each site split its offset into external controls and local offsets. Let all feedback enter only the local ports. Controls may be shared arbitrarily between sites, but after fixing them every local offset string is admitted independently. Restrict the truth tables to those controls. Universal extension is equivalent to the U3911 test passing for each control assignment. Given a particular control assignment and local offsets, run the test on its restricted tables and then the evaluator. On universally extendible families this always succeeds. With $k$ shared binary controls the complete audit costs at most $2^k$ times polynomial work, by enumerating the shared values and treating all private free bits as local offsets. A failing audit has a polynomial certificate consisting of shared values with a failed U3911 test. These claims assume the shared values are free, or that their admissibility is efficiently verifiable.

**Hardness even for disjoint pairs.** The universal audit is coNP-complete with just one incoming feedback bit per site, at most three external control ports per site, and each control used exactly twice. The individual extension problem on this ring, including reporting no solution, is in P.

To see this, encode a Boolean circuit $G$ with explicitly listed inputs as a network of local truth constraints on wires. Use binary NAND gates, binary copy trees for fan-out, unary input nodes accepting either value, and a unary output test requiring one. Unused input wires end at an unrestricted sink. Pad with identity wires if needed to get at least two sites. Each wire carries one control bit and is incident to exactly two ports. All constraints have degree at most three. For any input assignment there is exactly one assignment to internal wires satisfying the gate and copy constraints, so the number of assignments to all wires satisfying every constraint is exactly $\#G$, the number of accepting inputs. This is the standard edge-variable view of local constraint systems.

List these nodes in any order around a ring. With $e$ the control vector, write $C_i(e)$ for the local test. Each site has the four-or-fewer-bit table
$$
 w_i=p_i+C_i(e)(u_i+w_{i-1}) ,
$$
with cyclic indices. For a fixed $e$ some local test fails precisely when a constant site breaks the ring. If every test passes, the only obstruction is odd parity of $\sum_i(p_i+u_i)$. Hence, with $t$ sites and $k$ control wires,
$$
 \#\{(e,u):\text{no solution}\}=2^{t-1}\#G,\qquad
 \Pr_{e,u}[\text{no solution}]=\#G/2^{k+1}.
$$
The audit succeeds exactly for unsatisfiable $G$. Checking an individual ring takes one scan to find a break and one traversal, or a parity test if there is no break. An exact count of failing controls at any fixed odd parity is parsimoniously as hard as counting accepting inputs.

**One-fault version.** Fix $p$ and one local-offset vector of odd combined parity. Take the horizon indices to be the $k$ shared wire bits alone. For every index there is either a unique extension or no extension. There are exactly $\#G$ failing indices. This count is over the controls, without also counting all local-offset vectors. It differs from a setting where every index has a solution and only the proposed answer is wrong.

For the latter convention introduce a global flag $b$ and a distinguished site. If $b=0$ require the original equations. If $b=1$ require all local tests to pass and all $w_i$ zero. Check this alternative locally by inspecting each test and output, with the same flag everywhere. At odd parity this augmented relation has exactly one answer per index. The flag is forced to one precisely at a missing extension. A fixed candidate that returns flag zero and propagates from a break (or defaults to all zeros if there is no break) errs exactly on the same $\#G$ indices. The flag changes the relation and is not needed in the four-port ring hardness result.

Under the promise of zero or one faulty control, a bounded-error uniform polynomial-time auditor on this ring family exists exactly when RP equals NP. In one direction existence of a faulty control is in NP. In the other, apply [Valiant and Vazirani](https://ics.uci.edu/~vazirani/ValVaz.pdf) to SAT, retaining the initialized input wires so unused variables are counted. Compile the isolated circuit to the ring with the same number of solutions as faults. On a unique trial recover the input bits by prefix restriction of the circuit, compiling each restricted circuit afresh. On that trial the queries stay inside the promise. Amplify each reply to error below $1/(10(m+1))$ for $m$ input bits. On other trials verify the final proposed assignment against the original instance, so a NO input never accepts. Polynomial repetition handles the inverse-polynomial isolation probability. This specializes the 26 December one-fault audit to cyclic tables and does not eliminate a case.

## U3914. Transfer to the single GCR-7 and OTR-4-v2 frame

Take any explicit three-option compatibility core from [U3895](hidden_compatibility.md) with one-hot witness $z$. Include the pair blocks of U3904 if desired. Let the offset be $u+Lz$ with any explicitly given linear map $L$. On the family passing U3911 the verdict can be checked in polynomial time, each old witness has one solution vector for the new sites and projection recovers that witness. In particular arbitrary cyclic mixing of witness bits into the addressing rule cannot amplify polynomial search into superpolynomial search under these hypotheses.

**Encoding check.** Use the [U3904](feedback_addresses.md) address tree at each site, without previous-only restrictions. Represent each scalar site output by a binary block. Supply the bits of $u+Lz+Hw$ by auxiliary binary blocks. Realize linear combinations by XOR circuits, with two-input NAND constraints if needed. A NAND gate has a ternary block with states $0*,10,11$ determined by its input bits, and its output is zero exactly for the last state. For repeated inputs use separate equality copies. Domain pins supply constants. These constraints impose no evaluation order between different sites. Distinct bit copies also avoid combining a self-reference test with an edited table on the same pair. Use exact equality to the copied signal, so copies introduce no new choices.

The root is active. At each level a ternary option is the selected branch or the inactive symbol. Binary tables to the address bits enforce active branches. Parent-child tables propagate activity. The last active row for index $a_i$ has entries $(1+p_i,p_i)$ toggled by $f_i(a_i)\cdot1$, and inactive rows allow both output values. Place all target blocks after the trees in the physical order. Other binary constraints can be transposed into the required order. Copies of a shared external control are checked as aliases. Shared-control audits vary those external pins, rather than adding universally quantified conditions to a single frame.

Use [U3900](addressed_rows.md), [U3811](robust_trace.md) and [U3770](coupled_hidden.md) with the fixed local parameter eight. Paired capacity $16+3+2+20=41$ and single capacity $22+1=23$ force one allowed column and its mirror at quota 64. Mirror-to-column edges implement the selected binary constraints. Repeated toggle slots have zero adjacent XORs. The three forbidden values $(1+e)(1+x),(1+e)(1+y),exy$ vanish exactly for $e+xy=1$. The same overlapping-window emitter, weight check, common registers, explicit site count, five field bits, thirteen bounded addresses and alias validation by re-emission apply. A satisfying selection extends to a trace. Uniqueness here refers to the logical lookup solution for a fixed core answer. No claim needs uniqueness of every internal trace bit. Explicit tables pay for all their entries. With $b$ blocks the dense frame uses $O(b^2\log(2b))$ bits in addition to the explicit layout.

**Completeness.** Reject malformed descriptions and failures of U3911 for the independently shifted restricted language. Use the [U3828](masked_verifier.md) bounded universal verifier with program, input, unary time and witness bounds and length-tagged canonical padding. Each fixed NP verifier supplies its own polynomial bounds. Unroll local steps, encode gate equalities by clauses of width at most three, assert acceptance and repeat literals to fill short clauses. Send empty clauses to a fixed contradiction. Make a block per clause selecting a literal occurrence, with complementary pairs forbidden. Consistent choices yield an assignment and an accepting witness. Conversely an accepting computation supplies such choices. Append the genuine cycle of U3911 with fixed tables and offsets, optionally shifted by the selected core bits. Its test passes. Everything is of polynomial size and the trace is polynomially verifiable. This proves NP-completeness and witness-preserving FNP-completeness of this combined language. The lookup extension alone is in FP under the test. For the paired ring use ordinary pointwise satisfaction if included in a general NP frame. **Do not** require the coNP-complete all-settings audit as part of polynomial syntax validation.

**Uniformity and simultaneous costs.** Given a core solver, evaluate it once, perform U3911, fill the tree masks and construct the trace. Conversely use the fixed cycle and project. Both transformations preserve deterministic polynomial time. They also preserve polynomial-size nonuniform witness circuits, since polynomially many possible output lengths of a reduction can be handled by parallel copies and a length selector. Neither implication constructs an efficient generator from bare nonuniform existence.

Under P equals NP, witness-prefix extendibility for the padded verifier is in P and a single search program suffices. Include initialization, validation, addressing, I/O, reset and a fixed kernel in a bit-machine clock $T(N)\ge N$. Generate $O(T^2)$ local tableau records on unary length in polynomial time, with $O(T^2\log T)$ description bits if stored. Two live rows use $O(T)$ words and $O(T^2)$ word traffic. Halting padding and common tape pins preserve outputs for every input and tape. Count the generator and evaluator once each. The kernel is inside that simulation. A fixed normalized network can likewise use XOR wiring for the linear changes and a single scan per residual table. Sharing, retention, cancellation and independent redesign do not invalidate the upper bound. This gives no forbidden polynomial region.

### Comparison and remaining scope

Acyclic evaluation is classical. The classification uses binary table outputs. With larger output alphabets a nonconstant derivative need not attain the desired difference. See [Richard's fixed-point results](https://doi.org/10.1016/j.tcs.2015.03.038) and [positive feedback vertex set algorithms](https://arxiv.org/abs/2004.01259). The independent-offset condition is stronger than existence of a fixed point for a given network. The criterion here uses the transformed graph and constructs a collision whenever it has a cycle. Compare also [U3826](shift_feedback.md), whose shared shift correlations are different from independent tables. The fixed-witness quantifier is essential. For example a one-site equation $w=u+z+w$ always has some extension if the core permits either bit and the solver chooses $z=u$. No fixed $z$ works for both offsets. Only the per-witness guarantee supports the reduction of the extension stage to U3911.

When the allowed offsets couple **feedback** ports, a new check is needed. Correlations of external controls alone can make certification hard while leaving evaluation easy, as U3913 shows. A small number of backward wires is also insufficient by itself: cutting $k$ such wires, trying all $2^k$ values and checking consistency after acyclic evaluation costs polynomial time for logarithmic $k$. Neither approach yields a nonrelativizing or nonalgebrizing lower bound. Minimum parity decision tree depth cannot exceed a full input read when unrestricted leaf descriptions are free.

## U3915. Pairing offsets at feedback ports preserves every witness

In U3913 the tied bits were external controls. Now permit a tied bit on a port that also reads an answer. Keep all polarities zero. Use at most four ports per site, each reading either a free offset bit or one offset bit XOR one site output. Every free offset bit occurs **exactly twice, at distinct sites**. Polynomials below refer to explicit network descriptions.

For any specified Boolean circuit $R(x,y)$ construct such a network in polynomial time, with free bits $(x,\eta)$. For **each** setting of these bits the network solutions correspond bijectively to the strings $y$ satisfying $R(x,y)$. The extra settings $\eta$ are immaterial to the count. Each logical wire is recovered by a fixed output projection.

**Wire construction.** To feed a logical bit $v$ into a gate, introduce two fresh bits $\alpha,\beta$ and a fresh helper site with output $h=\alpha+\beta$ read from two external ports. Give the gate the two ports
$$
 \alpha+v,\qquad \beta+h.
$$
Their XOR equals $v$. Each fresh bit occurs once at the helper and once at the gate. A binary gate with truth function $D$ now uses the fixed four-port table $D(b_1+b_2,b_3+b_4)$. A unary gate uses two ports. Sharing a source costs one such construction per wire occurrence. A primary bit $x_i$ enters a copy site and a separate discarded copy site. Constants can use a constant table and a discarded site on one fresh bit. Dummy sites are forced. All choices are made by the original circuit layout.

**Closing the equations.** Represent each free witness bit by two sites copying one another through the wire construction. There are exactly two consistent settings of the pair. Evaluate the verifier gates in order. For its output $o$ add a copy $d$ of a test bit $b$ and enforce
$$
 b=(1+o)(1+d).
$$
All inputs to these sites use the same wire construction. For $o=0$ there is no solution. For $o=1$ the unique setting is $b=d=0$. No self-loop is needed. Given $x,\eta,y$ the helpers and all remaining values are forced on acceptance. Conversely every solution reads out such a $y$. The extra bits hide no computation and cancel even when a circuit optimizer recognizes the complete construction.

This is a change in the offset hypothesis of U3911. Even a table with four ports and offsets shared in pairs can simulate ordinary logic. For the literal combined frame use U3914 with the tree address tests reading the corresponding paired pins. The general paired family checks **pointwise** consistency. A trivial pinned core and an ordinary bounded verifier give NP-hardness, and polynomial trace checking gives membership. Counts here concern logical solutions, without assuming unique internal trace representations.

**Universal audit.** Asking whether every setting of the paired bits has a solution is $\Pi_2^P$-complete. Membership follows by quantifying the explicit settings universally and the site outputs existentially. For hardness start with any polynomial-time predicate in the defining form $\forall x\,\exists y\,R(x,y)$, fixing the original instance in its circuit. The additional universally quantified helper bits cancel pointwise. Thus the construction has precisely the required truth condition. This audit is separate from both U3913 and the NP pointwise language.

## U3916. Scope of total and unique cyclic search

Fix a polynomial-time uniform family of such paired networks of polynomial explicit size, indexed by a unary length parameter. The input is the parameter and a setting of the free bits. Malformed inputs have a single default answer. A **total family** has at least one solution at every setting. A **unique total family** has exactly one. These are semantic properties of the chosen family. We do not ask a solver to recognize them from arbitrary incoming descriptions.

1. Every total family admits deterministic polynomial-time solution generation if and only if every TFNP relation admits such generation.
2. Every unique total family admits deterministic polynomial-time solution generation if and only if $P=UP\cap coUP$.

For the first statement, verification of a complete site assignment is polynomial, and the totality hypothesis supplies existence. Conversely unroll any fixed polynomial-time, polynomially balanced total verifier into uniform circuits and apply U3915. Use canonical length tags and zero padding so multiplicities do not change. Choose zero helper bits, run the proposed solver and project. This gives a correspondence of **families**, with no claim of a universal complete member of TFNP. Compare [Megiddo and Papadimitriou](https://theory.stanford.edu/~megiddo/pdf/papadimX.pdf).

For the second, the bit predicate for the unique assignment is in UP and coUP. Guess the full assignment once in canonical order, check it, then check the queried bit or its complement. If their intersection equals P, recover the assignment by polynomially many bit queries. Conversely for any language in the intersection, take unambiguous polynomial-time machines for the language and its complement. A witness consists of a side bit and the accepting computation of the machine for that side. Encode the full bounded history with canonical halting padding and transition choices, including no spurious choices at deterministic steps. Exactly one witness exists. U3915 and solution projection recover the side bit. This proves the equivalence. Identity on a supplied random tape is preserved by ordinary deterministic simulation with that tape as input.

**Implications and limits.** A deterministic lower bound for a unique total family would separate P from NP through the more specific target $P\ne UP\cap coUP$. It is not a consequence of an audit being hard. If RP equals NP, *every* total family above has a zero-error expected-polynomial search algorithm. Prefix extendibility is an NP language. At each extendible prefix run independent RP tests on both children until one accepts and follow that child. A nonextendible child never accepts, and at least one child gives success probability at least one half per round. Verification and a polynomial number of bits give the expected bound. This observation does not derandomize the search. It also does not apply to recognizing all total families.

For an arbitrary static input, a dedicated nonuniform circuit can return a fixed correct assignment when one exists. An outlier for each **fixed uniform** program has different quantifiers. Moreover an arbitrary polynomial circuit family at each length does not give a uniform solver. The classification retains sharing, cancellation and redesign, but does not rule out polynomial implementations. It neither resolves the unrestricted search question nor supplies a nonrelativizing or nonalgebrizing argument.
