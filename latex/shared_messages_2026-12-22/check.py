from itertools import product, combinations
# Every five-bit valuation fails at most one clause of the example.
counts = []
for x in product(range(2), repeat=5):
    counts.append(sum(not (x[i] or not x[(i+1)%5] or not x[(i+2)%5]) for i in range(5)))
assert max(counts) == 1 and sum(counts) == 20
print("Five clauses:", counts.count(1), "of 32 assignments fail exactly one, none fail two.")
# Exhaust all digraphs on four vertices. For binary exact recovery,
# test two decoder families on the induced acyclic sets via triangular
# decoding for fixed outside bits and fixed message, using arbitrary
# representative XOR and AND functions; check the resulting count.
arcs = list((i,j) for i in range(4) for j in range(4) if i != j)
cases = 0
for mask in range(1<<12):
    side = [set() for i in range(4)]
    for k,(i,j) in enumerate(arcs):
        if mask>>k & 1: side[j].add(i)
    for a in range(1,5):
        for A in combinations(range(4),a):
            left = set(A)
            while left:
                sources = {i for i in left if not left & side[i]}
                if not sources: break
                left -= sources
            if left: continue
            for op in (lambda y:sum(y)%2, all):
                hits = sum(all(x[i]==op([x[j] for j in side[i]]) for i in A)
                           for x in product(range(2),repeat=4))
                assert hits == 2**(4-a)
                cases += 1
print("Acyclic subset tests with specified decoders:",cases)

