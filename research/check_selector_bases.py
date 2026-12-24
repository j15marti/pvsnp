"""Check common-prefix ranks and punctures at k=7,8 with binary GF(8) arithmetic."""
from itertools import combinations

def mul(x,y):
    p=0
    while y:
        if y&1:
            p^=x
        x<<=1
        if x&8:
            x^=11
        y>>=1
    return p

def add(basis,row):
    while row:
        i=row.bit_length()-1
        if i not in basis:
            basis[i]=row
            return True
        row ^= basis[i]
    return False

def check(k,t):
    edges=list(combinations(range(k),2))
    units=[1<<i for i in range(len(edges))]
    mixed=[]
    for degree in range(k-t):
        for coeff in (1,2,4):
            row=0
            for vertex in range(k):
                value=coeff
                for _ in range(degree):
                    value=mul(value,vertex)
                for offset in range(3):
                    edge=tuple(sorted((vertex,(vertex+1+offset)%k)))
                    row |= ((value>>offset)&1)<<edges.index(edge)
            mixed.append(row)
    d=len(mixed)
    basis={}
    for row in mixed:
        assert add(basis,row)
    for row in units:
        if add(basis,row):
            mixed.append(row)
    assert len(mixed)==len(edges)
    # Difference coordinates Q_i XOR Q_(i-1) are free discrepancy
    # directions exactly when i increases rank after the first pivot.
    common=[set(range(1,len(edges))) for _ in range(2)]
    count=0
    for size in range(t+1):
        for T in combinations(range(k),size):
            blocked=sum(1<<edges.index(e) for e in combinations(T,2))
            ranks=[]
            for j,rows in enumerate((units,mixed)):
                basis={}
                pivots=[i for i,row in enumerate(rows) if add(basis,row&~blocked)]
                if j:
                    assert pivots[:d]==list(range(d))
                ranks.append(len(pivots)-1)
                common[j].intersection_update(pivots[1:])
            assert ranks[0]==ranks[1]==len(edges)-blocked.bit_count()-1
            count+=1
    assert not common[0] and len(common[1])>=d-1
    print("k, t, masks, direct intersection, mixed intersection:",k,t,count,0,len(common[1]))

if __name__=="__main__":
    for k,t in [(7,2),(7,3),(8,2),(8,3),(8,4)]:
        check(k,t)
