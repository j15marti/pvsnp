# B2: Noisy affine-coset admission (NACA-1)
2026-12-12 08:28:47 UTC, iteration identifier. Scoped unconditional composition, not P versus NP closure. No priority claim for finite Fourier inversion, linear codes, or smooth boosting.

## 1. Intake and fixed source

Read AGENTS.md, fetched current README, targeted unconditional.txt entries and tail through U1702, fetched Williams transfer TeX (U0539–40), retrieved all four requested Library manuscripts by exact title and read full-file windows with targeted model/quantifier/Levin sections inspected. Read original U1674, U1688, U1672, U1658, U1603, latest B1 U1702 and B3 MICJ commit 07f7053f, and pnp U1150. Targeted inspection, not full recertification of the registry. See source links below.

Keep g=log*_2 m, s=m^g, r=2 ceil(log2(s+2)), M=2^r=Theta(s^2), f=f_m exactly the shortest then lexicographically first eligible AND/OR/NOT fan-in-two ordinary circuit function, with free constants/projections and unrestricted fanout. Counting gives log number of <=s-gate circuits O(s log s)=o(M); first single-table-bit threshold crossing costs <=2r+3 additional gates. Thus s<CC(f)<=s+2r+3 for large m. Explicit unary-s canonical prefix construction takes poly(s) including query bits and gate descriptions. No substitution of a different hard table, free source, or cheap semantic decoder assumed.

## 2. Noisy affine-coset likelihood theorem (unconditional)

Let X=(x_1,...,x_D) be an ordered tuple of active r-bit coordinates, y=f(X). Fix ONE deterministic clocked decoder U, optionally with ONE fixed PH oracle B. Inputs: physical descriptor theta, X, a b-bit nonlinear mode a, unary caps including h,D,b,L. On each mode it returns an explicit q-by-D full-row-rank binary matrix H (0<=q<=D), q-bit c, explicit q-by-j matrix G (j<=h), and dyadic probabilities p_i=k_i/2^L with 0<=k_i<=2^L, one for each syndrome row. All matrix entries, delimiters, rank checks, actual queries, mode selection, timeout and failed work charged. Invalid output maps to uniform D-bit law, e.g. q=0. No true labels except explicitly charged theta. Independent latent seed Z uniform in F2^j, E_i independent Bernoulli(p_i); conditional on E,Z, sample Y uniformly over solutions of H Y=c+GZ+E. Full row rank ensures nonempty solution set of size 2^(D-q). This law P_a is sampled with explicit independent random bits, Gaussian elimination and free-variable bits; pad random seed widths up to common j-cap and D*L+D bits so all modes have identical seed counts. Let P_X be the equal mixture of P_a over all 2^b modes.

For an integer u>=1 use q_X=(1-1/(4u))*Uniform + P_X/(4u). Tags in [0,4u) with equal seed counts implement the mixture, excluding invalid binary tags. Choose K>=64, K<=M, D<=K/4 and D(D-1)<=K/2; K0=ceil(K/2). Suppose EVERY K0-point subset has >=1/u fraction of its ordered DISTINCT D-tuples with some mode a satisfying
  2^q * Pr[GZ+E=H f(X)+c] >= 32u*2^b.              (NC)
Here the probability is over actual latent/noise bits, not over claimed witnesses. A simple sufficient test is that for some z, e=H f(X)+c+Gz satisfies
  2^(q-rank G) * product_i p_i^(e_i)*(1-p_i)^(1-e_i) >=32u*2^b,
with 0^0 interpreted as 1. This follows from uniformity on im G. It does not require producing that z, or complete classification of all charts. If p_i=p and e has weight t, the left-side log is q-rank G+t log2 p+(q-t) log2(1-p). At p=t/q (when dyadic, or use paid dyadic approximation) the expression is q-rank G-q H_2(t/q). For exact noise zero it is q-rank G, irrespective of the number of latent seed bits. The NC condition itself is about the fixed actual source f.

