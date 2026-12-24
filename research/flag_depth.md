# A depth bound for flags on their own graph

Companion to [the kernel proof](flag_kernel.md). Fix rational $0<\delta\le2/9$ and depth d at least one. Consider unbounded-fan-in AND, OR and input negations, polynomially many flag slots, size M and arbitrary sharing. A successful circuit on every 3-colorable graph of n vertices requires
$$
M\ge \exp(\Omega_{\delta,d}(n^{1/(d+1)})).
$$
This is a restricted circuit result. No general algorithmic time bound follows.

Use the switching chain of Section 2 of the kernel proof with $m=\lfloor n/3\rfloor$, h=1, full triangles and every permitted transfer edge, with up to two isolated vertices. As before each adjacent transfer includes exactly the edges $k\ne l+x_j\bmod 3$. Every input pin is constant or a switch literal. The entire chain has one forced coloring up to permutation. For a flag to succeed for large n, its normalized phase Z must have modulus at least $\tau=3\delta/4$, by the bound on the noncore contribution.

For each term of the order 2r moment let F be the product of 2r output bits. It is an indicator computed by adding one AND gate on top of the shared circuit after substituting literals. The size is at most M+1 with input literals free. Allowing a polynomial overhead for literals has no effect on the conclusion. The [Linial–Mansour–Nisan Main Lemma, p. 608](https://www.asc.ohio-state.edu/statistics/dmsl/Linial_1993.pdf) bounds the squared Fourier mass above degree k by
$$
2(M+1)2^{-k^{1/(d+1)}/20}.
$$
The same upper bound works for 0/1 indicators by converting the sign output.

Write $B=\lfloor\lambda m\rfloor$ and $k=\lfloor B/2\rfloor$ where $\lambda=\tau^2/128$. When the moment term's phase involves at least B switches, its squared Fourier mass through degree k is at most $\exp(-B/8)$. Indeed each active coordinate contributes squared mass 1/4 at the empty frequency and 3/4 at the singleton frequency. Apply the binomial lower tail bound. By Cauchy-Schwarz on low and high frequencies the absolute expectation of the term is at most
$$
e^{-B/16}+\sqrt{2(M+1)2^{-k^{1/(d+1)}/20}}.
$$

If fewer than B switches are active, in the sorted-gap argument at least r specified active gaps have total length below B. Their lengths have at most $\binom{B+r}{r}$ choices. The other r lengths have at most $\binom{m+r}{r}$ choices. Hence the fraction of such terms is at most
$$
\frac{(2r)!\binom{B+r}{r}\binom{m+r}{r}}{m^{2r}}
\le \left(\frac{4(B+r)(m+r)}{m^2}\right)^r
\le (\tau^2/8)^r
$$
for $r\le\lambda m$. Bound each exceptional expectation by one.

Let $a=1/(d+1)$. Choose a constant $c_0>0$ small enough that, for $M\le\exp(c_0m^a)$, the two long-phase terms together are at most $\exp(-c_1m^a)$ for some $c_1>0$ and large m. Take $r=\lfloor c_2m^a\rfloor$ for a positive constant with $2c_2\log(1/\tau)<c_1/2$. Markov bounds the probability of a successful flag by
$$
8^{-r}+\exp(-c_1m^a/2).
$$
A union bound defeats all polynomially many slots with probability tending to one. Sampling and checking on the forced core gives a randomized solver-specific search. The same distribution works for each fixed circuit, without asserting one graph defeats every circuit at once.

The model limitation is explicit. Each switch is read from an adjacency pin, and a running three-state update propagates a whole coloring in O(m) ordinary gates with growing depth. At each step, for each color position the state bit is a multiplexer between two preceding state bits. The bound does not apply to free XOR or arbitrary depth.
