# One witness input per round in the three-lane GCR-SAT-v6.2 template

23 December 2026. U3709. The three-lane coupled-overwrite template accepts an NP-complete restriction with at most one witness bit entering any round. The restriction uses the cyclic arithmetic witnesses of GCR-SAT-v6.2 and its public round rule from Research Note 15. The v6.2 dependency ledger records a verified false NO for a specified polynomial-time first-witness candidate.

## 1. Embed an OW-SAT-4 pair test

Take three lanes and one bit per field. Use the v6.2 update simultaneously at all lanes,

$$S'_i=S_i\oplus u_i\bigl(x_i\oplus S_{i+1}(z_i\oplus S_{i+2}y_i)\bigr),$$

with indices modulo three and arithmetic over $\mathbb F_2$. All $x,z,y$ pins are constants in the reduction. Each round either has all $u$ pins constant or supplies a single $u$ pin from an encoded bit of a single common witness, possibly complemented. The other lanes can be held fixed by setting their queries to zero. Use initial state $(1,0,0)$, obtained from the note's initialization by pinning the base bit to zero and choosing the stated initial offsets. Require terminal parity one.

The first lane carries the Boolean state $s$. The other two lanes are scratch space. To test a pair of witness bits $a,b$ on input $(s,0,0)$, write $a$ to lane 2 using $x=1,u=a$. Then update lane 1 using $y=1,u=b$ to obtain $(s,sab,a)$. Apply the public update $S_0\gets S_0\oplus S_1$, and toggle lane 2 again by $a$. This yields $(s\oplus sab,sab,0)$. Every one of these rounds has at most one witness input.

To clear the scratch, let $L_I$ apply $S_i\gets S_i\oplus S_{i+1}$ simultaneously for $i\in I$. This is a public round with $z_i=1,u_i=1$ on the marked lanes and all other active terms zero. The following four rounds act as indicated:

| Active lanes | State |
|---|---|
| Start | $(p,q,0)$ |
| $\{0,2\}$ | $(p\oplus q,q,p)$ |
| $\{2\}$ | $(p\oplus q,q,q)$ |
| $\{0,1,2\}$ | $(p,0,p)$ |
| $\{2\}$ | $(p,0,0)$ |

Thus the eight-round program sends $(s,0,0)$ to $(s\land\neg(ab),0,0)$. The scratch is reset in the live state, with full historical retention allowed. In particular, a proof that assumes each live round can inspect only its newly supplied bit misses the earlier bit held in a lane.

## 2. NP-completeness with one entering bit

Apply the reduction from [U3708](witness_gcr_overwrite.md#3-two-selectors-per-round-suffice-for-np-completeness), replacing each of its two-selector tests with the eight-round program above. Use the same affine background, including the odd-parity equation on three selectors for each 3-SAT clause. Pair tests enforce at most one selector and reject a selected false literal. Each pair test ends with zero scratch, so the programs compose and final parity equals the original acceptance bit. The free witness-controlled toggle pair from U3708 can be implemented by two $x_0=1$ rounds sharing one witness bit. It gives distinct accepting trajectories without changing the terminal.

The translation uses two initial toggle rounds and 48 rounds per clause. It has polynomial size, and any satisfying witness of the new instance projects to a satisfying assignment of the source formula. Conversely any satisfying source assignment extends by choosing a true literal per clause. Membership in NP is by evaluating the witnessed affine background and explicit round list. The construction embeds into the v6.2 arithmetic grammar by the gate and literal encoding in U3708 §1. This proves NP-completeness already for three lanes, one-bit fields, and one witness-controlled input per round. U3708's polynomial one-control algorithm applies to its two-state transition model. It does not apply to this construction, where an earlier witness bit can survive in scratch until a later round reads another bit.

## 3. Prime roles certify the concrete error

The [checker](check_gcr62_overwrite.py) compiles $x_1\lor x_2\lor x_3$. The first affine-background witness makes all source literals false and selects the third one. The candidate checks the entire trajectory, keeps every round and lane version, and returns NO. An alternative witness sets $x_1$ and the first selector, giving YES for the same formula. Flipping the free control gives a second distinct accepting trajectory.

The logical replay uses an isolated v6.2 registry. Each run allocates situation, operation and step triples, followed by parent/child role pairs in child and slot order. The allocator continues between all three runs. A transition cites the query, the arithmetic witness, and all three producers of the immutable before-state. Each write cites the retired lane producer first and the computed transition second. Each run retains 205 steps and 558 dependencies. The first run binds query prime 43 to the false NO at report prime 4639. The two YES runs bind equal source queries to different witnesses. The checks exhaust all eight inputs to the pair-test program, check projected acceptance on all 128 witness bit vectors of the example, and reject a duplicated child role prime.

Run `python3 research/check_gcr62_overwrite.py --emit /tmp/ow-gcr62.json`, then `python3 research/check_gcr62_overwrite.py --check /tmp/ow-gcr62.json`. The verifier replays the specified candidate and the satisfying witnesses, checking arithmetic values and dependency roles. The Research Note 15 evaluator agreed on all 6,400 individual rounds across the 128 assignments. Its gate-level checker also accepted the three resolved programs at its separately declared unit of work.

## 4. Scope

The witness-controlled lane inputs are part of the problem's verifier. The role primes are external, as specified in GCR-SAT-v6.2 §§8–11. Erasing them leaves the same satisfying witnesses and acceptance bit, while recording them retains each shared producer and every write that consumes it. A valid witness proves a recorded NO wrong. The log does not force a candidate to use the first affine-background witness. Under $P=NP$, compiling the explicit trajectory to SAT and using witness self-reduction yields an exact checked-YES polynomial-time solver for this restriction. Conversely a polynomial-time solver with checked YES and no false NO would decide the NP-complete restriction. No unrestricted lower bound or barrier crossing follows.
