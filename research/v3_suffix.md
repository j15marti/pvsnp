# Static OTR-345-v3 feedback: suffix elimination and an efficient planted solver

[Original frame and Fourier bound](v3_feedback.md) · [Checks](check_v3_suffix.py). This is a limitation on that specific lower-bound strategy. RP versus NP remains open.

## Split at the final b sites

Use zero-based indices here. For d>b>=2 let m=d-b, r=d mod b. The d recurrence sites satisfy

$$y_i=x_i\oplus y_{i-2}\oplus (u_i\oplus s_{i\bmod b}) y_{i-1},\qquad s_t=y_{m+t},\quad y_{-2}=0,\quad y_{-1}=s_{b-1}.$$

Call a suffix locally feasible if for t=2,...,b-1 it obeys

$$s_t=x_{m+t}\oplus s_{t-2}\oplus(u_{m+t}\oplus s_{(t+r)\bmod b})s_{t-1}.$$

Write C for their count and Z for the full witness count. Each local word gives one required incoming pair at the cut. Start at (s0,s1) and reverse steps m+1,m using the invertible update (p,q) -> (q,x_i XOR p XOR a_i q) with known a_i. Compare that pair to the result of running the m prefix steps from (0,s_{b-1}). This equality is necessary and sufficient. For m=1 it also enforces the fixed initial zero. All other sites in the framed witness are uniquely reconstructed. Thus Z<=C. A trial costs O(d) bit operations in indexed storage.

## Two unconditional worst-case shortcuts

Guess the first two bits and the last b-r bits if r>0. Propagate forward, since the rotated source is either in the guessed tail or already known. Alternatively guess the last two bits and the first r bits. Propagate backwards from t=b-1 to 2, since the rotated source is at or above t or in the guessed head. Always verify. In particular

$$C\le 2^\ell,\qquad \ell=\min(b,2+\min(r,b-r)).$$

This replaces 2^b by 2^ell in enumeration and in the multiplicity factor of the earlier Fourier bound (not its extra-coordinate parameter). When b divides d only four trials are needed. Whenever min(r,b-r)=O(log d), even a superlogarithmic b permits polynomial worst-case search. Fixed-length candidate guesses can be enumerated without duplicate guesses of overlapping positions.

## Count the whole local population without listing it

Let k=ceil(sqrt(b)). Among the k+1 residues i r mod b for i=0,...,k, two coincide or are circular neighbors at distance <=b/(k+1). Their index difference j satisfies 1<=j<=k and circular distance of j r to zero <=k. Place variable s_t at residue j t mod b. With g=gcd(j,b), every occupied residue hosts g variables and occupied positions are spaced g apart. Each interval of length L contains at most L+g variables, with g<=k. Every variable in the constraint centered at t lies within circular distance 2k of its center, by the three offsets -1,-2,r.

Branch on the variables within 4k of the cut at zero. Every constraint crossing the cut has all its variables there (use lifts within 2k of the center). Scan remaining variables in residue order, retaining the last 4k positions and the fixed boundary. Check each constraint at its last variable. The boundary and active interval together contain O(k) variables, even with collisions. For small b one can enumerate all variables. Counts at each state have O(b+1) bits. This yields exact counting, including with arbitrary additional pins, in time

$$2^{O(\sqrt b)}\operatorname{poly}(d).$$

Recover a uniform local word by drawing a uniform integer in [0,C) and unranking with pinned counts. Or enumerate all local words by traversing the prefix tree and skipping zero counts in polynomial overhead per word times the same parameter factor. For b=ceil(log2(d)^2) all this overhead is polynomial. Exact uniform integer generation uses expected fewer than two draws of ceil(log2 C) bits, handling C=1 separately.

## A distributional reversal

Under uniform independent u,x, for every fixed u the b-2 local pins of x are determined for each s, so E[C|u]=4. For each complete y, exactly one x is produced, so E[Z|u]=1. These facts also give a deterministic exact solver on every frame in this family with polynomial expected time under uniform u,x by enumerating all local suffixes.

The original planted law samples independent uniform u,y and computes x. Relative to uniform u,x its probability density is exactly Z. Conditional on the frame the hidden y is uniform among its Z solutions. Sample uniform local suffixes until the two-bit cut test succeeds. On every planted frame the expected number of samples is C/Z. Therefore

$$\mathbb E_{\rm planted}[C/Z]=\mathbb E_{\rm uniform}[C\,1_{Z>0}]\le4.$$

This is a zero-error expected-polynomial algorithm under the planted law. It can return any valid repair. For a strict polynomial clock, run T independent attempts with one bounded draw per attempt, counting rejected integers as failures. Each trial succeeds with probability at least Z/(2C). Average failure is at most 8/T by the expectation bound and Markov; taking T=24 suffices for at least 2/3 average success. No conditioning on satisfiability of an independently sampled uniform frame is claimed. No uniform lower bound on Z/C is proved.

## What survives

The small-gate Fourier bound still holds, since the polynomial algorithm may use many more gates. Small local width alone does not solve the global problem: the prefix product repeatedly reads the same rotated feedback bits, so an arbitrary residue-order scan cannot assume that the two output bits summarize it before their dependencies are resolved. The open task is worst-case consistency of these two cut bits for large rotation distances. Hardness based on average failure under the original planted distribution is excluded for polynomial time in this range. This strategy uses polynomial storage; no superpolynomial restoration follows.

Checks compare brute forward trials, local tests and reverse cuts, the rotation bound and both uniform moments over 101952 parameter/input tuples (3<=d<=7, 2<=b<d). They also check the modular spacing multiplier through b=500. The counting DP matches 100 brute-force pinned counts; four larger planted cases check nonemptiness and a split by the first bit through b=144. No binary parser is tested.