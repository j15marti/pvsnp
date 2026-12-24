"""OTR-345-v4 reference decoder and exhaustive small controls. Python 3.10+."""
from itertools import product

def encode(rows):
    m = len(rows)
    assert m >= 2
    w = (m-1).bit_length()
    out = '1'*m+'0'
    for row in rows:
        if isinstance(row, int):
            assert row in (0,1)
            out += '0'+str(row)
        else:
            j,k,t = row
            assert 0 <= j < m and 0 <= k < m and 0 <= t < 16
            out += f'1{j:0{w}b}{k:0{w}b}{t:04b}'
    return out

def decode(s):
    if set(s)-set('01') or '0' not in s:
        raise ValueError('bad frame')
    m = s.index('0')
    if m < 2:
        raise ValueError('bad size')
    p,w = m+1,(m-1).bit_length()
    def read(n):
        nonlocal p
        if p+n > len(s):
            raise ValueError('short')
        p += n
        return int(s[p-n:p],2)
    rows = []
    for _ in range(m):
        if not read(1):
            rows.append(read(1))
        else:
            j,k,t = read(w),read(w),read(4)
            if max(j,k) >= m:
                raise ValueError('address')
            rows.append((j,k,t))
    if p != len(s):
        raise ValueError('trailing')
    return rows

def F(rows,a):
    def val(row):
        if isinstance(row,int):
            return row
        j,k,t = row
        return (t >> (3-2*a[j]-a[k])) & 1
    return tuple(map(val,rows))

def xor(a,b):
    return tuple(x^y for x,y in zip(a,b,strict=True))

def routes(a):
    # First two rows have no incoming route.
    r = [None,None]
    for i in range(2,len(a)):
        w = (i-1).bit_length()
        v = sum(a[i-1-j] << j for j in range(w))
        r.append(0 if a[i] else (1 if i%2==0 or a[i-1]==0 else 1+v%(i-1)))
    return r

def fifth(rows,a,b):
    e = b
    return xor(F(rows,a),tuple(0 if j is None else e[j] for j in routes(a)))

def complete(rows,a,omit):
    if omit == 5:
        return a,a,a
    if omit == 4:
        return a,a,fifth(rows,a,a)
    if omit != 3:
        raise ValueError('omit 3, 4 or 5')
    b = []
    for f,j in zip(F(rows,a),routes(a)):
        b.append(f if j is None else f^b[j])
    return a,tuple(b),tuple(b)

def verify(s,witness):
    rows = decode(s)
    if len(witness)!=5*len(rows) or set(witness)-set('01'):
        return False
    a,b,c,d,e = [tuple(map(int,witness[i::5])) for i in range(5)]
    return not any(d+e) and a==b==c==fifth(rows,a,b)

def compile_sat(n,gates,output):
    # Gates are (earlier wire, earlier wire, truth table integer).
    rows = [(i,i,3) for i in range(n)]
    for j,k,t in gates:
        assert 0<=j<len(rows) and 0<=k<len(rows)
        rows.append((j,k,t))
    assert 0<=output<len(rows)
    rows.append((output,len(rows),8)) # NOR(output, own bit)
    padded = [0,0]
    for j,k,t in rows:
        padded.extend([0,(3+2*j,3+2*k,t)])
    return encode(padded)

def check(rows):
    s = encode(rows)
    assert rows == decode(s)
    m = len(rows)
    bits = list(product(range(2),repeat=m))
    detected = set()
    counts = [0]*4
    for a in bits:
        delta = xor(fifth(rows,a,a),fifth(rows,a,(1-a[0],)+a[1:]))
        assert delta[2:]==a[2:]
        detected.add(delta)
        for b in bits:
            result = fifth(rows,a,b)
            for c in bits:
                checks = [a==b,b==c,c==result]
                for i,omit in enumerate((3,4,5)):
                    if all(checks[:i]+checks[i+1:]):
                        counts[i] += 1
                        assert complete(rows,a,omit)==(a,b,c)
                counts[3] += int(all(checks))
        packed = ''.join(str(x)*3+'00' for x in a)
        assert verify(s,packed)==(a==fifth(rows,a,a))
    assert len(detected)==2**(m-2) and counts[:3]==[2**m]*3
    print(m,len(s),counts,len(detected))

if __name__=='__main__':
    check([0,0,0,1,0,1])
    check([(0,0,3),(1,1,3),1,0,1,(1,4,6)])
    for t,expected in [(1,1),(7,3),(0,0),(6,2)]:
        s=compile_sat(2,[(0,1,t)],2)
        rows=decode(s)
        hits=[a for a in product(range(2),repeat=len(rows)) if a==fifth(rows,a,a)]
        assert len(hits)==expected
        print('SAT table',t,'full witnesses',len(hits))
