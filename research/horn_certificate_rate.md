# A fixed Horn pair whose indexed certificate rate characterizes P versus NP

22 December 2026 · U3677 · Unconditional equivalence, no separation

## Statement

Set $h=\max(2,\lfloor\log_2\log_2(n+4)\rfloor)$, $m=h\lceil\log_2(n+2)\rceil$ and $H=2^m$. There is a fixed, locally generated pair of width-at-most-three Horn CNFs $F_n,G_n$ on the same variable IDs. The first has exactly one model and the second is unsatisfiable. They differ by one added negative unit. For each of the following minimum Boolean circuit encoding lengths $J_n$, independently, we have

* If P = NP then $\liminf_n \log_2(2+J_n)/m>0$.
* If P differs from NP then $\lim_n \log_2(2+J_n)/m=0$.

The measures are (i) the model bit of $F_n$ as a function of variable ID and (ii) membership in a rooted, backward closed derivation of the forbidden atom of $G_n$, defined below. The circuits may be nonuniform, of arbitrary depth over AND, OR, NOT with fan-in at most two. Use explicit gate lists with binary wire names. Invalid addresses return zero. Thresholds concern bit lengths, not numbers of variables of the expanded formulas.

Thus even a zero **lower** rate for either measure is equivalent to a zero **upper** rate for both, and to P differing from NP. The converse is engineered by the varying simulation budget. This gives no independent reason for the rate to vanish.

## Fixed local layout

Fix a universal deterministic one-tape machine with finite alphabet, a binary output at the origin on halt, and stationary configurations after halt. A program returning a bit first brings its head home. Ordinary interpreters and counters with polynomial overhead suffice. On program p and data (p, unary n) use the first H steps, with a fixed default output for nonhalting or malformed runs. A local query for the output can test the origin symbol at H, with a default for an unfinished run. Use a tape interval of radius H plus input length plus two, fixed blank boundaries. For programs longer than n use a trivial default layout.

Make one atom for each time, position and augmented symbol. Assert the true initial symbols. Encode each deterministic three-neighbor transition by all rules for the constant alphabet, splitting a triple into a private pair conjunction z and a rule from z and the third symbol to the successor. Assert reverse implications from z to its two inputs and pairwise exclusions among symbols at a cell. Boundary cells are fixed by facts and exclusions. At the final origin each possible symbol implies the corresponding bit atom, and the two bit atoms exclude one another.

For every cell introduce a presence atom implied by each of its symbols. Combine all presence atoms by a canonical binary AND tree (pad by true facts to a power of two), with forward rules only, ending at root r. This is F. Put $G=F\land\neg r$. Every gate or clause ID is a tuple of fields of total width $O(m)$, with lexicographic cell order and heap indices for the tree. Arithmetic on these fields and initial-symbol lookup take polynomial time in n and the program length. No address computation executes p. No hash equality is used. The expanded formulas have $2^{O(m)}$ bits.

Induction in time forces the true symbol and excludes the others. Each z is determined in both directions. All presence and tree atoms are forced, as is the bit. Thus F has a unique model and G is inconsistent. For measure (ii) retain only initial and boundary facts, forward transition rules, presence and tree rules, and padding facts. A marked set must contain r and each marked atom must be a fact or have an incoming retained rule with all premises marked. The rank order is acyclic. Induction implies every marked atom is true. Root descent forces every presence atom, hence exactly the actual symbol of every cell. Conversely the true atoms of the retained system give a support (omit the bit atoms). This is a specified derivation format, not unrestricted resolution.

Let L be minimum circuit description length for the predicate "cell (t,j) has symbol a". Either certificate yields that predicate by a fixed ID substitution. From it, a constant number of copies and address arithmetic recover the full model or the indicated support, including z values. Costs in either direction are polynomial in the source length and n, so a zero rate in either direction is preserved since $\log n=o(m)$.

## Admission and training

Define A(p, unary n, b, unary B) to ask if a cell predicate of description at most B gives a valid full tableau with output b. Guess the circuit, then universally check one address at a time for initial and boundary values, one-hot validity, local successor consistency, invalid slots and final output. Each test costs polynomial in the physical input and B. This is one fixed existential-universal polynomial predicate. Every accepted circuit is exact by determinism. Under P = NP this predicate is decidable in P by two successive eliminations of existential quantification with complementation.

