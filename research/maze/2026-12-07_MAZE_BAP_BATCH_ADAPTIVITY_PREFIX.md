# MAZE-BAP-1–3: Batched adaptivity barrier in faithful static width-three mazes
2026-12-07 UTC (December 6 Pacific). Scoped lower bounds; P versus NP OPEN.

## Continuity
Read canonical boolean_letter_linked_maze.tex at required bcc8a872dd351601340649afce474422cb8d6af1 (including revised guarded pathway and coverage sections), multiport_maze_optimal_strategy.tex main; latest accessible repository peer MAZE13-BOK at 6dbae34ac6b567302946cc6487c5f4be803b03c8, STRUCTURE RBS handoff comment 7474264142, RBS, DMC and RDC reports, and searched project moment/nonadaptive work. BOK cites prior SFR suffix disclosure, so do not re-claim that. Prior conversation repeatedly shows hidden acquisition vs explicit computation gap; exact three consecutive role-specific failures not independently established. Pivot to quantitative adaptivity in the *same faithful serial CNF geometry*, not another anonymous routing lock.

## BAP-1 (proved): fixed topology, hidden incidence and a first-mismatch oracle
Let m>=1, target a in {0,1}^m, variables x_1,...,x_m and two global padding variables y,z. Define the unit block U(l) as the four clauses (l OR sigma*y OR tau*z), for all four signed choices sigma,tau. Every clause has three distinct variables; for any y,z exactly one clause is false if l is false, all pass if l is true. SAT maze M_a uses serial blocks U(x_i=a_i) for i=1..m followed by U(x_1=a_1). UNSAT maze U_a uses the identical prefix followed by U(x_1!=a_1). Canonical four-control prefix for all m+2 variables, two merged ports and entrance trap, ordinary bypasses/failure sinks as in manuscript; q=4(m+1), D=4(m+2)+3q+1=16m+21, conventional indexed encoding N=Theta(m log(m+2)). SAT has exactly four satisfying assignments (x=a, arbitrary y,z), UNSAT none. Fixed geometry is the same for all targets; only verification literal labels vary. All suffix guards committed, operation signs inert; no remote feedback, reset and local observations as manuscript. There is no need for automatic section indices. Under x!=a no route can get beyond the first false unit block, by the guarded DAG recurrence. All transcripts under a query x are determined by a's prefix through its first mismatch with x (or full a on a hit) and the chosen route/known padding; M_a and U_a differ only at the final block, inaccessible unless x=a. Even arbitrary adaptive local routing within one trial cannot reveal later a bits. No speculative path enumeration. Greedy take-first-open with known/calibrated assignment prefix observes the first literal in each reached clause, hence at least the first mismatch bit, and can determine the tail mode on a hit. This is an upper bound on the information of all physical trial transcripts, not a claim arbitrary hidden geometry provides LCP feedback. Full explicit input can be solved by inspecting the block signs or two-value guarded DAG recurrence for known x=a, so this family is easy in both universes.

## BAP-2 (proved): sharp batch-round complexity up to constants
Define an r-batch policy (1<=r<=m): at the beginning of each round choose a finite list of complete assignment-prefix trials, possibly using all previous rounds' observations, random coins and unlimited computation. Execute all trials in that list before choosing any next list, though physical routing can be locally adaptive. Every counted trial completes its assignment prefix; a-independent aborted prefix experiments provide no information. Stop between rounds, pad with empty lists. This models limited *adaptivity*, not unrestricted robot; the expected lower bound below charges all launched complete trials and assumes no within-round cancellation of precommitted trials. Allowing within-round choice of next assignment is explicitly outside this restriction. For unrestricted adaptive upper bound simply use m+1 sequential trials or at most 2m trials in m batches.

Upper: partition m bits into r blocks of lengths differing by at most one. At round i enumerate all assignments to the next block extending the currently known target prefix, filling later positions arbitrarily. One trial matches the block, and greedy local traversal reveals at least those bits. Thus Q<=r*2^ceil(m/r); final batch hits a and distinguishes the tail. This deterministic policy needs no free SAT computation.

