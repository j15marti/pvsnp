# PWC48. Individual completions and exact communication under shared computation

This strengthens the two-sided local abundance test of PWC47. All results concern a structured promise family. No separation of complexity classes follows.

## Theorem

For sufficiently large k choose an odd prime $k^2\le q\le 2k^2$. Put $m=\lceil 2k\log_2 q\rceil$, $a=(q-1)/2$, $N=mq$. A PWC input specifies m lists of size a by incidence bits at public distinct field points. Witnesses are polynomials of degree below k passing all lists.

There exists a family with zero or one witness and $2^{\Omega(m)}$ balanced (within one row) partitions of each input. For every partition and every fixed half on either side, at least $2^{\Omega(m)}$ distinct local witnesses can each be made the unique global witness by varying the other half. A NO completion also exists. Deterministic exact communication is $\Theta(k\log q)$ interactive and $\Theta(m\log q)$ one-way in either direction. One uniform polynomial-time algorithm solves all these cases without knowing the partition.

## Construction

Use $H=2\lfloor2m/5\rfloor$ distinct nonsquare points and $f=m-H$ nonzero square points. Write R and M for nonzero squares and nonsquares. The square points are flexible with unchanged list R. Divide nonsquare points equally into fixed left and right rows with backgrounds R and M respectively.

Choose this division so every possible witness misses more than $2(k-1)$ fixed backgrounds. For independent fair signs, zeros always miss, so the probability of any exception is bounded by

$$q^k 2^{-H}\sum_{i=0}^{2(k-1)}{H\choose i}=2^{-0.3m+o(m)}.$$

Indeed the log of the sum is $O(k\log(m/k))=o(m)$. Balance has probability at least $1/(H+1)$. This proves existence only. One can sample balanced signs with exponentially small failure probability. No efficient certification of the background is assumed.

Let $s=\lfloor k/2\rfloor$. Use families $P=r^2$ and $Q=z r^2$ where r has degree below s and no zeros on the m points. Both degrees are below k. On fixed rows P takes values in R and Q in M. Both pass the flexible rows.

Left chooses a Q and replaces one arbitrary background value per fixed left row by its Q value. Right independently chooses a P and does the symmetric replacement. Retain instances with at most one witness. Split flexible rows arbitrarily as evenly as possible, giving at least $2^f/(f+1)$ splits.

## Exact survival and completion

Any third polynomial agrees with each inserted polynomial at most k minus one times, insufficient to repair all misses. Thus P survives exactly when left deletions avoid P, and Q survives exactly when right deletions avoid Q.

Fix left. Among the $q^s$ choices for r, zero exclusions and left deletions remove at most $(m+H)q^{s-1}$ by a union bound. Squaring identifies at most two polynomials. Each remaining P can be inserted by right while deleting the fixed Q value on one right row. This makes P unique. To obtain NO, instead insert a P hitting a specified left deletion. Prescribe a square root there. At every other point evaluation is uniform under this conditioning by interpolation, so simultaneous nonvanishing remains possible. Kill Q as before. The reverse argument divides values by the nonzero point before taking square roots for Q. Flexible rows impose no further constraint.

## Reverse direction from exact protocols

Fix the inserted Q on left and always kill it on right. This entire rectangle respects the promise. Two different left deletion vectors are distinguishable. At a differing coordinate force P to hit the first deletion. At all other points avoid zeros and the second vector's deletions, possible by the same conditional union bound with failure probability at most $3m/q$. Thus one-way messages require at least $(H/2)\log_2 a$ bits at fixed length. Sending deletions and coefficients suffices. The reverse direction is symmetric.

For interaction, choose $t=s-1$ fixed left rows, one reference deletion per chosen row and fixed deletions elsewhere. For each tuple u of nonreference background values on these t rows, construct a right column inserting a P with values u there and avoiding all fixed left deletions elsewhere. Prescribing t roots leaves uniform evaluation at every remaining point, so the same bound applies.

For each tuple v form the alternating sum of the $2^t$ decision rows choosing v or reference coordinate by coordinate, taking reference minus v. At column u this equals

$$\prod_{i=1}^t (1-{\bf1}[u_i\ne v_i])={\bf1}[u=v].$$

Hence real rank is at least $(a-1)^t$. These sums are a rank argument only. No solver is charged for forming them. Each accepting transcript contributes a rank-one rectangle, giving at least $t\log_2(a-1)$ bits for a protocol with public answer. Exchanging both coefficient vectors and survival flags matches the order. An XOR-AND circuit with g products admits such a protocol with at most $2g+2$ bits by exchanging the left contributions to both affine operands at each product, letting right retain all products and exchanging output contributions. Thus $g=\Omega(k\log q)$ even with arbitrary sharing.

## Resource audit

On a fixed-left, flexible, fixed-right read-once stream, vary left deletions uniformly with Q fixed and use a common right suffix killing Q. After left and after each flexible row, all deletion vectors require distinct states by the distinguishing suffixes above. Including control and halted states gives peak $\Omega(m\log q)$ bits and cumulative $\Omega(fm\log q)$ bit-steps on some run by averaging distinct string lengths. These are actual successive cuts. Arbitrary rereads invalidate this deduction.

For unrestricted access, tabulate square membership by squaring, scan lists, and extract the single minority-character value at each nonsquare point. Recover each inserted polynomial from k such values of its respective type by Newton interpolation and check both directly. Return a passing candidate or NO. This works even for two survivors if only existence is requested. The sign pattern and split need no advice.

With $w=\lceil\log_2 q\rceil$, allow $T=O(N+k^2w+mk)$ word operations including inversion by powering, $O(q+m)$ working words, $O(T)$ word probes and $O(T(q+m))$ cumulative working word-steps. Resident input adds N bits per step. A sequential input copy costs O(N) bits if rereads are unavailable. For a direct circuit use fixed scans, multiplexed selection of k samples per type, schoolbook modular arithmetic and full incidence scans for verification. With public points, $O((N+mk+k^2w)w^3)$ Boolean gates suffice including routing, equality tests and control. No charge is replicated across alternative partitions.

The flexible rows are inert. The result rules out an implication from individual completability, these communication bounds and split count alone to superpolynomial cost. A stronger test would require changing the active constraints across cuts and controlling reuse of nonlinear intermediates even when neither candidate can be read from minority entries.
