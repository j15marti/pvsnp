# LowerBounds

[Search the plain-text registry](LowerBounds.txt) for **1,691 entries**. Choose a class to browse its linked proof documents.

The first two digits after `LB` identify the main model or restriction. The last four identify the entry within that class. For example, [LB040001](04/LB040001.md) is filed under tapes and streaming.

| Code | Model or restriction | Entries |
|:--|:--|--:|
| [00](00/) | [Unrestricted Boolean circuits on total functions](00/README.md) | 17 |
| [01](01/) | [Boolean circuits under promises or minimum-size conditions](01/README.md) | 33 |
| [02](02/) | [XOR/AND circuits, nonlinear gates and gate substitutions](02/README.md) | 53 |
| [03](03/) | [Restricted gate bases, structure, depth and formulas](03/README.md) | 65 |
| [04](04/) | [Tapes, streaming, time, space, state and movement](04/README.md) | 172 |
| [05](05/) | [Branching programs, decision trees and automata](05/README.md) | 21 |
| [06](06/) | [Probes, query access, observation and anti-checkers](06/README.md) | 207 |
| [07](07/) | [Communication, storage, advice, coding and interfaces](07/README.md) | 159 |
| [08](08/) | [Tensor, decomposition, representation rank and width](08/README.md) | 141 |
| [09](09/) | [Affine, algebraic, polynomial, field and degree constraints](09/README.md) | 230 |
| [10](10/) | [Proofs, witnesses, certificates and verification](10/README.md) | 182 |
| [11](11/) | [Clocks, simulation and diagonal constructions](11/README.md) | 164 |
| [12](12/) | [Mazes, games, navigation and puzzle rules](12/README.md) | 19 |
| [13](13/) | [Combinatorial covers, partitions and counting constraints](13/README.md) | 140 |
| [14](14/) | [Reductions, transformations, explicit output and compilation](14/README.md) | 64 |
| [15](15/) | [Other specified models and structural restrictions](15/README.md) | 24 |

## Scope and sources

The initial review covered [U0001 through U3388](https://github.com/j15marti/pvsnp/blob/e00571f8a670aa924483e9db7ff3069938a83c8e/unconditional.txt), the earlier October reports in [j15marti/pnp](https://github.com/j15marti/pnp/tree/1e0c15a2c4c360dfa27c2c3e66a19bfe46e0486d/research/review/reports/lower_bound), and the December 17 notes on affine checkpoints and chronological rank. The U index also contains algorithms, equivalences and experiments. Those alone do not qualify.

An entry may give a necessary inequality, a matching minimum, or a proof that a particular resource budget cannot suffice. Closely related bounds in one argument may share an ID. Different formulations can overlap. Counts measure records, not independent discoveries or claims of priority.

**Class 00** allows unrestricted circuits for the specified total function in the stated bounded fan-in gate model. Some functions are chosen by counting. The class neither guarantees an efficient description nor asserts a superpolynomial lower bound for an NP language. Each other class identifies a primary restriction. Keep every additional hypothesis in the proof when reusing a result.

The documents reproduce original proof arguments with definitions and relevant context, or give direct mathematical reconstructions. LaTeX manuscripts appear as source text. Archival reports may include separate conditional statements. Only the scoped result at the top is registered. This review does not provide formal verification or settle P versus NP.

Known corrections apply. U1273 requires h ≥ 3. U0708 concerns full trace outputs. The old general time-space product audit is excluded from U1407 and U1461. The U3312 entry is limited to its matching result.

## Adding bounds

Use the next unused four-digit serial in the appropriate class. Keep published IDs stable. Add the proof, its one-line index entry and its class link together. Cite the original source and any U identifier. Record the model, quantifiers, charged resource and any endpoint exceptions in the proof. Preserve corrections or withdrawals at their existing IDs.
