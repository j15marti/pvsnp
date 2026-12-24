# Framed OTR-345-v3: exact late selection and randomized repeated repair

[Checks](check_v3_late.py) · [Earlier simultaneous products](v3_products.md). Restricted online interface. No RP separation.

## Frame

Data x is d bits, d>=2. The later selector a is another d bits. Pin the data, a one site and the selectors by 000/001 checks, putting the selector pins last. Split data into chunks of length b=floor(log2 d), except possibly the last. For every position build the chunk prefix product by 10001 addressed AND: first source is one or x_i selected by a_i, second source is the previous prefix (one at a chunk start) regardless of its selector. Multiply chunk endpoints into an accumulator starting at one using 10001 with equal alternatives. The final site equals the monomial on support(a). Add a complementary site per site via 011. With L original sites use 2L fields 0000 and counts (L+h3,L+h4,h5). Use the manuscript's one-based addresses and unused fields set to one. No changes to header or checks except pin opcode bits. The zero vector violates every complement check and the unique repair changes L bits. Frame length Theta(d log d). The experiment reveals data pins before selector pins. Counts and all fixed records reveal no selector.

## One exact continuation

Before a arrives allow arbitrary preprocessing into s bits Z(x), retaining all d raw inputs free. Count only binary ANDs after a is revealed, with free XOR, constants, unrestricted fan-out and retention. Even allow a different decoder circuit per selector for free. The stored bits are ordinary wires, not free selection of a circuit by the stored state. Let t bound all these circuits.

$$2^d \le \sum_{j=0}^{\min(t+1,d+s)} {d+s\choose j}.$$

Indeed, treat all d+s wires as formal independent Boolean variables. With t ANDs the degree is at most t+1. To see this write the output as affine in the wires and gate symbols, then substitute the gate symbols backwards in topological order. Each substitution replaces one Boolean factor by a degree-at-most-two expression and increases degree by at most one after multilinearization. This proves the bound with arbitrary sharing. Substitute the actual functions Z(x) only now. All answers lie in the same span of products of at most t+1 stored and raw bits. Across selectors the final answer sites include every squarefree monomial on x. These are independent (their evaluation matrix on supports is triangular). This proves the inequality even though only one selector arrives.

For any fixed polynomial s this implies t=Omega(d/log d) by bounding the sum by (1+d+s)^(t+1). For s=d² a matching order is attained: store every subset product inside each chunk, at most ceil(d/b) 2^b <= d² bits. Once a is fixed, all within-chunk prefix sites are stored products. The accumulator requires at most ceil(d/b)-1 new ANDs. Other sites and complements are free. This bound allows free changes of wiring with a. It makes no assertion that indexing arbitrary memory is a free Boolean operation in a unified circuit. A static solver seeing the whole frame from the start can just evaluate the checks forward in O(d) ANDs on this family.

## Repeated randomized repair with arbitrary sharing

At the start of an epoch retain any s bits about x plus all raw x. Fix b'<=d. Give all 2^b' selectors supported on the first b' positions in a fixed order. The solver may retain all intermediate results throughout the epoch. Even allow it to know the schedule. Demand a correct repair at every step with joint probability at least p for each x. If the epoch uses Q total ANDs in a common circuit per fixed seed, then

$$Q+s+d+1\ge p 2^{b'}.$$

Fix the other d-b' data bits to zero (so d can actually be replaced by b'). Some seed succeeds on at least p times 2^b' inputs by averaging. On this success set the complete monomial table has rank its number of rows, since the original square matrix is invertible. But the answers across the whole epoch are in the span of one, the b' raw bits, the s stored bits and Q AND outputs. This proves the stronger bound Q+s+b'+1 >= p times 2^b'. It allows arbitrary state construction before the cut. Output readback must be counted in retained state across cuts. Per-query half success alone does not imply joint half success. An RP solver for the static frames could be repeated and checked separately to obtain joint success with O(b'+1) repetitions per frame, charging this overhead.

For example 2^b' >= 4(s+b'+1) gives Q >= 2^b'/4 at p=1/2. This can be a superpolynomial total only with superpolynomially many requests. For this schedule a subset recurrence computes the roots with at most one AND per subset and also gives every chunk and accumulator prefix by lookup of another subset (free wiring for a fixed schedule). Thus even those compulsory costs admit extensive reuse. Charging the entire sequence to one static execution would be invalid.

The finite check verifies the addressed-AND wiring and balanced witnesses on every x,a pair through d=7, and reports single-query dimension bounds for s=d². It does not parse binary files or prove a uniform lower bound.