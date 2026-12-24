# OTR with logarithmic window length: exact repair population and linear cost

[Finite checks](check_otr_log_repair.py). Unconditional restricted family, no RP separation.

Let n be witness length, k=ceil(log2 n), L=floor(n/8), s=L-k+1, with n large enough that s>=1. Use one binary compatibility table per unordered pair of distinct length-k windows. The dense input has N=binom(n-k+1,2) times 4^k bits. Allowing all smaller lengths down to three as well keeps N=Theta(n^4), by summing the geometric series of window domain sizes. Leave extra tables unrestricted. A local predicate on one window can be placed in a pair table ignoring its other argument. Intersect constraints assigned to the same table.

## From a failed assignment to a selected entry

Make two independent parts, each with L data bits x[0..L-1] and s+1 consecutive control bits p[0..s]. Include the bitwise complement of all these bits as separate positions enforced by pair constraints. Fix the remaining padding to zero. The used length 4(L+s+1) is at most n. Every complement pair is violated initially at the all-zero word. Every solution changes exactly 2(L+s+1) positions and is inclusion-minimal as a repair.

In each part require p[0]=0, p[s]=1 and nondecreasing p. For each possible start i in 0..s-1 impose

* If p[i]=0 and p[i+1]=1 then x[i]=x[i+k-1]=1.
* For every data position t, x[t]=1 implies p[min(s,t+1)]=1 and p[max(0,t-k+1)]=0.

The first implication uses a window covering the control pair and the data window starting at i. The second splits into two binary constraints per position. Other control, padding and complement constraints are unary or binary. Reserve all cross tables between full data windows of different parts exclusively for the following rule. Other constraints can use windows inside their respective strips or windows meeting control, complement or padding positions.

The unique transition 01 selects a start i. The two inequalities permit a one only at i <= t <= i+k-1. Thus the selected word has endpoints one and arbitrary interior, and every other full data window in this strip has at least one endpoint zero. There are B=s times 2^(k-2) possibilities per part, each determining every bit of that part including its complements.

For each pair of full data windows from opposite parts allow all joint values unless both words have endpoints one. For those entries put independent input bits b indexed by the two starts and interiors. Exactly one such entry is evaluated by each locally legal repair. Consequently

$$ M=B^2=s^2 2^{2k-4}=\Theta(n^4)=\Theta(N),\qquad |\mathcal W(G_b)|=|b|_1. $$

The correspondence preserves uniqueness. This is an explicit restriction to OR with search for a marked location. Arbitrary sharing, retention and input access are allowed.

## Randomized bit probes

For a fixed random tape run the clocked solver on the all-zero **table vector** b. If at most q distinct b entries are inspected, every singleton input at an uninspected position follows exactly the same path. The output can be right for at most one of those inputs. Hence average search success on a uniform singleton, also after averaging tapes, is at most (q+1)/M. To succeed with probability at least half on each singleton requires q>=M/2-1. With one-sided decision, zero cannot be accepted and the bound is q/M. Full verification probes must be counted. With w-bit words replace q by w times the number of reads. A scan of M designated bits suffices. Random cyclic order and one final guess achieve (q+1)/M on singleton search for q<M.

## Nonlinear gates for deterministic search

Restrict a common XOR-AND circuit to these M independent bits. It must output a valid n-bit repair on every nonzero b. On zero its output is unconstrained. With t AND gates freeze one operand per gate to its value at zero in topological order. Each operand is affine on the previously restricted space, so a linear subspace H of dimension at least M-t remains. All gates and outputs are affine there. The linear part of the n-output map on H has a kernel J of dimension at least M-t-n.

If dim J>=2, choose independent u,v in J. The three nonzero inputs u,v,u+v give identical outputs. A common valid repair selects an index j with u[j]=v[j]=(u+v)[j]=1, impossible over the binary field. Thus

$$t\ge M-n-1.$$

This argument needs correctness on all nonzero masks. Singleton search alone is easy with free XOR by encoding the index or the entire repair as a linear combination of singleton outputs. Conversely a prefix OR scan and first-one indicators suffice with O(M) AND gates, then free XOR synthesizes every output bit. For general bounded fan-in Boolean circuits, any binary gate uses at most one AND with free affine gates.

## Why amplification stalls

The all-zero witness violates linearly many constraints even before consulting b. A solver can ignore that witness and scan b. Consequently a linear lower bound in N is tight for this family. A common affine subspace for fixed tapes does not follow from per-input randomized correctness. Freezing operands separately for each tape changes the subspace. Even disjoint repetitions with separate input masks still admit a linear scan in total mask length. A useful next step would require interacting selections with no explicit list of global options, and an argument charging computation after the whole input is known.

Checks enumerate local patterns at seven logarithmic sizes, all 65536 masks for a reduced k=3 example, and cyclic singleton search. They test the abstract selection rules, not a full dense table compiler.
