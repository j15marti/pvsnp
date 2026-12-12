# B2: Exchangeable syndrome admission and cut-rank prefix counting (ESA-1)
2026-12-12 09:27:52 UTC, iteration identifier. Scoped unconditional reconstruction; conditional separation criterion only. No priority claim for universal Bernoulli mixtures, syndrome trellises or smooth boosting.

## 1. Intake
Read AGENTS.md, targeted registry entries/tail through U1717, current README opening, model/counting sections of latex/williams_resource_transfer_2026-12-09.tex (U0539–40); retrieved defining excerpts of all four requested exact-title Library manuscripts (Complete logstar compact verification, indexed access construction, logstar circuit lower bound, shortest circuit proof attempt). Inspected original U1705, U1674, U1672, U1673, U1603, U1707, latest B1 U1717, and pnp U1150. Targeted inspection, not full recertification. Keep g=log*_2 m, s=m^g, r=2 ceil(log2(s+2)), M=2^r=Theta(s^2), f the exact gate-count-first then lex-first eligible ordinary AND/OR/NOT fan-in-two circuit's function, free constants/projections. Counting and single-bit threshold crossing give s<CC(f)<=s+2r+3. Unary-s prefix queries and explicit construction cost poly(s); binary source name does not shrink this. We extend U1705's noisy affine-chart model rather than choosing a new hard table.

## 2. Exchangeable syndrome likelihood theorem (unconditional)
Retain U1705's one fixed total clocked decoder U, optionally with one fixed PH language B. On explicitly encoded theta, tuple X of D active addresses, b-bit mode a and unary clock/caps, return full-row-rank q-by-D matrix H, q-bit c, and q-by-j matrix G with j<=h. Invalid or timed-out modes return q=0. All matrix entries, clocks, ports and queries physically charged. Define one law P_a: Z is uniform in F2^j; draw E by taking a uniform permutation of q named coordinates and one marker, setting E_i=1 iff i precedes marker; choose Y uniformly among H Y=c+GZ+E. The distribution of E is exchangeable, not independent:
   Pr(E=e)=t!(q-t)!/(q+1)!=1/[(q+1) binom(q,t)], t=wt(e).
Indeed marker position is uniform and every subset of that size is equally likely. For any homogeneous independent Bernoulli(p) law and any e, Pr_exchangeable(e)>=Pr_p(e)/(q+1), since binom(q,t)p^t(1-p)^(q-t)<=1. Thus the exchangeable affine-chart output probability is at least the best homogeneous-noise output probability divided by q+1, pointwise, with no fitted noise rate or separate mode to encode it. This does not dominate arbitrary row-specific noise laws.

Let P_X be the equal mixture over all 2^b modes. Let y=f(X) and for each X define the mathematical score
   S(X)=max_a [q-rank G-log2((q+1) binom(q,t_a))-b],
   t_a=min_{z in im G} wt(Hy+c+z).
No efficient calculation of t_a is assumed or used by predictor. Because uniform GZ has mass 2^(-rank G) on its image,
   2^D P_X(y)>=2^S(X).
Take u>=1 unary and q_X=(1-1/(4u))*Uniform + P_X/(4u). Define W(X)=max(0,S(X)-log2(4u)). Then
   log2(2^D q_X(y))>=log2(1-1/(4u))+W(X).
This is true if W=0 by uniform fallback; otherwise use the displayed likelihood lower bound. It is not legitimate to count proof witnesses as probability mass.

Choose K>=64, K<=M, D<=K/4, D(D-1)<=K/2, K0=ceil(K/2). Sufficient premise: for EVERY K0-point subset, its uniform ordered distinct D-tuples satisfy E W(X)>=4/u. This average truncated saving condition does not require a specified fraction of tuples all to reach one likelihood cutoff; it uses actual canonical label distances. It is an alternative, not claimed to dominate all of U1705's row-specific noise conditions.
U1672's size-biased Bernoulli lifting for a nonnegative score gives E_{mu^D} W >= (9/16)*4/u for every mu with max mu<=1/K. For clarity: p_x=K mu(x), independently include each point; size-bias the set by its number of ordered distinct D-tuples, then choose one. Conditional on the tuple, its elements are forced, remaining inclusions independent; mean set size >=K, variance <=K, so Pr(size>=K0)>=3/4. Every such set inherits the premise by averaging its K0-subsets. Distinct probability >=3/4. The same lower bound holds jointly by conditioning on the tuple (uniform given the set). Since log2(1-1/(4u))>=-1/u, E log likelihood ratio >=1/u. True-prefix probabilities telescope and Jensen gives mean conditional next-bit success >=1/2+1/(4uD). Apply U1674/U1672's fixed-PH approximate-count and smooth minimax reconstruction at precision polynomial(uD) (e.g. loss <=1/(16uD)); yields one fixed A in PH and nonuniform circuit with fewer than K errors and complete charge poly(m+|theta|+r+D+b+h+u). The exponent depends only on fixed U,B and fixed reconstruction routines. This is an unconditional implication for any f satisfying the score premise.

