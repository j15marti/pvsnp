# Framed OTR-345-v3: one initial error and a local repair barrier

Uses the framed binary v3 definition (24 December 2026), not the [indexed v2 variant](otr_v2_mode.md). [Executable compiler and checks](check_otr_v3_cube.py). The witness selects one prefix or full field per site. Width families here mean mandatory opcode widths. In ablations keep the sites, remove omitted checks and recompute the three header counts. Verification is simultaneous. Local repair paths are an additional model.

## Compiler

Take a fan-in-two AND/OR/NOT circuit with g input and gate wires, one output o. Add coordinates t,s. Write p=g+2, r the largest power of two at most p, and d=p+r. Use r mode bits indexed by the vertices of a log2(r)-dimensional cube. Assign the p nonmode coordinates cyclically to modes, so every mode controls at least one equation. There are three d-bit words X,Y,Z. Give each bit a complementary site. There are m=6d sites. Every width independently enforces all complementary pairs, using 011 (unequal), 0011 (NOT), 01100 (direct NOT of first operand), respectively. Set counts (3d+h3,3d+h4,h5).

* Width 3 enforces X=Y and equality between the X modes along every cube edge by 010.
* Width 4 enforces Y=Z by 0010.
* Width 5 enforces Z=F(X). The root mode output is constant one (01111), other mode outputs are copies (00011). Nonmode equations use 1 followed by the four truth bits in order 00,01,10,11. Both selectors are the assigned X mode. In the active branch, input wires copy themselves, gates use the specified sources and operations, t=NOR(o,s), s=t. In the inactive branch feed the controlling mode itself to both operands for copy, AND and OR, and its complementary site to both for NOT and NOR. Each inactive output is zero on consistent rails.

There are O(p log p) checks and O(p log^2 p) encoded bits. Unused addresses are 1. The common initial witness has zero primary rails and one complementary rails. Only the width-5 root check fails.

## Exact counts and hardness

Any two widths leave every X satisfying the retained cube equalities free. Widths 3+4 set Y=Z=X. Widths 3+5 set Y=X, Z=F(X). Widths 4+5 set Y=Z=F(X). Therefore the three counts in that order are 2^(p+1), 2^(p+1), 2^d. Singles 3,4,5 have counts 2^(d+p+1), 2^(2d), 2^(2d). Each pair thus leaves at least 2^Omega(N/log^2 N) witnesses for encoded size N.

All three force the root and then every mode to one. The fixed-point condition evaluates the circuit and forces t=s and t=NOR(o,s). Output zero makes this impossible, output one gives t=s=0 uniquely. Thus the number of repairs equals the number of accepting primary input assignments. The single-error subclass is NP-complete and preserves uniqueness. Valiant–Vazirani isolation followed by compilation and verification gives the same RP equivalence as [the cycle construction](otr_cycle.md).

## Simultaneous violations along local paths

Every solution is at distance at least 6r site bits from the initial witness. More strongly, let a path to any solution change at most b X-mode bits per transition, with other sites unrestricted, even allowing transient invalid weights and inconsistent complements. For b<=r choose the closer of the two states bracketing r/2 ones on X modes. Its count u differs from r/2 by at most b/2. At least

    2u(r-u)/r >= r/2 - b^2/(2r)

mandatory width-3 checks fail simultaneously. Indeed route each ordered cube pair by flipping differing coordinates in a fixed order. Each undirected edge carries r ordered paths (at its coordinate the earlier source bits and later destination bits are free, with two directions). The 2u(r-u) ordered pairs of opposite mode values must cross at least one unequal edge. In particular b<=r/2 forces at least 3r/8 failed checks. This holds for every path and every random tape that reaches a solution. A solver forced to keep fewer failures and respect the step bound has zero success.

## Unrestricted escape

For any guessed primary input, set all modes to one, evaluate the circuit once in topological order, set t=s=0, copy all three words and write complements. At most the t check fails, exactly when the guess rejects. Thus a global update bypasses the barrier. Even sequential writing into a fresh buffer need never expose an intermediate state to verification. A circuit checking equality to a public target gives unique, easy examples with the same barrier. Moreover on YES instances an omniscient path need change only the r X modes together with the other free sites in one transition. No assumption of per-step auditing belongs to v3. The local barrier neither forces a time lower bound nor a random-tape deficit for unrestricted solvers.