**Conclusion:** one fixed A in PH and a nonuniform A-oracle circuit with <K errors exist, of complete charge poly(m+|theta|+r+D+b+h+L+u). Degree fixed by U,B, not by m, parameters, or q. No dependence on M or K in the predictor. If B absent, the ordinary exact-count route in section 3 can remove A entirely under its additional budget.

Proof: P_a(y)=2^(-(D-q))*Pr[GZ+E=Hy+c]. Thus R=2^D q_X(y)>=1-1/(4u) always and >=8 on (NC). U1672's size-biased Bernoulli lifting applied to the nonnegative success indicator gives success probability >=1/(2u) for each distribution mu capped pointwise by 1/K (the forced-inclusion set conditional on a distinct tuple has mean >=K, variance <=K, and distinct event has probability >=3/4). Consequently E log2 R>=3/(2u)+log2(1-1/(4u))>=1/(2u); use ln(1-z)>=-2z, ln 2>1/2. For the true conditional prefix probabilities, the product equals q_X(f(X)), so averaging over X and slot i yields E log2 p_true>=-1+1/(2uD); Jensen gives mean conditional prediction success >=1/2+1/(8uD).

All seed-set membership tests (output extends explicit supplied prefix) are in fixed P^B with polynomial charged bit clock. U1658/U1674's Cartesian-power approximate counting via NP^(P^B) affine-hash hit queries, on actual seed sets, with unary precision j0=2uD and explicit matrices, yields a fixed PH next-bit predictor with expected loss <=1/(16j0); conservative weak advantage epsilon=1/(16uD). No exact #P query is assumed. Every context includes other coordinates, actual true preceding labels, slot, hash matrices and threshold coins; all are charged and independent of fresh slot x. The U1672 finite smooth minimax argument selects a mixture of contexts with >=1/2+epsilon success on every 1/K-smooth distribution. Fewer than K points have individual success <1/2+epsilon/2 (otherwise use uniform law on K such points). A majority of O((r+1)/epsilon^2) independently selected contexts is correct on every other point with positive probability by Hoeffding/union bound. Hardwire one such majority; this is nonuniform existence, not uniform context acquisition. All ports/wires, mode and sampler computations, failed checks and oracle queries are counted in the stated polynomial charge. One fixed A suffices; all precision and time caps actual unary, no changing hierarchy level. Same-run branch time polynomial in physical query, work space at most time+input length, work CM bounded by their product; no deterministic Williams transfer. QED.

## 3. Exact rank-dual prefix marginalization (unconditional)

Unlike U1688's point-centered Hamming balls, use noise on affine syndromes. No enumeration of the latent seeds, full solution set, or all noisy syndromes is necessary in the following direct ordinary route.

Fix mode, prefix length k, prefix value v. Write H=(H_P,H_R) for prefix and suffix columns, C=im(H_R), W=C+im G, d=c+H_P v, a=dim W. For each fixed E and Z there are 2^(D-k-dim C) suffix completions if the syndrome is attainable and zero otherwise. The uniform GZ cosets in the quotient by C give a factor 2^(dim C-a) if E lies in d+W. Hence
  P_mode(Y_prefix=v) = 2^(q-k-a) Pr[E in d+W].        (1)
This holds even with redundant columns of G, arbitrary latent rank, and k=0,D. Orthogonality of characters gives the equivalent formula
  P_mode(Y_prefix=v)=2^(-k) sum_{w in W^perp} (-1)^(w dot d) product_{i:w_i=1}(1-2p_i).    (2)
Indeed the indicator of an affine coset d+W is 2^(-(q-a)) sum_{w in W^perp} (-1)^(w dot(E+d)); independence of E yields the product. All arithmetic is exact dyadic with O(D*L+D) bits before adding up to 2^D terms; signed intermediate sums have O(D*L+2D) bits. The denominator can be normalized by powers of 2. No floating-point evaluation is needed.

