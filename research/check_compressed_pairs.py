"""Finite controls for compressed_pairs.md. Python 3.10+, assertions enabled."""
from itertools import product, combinations
from fractions import Fraction
from functools import reduce
from operator import xor

def parity(x):
    return x.bit_count() & 1

def rank(rows):
    piv = {}
    for x in rows:
        while x:
            k = x.bit_length()
            if k not in piv:
                piv[k] = x
                break
            x ^= piv[k]
    return len(piv)

def rref_spaces(n):
    # Low bit first.
    for d in range(n+1):
        for piv in combinations(range(n),d):
            extra = [(i,j) for i,t in enumerate(piv)
                     for j in range(t+1,n) if j not in piv]
            for a in range(1<<len(extra)):
                rows=[1<<t for t in piv]
                for k,(i,j) in enumerate(extra):
                    rows[i] |= ((a>>k)&1)<<j
                yield piv,rows

def polar(u,v,t,n):
    return sum((((u>>i)&(v>>(2*n-1-i))) ^
                ((v>>i)&(u>>(2*n-1-i))))&1
               for i in range(n) if (t>>i)&1) & 1

def leaf_test(n):
    count=0
    for piv,w in rref_spaces(2*n):
        hit=sum(1<<i for i in {min(j,2*n-1-j) for j in piv})
        basis=[(1<<j) | sum(parity((1<<j)&a)<<i for i,a in zip(piv,w))
               for j in range(2*n) if j not in piv]
        for t in range(1<<n):
            r=rank(sum(polar(u,v,t,n)<<j for j,v in enumerate(basis))
                   for u in basis)
            assert r>=2*(t & ~hit).bit_count()
            count+=1
    return count

def prob(cols,b,q):
    n=len(cols)
    best=Fraction()
    for keep in combinations(range(n),min(n,q)):
        rows=[sum(parity(a&z)<<j for j,z in enumerate(cols))
              for a in range(1<<b)]
        missing=((1<<n)-1)^sum(1<<i for i in keep)
        expected=sum(Fraction(1,1<<((row&missing).bit_count())) for row in rows)/(1<<b)
        count=0
        for x,y in product(range(1<<n),repeat=2):
            error=reduce(xor,(col for i,col in enumerate(cols) if (x&y&missing)>>i&1),0)
            count+=int(error==0)
        assert expected==Fraction(count,1<<(2*n))
        best=max(best,expected)
    return best

def matrix_test():
    n=0
    for cols in product([1,2,3],repeat=3):
        for q in range(4):
            prob(cols,2,q)
            n+=1
    assert [prob([1,2,3],2,i) for i in range(4)]==[
        Fraction(7,16),Fraction(9,16),Fraction(3,4),1]
    return n

def slack():
    # Quadratic coordinates indexed by ordered pair (x_i,y_j).
    for b in range(2,7):
        n=(1<<b)-1
        Q=[1<<(i*n+i) for i in range(n)]
        mix=[sum(1<<(i*n+j) for i in range(n)) for j in range(n)]
        gates=[q^u for q,u in zip(Q,mix)]
        for j in range(b):
            mask=[i for i in range(n) if (i+1)>>j&1]
            gates.append(reduce(xor,(mix[i] for i in mask)))
            assert gates[-1]^reduce(xor,(gates[i] for i in mask))==sum(Q[i] for i in mask)
        assert rank(gates)+n-rank(gates+Q)==b
        assert all(rank(gates+[q])>rank(gates) for q in Q)

def layout(x,y):
    # Framed v3 with x,y three-bit integers. Sites in 1-based order
    # zero, x1,x2,x3,y1,y2,y3, two compressed outputs, then complements.
    def header(k):
        z=bin(k+1)[2:]
        return '1'*len(z)+'0'+z
    checks=[]
    for i,bit in enumerate([0]+[(v>>j)&1 for v in (x,y) for j in range(3)]):
        checks.append(('00'+('001' if bit else '000'),[1,i+1,1,1,1,1,1]))
    for i in range(2):
        checks.append(('10'+'10110',[8+i,1,1,5+i,6+i,2+i,3+i]))
    for i in range(1,10):
        checks.append(('00'+'011',[1,i,i+9,1,1,1,1]))
    return (''.join(map(header,(18,18,25,9,2)))+'0000'*18+
            ''.join(op+''.join(format(a,'05b') for a in add) for op,add in checks))

def verify_frames():
    for x,y in product(range(8),repeat=2):
        raw=layout(x,y)
        at=0
        def get(n):
            nonlocal at
            at+=n
            return raw[at-n:at]
        def read():
            n=0
            while get(1)=='1':
                n+=1
            return int(get(n),2)-1
        m,h,X,Y,Z=[read() for _ in range(5)]
        assert get(4*m)=='0'*(4*m)
        checks=[]
        for _ in range(h):
            size={'00':3,'10':5}[get(2)]
            op=get(size)
            addr=[int(get(m.bit_length()),2) for _ in range(7)]
            assert all(1<=i<=m for i in addr)
            checks.append((op,addr))
        assert at==len(raw)
        hits=[]
        # Complement checks force the other nine coordinates.
        for low in range(512):
            w=[None]+[(low>>j)&1 for j in range(9)]+[1-((low>>j)&1) for j in range(9)]
            ones=sum(w[1:])
            if (m-ones+16,ones,2)!=(X,Y,Z):
                continue
            for op,addr in checks:
                i,a,b,c,d,s,r=[w[j] for j in addr]
                if op=='011':
                    ok=a!=b
                elif op in ('000','001'):
                    ok=a==int(op,2)
                else:
                    assert op=='10110'
                    ok=i==int(op[1+2*(c if s else a)+(d if r else b)])
                if not ok:
                    break
            else:
                hits.append(w[8:10])
        f=x&y
        assert hits==[[parity(f&3),parity(f&6)]]

def raw_basis():
    # Exhaust the 2-gate zero-slack case in raw-operand coordinates.
    # Any correct common-radical-zero target requires both gate columns used.
    count=0
    for c1,c2,c3,c4,p,q in product(range(2),repeat=6):
        for a,b in product((1,2,3),repeat=2):
            T=[]
            for t in range(16):
                x,y,u,v=[(t>>i)&1 for i in range(4)]
                g=(x^c1)&(y^c2)
                h=(u^c3^(g&p))&(v^c4^(g&q))
                T.append(a*g^b*h)
            for j in range(4):
                for t in range(16):
                    if (t>>j)&1:
                        T[t]^=T[t^(1<<j)]
            assert all(not T[t] for t in range(16) if t.bit_count()>2)==(p==q==0)
            count+=1
    return count

if __name__=='__main__':
    print('Leaf/support comparisons:',leaf_test(3))
    print('Character/translation tests:',matrix_test())
    print('Two-gate normal forms:',raw_basis())
    slack()
    verify_frames()
    print('Five slack tests and 64 literal v3 frames passed')
