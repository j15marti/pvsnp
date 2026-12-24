from itertools import product
count=0
for m in range(1,9):
    for tail in product((0,1),repeat=m-1):
        S={0}|{i for i,b in enumerate(tail,1) if b}
        M=max(S)
        for a in product((0,1),repeat=m):
            actual={i for i in range(m) if {int(j==i) for j in S if j>=i}=={1-a[i]}}
            expected={i for i in range(M) if i not in S and a[i]}|({M} if not a[M] else set())
            assert actual==expected
            count+=1
batches=0
for n in range(1,4):
    for Y in range(1<<n):
        for f in range(1<<(1<<n)):
            S=set()
            for U in range(1<<n):
                if U & ~Y: continue
                k=U.bit_count()
                S.update(range(2*k+1))
                S.add(2*k+2)
                if not (f>>U)&1: S.add(2*k+1)
            holes=set(range(max(S)))-S
            assert holes==({max(S)-1} if (f>>Y)&1 else set())
            batches+=1
print(count,"profile/answer pairs and",batches,"parallel-query cases passed")
