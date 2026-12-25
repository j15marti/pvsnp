from itertools import product, combinations

def check(n):
    a=n//4
    permutations=set()
    for flags in product(range(2), repeat=a):
        p=list(range(n))
        for i,b in enumerate(flags):
            if b:
                j=2*i
                p[j],p[j+1]=p[j+1],p[j]
        permutations.add(tuple(p))
        for c in range(1,1<<n):
            basis={}
            for i in p:
                row=c<<i
                while row:
                    j=row.bit_length()-1
                    if j not in basis:
                        basis[j]=row
                        break
                    row ^= basis[j]
            assert len(basis)==n
    assert len(permutations)==2**a
    print(n,len(permutations)*(2**n-1))
for n in (4,8,12):
    check(n)
for bits in product(range(2),repeat=3):
    def accepts(e):
        return sum(e)%2 and not any(x*y for x,y in combinations(e,2)) and all(x<=y for x,y in zip(e,bits))
    assert any(accepts(e) for e in product(range(2),repeat=3))==any(bits)
for B in range(1,129):
    for p in range(256):
        assert (p^(p+B)) & (B&-B)
for X in product(range(2),repeat=4):
    for Y in product(range(2),repeat=7):
        def z(u):
            return [sum(u[i]*Y[i+j] for i in range(4))%2 for j in range(4)]
        assert z((X[1],X[0],*X[2:]))==[v^((X[0]^X[1])&(Y[j]^Y[j+1])) for j,v in enumerate(z(X))]