More generally supply a row partition for each mode (one common partition suffices for all prefixes). For each prefix check whether W is the direct product of its coordinate-block projections W_j: it is always contained in their product, and equality is equivalent to dim W=sum_j dim W_j. All bases, projections, and dimensions computed by actual elimination. If it factors, Pr[E in d+W]=product_j Pr[E_j in d_j+W_j] by independent noise. For block dimension q_j and projected rank a_j, evaluate the coset probability by the cheaper of primal enumeration of 2^a_j terms (individual independent-noise masses) and dual enumeration of 2^(q_j-a_j) terms via (2)'s character identity before multiplying factors. Therefore if each block has min(a_j,q_j-a_j)<=tau on every prefix and every mode, exact conditional probabilities of the mixture can be computed in poly(m+|theta|+r+D+b+h+L+u+2^b+2^tau) ordinary bit time. Enumeration of at most 2^b nonlinear modes is charged; no factor 2^j for latent seeds. Blocks may have large rank and large number of rows. The rank/product check is indispensable; can enforce it and the tau cap on all D+1 prefixes after decoder output and replace ineligible modes by uniform law, then NC must hold for this capped decoder. Thus worst-case cost includes failed/invalid modes, not merely a successful mode. The uniform fallback and tags are counted analytically. Prefix probabilities are dyadic times 1/(4u); exact ratios are computed by binary integer cross multiplication with a uniform power-of-two threshold of O(log(uD)) bits, rounding loss at most 1/(64uD). Same weak-context/minimax proof yields an ordinary circuit with the corresponding polynomial charge, without approximate counting. No uniform acquisition of contexts or error set is bounded.

Example: q=D/2 checks of pair equality, one row per pair, arbitrary independent dyadic row noise. Each singleton row block has min(rank,corank)=0 for every prefix, so evaluation is polynomial even when q grows and the number of affine label patterns is exponential. At zero noise, the equality-pair chart contains all pair-constant words; for any center every coordinate is uniform under that chart, so its mean distance is D/2 and a single Hamming ball containing the entire chart must have radius >=D/2. This is a strict advantage over one enclosing-ball representation, not a comparison against all U1688 possible code families. A rank-only noisy estimate is false: in q=2 with p=1/4 and d=0, span(10) has coset noise mass 3/4, span(11) has 5/8, though both rank one. For the diagonal span, both singleton projections are full; treating them independently without rank verification gives mass 1, which is wrong.

Quantitative NC example: D=128, q=64, rank G=16, t=4, p=1/16. Sufficient log likelihood =48-16+60 log2(15/16)=26.4134357365. For u=1, b=21 fits the b+5 threshold. This is an illustrative chart budget, not a proved chart for f_m.

## 4. Marked contradiction and restricted exclusion

MARKED CONTRADICTION: Assume P=NP. Fix U,B and the actual single A and its constant ordinary circuit simulation exponent p before the length sequence. Take K=floor(s/4). If D+b+h+L+u+|theta|=s^o(1) on infinitely many common original m, and NC holds, the predictor has full charge s^o(1) including each oracle arity and all wiring. Substitution yields ordinary gates s^o(1). U1603's three-block sparse patch corrects e<K errors with <=3e+O(r+2^ceil(r/3)) gates, so CC(f_m)<=3s/4+o(s)<s, contradiction. END MARKED CONTRADICTION.

If B absent and additionally 2^b+2^tau=s^o(1), the exact marginal route already contradicts CC(f_m)>s unconditionally. Thus at every sufficiently large eligible length, some K0-subset fails NC for every fixed such ordinary decoder and fixed common parameter choices. This is a scoped exclusion of the density promise, not a lower bound on unrestricted SAT. In the interesting PH regime the nonlinear mode count or rank-dual cost may be large, or the decoder may actually query a fixed PH language. No proof NC follows from collapse. Nonuniform patch gates use genuine error addresses; their explicit description can exceed subpower, which is permitted for this ordinary gate-count contradiction only.