Explicit equal-multiplicity seed encoding is indispensable: use valid tag in [0,4u), b mode bits, h latent bits (ignore excess), a permutation rank in [0,(D+1)!), D free-solution bits, and D uniform fallback bits. For mode with q rows, reduce the rank modulo (q+1)!, which divides (D+1)!, and unrank the permutation by successive factorial-digit choices. Uniform rank gives exactly uniform permutations. RREF with free bits gives uniform affine solutions (ignore excess free bits). Every tag has the same number of valid seeds. Invalid binary representations of tag/rank are rejected, not treated as extra outputs. Physical seed width O(b+h+D log(D+2)+log(u+1)); factorial computations, division, decoding, elimination, failed checks and each actual B-query run in fixed polynomial bit time in actual input. The two prefix seed counts are approximately estimated using U1674's actual Cartesian-power hash-hit tests in NP^(P^B); one fixed P^(NP^(P^B)) language suffices for the predictor with explicit coins. No exact #P oracle. Contexts contain genuine prefix labels, all other tuple coordinates and actual coins; smooth minimax and majority use O(r (uD)^2) contexts, all bits/wires charged. Nonuniform existence, not cheap uniform selection of context or patch. Actual acquisition of f(X) is not asserted.

## 3. Exact cut-rank prefix counting (unconditional)
Let prefix length k and value v be supplied. Write H=(H_P,H_R), W=im H_R+im G, a=dim W, d=c+H_P v. The same counting as U1705, valid for any noise law, gives
   P_mode(Y_prefix=v)=2^(q-k-a) Pr(E in d+W).
Compute a full-row-rank parity check Q for W (kernel Q=W) by Gaussian elimination. Put target syndrome z=Qd and let c_i be column i of Q in a fixed supplied or canonical order (permutation validated and charged). At cut i define L_i=span(c_1,...,c_i), R_i=span(c_(i+1),...,c_q), tau_i=dim(L_i intersect R_i). Their ranks are computed without enumerating spans. A partial syndrome reachable from the left and extendible to z lies in L_i intersect (z+R_i), either empty or an affine space of dimension tau_i. Hence at most 2^tau_i live states. Start at syndrome 0 with histogram n_0=1 for Hamming weight 0. At step i add bit e_i=0 or 1, update syndrome by e_i*c_i and histogram index by e_i. Reject states for which z+new syndrome is not in the remaining column span, tested by exact elimination. Merge equal syndrome keys and add integer counts. End at z; histogram N_t counts exactly the weight-t vectors in d+W by path bijection. Thus
   Pr(E in d+W)=sum_t N_t*t!*(q-t)!/(q+1)!.
Counts have O(q) bits, factorial operands O(q log(q+2)) bits. Build suffix bases by elimination, dictionary key lengths <=q, store O(2^tau * poly(q)) bits per layer and use deterministic sorting or comparison (even naive quadratic comparisons still polynomial in 2^tau). With tau=max_i tau_i, time and live space poly(q+D+2^tau) on one ordinary bit machine, including arithmetic and all preparation. No assumed fast optimal ordering algorithm. For the independent row-specific dyadic mode of U1705 the same trellis with scalar weight multiplication/addition computes its exact probability at polynomial cost in q,L,2^tau. This is the classical syndrome trellis technique, applied here to exact prefix likelihoods.

For ordinary U and 2^b+2^tau subpower, impose the width cap for EVERY prefix k and mode (W depends on k but not v). Precheck all caps, reject invalid modes to uniform q=0 before using either next-bit prefix count; hence the distribution is consistent across prefixes. All failed mode checks, all 2^b mode evaluations, all output copies, rank/width operations and prefix computations are charged. Sum exact rational probabilities across modes with common denominator dividing (D+1)! times a sufficiently large power of 2 and tag denominator 4u. Compare ratios via cross multiplication, with O(log(uD)) threshold bits and rounding loss <=1/(16uD). Same smooth minimax reconstructs ordinary approximate circuit at polynomial charge in m+|theta|+r+D+b+h+u+2^b+2^tau. This is a sufficient exact ordinary evaluation interface, not necessary; even high trellis width might have another efficient algorithm.

