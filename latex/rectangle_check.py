"""Finite tests of synchronized rectangles, including all monotone two-bit seeds."""
from itertools import product
def masks(n):
    return list(product((0,1),repeat=n))
def test(f,g,X):
    # independent brute force through row and column supports
    return any(f(u) and g(v) and all(not (a and b) or X[i][j]
                for i,a in enumerate(u) for j,b in enumerate(v))
                for u in masks(len(X)) for v in masks(len(X[0])))
def maj(x,y,z): return int(x+y+z>=2)
def restrictions():
    n=0
    for gt in product((0,1),repeat=2):
        def g(v): return (0,*gt,1)[2*v[0]+v[1]]
        for rows in product(masks(2),repeat=3):
            ans=test(lambda a:maj(*a),g,rows)
            x,y,z=rows
            if x==(1,1) and y==(0,0): assert ans==g(z)
            if y==(0,0) and z==(1,1): assert ans==g(x)
            if x==(1,1) and z==(0,0): assert ans==g(y)
            n+=1
    return n
def recursive():
    # T1 on three row blocks of two rows. Seed is AND or OR on two bits.
    n=0
    for f,g in product((all,any),repeat=2):
        def tree(a): return maj(f(a[:2]),f(a[2:4]),f(a[4:]))
        zero=((0,0),)*2
        one=((1,1),)*2
        for block in product(masks(2),repeat=2):
            for z in masks(2):
                uniform=tuple((a,a) for a in z)
                assert test(tree,g,one+zero+uniform)==f(z)
                if f(z):
                    assert test(tree,g,block+zero+uniform)==test(f,g,block)
                else:
                    assert test(tree,g,one+block+uniform)==test(f,g,block)
                n+=2
    return n
if __name__=='__main__':
    print("Small matrices:",restrictions())
    print("Recursive identities:",recursive())
    X=((1,0),(0,1))
    assert all(map(any,X)) and not test(all,any,X)
    print("Independent-row shortcut fails as predicted.")