## 5. Attempted source acquisition and red team

U1702 can authenticate individual parity relations via its fixed PH verifier when actual compact charts and local proof accessors exist. If one common source-bound mode could emit enough such independent rows on every large subset, exact noise or positive noisy likelihood would supply NC. But a guessed matrix H alone says nothing about the actual canonical label word. One must pay for a fixed decoder that produces the rows and c (or explicitly include the choice in the b-bit budget); an arbitrary row/witness list cannot be treated as a free source. U1702's parity certificate charts are for indexed incidence, not automatically a chart of canonical output words. The latest B3 MICJ replaces per-gate values by indexed miter refutations but still requires compact actual proof existence, and does not bound the likelihood of a sampled chart.

Attempted naive affine abstraction of canonical gate-list evaluation: allow all nonlinear gate outputs as unconstrained unknowns. This can put all D output bits into the affine image independently, giving q-rank G=0 at zero noise; it does not force a single nontrivial relation on y. Evaluating the full selected circuit to fix those gates already costs at least s records in that explicit interface. This is not a lower bound for alternative decoders. Correlated syndrome noise invalidates factorization unless its exact law is included; independent row noise here is a definition. Large true-containing affine sets without a positive likelihood margin do not suffice; setting p_i=1/2 makes uniform syndrome and no gain. Uniform-coordinate-only success is inadequate (U1674/U1688). Exact seed multiplicity matters, never count proof witnesses as probability mass. A long expanded history may have short Kt because it charges logarithmic time, but the actual h and each query width here remain charged. No unproved universal easy witness theorem used.

## 6. Literature and barrier audit

Allender et al., Power from Random Strings, Definition 10 and Theorem 11 (PDF pages 9–10, checked): KT uses indexed access and actual time rather than logarithmic time; polynomial relationship to circuit size in their stated oracle/access model. We charge physical conditioning and query widths separately, not a free hard table. https://people.cs.rutgers.edu/~allender/papers/KT.pdf
Murray–Williams, Easy Witness Lemma NP/NQP, primary manuscript abstract: NP version assumes a single class-wide fixed circuit exponent; P=NP alone does not supply it. https://people.csail.mit.edu/rrw/easy-witness-nqp.pdf
Kabanets–Kolokolova, Chain Rules, March 13 2026 revision abstract checked: distinctions between conditional fixed-clock K^t and pK^t, and additional hardness/gap assumptions; does not yield a short indexed conditioning tape for our source. https://eccc.weizmann.ac.il/report/2025/089/revision/1/download/
Ghentiyala–Li–Stephens-Davidowitz, revision Sept 20 2026 (ECCC landing, earlier abstract), explicit Avoid decision reductions in AM intersect coAM with actual explicit oracle interfaces; arbitrary missing outputs are not the canonical f_m. https://eccc.weizmann.ac.il/report/2025/210/
Klivans–Servedio, Boosting and Hard-Core Sets, author abstract, https://www1.cs.columbia.edu/~rocco/papers/focs99.html ; Stockmeyer, On Approximation Algorithms for #P, https://doi.org/10.1137/0214060 ; Fourier character identity proved directly above (classical dual weight enumeration).
The new reconstruction and affine identities can relativize with a correspondingly relativized fixed decoder/query interface; ordinary canonical counting is not a demonstration of a nonrelativizing acquisition. No large constructive useful natural property of all tables, no algebrization bypass or extension-oracle analysis. No ETH/SETH, crypto hardness or free oracle. No unrestricted lower bound.

## 7. Executed exact finite audit