Strict representation extension beyond U1705's direct-product rank/corank cap: let q=D=2n-1, H=I, im G be words (a1,a1+a2,a2,a2+a3,...,an) with independent a_i. Rank n, corank n-1. The dual has independent checks supported on each consecutive triple. No nonzero dual check has weight 1 or 2 since generator-coordinate columns are nonzero and distinct. Any direct product partition of the code would force the projection of each triple check onto each block to be dual; splitting a triple would create weight 1 or 2, impossible. The triples connect all coordinates, so no proper product partition exists. At k prefix the dual of W consists of checks supported wholly in the prefix, namely the fully contained triple rows (unique parity coordinate per row and final crossing row cannot cancel its endpoint). With natural interleaved order at most one check row crosses any cut, hence tau_i<=1: intersection vectors vanish in every row with all columns on one side. All prefix marginals have polynomial ordinary cost despite growing rank and corank and no product partition at k=D. This is a control family, not a claim the canonical table satisfies its charts.

## 4. Marked contradiction
Assume P=NP. Fix U,B and actual fixed PH predictor A before choosing the common infinite sequence. Let its ordinary circuit simulation use <=C(ell+1)^p gates at query width ell for a single fixed p. If score premise holds at K=floor(s/4) on infinitely many original m with D+b+h+u+|theta|=s^o(1), the predictor's full charged size is s^o(1). Topological gate substitution costs a_0+C sum_i(ell_i+1)^p=s^o(1) including all actual query widths and routing. U1603's exact shared equality dictionary corrects <K errors using <=3K+O(r+2^ceil(r/3)) gates, so CC(f)<=3s/4+o(s)<s, contradiction. Error addresses and patch construction are paid as nonuniform ordinary circuit description, not part of the oracle's input or claimed subpower uniform construction. End marked contradiction.
Unconditionally, if ordinary U and 2^b+2^tau are also subpower, exact ordinary reconstruction already contradicts canonical hardness. Thus in that restricted parameter regime some K0-subset must fail the score premise for all sufficiently large lengths. This excludes a joint compact-chart promise, not unrestricted SAT. No collapse-derived canonical score established.

## 5. Attempts, counterexamples and audit
- Merely having a high rank H is not enough: if im G=F2^q then output is uniform for every noise law. No saving. Even full-rank charts with a true label far from every latent shift may lose likelihood.
- The universal noise law is NOT independent; using product of its marginal Bernoulli(1/2) probabilities is wrong. For q=2, probabilities of 00,11 are 1/3 each and of 01,10 are 1/6 each. Also min distance gives a lower bound on probability, not necessarily the exact probability of the coset.
- A small code for the noise rate, or short Levin Kt name of the source, does not give compact chart acquisition. Every actual matrix and query is physically written. KT indexed time is different from log-time Kt; MCSP on explicit expanded inputs does not establish compact indexed evaluation. Murray–Williams easy witnesses require a class-wide fixed circuit exponent, not a conclusion used here. Li's Avoid is on explicit expanding circuits and may choose a different table; pnp U1150 does not authenticate this f.
- Attempted using U1717's parity certificates to generate latent charts: the rank and true label-distance promise would require a common compact decoder that finds many jointly useful parity equations across every large subset. U1717 authenticates a supplied compact parity lift but does not produce such rows. Guessed rows independent of actual labels may all be wrong; counting them as evidence is invalid. U1673 pair certificates and U1707 representatives do not imply the needed score on all smooth subsets.
- The likelihood compiler and trellis are finite identities and relativize with the matched fixed decoder. Ordinary gate-source semantics alone do not demonstrate nonrelativization. No constructive large useful natural property, no analysis of extension oracles establishing a bypass of algebrization. No crypto, ETH/SETH or free oracle. No fixed-level Kannan unbounded exponent ratio proved.

