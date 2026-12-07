# MAZE9-MSV-1–3: merge-slot visibility and a linear-size hidden assignment lock
2026-12-07 UTC. P vs NP OPEN. Scoped analytic results; no claim of literature novelty.

## Dependencies
Read revised boolean_letter_linked_maze.tex at bcc8a872dd351601340649afce474422cb8d6af1 and multiport_maze_optimal_strategy.tex (blob 8375a52c9b2c4710fc001d79ec72e14ee077ee81), HCL hidden counter report, LVF live-label report, latest RDC at fac24d28add9fa88aeac01ca2c5a81f31ca17740. Prior project-chat search confirms earlier n+1 permutation-router width result (RCF) and RBS one-variable lock; no claim that width bound is new. New contribution: a two-state noninjective router with padding and canonical assignment prefix, exact interface distinction, and source-aware escape. Dot retrieval unavailable.

## MSV-1 (proved, anonymous incoming merge slots only)
For m>=1 hidden target a in {0,1}^m, use two entrance ports merging to a chain of 4m+1 locked injection splits (fresh distinct letters, each ordinary bypass continues; never traversable). Next use exactly the revised four-control gadget for each of m variables, all controls initially open, committing P_i,N_i to (x_i,1-x_i), with mandatory bypass failure sinks and disjoint interiors. The common continuation enters verification layer 1 in match-state p=1. The other state p=0 has a structurally incoming but locked injection edge. There are two distinct state interiors per layer i. Each has a P_i test with gated true branch, ordinary bypass to N_i test with gated false branch, whose ordinary bypass is failure. Test doors initially closed, inert after complete prefix. Under fixed x, exactly one successful continuation per layer, carrying b=x_i. Both states have identical local labels/states and local branching options for fixed b, including an intentional bypass to failure if b=1. The ordinary bypass itself asserts no negation; the mandatory N_i gate does.

Route each of the four (p,b) pairs to next state p'=p AND [b=a_i]. At each destination use a complete two-level binary ordinary merge tree with four incoming leaves, indexed by (p,b). A real route uses its own leaf at the corresponding destination; fill each remaining leaf with one locked injection gate edge. Exactly four padding leaves per transition, hence 4m injection edges plus one for initial bad state. Each real route sees exactly two merges; use identical corridor observation types/lengths (tunnels, not intersections). Geometry must not reveal which incoming slot or merge identity is used. No side channels, coordinates or remote feedback. This is a specified anonymous-slot quotient, not a theorem for all possible local geometry interfaces. Every split is gated/ordinary with one incoming; merges binary, private failure sinks; final two states each contain fresh same-letter H gate to a binary success collector and ordinary failure bypass. In SAT M_a good H initially open and bad H closed. In UNSAT U both H closed, with fixed target e.g. zero. All same sizes, labels, visible states except the final open bit. No H crossed earlier. DAG with distinct downstream vertices; no unintended crossover. All vertices structurally accessible ignoring locks. Door count D=(4m+1)+4m+4m+2=12m+3, O(m) vertices/edges, standard indexed adjacency N=Theta(m log(m+2)) bits. True planar layout not claimed; tunnels allowed.

Induction gives p_i=1 iff x_1..x_(i-1)=a_1..a_(i-1). Every partial legal transcript before final H is identical between U and every M_a for same actions, since state interiors and merge observations identical; deliberate early failure/reset also identical. At final H the first difference occurs exactly for x=a. Thus each completed experiment excludes at most one SAT alternative on U. Complete observation cost, excluding final junction itself (add one if charged upon encounter), is c(x)=4m+1+2m+#zeros(x)+m+#zeros(x)=7m+1+2#zeros(x). Any deterministic exact controller on U must test every x, so J>=sum_x c(x)=(8m+1)2^m (plus final charge if used). Enumeration attains this up to final observation convention. J=2^{Omega(N/log N)}; sharper input-scale than quadratic HCL but weaker incoming-slot visibility assumption. Zero-error randomized same pathwise bound a.s.; for per-instance error epsilon<1/2, coupling on U and M_a implies Pr_U(test a)>=1-2epsilon, hence E_U J>=(1-2epsilon)sum c(x). Uniform random permutation gives uniform SAT rank only, no UNSAT improvement. No guessing SAT without evidence for zero-error.

## MSV-2 (proved, visible slots)
The SAME physical padded graph with observable incoming merge slots ordered first by b, then by prior match flag p, leaks p at each transition. For i<m, test a word extending already known matching prefix of length i-1 with x_i=0 and arbitrary suffix. At layer i+1 transition observe prior p, which equals [a_i=0]; hence learn a_i. After m-1 trials test both final-bit completions. For U, the same procedure learns the fixed routing target, both completions fail; for M_a one succeeds. <=m+1 trials, O(m^2) J, O(m) bits for prefix plus counters (label parsing O(log m)), deterministic. No automatic clause indices, remote observations or operation signs. This is an upper bound on this specific promise and leaf-slot convention, not on all slot-visible geometries.