Lower with two-sided error epsilon<1/2 fixed: grant stronger first-mismatch oracle (exact prefix through first mismatch or complete target and tail mode on a hit); simulate the physical controller's transcript using it, with no loss of generality for lower bounds on complete trial count. On U_a couple random tapes with M_a until first hit. Correctness on both requires Pr_{U_a}(hit)>=delta=1-2epsilon for every a. Draw uniform a on the UNSAT side. Conditional on a history of stronger oracle responses (and independent controller randomness), unobserved target is uniform over a prefix cylinder: each individual reply fixes a prefix, intersections of compatible prefix cylinders are prefix cylinders. Let L_i be number of newly fixed target bits in round i; q_i the number of queries in its batch, measurable before replies, Q=sum q_i. After a hit sum L_i=m. For l>=1, Pr(L_i>=l | history)<=min(1,q_i*2^{-(l-1)}); queries inconsistent with known prefix reveal nothing new, other queries must match at least l-1 fresh bits. Also E[L_i|history]<=2q_i by union bound and summing tails. Therefore E Q>=delta*m/2.

Sharper bound: for q=q_i>=1, a0=ceil(log2(q+1))+1, Pr(L_i>=a0+j|history)<=2^{-j} for j>=1. Split at a0 and bound geometric tail to get E[2^(L_i/2)|history] <=2^(a0/2)*(1+sum_{j>=1}2^(-j/2)) <=7 sqrt(q+1). Empty batches also satisfy bound. Hence Z_i=2^(sum_{j<=i}L_j/2)/(7^i prod_{j<=i}sqrt(q_j+1)) is a nonnegative supermartingale starting at 1. On hit and Q<=B, AM-GM gives Z_r>=2^(m/2)/(7^r(1+B/r)^(r/2)). Markov gives Pr(hit and Q<=B)<=7^r(1+B/r)^(r/2)2^(-m/2). With B=2 E Q/delta, Markov on Q gives Pr(hit and Q<=B)>=delta/2 (if E Q is infinite bound trivial). Rearrangement:
E Q >= (delta*r/2)*[(delta/2)^(2/r)*2^(m/r)/49 - 1].
Together with E Q>=delta*m/2 this is Omega_epsilon(r*2^(m/r)) for 1<=r<=m: when 2^(m/r) exceeds a sufficiently large constant depending only on delta the exponential bound dominates; otherwise r*2^(m/r)=O_epsilon(m). Worst-case expected over U_a is at least uniform average. No favorable exponent, oracle computation restriction, or deterministic tie-break assumption. Deterministic zero-error is a special case. For r=1 deterministic zero-error specifically needs all 2^m target projections; even arbitrary nonadaptive route scripts cannot distinguish an untested M_a/U_a pair. For fixed epsilon, matching order for all r. At least 2(m+2)+1 bifurcations for each completed assignment prefix, at most D per full trial, hence optimal worst-case expected J=Theta_epsilon(m*r*2^(m/r)) within this batch model. No claim about costs for cancellation or additional assignment adaptivity inside a round. In particular r=O(1) exponential, r=o(m/log m) superpolynomial, r=Theta(m/log m) admits polynomial J. Full adaptivity gives O(m^2) J.

## BAP-3 (proved counterexample and resource limits)
The batch restriction alone creates exponential physical lower bounds in faithful width-three canonical mazes with visible local literal labels and identical geometry, even though unrestricted adaptive exploration and explicit input decision are polynomial unconditionally. Therefore fixed schedules/random tie-breaking or nonadaptive polarity-coverage enumeration cannot establish unrestricted P!=NP. Hidden incidence here is only polarity labels. Positive/negative occurrence totals of a variable can differ between the paired tail modes; no moment matching claimed. The construction uses repeated padding supports across clauses, no repeated variable within a clause. Under P=NP, arbitrary fixed polynomial SAT exponent p does not force a constant or sublogarithmic-round policy. Need a theorem making low adaptivity compulsory for the same ordinary solver, which fails for this example.

