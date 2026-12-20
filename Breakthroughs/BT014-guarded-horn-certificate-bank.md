# BT014 · Single-head guarded Horn certificate bank

**Historical identifier** AFEC-SHG-1

**Scope** Scoped unconditional certificate theorem

**Assistant wording recovered from conversation search** “Most important breakthrough: FLMV Resource Compiler” (2026-12-05 04:17 UTC)

## Statement and proof

An ordinary decoder on a record address outputs a component ID, a guard on b explicit boundary variables, and a private Horn rule using at most v explicit private variables in that component. Private components are disjoint. Fix the promised grammar: across all records of one component, at most one distinct boundary variable may occur negatively in guards. The decoder is independent of the actual boundary assignment.

For a fixed boundary word, one unsatisfiable private component has a forward-chaining derivation of bottom using at most v+1 active records, one per new private atom plus the final contradiction. For each such potential private derivation, negate the conjunction of the selected guards. The resulting blocking clause excludes exactly that sufficient activation pattern. The conjunction of all blockers accepts precisely those boundary words whose active private components all have a model. Each blocker is Horn, since only the shared negatively occurring guard variable can yield a positive literal.

If the projected Horn system is infeasible, forward chaining needs at most b+1 blocker reasons. Store each reason as its original component ID and up to v+1 original record addresses, with private and global derivation ranks. Verify each decoder output, component, head, antecedent rank and guard literal against the appropriate rank rule. Induction on private ranks checks every underlying contradiction, and induction on global ranks checks each forced boundary atom and final infeasibility. The certificate length is polynomial in the explicit widths, with no enumeration of component IDs or blockers. The source separately analyzes conditional FLMV resource envelopes under P=NP. The certificate theorem is unconditional for its grammar and does not supply a deterministic constructor or a source adapter covering arbitrary SAT.

## Sources and proof artifacts

- [Original proof report](https://github.com/j15marti/pnp/blob/0e231284265ea163e289f7f34c97a8602663d05a/research/agents/nonrelativizing/2026-12-05_0408Z_FLMV_SINGLE_HEAD_GUARDED_HORN.md)
- [2026-12-05_0408Z_FLMV_SINGLE_HEAD_GUARDED_HORN_check.js](https://github.com/j15marti/pnp/blob/0e231284265ea163e289f7f34c97a8602663d05a/research/agents/nonrelativizing/2026-12-05_0408Z_FLMV_SINGLE_HEAD_GUARDED_HORN_check.js)
- [Original executed-checker commit](https://github.com/j15marti/pnp/commit/2ca85b0930dbf497aab37d6f01240dff1cd28717)