## 6. Executed exact checks
600 deterministic pseudorandom full-row-rank charts D<=6 with q<=D, latent j<=4: 22,604 prefix probabilities agreed with brute table masses, and 22,604 trellis histograms weighted by t!(q-t)! agreed with direct coset sums. 255 probability checks by enumerating every permutation for q=0..7 confirmed factorial multiplicities. 2,596 cut checks on all prefix-restricted chain controls n=2..12 confirmed at most one crossing row. Zero discrepancies. Finite checks only, not asymptotic complexity.
Reproduction pseudocode:
```
for random full-rank H, G, c:
  weights[t]=factorial(t)*factorial(q-t)
  Y[y]=sum_{g in span(G)} weights[wt(H*y XOR c XOR g)]
  den=2^(D-q)*|span(G)|*factorial(q+1)
  assert sum(Y)==den
  for k,v:
    W=span(H_suffix,G); d=c XOR H_prefix*v
    mass=sum_{w in W} weights[wt(d XOR w)]
    brute=sum(Y[y] for y extending v)
    assert brute*|W|*2^k==mass*2^q*2^(D-q)*|span(G)|
    Q=basis(W^perp); target=Q*d
    dp={0:[1,0,...,0]}
    for i:
      next={}
      for syndrome,hist in dp:
        for bit in [0,1]:
          s'=syndrome XOR (bit*Q_column_i)
          if target XOR s' in span(remaining columns):
             next[s'][t+bit]+=hist[t] for each t
      dp=next
    assert sum(dp[target][t]*weights[t])==mass
for q=0..7:
  enumerate permutations of q coordinates and marker
  assert counts[e]==factorial(wt(e))*factorial(q-wt(e))
```

## 7. Smallest next target
Find one fixed physically clocked decoder for the genuine canonical f that achieves E[positive syndrome savings above log2(4u)]>=4/u in every K0-point subset at subpower caps along infinitely many original lengths. No mode need know the best noise parameter or identify the true latent shift. This changes the U1705 target to a distance/rank average, not free discovery. The ordinary low-width mode gives a precise excluded chart regime, so any successful collapse-sensitive decoder must avoid that regime or invoke genuine fixed PH machinery. P versus NP remains open.

Sources:
- U1705 https://github.com/j15marti/pvsnp/blob/3f938207f4c1bfec72c41c359af24ab8bbb751ff/research/three_spine_agents/B2_levin_mcsp/2026-12-12_082847Z_noisy_affine_coset_admission.md
- U1674 https://github.com/j15marti/pvsnp/blob/main/research/three_spine_agents/B2_levin_mcsp/2026-12-12_062548Z_rare_conditional_description_mixture.md
- U1672 https://github.com/j15marti/pvsnp/blob/main/research/three_spine_agents/B1_canonical_hard_function/2026-12-12_062246Z_smooth_subset_entropy_patch.md
- U1603 https://github.com/j15marti/pvsnp/blob/main/research/three_spine_agents/B5_circuit_proof_audit/2026-12-12_023719Z_hardness_response_floor_and_weighted_patch.md
- U1673 https://github.com/j15marti/pvsnp/blob/main/research/three_spine_agents/B3_PH_adversarial_game/2026-12-12_062338Z_parity_anchor_independence.md
- U1707 https://github.com/j15marti/pvsnp/blob/7cba3fa2f12e8929219e3d25dcb639a51eba788e/research/three_spine_agents/B5_circuit_proof_audit/2026-12-12_083454Z_parity_representative_patch.md
- U1717 https://github.com/j15marti/pvsnp/blob/80f34ce5ef9e002161c69db9579adb27ffe840a8/research/three_spine_agents/B1_canonical_hard_function/2026-12-12_092135Z_affine_fiber_parity_admission.md
- U1150 https://github.com/j15marti/pnp/blob/main/research/agents/nonrelativizing/2026-12-03_1406Z_KANNAN_AFFINE_SYNDROME_AVOIDANCE.md
- U0539–40 https://github.com/j15marti/pvsnp/blob/main/latex/williams_resource_transfer_2026-12-09.tex
- Allender et al., Power from Random Strings, author abstract https://pages.cs.wisc.edu/~dieter/Research/r-kt.html
- Murray–Williams, Easy Witness Lemma for NP/NQP, abstract and introduction (visual page 1 checked), https://people.csail.mit.edu/rrw/easy-witness-nqp.pdf
- Li, single-valued FS2P Avoid Theorem 1.1 (printed p.2 visually checked), https://eccc.weizmann.ac.il/report/2023/156/revision/1/download/
- McEliece, On the BCJR trellis for linear block codes, primary abstract https://authors.library.caltech.edu/records/rr13a-7te87 ; Forney, Dimension/length profiles and trellis complexity, https://doi.org/10.1109/18.340452 . Classical trellis mathematics independently proved above.
