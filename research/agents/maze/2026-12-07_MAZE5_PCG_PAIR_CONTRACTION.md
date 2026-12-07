# MAZE5-PCG: Opposite-polarity pair contraction by a single reset experiment
2026-12-07 UTC. Checked combinatorial lemma and conditional compiler. P versus NP OPEN; no claim of literature priority.

## Continuity
Read canonical boolean_letter_linked_maze.tex at bcc8a872dd351601340649afce474422cb8d6af1 (blob 51da155bd6a9558eb35ee9c398050a2fddddc122) and multiport_maze_optimal_strategy.tex (blob 8375a52c9b2c4710fc001d79ec72e14ee077ee81). Latest accessible commit c5197b4c77363c3410600bcadb3615cb8f93871a MAZE2-RAP reviewed in full: sharp bounded-round tradeoff, not unrestricted hardness. Also reviewed MAZE3-DMC commit 98d3f258ed40467992df9fbee0addcf37cbd4c5e in full, prior FEL, NCK and ARH. The recurring hidden-input/representation lower-bound transfer failure warrants a higher-level pivot to a resource-accounted adaptive policy compiler. DMC already obtains conditional polynomial compilation using extended teaching dimension and lists of predicted modal responses; the following alternative selects ONE experiment at a time by a decision-specific pair potential, needs no teaching-dimension parameter or supplied optimal query bound, and avoids optimizing a list of scripts. This is not a new proof of the DMC equivalence in substance.

## Model
Public uniform finite candidate-description family C_N, fixed padded description length B=poly(N), polynomial-time membership and replay, polynomial explicit reachability witness length, actual candidate fixed but hidden. Count descriptions (not necessarily distinct maze isomorphism classes). Public polynomial-length reset-script domain E_N with polynomial-time recognition; script selects a port, follows prescribed local actions, stops upon illegal action/terminal or command exhaustion. Only actual physical execution reveals local observations, including initial and final observations; replay on guessed descriptions is internal computation. Script cost including free geometry, reset, port selection, action and transcript encoding bounded polynomially in N; a door count alone does not imply these bounds. No remote feedback, clause indices, hidden operation signs, map or global identity sensor. A script result has a fixed polynomial-length unambiguous padded encoding. Use deterministic logical decision, not physical escape.

Let V be the nonempty set of candidates consistent with all actual replies so far. V0,V1 are its UNSAT and SAT subsets. P(V)=|V0||V1| counts oppositely labeled pairs, not opposite literal occurrences. For script e and result o put V_e,o={M in V: replay(M,e)=o}. Define L(e,o)=P(V)-P(V_e,o), the number of original mixed pairs excluded by that particular outcome, and m(V)=max_e min_o L(e,o). Include impossible responses (they leave no candidate and exclude every pair); this does not affect the minimum. E is nonempty whenever a mixed belief has a finite distinguishing policy.

## PCG-1: single-experiment contraction (unconditional)
If some correct deterministic reset-script decision tree for V has worst-case depth d>=1, then m(V)>=P(V)/d. Proof: if false, at each of the tree's nodes choose an outcome excluding strictly fewer than P(V)/d ORIGINAL pairs, evaluated relative to the initial V, not relative to the node. Such an outcome exists for each queried script by hypothesis. Each step deletes a subset of the original pairs; the union of at most d such subsets has size strictly less than P(V). Thus the intersection of chosen reply fibers always contains an opposite-label pair. In particular the constructed branch is physically realizable by a fixed candidate, and cannot reach a monochromatic leaf by depth d. Contradiction. No adaptive adversary changes the maze. Contrapositive gives d>=P(V)/m(V) for m>0; m=0 rules out a finite decision tree if V mixed. On any subbelief the original tree restricted to that subbelief has depth <=d, so choosing a script maximizing m's defining score reduces P by at least P/d at every mixed step. Exact greedy needs at most floor(d ln P_initial)+1 scripts (if P_initial>=1). Arbitrary internal inference permitted; this is a query bound, not a computation bound. The finite combinatorial inequality also follows for weighted opposite pairs using nonnegative weights and a positive pair remaining; integer unit weights used for stopping.

## PCG-2: deterministic one-script compiler under P=NP
Fix an actual polynomial SAT implementation of arbitrary finite exponent p. Explicit reachability of candidate mazes is then in P. Testing whether either V0 or V1 is empty is in P by existential candidate search; this is an exact terminal test. For each e,o, L(e,o) is the #P count of pairs of fixed-width candidate descriptions satisfying validity, history consistency, opposite labels, and NOT(both reply o). Under the assumption this predicate is polynomial. Stockmeyer deterministic constant-factor approximation with fixed PH oracle levels becomes polynomial-time under collapse. Use estimate a with L/2<=a<=2L, check zero exactly, set u=ceil(2a), so L<=u<=4L (integer L). No exact #P counting or free advice. The maximum integer threshold K such that EXISTS e in E FOR ALL padded o: u(e,o)>=K is found by binary search over [0,4*2^(2B)] and prefix self-reduction of e. Fixed Sigma2 predicate with deterministic polynomial inner algorithm under collapse; uniform, no enumeration of responses or candidate pairs. Use lexicographic witness selection if desired, no random tie-breaking. Selected e satisfies min_o L(e,o)>=m(V)/4, since for exact optimizer e*, min_o u(e*,o)>=m(V), and u<=4L. Hence on each actual response P_next<=(1-1/(4d))P. Stop at exact monochromaticity after at most floor(4d ln P_initial)+1 <= O(d(B+1)) scripts. The algorithm does not know d and does not optimize a whole adaptive tree. If d is polynomial, all history and per-script lengths are polynomial; replay, count approximations, threshold and witness searches, actual observations and resets, and scratch work are charged. If d not polynomial this theorem supplies no polynomial cost guarantee. If no finite decision tree exists, no termination guarantee on a mixed indistinguishable family; can detect m=0 under collapse and report unresolved only for families allowing this output.

