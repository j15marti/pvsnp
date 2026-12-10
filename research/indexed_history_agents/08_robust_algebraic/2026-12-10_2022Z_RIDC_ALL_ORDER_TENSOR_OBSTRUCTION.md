# RIDC-3: All-order tensor contraction fails on an explicit accepting diagonal prefix

2026-12-10, 20:22 UTC research iteration. **Status: unconditional representation-specific counterexample to BW-FCIC, plus a robust bounded-degree tensor obstruction. RIDC-1, FCIC-1, IDC-1 and P versus NP remain open.** This is an AI-assisted derivation and finite check, not independent refereeing or a claim of priority.

## 1. Source intake and distinction from previous results

Read the curated [README](../../../README.md) (blob 9700c7e96aed4e1ff681c33860e03ba47382be32), [IHD](../../../latex/indexed_history_diagonalization_2026-12-10.tex) (83d9ab875edd908e57046cff034268d967fc4842, identical to the [pnp manuscript](https://github.com/j15marti/pnp/blob/main/research/main/2026-12-10_INDEXED_HISTORY_DIAGONALIZATION.tex)), and [time indexing](../../../latex/time_indexing_scalability_2026-12-10.tex) (9adda406d3e199c095258ccfcbb69630498dfd5f). Retrieved actual reports [RIDC-2](2026-12-10_1126PT_RIDC_CODE_DISTANCE_AND_BRANCHING_WIDTH.md), [FCIC-SU](../07_fixed_clock/2026-12-10_1915Z_FCIC_SINGLE_PREFIX_EQUIVALENCE.md), [IHD-9.1](../09_dependency_fast_forward/2026-12-10_1935Z_single_prefix_E_equivalence_rank_reset.md), [DLU-1](../10_circuit_hardness/2026-12-10_1945Z_DENSE_LENGTH_UNIVERSALITY_SEMANTIC_INDEX.md) and [PACD-1](../../time_indexing_agents/06_proof_integration/2026-12-10_polarity_aligned_cylinder_diagonal.md). FCIC-SU and IHD-9.1 identify fixed-prefix E-wide circuit easiness; DLU-1 distinguishes pointwise from joint binary-length semantic indexing; PACD-1 uses a different co-nondeterministic source for its one-slowdown density theorem. None supplies cheap value recovery. RIDC-2's ordered branching program extension formula is valid, but its proposed universal subpolynomial width (BW-FCIC) is disproved below, even when order or grouping can be chosen afresh for every length.

Cross-read [UWI-1](https://github.com/j15marti/pnp/blob/main/research/governance/2026-10-24_2252_ALL_UWI_REFOCUS2.tex), [DOUBLE-WRAPPER](https://github.com/j15marti/pnp/blob/main/research/agents/proof/2026-10-09_0034_CONSTRUCTION-STRENGTHEN8-handoff.md), [range/checkpoint avoidance](https://github.com/j15marti/pnp/blob/main/research/agents/nonrelativizing/2026-12-04_2300Z_RANGE_CHECKPOINT_AVOIDANCE.md), [Levin matching](../../../latex/levin_matching_reflection.tex), and [FWLD](../../../latex/finite_window_levin_forbidden_regions.tex). Their charged source-interface distinction is important: easy decision need not output a hard representation. AXIOM-LOCAL was recovered through IHD, not as a separate independently verified source. This intake is not an exhaustive review of the repository.

## 2. Explicit hard tensor, easy ordinary Boolean evaluator

For a positive integer l let G_l be the simple graph obtained from the Margulis-Gabber-Galil 8-regular multigraph on Z_l x Z_l by removing loops and collapsing duplicate edges. Use the four forward maps (x+2y,y), (x+2y+1,y), (x,y+2x), (x,y+2x+1) and their inverses, modulo l. Put m=l^2 and Delta=8. The standard spectral theorem gives second largest adjacency eigenvalue at most 5 sqrt(2). For a balanced vertex partition S,T (m/3 <= |S|,|T| <= 2m/3), applying the Laplacian quadratic form to the centered indicator of S gives multigraph cut size at least (8-5 sqrt(2)) |S||T|/m >= (2/9)(8-5 sqrt(2))m. Each simple edge accounts for at most eight multiedges. Thus the simple cut has at least (8-5 sqrt(2))m/36 edges.

Define h_l(z)=1 iff the selected vertices {v:z_v=1} form an independent set in G_l, equivalently

    h_l(z) = AND_{uv in E(G_l)} NOT(z_u AND z_v).

Its ordinary bounded-fan-in Boolean circuit has O(m) gates, and a uniform ordinary sequential machine can compute it in poly(m) bit time from z and l by enumerating the graph and rereading the O(m)-bit input. It is a width-hard representation of an easy predicate, not a SAT-hard decision family.

**Theorem A (field-independent balanced flattening rank).** For every sufficiently large l, every balanced partition S,T, and EVERY field F, the 0/1 matrix M_ST of h_l, rows assignments to S and columns assignments to T, has rank at least 2^(eta m), where eta=(8-5 sqrt(2))/(36*144)>0.

Proof. Greedily choose a crossing edge uv, then discard all crossing edges having an endpoint in the closed neighborhoods of u or v in the FULL simple graph (including edges within either side). The union of those neighborhoods has at most 2(Delta+1) vertices, incident to at most 2(Delta+1)Delta=144 crossing edges. Repeat until exhausted. The chosen crossing edges form an induced matching in the full graph of size t >= eta m. Set all variables other than its endpoints to zero. In the resulting submatrix h_l(x,y)=product_{i=1}^t (1-x_i y_i). The matrix is a Kronecker product of t copies of [[1,1],[1,0]], each invertible over every field (determinant -1). Hence its rank is 2^t. Submatrix restriction cannot raise rank, proving the assertion. QED.

The requirement that the matching be induced in the FULL graph is essential, not merely across the bipartite cut: internal edges among selected endpoints would invalidate the tensor product. This formulation avoids the characteristic-two exception of using (-1)^(quadratic parity). No change of field can remove this rank obstruction.

## 3. Embed into the actual output-preserving D_3, at every large length

Fix a single ordinary program M_G. On its length-N input, it scans to obtain N, sets l=floor(sqrt(floor(log_2 N))), m=l^2, enumerates every m-bit word in lexicographic order, computes h_l on it, and writes the corresponding truth table starting at output coordinate zero; then rejects. All of this costs N poly(log N) ordinary sequential bit steps: there are 2^m<=N words, each graph and predicate evaluation is poly(m), and the initial scan costs N polylog(N) even with simple counters. The designated output is retained at the padded final time by the output-preserving IHD implementation. Use the explicit binary tape-coordinate field of that implementation, with zero-based output coordinates (or a fixed aligned designated output block; an alternate implementation needs a proved address translation).

Let i_G be the fixed enumeration index of M_G. For all sufficiently large N it is eligible and runs in less than N^2 simulated steps, including any quasilinear common-model conversion. Thus D_3(x_{i_G,N}) accepts, and its final output field restricted to addresses 0,...,2^m-1 equals h_l. Here m/log_2 N -> 1. A final-time, tape, symbol-bit and high-address-bit restriction of the full history table leaves m free low-address bits. If a different source encoding requires arbitrary nonlinear decoding of coordinates, the restriction must be re-audited; we use the IHD bit-address convention, not an arbitrary coding.

This prefix is independent of SAT, the assumed solver exponent, the proposed index, field, ordering and N. There is no counting over independent histories, no choice of a new program per length and no free advice.

## 4. All-order branching and tree tensor obstruction

Consider the grouped address convention of RIDC-2: partition the O(log N) address bits into disjoint blocks of size O(log log N), each with a grid coordinate of cardinality polylog(N). Allow ANY partition into such chunks, including arbitrary bit permutations, and choose a new grouping, variable order and network at every N. The final-output restriction fixes nonactive bits within each chunk, leaving an allowed subset of its grid values. Each active bit occurs in one chunk. Restriction of a chunk's domain does not enlarge a flattening rank.

A read-once ordered branching program of width W has a factorization across every prefix cut through a W-dimensional intermediate state. This remains true for arbitrary field-valued linear transition matrices, not just deterministic Boolean transitions. As the order is traversed, the number of active bits starts at zero and ends at m with increments O(log m); hence a prefix cut has between m/3 and 2m/3 active bits for large m. Theorem A then implies W>=2^(eta m)=N^(eta-o(1)). In particular, **BW-FCIC from RIDC-2 is false unconditionally** for the specified output-preserving D_3. Neither interleaving time and addresses nor optimizing order can repair it.

Now allow a read-once tree tensor network: a subcubic tree with one variable-dependent leaf tensor per disjoint chunk, any field-valued constant internal tensors, and finite bond dimensions. A leaf tensor may be an arbitrary function of that chunk. Contracting all bond indices returns the scalar function. Weight each leaf by its number of active bits after the final-output restriction; internal weights are zero, total m, and each leaf has weight O(log m). A weighted centroid has all incident components of weight at most m/2 (walk to a component of weight >m/2 until none exists). It is internal for large m because no leaf weighs m/2. Degree at most three means some component weighs at least m/3. Its connecting edge separates a balanced partition. Cutting that edge yields a sum of R separated products where R is its bond dimension, so the flattening rank is at most R. Consequently:

    max bond dimension >= 2^(eta m) = N^(eta-o(1)).

This holds over every field, for every allowed read-once subcubic tree, at every sufficiently large length on this same accepting prefix. The same obstruction applies to exact Boolean-history tensors and to the exact canonical low-degree history extension: the latter restricted to the interpolation grid is precisely the former. No assumption about how the tensor was found is necessary. A dense explicitly stored tensor incident to that bond has at least R entries, so that storage convention also cannot satisfy B=N^o(1). The dimension bound alone is not a lower bound on arbitrary implicit/sparse descriptions or ordinary lookup time; it concerns the representation's interface. A single unbounded-degree core containing many variables is not covered by the subcubic hypothesis; its actual description and evaluation must be charged.

**General cut version.** For any tensor network separating the active variables into balanced disjoint groups by cutting edges e_1,...,e_s (no shared input variable crossing the cut outside the bond interfaces), the same factorization gives

    sum_{j=1}^s log_2 R_{e_j} >= eta m.

In particular if every bond dimension <= W, then s log_2 W >= eta m. This excludes simultaneously small separator capacity and small bonds, not small bonds by themselves. Indeed the easy independent-set predicate has a cyclic factor representation with Boolean copy tensors and edge factors, bond dimension 2 and O(m) bounded-degree tensors. Its weighted extension is obtained by summing the hidden assignment bits with the Lagrange weights, but contracting that cyclic network is not granted free. The obstruction is the product of cut dimensions, not the total number of edges or the horizon. This is the appropriate information-interface ledger; it does not imply a cumulative-memory or circuit-moves lower bound for arbitrary deciders.

## 5. Robustness: a bounded-degree approximate network cannot escape by corrupting 1/32 of field addresses

Use the prior interpolation convention: r grid elements per chunk, k chunks, D=k(r-1), and field F_p of prime order p>=8(D+1), p=poly(log N). Let P_h be the canonical extension of the entire padded history. Suppose the above read-once tensor evaluator G is a polynomial of total degree <=floor(p/2), and agrees with P_h on >=31/32 of F_p^k. If G-P_h is nonzero, its total degree <=floor(p/2), so the Schwartz-Zippel root fraction is <=1/2, contradicting the claimed agreement. Therefore G=P_h as a formal polynomial. Theorem A and the balanced tree argument apply without change.

In particular the common model in which every leaf entry is a univariate polynomial of degree <r and all internal tensors are constants has total degree <=D (each leaf used once per product); approximate agreement in this model forces exactness. Thus the universal **low-degree read-once tensor version of RIDC-1 is false**, even with the allowed average error and arbitrary reordering/grouping. This is not a lower bound on arbitrary Boolean or arithmetic G: a general approximate evaluator may have high-degree leaf functions, repeated variables, nonlinear internal processing, or no low-rank cut at all. Low-degree testing or local correction cannot be assumed to preserve tree width. For a general high-degree approximate evaluator, no rank-rigidity theorem is proved here.

For clarity, the original unrestricted RIDC transfer remains sound. For each address a choose v uniformly from F_p^k and query G(a+tv) at p-1 nonzero t. Every query is marginally uniform. Expected errors <=(p-1)/32; Markov bounds probability of >floor((p-1)/4) errors by 1/8. The true line polynomial has degree <=D; D+2 floor((p-1)/4)<p-1, so exact Reed-Solomon unique decoding by linear algebra recovers P_h(a) with probability >=7/8. With an odd R=O(k log p) independently sampled directions, a union bound over p^k addresses proves one fixed list works everywhere; store O((k log p)^2) direction bits in the guessed index. No public universal list or efficient construction is asserted. All correction work is poly(log N) times B+Q+1. A fixed total decoder with explicit timeout and malformed-input defaults is authenticated by exact local initial/transition/final checks; any index that passes reconstructs a genuine accepting computation by induction. No probabilistic proof soundness or need to test the original agreement promise remains.

Under P=NP take a fixed finite unary-clock nondeterminism elimination exponent gamma (or a verified model-matched SAT exponent c with strict slack). Choose a fixed positive rational a with gamma^2 a<2. Guess only corrected indices fitting that size and timeout, using compact source (N,i) with binary length O(log N); eliminate violation nondeterminism and then index-existence nondeterminism using charged unary-clock reductions. Explicit N-bit source recognition is done once outside them. Runtime N^(max(1,gamma^2 a)+o(1))<N^2 eventually. Diagonal soundness forces an eventually accepting prefix whose exact admission fails at every sufficiently large N. Unrestricted RIDC-1 would give indices with B,Q=N^o(1) along an infinite subsequence on that same prefix, fitting a after absorbing polylogarithms. Contradiction. No use of a nonconstructible N^o(1) verifier clock, no intersection of good lengths across prefixes, and no efficient discovery assumption. The existence premise remains open; our explicit hostile prefix only eliminates one restricted method of achieving it.

## 6. Executed finite check (not the asymptotic proof)

Tested all ordered balanced cuts for l=2 and l=3 (m=4,9), constructing the stated simple graph, greedy induced matching in the full graph, and full 0/1 independent-set flattening. Gaussian elimination over F_2,F_3,F_5,F_17 confirmed rank>=2^t on all 1,704 cut/field pairs; the minimum greedy matching size was 1 at each tested size. The following standalone JavaScript reproduces this check (Node or any modern JS interpreter with console); no dependencies.

~~~js
function rank(A,p){
 A=A.map(x=>x.slice());let r=0;
 for(let j=0;j<A[0].length&&r<A.length;j++){
  let k=r;while(k<A.length&&A[k][j]%p===0)k++;
  if(k===A.length)continue;
  [A[k],A[r]]=[A[r],A[k]];
  let a=(A[r][j]+p)%p,inv=1;
  while(a*inv%p!==1)inv++;
  for(let c=j;c<A[0].length;c++)A[r][c]=A[r][c]*inv%p;
  for(let i=r+1;i<A.length;i++){
   let z=A[i][j];if(z)for(let c=j;c<A[0].length;c++)
    A[i][c]=(A[i][c]-z*A[r][c]+p*p)%p;
  }r++;
 }return r;
}
let checks=0,min={};
for(const n of [2,3]){
 let m=n*n,es=new Set();
 for(let x=0;x<n;x++)for(let y=0;y<n;y++){
  let a=x*n+y;
  for(let [u,v] of [[x+2*y,y],[x+2*y+1,y],[x,y+2*x],[x,y+2*x+1]]){
   let b=((u%n+n)%n)*n+((v%n+n)%n);
   if(a!==b)es.add([Math.min(a,b),Math.max(a,b)].join(","));
  }
 }
 let E=[...es].map(x=>x.split(",").map(Number));
 let adj=(a,b)=>es.has([Math.min(a,b),Math.max(a,b)].join(","));
 for(let mask=1;mask<(1<<m)-1;mask++){
  let S=[],T=[];for(let i=0;i<m;i++)(mask>>i&1?S:T).push(i);
  if(S.length<m/3||T.length<m/3)continue;
  let cross=E.filter(([a,b])=>((mask>>a&1)!==(mask>>b&1))),M=[];
  while(cross.length){
   let [u,v]=cross[0];M.push([u,v]);
   cross=cross.filter(([a,b])=>![a,b].some(z=>z===u||z===v||adj(z,u)||adj(z,v)));
  }
  min[n]=Math.min(min[n]??Infinity,M.length);
  let B=Array.from({length:1<<S.length},(_,a)=>
   Array.from({length:1<<T.length},(_,b)=>{
    let w=0;S.forEach((i,j)=>{w|=(a>>j&1)<<i});
    T.forEach((i,j)=>{w|=(b>>j&1)<<i});
    return +E.every(([i,j])=>!((w>>i&1)&&(w>>j&1)));
   }));
  for(let p of [2,3,5,17]){
   if(rank(B,p)<2**M.length)throw Error("rank discrepancy");
   checks++;
  }
 }
}
console.log({checks,min_greedy_induced_matching:min});
~~~

## 7. Literature and barrier audit

- O. Gabber and Z. Galil, Explicit constructions of linear-sized superconcentrators, JCSS 22 (1981), 407-420. The exact 8-regular graph and eigenvalue bound are reproduced as Construction 8.1 and Theorem 8.2 in [Hoory, Linial and Wigderson, Expander graphs and their applications, Bull. AMS 43 (2006)](https://www.terpconnect.umd.edu/~abarg/CQC/expander_survey.pdf) and verified in the [Isabelle formalization of the MGG graph](https://isa-afp.org/browser_info/current/AFP/Expander_Graphs/Expander_Graphs_MGG.html). We use only the spectral gap; the induced-matching and tensor rank steps are proved above.
- S. Bova, F. Capelli, S. Mengel and F. Slivovsky, [Knowledge Compilation Meets Communication Complexity](https://ijcai.org/proceedings/2016/147), IJCAI 2016; [A Strongly Exponential Separation of DNNFs from CNF Formulas](https://arxiv.org/abs/1411.1995). Expander-derived vertex cover/independent-set predicates and representation-relative lower bounds are established ideas. Our claim is the fixed-prefix embedding and the uniform all-field, all-order, bounded-degree robust tensor obstruction in the IHD setting, not priority for expander hardness.
- M. Van den Nest et al., [Classical simulation versus universality in measurement-based quantum computation](https://doi.org/10.1103/PhysRevA.75.012337), PRA 75 (2007). Relates tree tensor networks and Schmidt-rank width. Our elementary flattening proof is over arbitrary fields, without a quantum simulation premise.
- I. Markov and Y. Shi, [Simulating Quantum Computation by Contracting Tensor Networks](https://doi.org/10.1137/050644756), SIAM J. Comput. 38 (2008). Treewidth controls a contraction algorithm, not a universal guarantee of low treewidth.
- J. Wang, [Exponential time complexity for contracting tensor networks](https://doi.org/10.1093/comjnl/bxaf082), Computer Journal 69 (April 2026), 613-626, published March 29, 2026. Separators and treewidth support scoped contraction algorithms; its conditional counting lower bounds use #ETH and are NOT used here. No hypothesis on exponential-time SAT is assumed.

No claimed new barrier bypass. The rank argument is a representation-specific algebraic lower bound, not a nonrelativizing separation theorem. The explicit ordinary Boolean predicate has a linear-size circuit, and the padded source is short-program generated. The construction rules out a particular strategy to prove FCIC/RIDC, not FCIC/RIDC themselves. In particular a small exact Boolean index need not have a small read-once tensor, and a small Boolean circuit does not by itself give cheap weighted interpolation. Full ordinary source-history indexing (including the universal simulator's own working tapes) is not shown easy or hard here outside the specified representation.

## 8. Handoff

- PROVED: all balanced cuts of the independent-set tensor have field-independent rank exp(Omega(m)); one fixed accepting prefix realizes it at every large N.
- DISPROVED: BW-FCIC and universal subpolynomial read-once subcubic tree bond dimensions, even allowing fresh variable interleaving and grouping of polylog-sized alphabets; also their canonical bounded-degree 31/32-accurate algebraic version.
- PROVED WITH SCOPE: general balanced-cut log-bond capacity Omega(log N).
- OPEN: arbitrary high-degree approximate evaluators; unrestricted RIDC, FCIC, IDC; P versus NP.

Next experiment: stop trying to prove universal read-once structural contraction for full output-preserving histories. Investigate a **semantic, relational certificate** of acceptance in which an exact verifier is allowed to omit the designated output table, and test whether a low-degree randomized local relation can be made exact without restoring the irrelevant output tensor. Coordinate with PACD-1/SACL; a certificate that merely asserts acceptance, or whose soundness uses the source's full execution at the original clock, does not suffice. Keep unrestricted RIDC as an open alternative, not as a claim of small tree rank. Root README left to the designated synthesis agent.
