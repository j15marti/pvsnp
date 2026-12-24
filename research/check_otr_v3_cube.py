"""Framed OTR-345-v3 cube compiler, standard library Python 3."""
from itertools import product
from collections import Counter

def compile_cube(u,gates):
    # Zero-based circuit wires, last wire is output.
    g=u+len(gates)
    assert u>=1
    p=g+2
    r=1<<(p.bit_length()-1)
    d=p+r
    checks=[]
    def add(op,i=1,a=1,b=1,c=1,e=1,s=1,t=1):
        checks.append((op,(i,a,b,c,e,s,t)))
    def X(j):return 2*j+1
    for j in range(3*d):
        a=X(j)
        add('011',a=a,b=a+1)
        add('0011',a+1,a)
        add('01100',a+1,a)
    for j in range(d):
        add('010',a=X(j),b=X(d+j))
        add('0010',X(2*d+j),X(d+j))
    for j in range(r):
        for k in range(r.bit_length()-1):
            h=j^(1<<k)
            if j<h:add('010',a=X(p+j),b=X(p+h))
        if j:add('00011',X(2*d+p+j),X(p+j))
        else:add('01111',X(2*d+p))
    ops=[('copy',i,i) for i in range(u)]+gates+[('nor',g-1,g+1),('copy',g,g)]
    for j,(name,a,b) in enumerate(ops):
        if u<=j<g:assert 0<=a<j and 0<=b<j and name in ('and','or','not')
        mode=X(p+j%r)
        off=mode+int(name in ('not','nor'))
        table=dict(copy='0011',nor='1000',**{'and':'0001','or':'0111','not':'1100'})[name]
        add('1'+table,X(2*d+j),off,off,X(a),X(b),mode,mode)
    return p,r,checks

def frame(d,checks):
    def header(k):
        b=bin(k+1)[2:]
        return '1'*len(b)+'0'+b
    m=6*d
    h=Counter(len(op) for op,_ in checks)
    out=[header(k) for k in (m,len(checks),3*d+h[3],3*d+h[4],h[5])]
    out.append('0000'*m)
    for op,addr in checks:
        assert all(1<=a<=m for a in addr)
        out.extend([format(len(op)-3,'02b'),op])
        out.extend(format(a,'0%db'%m.bit_length()) for a in addr)
    return ''.join(out)

def failed(w,checks):
    for op,addr in checks:
        i,a,b,c,d,s,r=(w[j-1] for j in addr)
        if op=='011':ok=a!=b
        elif op=='010':ok=a==b
        elif op=='0011':ok=i!=a
        elif op=='0010':ok=i==a
        else:
            assert len(op)==5
            if op[0]=='1':
                a,b=(c if s else a),(d if r else b)
            ok=i==int(op[1+2*a+b])
        if not ok:yield op

def rails(x):
    return tuple(t for a in x for t in (a,1-a))

if __name__=='__main__':
    p,r,C=compile_cube(1,[])
    d=p+r
    print('frame bits',len(frame(d,C)))
    assert list(failed(rails([0]*(3*d)),C))==['01111']
    counts=Counter()
    for v in product(range(2),repeat=3*d):
        bad={len(op) for op in failed(rails(v),C)}
        for key in ('3','4','5','34','35','45','345'):
            if all(int(k) not in bad for k in key):counts[key]+=1
    print(counts)
    assert [counts[k] for k in ('3','4','5','34','35','45','345')]==[512,1024,1024,16,16,32,1]
    for name,hits in [('and',1),('or',3),('not',2)]:
        p,r,C=compile_cube(2,[(name,0,1)])
        d=p+r
        assert sum(not any(failed(rails(x*3),C)) for x in product(range(2),repeat=d))==hits
    for r in (2,4,8,16):
        edges=[(i,i^(1<<k)) for i in range(r) for k in range(r.bit_length()-1) if i<(i^(1<<k))]
        for x in product(range(2),repeat=r):
            u=sum(x)
            assert r*sum(x[i]!=x[j] for i,j in edges)>=2*u*(r-u)
    print('gate and cube tests passed')