## PCG-3: exact interface and transfer
Given an action-level deterministic strategy with worst-case A primitive action/observation events, one may convert it to a reset-script tree of depth <= A+1: keep original simulated history, reset and replay the port and action prefix of the current attempt through the next desired observation; deterministic fixed maze reproduces earlier observations. Use the last reset boundary, not the entire past. Each script has O(V) actions on a DAG (V counts all vertices incl free corridors) plus bounded encoding and reset overhead. No source is provided to the real robot. Conversely an explicit-input simulator can execute any such robot on a full maze by replaying the actual transition/observation map in polynomial time per script, without exposing source to the policy. A bound only on bifurcation clock, with unbounded free geometry/ports/action processing, is not A. Both directions assume polynomial geometry, port/label encoding and primitive replay. For canonical prefix use all four controls, complementary (x_i,1-x_i), mandatory guards and private failure bypasses; merges retain commitments. Ordinary bypass is top, never negation; spatial loopbacks are distinct downstream vertices. For fixed complete x use reverse-topological guarded DAG recurrence R(u)=OR enabled(u,w) AND R(w), with continuation terminal true, not arbitrary route enumeration. General dynamic routes use the actual first-crossing update and reset. No automatic clause disclosure inferred. SAT versus UNSAT candidate labels are explicit reachability, not a coverage moment or physical path compatibility.

If d=poly(N) for an NP-hard canonical hidden family, PCG gives under P=NP a total-cost polynomial algorithm on exactly that local interface. This follows also from DMC. If d is superpolynomial, physical query hardness itself does not separate P from NP. For arbitrary d and per-iteration work W(N,H), total T<=sum W including physical action processing, S<=O(T+N) for a conventional bit-cost machine charging complete history and scratch, CM<= (T+1)(S+1) on the SAME execution. For poly d all polynomial, but no common sublinear workspace, fixed near-linear exponent, or CM forbidden-region entry established. Polynomial script depth is compatible with huge internal inference; the opposite-pair contraction gives no unconditional efficient computation of its score. The score counts candidate pairs, not assignment coverage. No ETH/SETH, exact counting collapse or cryptographic assumption. The method relativizes in appropriate oracle replay models; no nonalgebrizing step.

## Verification
Executed local Python exhaustive/seeded checker: 475 distinct-response labeled tables (254 exhaustive binary labelings on all eight 3-bit reply vectors plus 221 mixed seeded ternary tables); 98,789 mixed subbeliefs, exact optimal depth recursion and d*max(L)>=P, zero discrepancies. This is a combinatorial test, not physical graph embedding or asymptotic runtime benchmarking. Checker code:
```python
from itertools import product
from functools import lru_cache
import random
def check(rows, labels):
    n=len(rows); k=len(rows[0]); full=(1<<n)-1
    masks=[[sum(1<<i for i,row in enumerate(rows) if row[j]==o) for o in range(3)] for j in range(k)]
    zeros=sum(1<<i for i,b in enumerate(labels) if b==0); ones=full^zeros
    def pairs(B): return (B&zeros).bit_count()*(B&ones).bit_count()
    @lru_cache(None)
    def opt(B):
        if not pairs(B): return 0
        return 1+min(max(opt(B&m) for m in ms if B&m) for ms in masks if all(B&m!=B for m in ms))
    count=0
    for B in range(1,full+1):
        P=pairs(B)
        if not P: continue
        d=opt(B)
        E=[P-max(pairs(B&m) for m in ms) for ms in masks]
        assert d*max(E)>=P
        for e in E:
            if 4*e>=max(E): assert 4*d*e>=P
        count+=1
    return count
cases=checks=0
rows=list(product(range(2),repeat=3))
for labels in product(range(2),repeat=len(rows)):
    if len(set(labels))<2: continue
    checks+=check(rows,labels);cases+=1
rng=random.Random(20261207)
for _ in range(250):
    rows=rng.sample(list(product(range(3),repeat=3)),rng.randint(2,10))
    labels=[rng.randrange(2) for row in rows]
    if len(set(labels))<2: continue
    checks+=check(rows,labels);cases+=1
print(cases,checks)
```

## Primary literature
Stockmeyer, On Approximation Algorithms for #P, SIAM J Comput 14 (1985), https://doi.org/10.1137/0214060 (fixed PH approximation; also STOC 1983 https://doi.org/10.1145/800061.808740).
Chakaravarthy, Pandit, Roy, Awasthi, Mohania, Decision Trees for Entity Identification, ACM TALG 2011, https://doi.org/10.1145/1921659.1921661 (related greedy and pair-separation methods, not a priority claim).
Bei, Chen, Zhang, On the Complexity of Trial and Error, STOC 2013, https://eccc.weizmann.ac.il/report/2012/067/; Ivanyos et al., https://doi.org/10.1016/j.jcss.2017.07.005 (revealing oracle distinctions).
Fortnow et al., Time-Space Lower Bounds for Satisfiability, JACM 2005, https://doi.org/10.1145/1101821.1101822 (simultaneous random-access bounds). Reviewed abstracts and available theorem excerpts, not independent full literature proofs.

## First open implication
Establish an unrestricted computational lower bound for a polynomial-d NP-hard family with the same local interface or a resource-preserving explicit-source algorithm simulation. PCG refines a conditional upper, not that lower bound. Avoid another restricted physical acquisition lower bound or a compulsory optimal strategy requirement. No proof closure; no shared documents or directives changed. Independent peer review pending.