Resources: all launched trials and resets charged, each real action at least one time tick in total cost, labels/address widths O(log N); physical free corridor and merge operations bounded O(N) per trial, no free external history. Efficient upper can retain current known prefix, best observed prefix, current assignment and block counters O(m) bits plus label dictionary O(m log m) if required; perfect recall available, if literal full log mandatory charge O(J log N) plus free geometry log, not a small-space assertion. A sequential implementation takes O(Q D polylog N) bit operations on suitable indexed encoding, S=O(m log N) with compact sufficient state, CM<=T*S; if complete archival log retained use its actual larger size. The physical lower yields CM>=J only when at least one bit of active state is charged each split. No independent simultaneous-space or stronger CM lower asserted; no parallel free advice or repeated hypothetical charges. Explicit map is ordinary input and bypasses query bound. Conditional Shannon entropy of deterministic transcript given full input is zero. FLMV (time exponent below golden ratio with small simultaneous space) and Diehl/van Melkebeek (fixed ell, c<ell with small space) do not cross for arbitrary p. This argument relativizes to computational oracles with no hidden-source access; no algebrization bypass, ETH/SETH, or circular assumption.

## Executed controls
Python finite check 86,856 clause trace assertions (m<=6, all targets, assignments, y,z; greedy logical serial transcript, not full physical graph simulation) and 28,798 prefix-partition/moment assertions (m<=4, all batches of distinct queries up to 4). Zero failures. Reproduce:
```python
from itertools import product, combinations
from math import sqrt
def words(m): return list(product((0,1), repeat=m))
def lcp(a,b): return next((i for i,(x,y) in enumerate(zip(a,b)) if x!=y),len(a))
def unit_block(a,i):
    return [((i,a), ('y',y), ('z',z)) for y,z in product((0,1),repeat=2)]
def trace(a,x,y,z,mode):
    vals=dict(enumerate(x)); vals.update(y=y,z=z)
    out=[]
    for i,bit in list(enumerate(a))+[(0,a[0]^mode)]:
        for clause in unit_block(bit,i):
            for var,sign in clause:
                ok=vals[var]==sign;out.append((var,sign,ok))
                if ok: break
            else:return tuple(out),False
    return tuple(out),True
checks=0
for m in range(1,7):
    ws=words(m)
    for a,x in product(ws,repeat=2):
        for y,z in product((0,1),repeat=2):
            t0,s0=trace(a,x,y,z,0);t1,s1=trace(a,x,y,z,1)
            assert s0==(a==x) and not s1; checks+=2
            assert (t0==t1)==(a!=x);checks+=1
            if a!=x:
                k=lcp(a,x)+1
                assert all(var in ('y','z') or var<k for var,sign,ok in t0);checks+=1
print(checks)
checks=0
for m in range(1,5):
    ws=words(m)
    for q in range(1,min(4,len(ws))+1):
        for batch in combinations(ws,q):
            cells={}
            for a in ws:
                resp=tuple(lcp(a,b) for b in batch)
                cells.setdefault(resp,[]).append(a)
            moment=0
            for cell in cells.values():
                a=cell[0];L=max(min(m,lcp(a,b)+1) for b in batch)
                assert set(cell)=={b for b in ws if b[:L]==a[:L]};checks+=1
                moment+=len(cell)*2**(L/2)/len(ws)
            assert moment<=7*sqrt(q+1);checks+=1
print(checks)
```

## Literature
Bei, Chen, Zhang, On the Complexity of Trial and Error (STOC 2013), https://eccc.weizmann.ac.il/report/2012/067/ ; violated-index access, not assumed here. Doerr and Winzen, Black-Box Complexity: Breaking the O(n log n) Barrier of LeadingOnes, https://arxiv.org/abs/1210.6465 ; their unknown permutation class differs from our fixed order and batch restriction. Beame and Kornerup, Cumulative Memory Lower Bounds for Randomized and Quantum Computation, https://eccc.weizmann.ac.il/report/2023/005/ ; actual memory accounting, no transfer of sorting lower bound. FLMV https://doi.org/10.1145/1101821.1101822 ; Diehl/van Melkebeek https://doi.org/10.1137/050642228. Primary abstracts checked, no full-paper verification or priority claim.

Open: unrestricted computational lower bound on a polynomially learnable NP-hard class after all source information is charged and accessible. Do not add restrictions on adaptation to manufacture a separation. Independent review pending. No schedules, role or routing changes.
