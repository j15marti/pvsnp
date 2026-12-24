# OTR-345-v2 with a fixed decoder and one initial error

An explicit instantiation under the selected-occurrence, fixed-count v2 syntax. No claim about other opcode dictionaries. [Executable checks](check_otr_v2_mode.py) and [earlier cycle](otr_cycle.md). The reduction permits indexed access to the public input S. If the available rule language forbids this access, the result is for an extension.

## Fixed rules

For an n-bit S, W has one bit for each start of each length 3,4,5, initially all available. Use public counts x=y=z=m>=1. Encode S by 2m+4 zeros followed by m fixed-width records, each five indices of width max(1,ceil(log2 m)) plus eight truth bits. Zero-based indices must be below m. Validate the format first. The 56 opcode entries are fixed: reject selected nonzero opcodes. For a zero opcode at each length reject starts outside 0 through 2m-1. This leaves two consecutive starts 2i,2i+1 per coordinate in every layer. Each selected start forbids its mate. Counts force exactly one per pair. Choice of even/odd encodes 0/1. Call the three logical words X,Y,Z. All disabled starts are zero by the rejection rule. All positions remain actual overlapping windows.

For each selected zero opcode require the following additional test, where b is its start parity. Read a logical bit by the selection at its odd start.

* 000 in layer 3 checks Y_i=b.
* 0000 in layer 4 checks Z_i=b.
* 00000 in layer 5 checks F_i(X)=b. Record i is (j,u0,v0,u1,v1,T0,T1). Read h=X_j, then use addresses u_h,v_h and the four-bit function T_h on their two values.

There are no per-instance opcodes. The records are data for a fixed indexed rule. Only three opcodes are productive. After format validation the decoder takes linear many indexed word operations and O(m log m) bit work in the random-access model. Serialization length is Theta(m log(m+1)).

## Exact ambiguity

Always keep count, eligibility and mate tests for present layers. For a restricted view omit cross tests whose source or destination layer is absent. One layer leaves 2^m choices. Any pair leaves 2^m choices, including 35 where X is free and Z=F(X). With all layers and zero, one or two of the cross tests enabled, the counts are 2^(3m), 2^(2m), 2^m respectively. For any two tests each X has exactly one extension. All three require X=Y=Z=F(X). These are solution counts, not concealment of public records.

## A single false selected check with a mandatory large repair

Take an acyclic binary circuit C with u input and g gate coordinates, r=u+g>=1, output o. Add a mode bit a, two check coordinates t,s and r duplicate mode coordinates. Thus m=2r+3. Set F_a=1 in both branches. All other records branch on a, use two addresses of a and constant zero when a=0. For a=1 use the following functions:

* identity on each input coordinate, then the given gates on their original sources,
* F_t=(NOT o) AND (NOT s), F_s=t,
* each duplicate copies a.

Use truth tables that ignore unused arguments. The all-even selection satisfies all counts and exactly one selected rule fails, the layer-5 check at a. Every solution has a=1. In that branch the input fixes every gate uniquely, and t=s with t=(NOT o) AND (NOT s) is impossible at o=0 and uniquely t=s=0 at o=1. Thus solutions correspond bijectively to accepting inputs, including the zero and unique cases. Addresses really change, for example on the check at t. Each solution changes the mode and r duplicates in all three layers, costing at least 6(r+1)=3m-3 literal selection-bit flips from the initial mask. This measures Hamming distance, not mandatory writes in a compressed representation. Omitting duplicates still gives the parsimonious single-error result.

There is also an easy control: use the same construction with the circuit checking equality to a public target via literal tests and an AND tree. One can read the target and fill every gate and duplicate in a single forward pass. Thus large distance alone is compatible with linear word work. On every circuit a guessed input allows a=1, t=s=0 and a shared forward evaluation satisfying every check except possibly t. The single remaining check passes exactly on accepting inputs.

## Randomized consequence

The unrestricted satisfiability question for this decoder is NP-complete even on the one-error layout. A polynomial-time repair routine succeeding with probability at least half on every unique instance here implies RP=NP by [Valiant–Vazirani isolation](https://cs-people.bu.edu/mbun/courses/535_F26/lectures/lec18.pdf), parsimonious compilation, independent repetition and direct verification. No behavior on multiple-witness instances is needed. Conversely RP=NP gives randomized verified search by amplified prefix queries. This is an equivalence, not a lower bound. No nonrelativizing or nonalgebrizing separation is proved.