1200 deterministic pseudorandom small full-row-rank charts (D<=6,q<=4,j<=3, p_i in {0,1/4,1/2,3/4,1}). Enumerated the entire D-bit output distribution with integer common denominator 2^(D-q)*|im G|*4^q. For each k=0..D and every prefix, compared brute probability with (1) via full span enumeration and (2) via full dual enumeration. Passed 63120 primal prefix comparisons and 63120 dual comparisons. Singleton-row block direct-product checks: 42420 valid factorizations agreed exactly; 20700 nonfactorizations rejected by projection-cardinality check. Zero discrepancies. Finite exact tests, not asymptotic coverage.

Reproduction pseudocode (all probabilities stored as integers, cross-multiply):
```
span(cols) = iteratively union S with S XOR column, starting S={0}
for each small full-rank H, G, c, dyadic numerators p_i:
  mass(e) = product_i (p_i if e_i else 4-p_i)
  Y[y] = sum_{g in span(G)} mass(H*y XOR c XOR g)
  den = 2^(D-q)*|span(G)|*4^q
  assert sum(Y)==den
  for k=0..D:
    W=span(H[k:] columns + G columns); a=log2(|W|)
    Wdual={w: for all x in W, parity(w & x)=0}
    for prefix v:
      brute=sum(Y[y] for y with first k bits v)/den
      d=c XOR H[:k]*v
      primal=2^(q-k-a)*sum_{w in W}mass(d XOR w)/4^q
      dual=sum_{w in Wdual}(-1)^parity(w&d)*product_i(4-2*p_i if w_i else 4)/(4^q*2^k)
      assert brute==primal==dual
      if product of singleton projection sizes == |W|:
        assert product of corresponding marginal noise masses==coset mass
```

## 8. Smallest next target

Find one fixed compact source-bound decoder (possibly with a fixed PH oracle) that produces *even noisy* affine relations on actual sampled canonical labels, satisfying NC on an inverse-subpower fraction of tuples within every K0-subset, with subpower actual mode/row/clock caps. For exact noise a useful sufficient rank margin is q-rank G>=b+ceil(log2(32u)). Try U1702 and MICJ only with charged actual generation and same canonical source, not a separate guessed label table. Alternative is the more general U1674 positive expected log-likelihood target. No fixed-level Kannan unbounded exponent ratio, canonical density, or P versus NP separation proved.

Sources: 
- U1688 https://github.com/j15marti/pvsnp/blob/f9a5d6f4b8bb9261c95a7f05541af0be5aec8c7f/research/three_spine_agents/B2_levin_mcsp/2026-12-12_072406Z_adaptive_distortion_prefix_admission.md
- U1674 https://github.com/j15marti/pvsnp/blob/main/research/three_spine_agents/B2_levin_mcsp/2026-12-12_062548Z_rare_conditional_description_mixture.md
- U1672 https://github.com/j15marti/pvsnp/blob/main/research/three_spine_agents/B1_canonical_hard_function/2026-12-12_062246Z_smooth_subset_entropy_patch.md
- U1658 https://github.com/j15marti/pvsnp/blob/main/research/three_spine_agents/B3_PH_adversarial_game/2026-12-12_053041Z_entropy_deficit_sparse_refutation.md
- U1603 https://github.com/j15marti/pvsnp/blob/main/research/three_spine_agents/B5_circuit_proof_audit/2026-12-12_023719Z_hardness_response_floor_and_weighted_patch.md
- U1702 https://github.com/j15marti/pvsnp/blob/391bad81d170d17933bf974f3401025374cb3d98/research/three_spine_agents/B1_canonical_hard_function/2026-12-12_082111Z_affine_chart_parity_admission.md
- MICJ https://github.com/j15marti/pvsnp/commit/07f7053f3509eaf730481d9d63cdcea8629cebb1
- U1150 https://github.com/j15marti/pnp/blob/main/research/agents/nonrelativizing/2026-12-03_1406Z_KANNAN_AFFINE_SYNDROME_AVOIDANCE.md
- U0539–40 https://github.com/j15marti/pvsnp/blob/main/latex/williams_resource_transfer_2026-12-09.tex
