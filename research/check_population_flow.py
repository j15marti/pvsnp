"""Exhaustively check inputs for sampled normalized circuits. Python 3."""
from itertools import product
from random import Random

def flow(b, gates, outputs):
    from collections import defaultdict
    g = defaultdict(dict)
    def edge(u,v,c):
        g[u][v]=c
        g[v][u]=0
    for i in range(b):
        edge('s',('x',i),1)
        edge(('y',i),'t',1)
    for j,(a,d) in enumerate(gates):
        edge(('in',j),('out',j),4)
        for i in range(b):
            if ((a|d) >> (4*i)) & 15:
                edge(('x',i),('in',j),b+1)
        for i in range(j):
            if ((a|d) >> (4*b+i)) & 1:
                edge(('out',i),('in',j),b+1)
    for j,m in enumerate(outputs):
        for i in range(len(gates)):
            if (m >> (4*b+i)) & 1:
                edge(('out',i),('y',j),b+1)
    f=0
    while True:
        parent={'s':None}
        queue=['s']
        for u in queue:
            for v,c in g[u].items():
                if c and v not in parent:
                    queue.append(v)
                    parent[v]=u
        if 't' not in parent:
            return f
        v='t'
        while v!='s':
            u=parent[v]
            g[u][v]-=1
            g[v][u]+=1
            v=u
        f+=1

def check(b,gates,outputs):
    f=flow(b,gates,outputs)
    hits=0
    for pins in product([1,2,3,4,8,12],repeat=b):
        x=sum(v<<(4*i) for i,v in enumerate(pins))
        def parity(mask):
            return (x & mask).bit_count()%2
        for j,(a,d) in enumerate(gates):
            x |= (parity(a)&parity(d))<<(4*b+j)
        # Defect indicators. First endpoint clean iff both first pins zero.
        hits+=all(parity(m)==int(v>=4) for m,v in zip(outputs,pins))
    assert hits<=5**(b-f)*6**f
    return f,hits

if __name__=='__main__':
    r=Random(711)
    for b in range(2,6):
        # OR of two first-endpoint defects predicts damage (complement
        # of membership). Use the two second-endpoint pins for membership.
        gates=[(4<<(4*i),8<<(4*i)) for i in range(b)]
        out=[(12<<(4*i))|(1<<(4*b+i)) for i in range(b)]
        assert check(b,gates,out)==(b,6**b)
        assert check(b,[],[12<<(4*i) for i in range(b)])==(0,5**b)
        for _ in range(15):
            gates=[tuple(r.getrandbits(4*b+j) for _ in range(2))
                   for j in range(r.randrange(6))]
            out=[r.getrandbits(4*b+len(gates)) for _ in range(b)]
            check(b,gates,out)
    print('68 circuits passed')
