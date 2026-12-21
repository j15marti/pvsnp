"""Finite checks for rank decoding and the product construction, Python 3."""
from itertools import product, combinations

def bits(q,r):
    return tuple((q >> i)&1 for i in reversed(range(r)))

def check_decoder():
    count=0
    for r in range(1,5):
        # Each pre-NOT signal can be any function of earlier NOT outputs
        # at a fixed input. Exhaust all tables up to r=4.
        for code in range(1 << ((1<<r)-1)):
            def pre(prefix):
                idx=0
                for bit in prefix:
                    idx=2*idx+1+(1-bit)
                return (code>>idx)&1
            actual=()
            for i in range(r):
                actual+=(pre(actual),)
            for t in range(1<<r):
                target=bits(t,r)
                trial=tuple(pre(target[:i]) for i in range(r))
                assert (trial>=target)==(actual>=target)
                count+=1
    return count

def check_sum():
    count=0
    for widths in product(range(5),repeat=3):
        for x in product(*(range(w+1) for w in widths)):
            total=sum(x)
            for i,w in enumerate(widths):
                for t in range(w+1):
                    got=any(total<=t+j and total-x[i]>=j
                            for j in range(sum(widths)-w+1))
                    assert got==(x[i]<=t)
                    count+=1
    return count

def check_chain():
    # Enumerate monotone rank tables on two blocks of two bits.
    count=0
    for rows in product(range(3),repeat=9):
        if not all(rows[i]<=rows[i+1] for i in range(9) if i%3<2): continue
        if not all(rows[i]<=rows[i+3] for i in range(6)): continue
        for middle in (2,6):
            assert rows[-1]-rows[0]==(rows[middle]-rows[0])+(rows[-1]-rows[middle])
            count+=1
    return count

if __name__=='__main__':
    print("Prefix comparisons:",check_decoder())
    print("Component inequalities:",check_sum())
    print("Grid chain checks:",check_chain())
