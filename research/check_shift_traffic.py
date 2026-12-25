"""Run with python3 research/check_shift_traffic.py. All tests are finite controls."""
from itertools import product
from collections import Counter
from math import comb


def rows(y,n,m):
    return [(y>>i)&((1<<n)-1) for i in range(m)]


def xor_all(words):
    v=0
    for w in words:
        v ^= w
    return v


def check_distance(n,m,q):
    # Enumerate every mask of rows. The resulting vector has uniform fibers.
    bad=set()
    for j in range(1,1<<m):
        hist=Counter()
        for y in range(1<<(n+m-1)):
            r=rows(y,n,m)
            z=xor_all(r[i] for i in range(m) if j>>i&1)
            hist[z]+=1
            if bin(z).count("1")<=q:
                bad.add(y)
        assert len(hist)==1<<n and set(hist.values())=={1<<(m-1)}
    assert len(bad)<=(2**m-1)*sum(comb(n,i) for i in range(q+1))*2**(m-1)
    return bad


def slices():
    n,m,q=8,2,1
    bad=check_distance(n,m,q)
    tested=0
    for y in set(range(1<<(n+m-1)))-bad:
        r=rows(y,n,m)
        for b in [0,1]:
            # Permute columns to put the swap on X.
            a=[v^3 if b and (v&3) in (1,2) else v for v in r]
            for i in range(n):
                for labels in [(0,),(1,),(0,1)]:
                    hist=Counter(tuple(bin(a[j]&x).count("1")%2 for j in labels)
                                 for x in range(1<<n) if not (x>>i&1))
                    assert len(hist)==1<<len(labels)
                    assert set(hist.values())=={1<<(n-1-len(labels))}
                    tested+=1
    return len(bad),tested


def encoding():
    # Exhaustively decode small linked blocks with the actual OTR-5 bit rule.
    # Also compare each gate with the compatible input tuple in a clique part.
    count=0
    for x0,x1,y0,y1,y2 in product(range(2),repeat=5):
        roles=[]
        def gate(w,a,b):
            roles.append([(w,z,a,b) for z in range(2)])
            return len(roles)
        for i,z in enumerate((x0,x1,y0,y1,y2),1):
            roles.append([("00110",z,i,0)])
        roles.append([("00000",0,0,0),("11110",1,0,0)])
        flip=gate("00010",6,gate("01100",1,2))
        u,v=gate("01100",1,flip),gate("01100",2,flip)
        out=[gate("01100",gate("00010",u,3+j),gate("00010",v,4+j))
             for j in (0,1)]
        t=len(roles)
        b=t.bit_length()
        def enc(s):
            return "".join("01" if c=="1" else "10" for c in s)
        def number(i):
            return enc(format(i,"0%db"%b))
        def marker(i):
            return "0"+"1"*10+"0"+number(i)
        k=len(marker(1))
        p=""
        starts=[]
        for i,opts in enumerate(roles,1):
            starts.append([])
            for w,z,a,c in opts:
                starts[-1].append(len(p)+k)
                p+=marker(i)+w+"".join(str(1-int(j)) for j in marker(i%t+1))
                p+="0"+str(z)+enc("00")+number(a)+enc("00")+number(c)+"01"
        circ=p[-k:]+p
        for i,ps in enumerate(starts,1):
            assert [h for h in range(len(p)-4) if circ[h:h+k]==marker(i)]==ps
        width=len(p)//sum(map(len,roles))
        bit=width&-width
        for swap in (0,1):
            values=[0]
            for i,opts in enumerate(roles,1):
                allowed=[]
                for pos in starts[i-1]:
                    q=pos+5+k
                    z=int(p[q+1])
                    a,c=[int(p[q+3+j*2*(b+2):q+2+(j+1)*2*(b+2):2],2)
                         for j in (0,1)]
                    if i<=5:
                        assert a==i and p[pos:pos+5]=="00110"
                        allowed.append(z)
                    else:
                        tuples=[(l,r,int(p[pos+2*l+r])) for l,r in product(range(2),repeat=2)]
                        if (values[a],values[c],z) in tuples:
                            allowed.append(z)
                if i==6:
                    assert allowed==[0,1]
                    values.append(swap)
                else:
                    assert len(allowed)==1
                    values+=allowed
            h,j=(x1,x0) if swap else (x0,x1)
            assert [values[o] for o in out]==[(h&y0)^(j&y1),(h&y1)^(j&y2)]
            for o in out:
                p0,p1=starts[o-1]
                assert ((p0^p1)&bit)==bit
            count+=1
    return count


if __name__=="__main__":
    bad,tests=slices()
    print("bad masks out of 512:",bad,"uniform projection tests:",tests,
          "linked selections:",encoding())
