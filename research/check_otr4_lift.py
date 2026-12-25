# A tape (selector, two-bit guess) attempts the guess only on the selected row.
def degree(table):
    a=table[:]
    for i in range((len(a)-1).bit_length()):
        for j in range(len(a)):
            if j>>i&1:a[j]^=a[j^(1<<i)]
    return max((i.bit_count() for i,b in enumerate(a) if b),default=-1)
rows=[1,2]
def errors(t):
    return (rows[0]|(rows[1]<<2))^((t>>1)<<(2*(t&1)))
base=[errors(t) for t in range(8)]
assert all(base)
for L in (2,3,4):
    values=[]
    for t in range(1<<(3+3*L)):
        mask=(1<<L)-1
        p=sum(int(((t>>(3+i*L))&mask)==mask)<<i for i in range(3))
        values.append(base[(t&7)^p])
    for v in range(16): assert values.count(v)==base.count(v)*(1<<(3*L))
    for s in range(1,16):
        f=lambda v:(v&s).bit_count()%2
        d=degree(list(map(f,base)))
        assert d>0 and degree(list(map(f,values)))==L*d
    print(L,len(values),'all 15 nonzero combinations passed')
