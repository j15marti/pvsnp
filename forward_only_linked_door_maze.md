# Forward-Only Timed Linked-Door Mazes
Research note, December 6, 2026

## Abstract
We define a planar, subcubic directed maze whose doors change state immediately when traversed. We prove that reachability with an explicitly supplied maze is NP-complete, even with bounded physical treewidth. Separately, we analyze a timed player with no foreknowledge, no backward movement, and arbitrary restarts. The online decision objective is to establish SAT or UNSAT, not merely to find an exit. Exponential bounds in the hidden-information model are distinguished from unrestricted computational lower bounds.

## 1. Explicit decision language
An instance consists of a finite directed acyclic graph G=(V,E), start s, exit t, door edges D subset E, initial open bits b, and explicit disjoint opening and closing lists O(d), C(d) for each door d. Require total incident degree at most three. Ordinary edges are always traversable. A door is traversable only when open; traversal closes it and simultaneously sets the bits in O(d) to one and C(d) to zero. Exclude d from O(d). No other changes occur. A player moves only along directed edges. A restart restores the initial state and position. The language FTLDM contains precisely the explicitly encoded instances admitting a legal s-to-t route. Restarts do not change membership because a successful final attempt starts from the initial state.

## 2. NP-completeness theorem
**Theorem.** FTLDM is NP-complete even when G is planar, subcubic, has constant treewidth, and all opening links point forward.

**Membership.** A successful route in a DAG has at most |V|-1 edges. A verifier stores the door bits, checks adjacency and availability, and applies the explicit update lists. Each door is encountered at most once, so the total work is polynomial in the input length. The route is a polynomial-size certificate.

**Hardness.** Reduce 3-SAT with n variables and q clauses. Construct a serial chain of n variable gadgets followed by q clause gadgets. Connect distinct gadget terminals by ordinary directed edges.

Variable gadget i: an entry splitter a_i and exit merger b_i, with two internally disjoint directed paths a_i -> u_i^T -> b_i and a_i -> u_i^F -> b_i. Put initially open doors T_i and F_i on the first edges of the respective paths. Traversing either may close the other (this is optional since movement is forward). Choosing T_i means x_i=1; choosing F_i means x_i=0.

Clause gadget j: use distinct vertices a,b,c,d,u1,u2,u3. Ordinary edges a->b and c->d; three routes a->u1->d, b->u2->c, b->u3->c. Put initially closed literal doors D_j1,D_j2,D_j3 on a->u1,b->u2,b->u3 respectively. The entry is a and exit d. All other edges are ordinary. Every entry-to-exit route crosses exactly one literal door. Each terminal has at most two internal incident edges, leaving room for a serial connector. All vertices have total degree at most three. This is a planar DAG.

For every occurrence of literal x_i in clause j at position k, put D_jk in O(T_i); for every occurrence of negated x_i, put D_jk in O(F_i). Clause doors have empty update lists. All other lists are empty except optional mutual closure of variable doors. There are 2n+3q doors, O(n+q) vertices, edges and link entries. Binary identifiers require O((n+q) log(n+q)) bits in a standard explicit encoding.

**Completeness.** Given a satisfying assignment, traverse its selected variable branches. Each clause has at least one true literal, hence an open literal door. Traverse one such door per clause and reach t.

**Soundness.** Every successful route passes each variable gadget exactly once, selecting a consistent assignment, then passes each clause gadget through an open literal door. Such a door can only have been opened by a selected variable branch making that literal true. Therefore all clauses are satisfied.

The construction is polynomial and preserves satisfiability in both directions. Its physical graph is a chain of constant-size planar gadgets joined by bridges, hence has constant treewidth. QED.

The complement, explicit maze nonreachability, is coNP-complete. This theorem does not establish NP-completeness of the hidden-information interaction problem, which is a different computational model.