Related structural proposition (prior RCF permutation-width bound with explicit physical hypothesis): in a layered router with disjoint state interiors and fixed action b followed only by a merge tree, if the incoming-slot word is observable and must depend ONLY on layer and b (not previous state), then the transition on reachable states is injective for fixed b. Reverse from common destination using the observed slot word; the unique leaf identifies the predecessor interior. A unique accepting word requires at least i+1 reachable states after i letters: one correct-prefix state, others bad; at step i, applying the mismatching bit to all reachable states is injective and yields only bad states, while the correct word reaches a distinct good state. Thus sum layer widths Omega(m^2) in this restricted slot-opaque-by-design class; HCL/RBS achieves order. If slots are hidden, two-state noninjective compression above refutes any universal such size bound. If slot words may depend on full history, or transitions include other geometry, the proposition does not apply.

## MSV-3 (proved restricted deterministic CM; explicit input bypass)
On U, each completed trial traverses the 4m+1 locked injection prefix before any commitments. At any fixed injection phase, physical state is identical on each visit (all bits/reset state unchanged), hence no complete deterministic controller state can repeat on a terminating run: otherwise full joint state repeats and loops. At least 2^m distinct state codes at each of 4m+1 actual cut families; summed bit lengths >=(m-O(1))2^m by counting short injective codes. Charge entire live state, including control, address metadata, history, clock if accessed, pending I/O; assume serialization length <=O(resident bits)+O(log m). Then CM=Omega(m^2 2^m) bit-steps. No independent transcript entropy assumed; deterministic transcript given full source/policy is fixed. No general randomized CM extension claimed here. Enumeration uses O(m) active bits if perfect recall is available rather than mandatory literal archive; full observation reading can cost O(log m) per junction, total T=O(m log(m+2) 2^m) with unit contracted physical actions, CM=O(m^2 log(m+2)2^m). Physical distance, resets, metadata, preprocessing and output charged separately if nonconstant; actual archive costs more. Lower bounds charge actual cuts only, no virtual recomputation.

Given explicit source, the promise family's routing graph can be read and solved by ordinary DAG reachability after deleting locked injections and locked final gates, treating both guard choices per layer as selectable: each selected bit is realizable by its canonical assignment prefix, and each variable tested only once per route. Or for fixed assignment use R(v)=OR(enabled(e) AND R(w)) in reverse topological order, not enumerate paths. This provides polynomial time/space and CM including source acquisition, addresses and output; no hidden oracle simulation needed. For general explicit NP-complete maze under P=NP and arbitrary fixed SAT exponent p, polynomial encoding length Z=poly(N), T=poly(N)+O(Z^p), S<=poly(N)+S_SAT(Z), CM<=TS. No favorable p, no FLMV crossing shown. Same-interface exponential lower bound is information acquisition and holds in both universes; it does not imply P!=NP. No ETH/SETH. Hidden-source indistinguishability relativizes to any inference oracle not granting source access; no algebrization or nonrelativizing separation.

## Verification
Executed finite arithmetic/transcript controls for m=1..6 over every target and word: 23,250 assertions, zero failures. This checks destination counts/padding, trace invariance for anonymous slots, final flag, visible prior flag, prefix learning. No independent full graph embedding/sensor simulation performed. Code:
```python
from itertools import product
from collections import Counter
for m in range(1,7):
    words=list(product((0,1),repeat=m))
    for a in words:
        for t in a:
            dest={(p,b):int(p and b==t) for p,b in product((0,1),repeat=2)}
            assert sorted(Counter(dest.values()).values())==[1,3]
            assert sum(4-list(dest.values()).count(q) for q in (0,1))==4
        for x in words:
            p=1; hidden=[]; slots=[]
            for b,t in zip(x,a):
                hidden.append(('P',b))
                if not b: hidden.append(('N',1))
                hidden.extend(('merge','merge'))
                slots.append((b,p)); p=int(p and b==t)
            assert p==int(x==a)
            assert all(s[0]==b for s,b in zip(slots,x))
            assert all(s[1]==int(x[:i]==a[:i]) for i,s in enumerate(slots))
            assert tuple(hidden)==tuple(y for b in x for y in ([('P',1),'merge','merge'] if b else [('P',0),('N',1),'merge','merge']))
        prefix=()
        for i in range(m-1):
            x=prefix+(0,)+(0,)*(m-i-1)
            prefix+=(0 if x[:i+1]==a[:i+1] else 1,)
        assert a in (prefix+(0,),prefix+(1,))
```
## Sources checked
Bei, Chen, Zhang, On the Complexity of Trial and Error, https://eccc.weizmann.ac.il/report/2012/067/ (indexed error oracle differs from anonymous maze); Ivanyos et al., https://doi.org/10.1016/j.jcss.2017.07.005 (revealing-oracle transfer depends on interface); Angluin, Queries and Concept Learning, https://doi.org/10.1023/A:1022821128753 (query lower-bound context). RDC supplies earlier CM, deadline and hidden-router references.

Open: unconditional source-aware lower bound for an NP-hard polynomially explorable family, not merely hidden singleton recovery. Repeated acquisition dead end avoided here by resolving interface-size sensitivity; no separation. No changes to shared manuscripts, schedules, roles or issue routing.
