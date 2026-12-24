"""Nonlinear OTR-4 seed restriction. Python 3, standard library."""
from itertools import product

def compile_rows(z,gates,out):
    u=len(z)
    rows=[('00000',1,1,1,1),('01111',0,0,0,0)]
    def D(a,s):
        rows.append(('01111',a,0,0,s))
        return len(rows)-1
    for i in range(u):
        j=len(rows)
        D(j+1,j+1)
        D(j,j)
    wires=[]
    for i,bit in enumerate(z):
        j=2+2*i+bit
        t=D(j,j)
        wires.append(D(t,t))
    for j,k in gates:
        wires.append(D(wires[j],wires[k]))
    o=wires[out]
    t=D(o,o)
    D(t,len(rows))
    return rows

def encode(rows):
    m=len(rows)
    k=(m-1).bit_length()
    return '1'*m+'0'+''.join(word+''.join(format(i,f'0{k}b') for i in idx)
                              for word,*idx in rows)

def value(row,w):
    word,i,j,k,l=row
    a,b,c,s=w[i],w[j],w[k],w[l]
    op=word[s:s+4]
    if op=='0000':return 1^(a&b)
    assert op in ('0111','1111')
    return (a&b)^(a&c)^(b&c)^(int(op[0])&a&b&c)

def errs(rows,w):
    return [i for i,row in enumerate(rows) if w[i]!=value(row,w)]

def evaluate(x,gates,out):
    v=list(x)
    for a,b in gates:v.append(1^(v[a]&v[b]))
    return v[out]

if __name__=='__main__':
    count=0
    for u,gates,out in [(1,[],0),(2,[(0,1)],2),(2,[(0,1),(2,2)],3)]:
        frames=[]
        for z in product(range(2),repeat=u):
            rows=compile_rows(z,gates,out)
            frames.append(int(encode(rows),2))
            m=len(rows)
            assert m==4*u+len(gates)+4
            assert errs(rows,[0]*m)==[0]
            assert errs(rows,[1]+[0]*(m-1))==list(range(2,m))
            expected=[x for x in product(range(2),repeat=u)
                      if evaluate([a^b for a,b in zip(x,z)],gates,out)]
            found=[]
            for w in product(range(2),repeat=m):
                count+=1
                if not errs(rows,w):found.append(w[2:2+2*u:2])
            assert sorted(found)==expected
            for x in product(range(2),repeat=u):
                w=[1,0]+[a for bit in x for a in (bit,1-bit)]
                for row in rows[len(w):-1]:w.append(value(row,w))
                w.append(1)
                assert errs(rows,w)==([] if x in expected else [m-1])
        if u==2:assert frames[0]^frames[1]^frames[2]^frames[3]==0
    print(count,"candidate masks passed")