## 3. Timed online decision model
A player has no initial map or linkage information, observes local outgoing corridors and door states, moves forward only, and may reset at any time. Memory survives resets. Each player uses an independent copy of the maze. The clock accumulates movement, observation, computation and reset costs. A correct SAT declaration requires a successful route; a correct UNSAT declaration requires a sound exclusion of all possible successful routes given the known family and observations. An arbitrary unknown family without a known finite bound need not admit a terminating UNSAT procedure.

## 4. Compact blind hard family
For each hidden string h in {0,1}^n construct n serial variable diamonds as above. After these, place a single terminal door g initially open. Each branch disagreeing with h_i closes g; agreeing branches leave it unchanged. No branch opens g. The UNSAT counterpart instead initializes g closed and otherwise has the same rules. All updates are immediate. Assume the player cannot observe remote door states or update lists, and g is first visible only after all n choices. Both branches at every diamond are initially open. The player sees the same local observations for all prefixes and sees g open exactly for the matching string in the SAT maze. In the UNSAT maze g is always closed. The physical size and number of links are O(n). This family requires no delayed update mechanism. The hidden linkage lists must not be disclosed; if disclosed, h and the initial state of g can be read directly in linear record time.

## 5. Exact query bounds
Let N=2^n. A complete attempt tests one string; early resets provide no extra information in this family. On the UNSAT instance, any untested string h is consistent with a SAT instance giving identical observations so far. Consequently every zero-error algorithm must test all N strings before declaring UNSAT. Deterministic worst-case SAT search also requires N attempts. A uniform random permutation of strings achieves the minimax expected SAT search cost (N+1)/2: for any deterministic ordering the mean rank of uniformly hidden h is (N+1)/2, and averaging over randomized orderings preserves this lower bound. A uniform permutation attains it for every h. No repeated attempts are needed.

For exactly one successful path, P(K=k | SAT)=1/N for k=1,...,N. On UNSAT, P(K=N)=1. For SAT prior p, the mixture has P(K=k)=p/N for k<N and P(K=N)=1-p+p/N. E[K]=N(1-p/2)+p/2. For p=1/2, E[K]=3N/4+1/4. For m uniformly located successful strings, E[K]=(N+1)/(m+1) and P(K>k)=binom(N-k,m)/binom(N,m).

With n charged choice traversals per attempt, traversal cost tau, and restart cost r, the expected clock cost is at least n*tau*E[K]+r*(E[K]-1), excluding final door traversal and other computation. UNSAT requires n*N choice traversals. These are physical/query bounds, not RAM time lower bounds for explicit input. With p_parallel coordinated players and synchronized rounds, worst-case rounds are ceil(N/p_parallel); aggregate provisioned player time is at least n*N in unit choice costs.

## 6. Small test cases
| n | Candidate strings | Mean unique SAT attempts | UNSAT attempts | Mean 50/50 mixture |
|---:|---:|---:|---:|---:|
| 1 | 2 | 1.5 | 2 | 1.75 |
| 2 | 4 | 2.5 | 4 | 3.25 |
| 3 | 8 | 4.5 | 8 | 6.25 |
| 4 | 16 | 8.5 | 16 | 12.25 |
| 8 | 256 | 128.5 | 256 | 192.25 |
| 12 | 4096 | 2048.5 | 4096 | 3072.25 |

These values are analytical, not simulation measurements.

## 7. Research implications and limitations
For general mazes, a dead prefix of length d can exclude up to 2^(n-d) strings, and observed linkages may permit symbolic pruning. The compact blind family deliberately prevents such observations. Its exponential bound holds regardless of P versus NP. Explicit disclosure removes its hardness, even though the full explicit maze language is NP-complete. No contradiction with polynomial hierarchy collapse, no unrestricted superpolynomial lower bound, and no general cumulative-memory lower bound follows. Future work should measure the transition from hidden to partially disclosed to fully disclosed linkages, charging information acquisition separately from computation and movement.

## References
1. Cook, S. A. (1971). The complexity of theorem-proving procedures. Proceedings of the Third Annual ACM Symposium on Theory of Computing, 151–158.
2. Karp, R. M. (1972). Reducibility among combinatorial problems. In Complexity of Computer Computations, 85–103.
