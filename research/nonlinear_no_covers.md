# GCR-7 | Nonlinear NO covers across the two-to-three-choice transition

This extends [the affine cover result](ternary_no_flats.md) for the pairwise compatibility template. A region is a common zero set of arbitrarily many degree at most $d$ multilinear polynomials over $\mathbb F_2$ on the input pins. Polynomials may mix all blocks, share terms and cancel freely. A sound NO cover has union exactly the NO set. Write $L$ for its number of regions. No bound on description size is imposed.

**Theorem.** For every fixed integer $d\ge1$, the worst-case logarithmic cover size is at most $O(n\log n)$ for two choices and $\Theta_d(n^2)$ for three choices, where $n$ counts positions. With three choices the lower bound still exceeds $n\log n$ by a diverging factor for $d\le(\log_2 n)/16$. This is a representation lower bound.

Binary implication paths give the first bound as before. Singletons give the ternary upper bound. For the lower bound take $r=4d$, $p=\lfloor n/(r+1)\rfloor\ge2$, $m=p^2$, $N=rm$, $q=2^{-r}$. Use one row chain and r identical synchronized column chains from the affine construction. Each chain selects one P via transitions LL, LP, PR, RR and endpoint exclusions. The PP pin between row i and column j in copy a is $x_{ija}$. Pad unused positions freely. YES means some block of r bits is all ones. Thus NO is

$$
D=(\{0,1\}^r\setminus\{1^r\})^m.
$$

Affine substitution preserves the degree bound. We prove that every region $S\subseteq D$ satisfies

$$
|S|/|D|\le B=2e^{-q^2m/128}+4\,2^{-qm/5}.
$$

**Step 1.** Take $k=\lfloor 7qm/4\rfloor$. Multiply k factors each equal to one plus an independent uniform linear combination of the defining equations. The resulting polynomial P equals one on S. Each point outside S survives with probability $2^{-k}$. Fix a choice with at most $2^{N-k}$ false positives E. Since $-\log_2(1-q)\le q/((1-q)\ln 2)<1.55q$ for $q\le1/16$, we have $|E|/|D|\le 2\cdot 2^{-qm/5}$.

**Step 2.** Degree at most $N/2$ polynomials restrict to rank at least $|S|/2$ on S. Indeed the full evaluation matrix has at least $2^{N-1}$ independent rows indexed by points, by independence of multilinear monomials. Translate that independent set by a uniform XOR shift. Independence survives affine translation and the expected intersection with S is at least $|S|/2$. Imposing vanishing on E loses at most $|E|$ dimensions of restricted values. Multiplying these polynomials by P preserves their values on S and kills everything outside S. Hence at least $|S|/2-|E|$ independent functions supported in D have degree at most $T=N/2+dk$.

**Step 3.** Complement every bit so each block excludes zero. A polynomial supported on this transformed D has only monomials meeting every block. Setting a block to zero kills the function identically, so uniqueness of multilinear representation kills every coefficient avoiding that block. The converse holds too. Thus the dimension through degree T divided by $|D|$ equals the probability that m independent uniform nonempty subsets of an r-set have total size at most T. Their total mean exceeds T by at least

$$
m r q/(2(1-q))-dk\ge mrq/16.
$$

Hoeffding's inequality with ranges at most r gives probability at most $\exp(-mq^2/128)$. Combining the dimension bounds proves the claim.

**Consequences.** Uniform NO mass covered by L sound regions is at most LB. Even after explicitly repairing a set F of points, an uncovered NO remains if $LB+|F|/|D|<1$. Consequently $\log_2 L=\Omega(m2^{-8d})-O(1)$ for a full cover, giving the stated regimes. With b existential binary variables in degree-d equations, fixing them gives at most $2^b$ regions per original region. Hence $b+\log_2 L\ge-\log_2 B$. This charges all guesses jointly, even with shared equations.

**Boundary.** The restricted NO function $\prod_j(1+\prod_a x_{ja})$ costs exactly $N-1$ binary ANDs with XOR and constants free. The displayed product gives the upper bound. For the lower bound its degree is N. With t ANDs the degree is at most t+1, by expanding a single output backwards in reverse topological order, replacing each product gate variable by two affine factors and multilinearizing after each step. Each substitution raises degree by at most one. Thus even the nonlinear cover gap coexists with linear circuit size. A general circuit may introduce a variable per AND and enforce consistency by quadratic equations. No unrestricted superpolynomial bound follows.

Methodological background: [Razborov approximation and Smolensky's Hilbert function method](https://www.cs.toronto.edu/tss/files/papers/Smolensky.pdf). The support calculation and explicit parameters above are proved directly.