Enumerate clocked deterministic binary algorithms for the tagged union of A and explicit 3-SAT, with code and integer polynomial clock, returning zero on timeout. Every polynomial decider occurs. This direct enumeration avoids any need to identify a SAT solver's exponent. On unary n simulate n steps of a fixed process which starts at index 1, checks its current candidate on all binary strings in length-lexicographic order by finite exhaustive computation of the tagged language, and on an error advances one index and restarts. Use the index i(n) reached, including any partially checked test. This costs polynomial in n even on the chosen tape model. It stabilizes at the first correct candidate if one exists. Otherwise it diverges to infinity.

**Why include the second tag?** A could conceivably be easy even when P differs from NP. The run below queries the A tag. Under equality both tags are easy. Under inequality no candidate is correct, by NP-completeness. No correctness information is supplied as advice.

## Program and rate proof

On data (p, unary n), train as above. Put $u=\lfloor m/(K i(n))\rfloor$. For each $j=0,\ldots,u$ and each bit b, try the current candidate on the A tag with (p, unary n, b, unary $2^j$). Cap each entire trial at $2^u$ elementary steps of a fixed interpreter, including writing the query, clock simulation and reading the answer. If any completed answer is YES return $1-b$ immediately. Otherwise return zero. A timeout is skipped. Use the program's actual code d as p in the layout. There is no source-code fixed point required, since the queried program is supplied as data.

Choose K once. With K an integer parameter supplied in the fixed program header, a single implementation costs at most
$C_K(n+m+2^u)^c$
actual universal steps, including reset, training, all trials, counters and return home, for a constant c independent of K. Indeed bounded interpreter simulation and tape clearing are polynomial in initial size and cap, with at most $2(m+1)$ trials. Use $K>4c$. Since $\log(n+m)=o(m)$, the run finishes before H for all sufficiently large n. The initial definition of A used only the fixed universal machine and H.

Under equality i stabilizes at I. Any completed YES is correct and certifies b, while the run on (d, unary n) then returns its opposite within H. Thus no completed YES occurs. The output is zero. For that fixed candidate some constant q at least one bounds the entire uncapped trial cost by $O((n+m+2^j)^q)$. At $j=\lfloor u/(2q)\rfloor$ both trials finish for all sufficiently large n since $u=\Theta(m)$. Hence $L>2^j$, giving a positive lower rate, transferred to both measures by the projections above.

Under inequality $i(n)\to\infty$, hence $u=o(m)$. The actual run takes $R=2^{o(m)}$ steps regardless of incorrect candidate answers. Hardwire the first R steps on the visited interval plus the initial input, costing $O((R+n+1)^2)$ symbols. Clamp later times to R and return blanks outside that interval. Comparators and a direct multiplexer give circuit encoding length polynomial in $R+n+m$. Thus $L=2^{o(m)}$ as an upper bound at every sufficiently large length. The same follows for both certificates. This proves both directions.

## Why the proof stops

The inequality branch uses divergence of training. Proving divergence independently would already separate the classes. In the equality branch ordinary direct storage charges the actual run and does not give a zero rate. In fact a compressed decision for this pair is trivial for either branch. The ambient explicit width-three SAT problem is NP-complete, while this Horn pair is easy. The hard 3-SAT tag is essential to the converse as proved. No transfer to arbitrary SAT decision circuits, no barrier escape and no novelty priority are claimed.

A useful control is to replace the training speed factor i by 1 while keeping the trained candidate. The equality lower bound survives. The inequality-side upper proof then only gives positive constant exponent overhead. This isolates exactly what the moving clock contributed.

## Provenance

* [U3670 and U3671](../latex/Counterexamples/Counterexamples.tex), Sections 5–9, for the earlier fixed timeout target and its one-way bound.
* [CAS-17](../latex/cas17_paired_diagonal_2026-12-22/CAS17_Paired_Diagonal.tex), finite training and paired layouts. [U3483](../latex/conditional_proof_carrying_fixed_source.tex) for a fixed-source predecessor.
* [CLOCK-DIAG-1](https://github.com/j15marti/pnp/blob/bb49be4eda0e084e6b486ed138598ed0eb595968/research/agents/nonrelativizing/2026-12-01_1806_CLOCK_DIAG_1.md) for charging actual calls.
* The added all-cell tree makes a rooted support recover the cell predicate. The decreasing cap gives a converse for this modified family only. It does not establish a converse for the earlier fixed sources.
