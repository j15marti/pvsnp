"""Construct Boolean DAGs for the forced-bit/SAT reductions. Python 3.10+.
Run python3 GCR_forced_bit.py to check the finite examples.
The small reference SAT module expands its truth table. It is exponential.
Replace it with a supplied gate builder to test a different circuit family.
"""
from itertools import product
import json
import argparse

class DAG:
    def __init__(self):
        self.nodes = [('CONST', 0), ('CONST', 1)]
        self.cache = {}
    def inp(self, name):
        self.nodes.append(('INPUT', name))
        return len(self.nodes)-1
    def gate(self, op, a, b=None):
        if op == 'NOT':
            if a < 2: return 1-a
            if self.nodes[a][0] == 'NOT': return self.nodes[a][1]
            key = (op, a)
        else:
            assert op in ('AND','OR')
            a,b = sorted((a,b))
            if a==b: return a
            if a<2:
                if op=='AND': return b if a else 0
                return 1 if a else b
            key = (op,a,b)
        if key not in self.cache:
            self.cache[key] = len(self.nodes)
            self.nodes.append(key)
        return self.cache[key]
    def neg(self,a): return self.gate('NOT',a)
    def fold(self, op, wires):
        w = list(wires)
        if not w: return int(op=='AND')
        while len(w)>1:
            w = [self.gate(op,w[i],w[i+1]) for i in range(0,len(w)-1,2)] + (w[-1:] if len(w)%2 else [])
        return w[0]
    def evaluate(self, inputs):
        vals = []
        it = iter(inputs)
        for op,*args in self.nodes:
            if op=='CONST': v = args[0]
            elif op=='INPUT': v = next(it)
            elif op=='NOT': v = 1-vals[args[0]]
            elif op=='AND': v = vals[args[0]] & vals[args[1]]
            elif op=='OR': v = vals[args[0]] | vals[args[1]]
            else: raise ValueError(op)
            vals.append(v)
        return vals

def verify(d, rows, x):
    # Each row is a clause. Columns 2i and 2i+1 enable x_i and NOT x_i.
    literals = [w for a in x for w in (a,d.neg(a))]
    return d.fold('AND',(d.fold('OR',(d.gate('AND',b,l) for b,l in zip(row,literals)))
                         for row in rows))

def pin(d,n,i,w):
    row = [0]*(2*n)
    row[2*i:2*i+2] = [w,d.neg(w)]
    return row

def reference_sat(d, rows):
    n = len(rows[0])//2
    return d.fold('OR',(verify(d,rows,x) for x in product((0,1),repeat=n)))

def predictor_from_sat(sat, prefer=1):
    # i is a hardwired query index. Off promise either convention is legal.
    def predict(d,rows,i):
        w = sat(d,rows+[pin(d,len(rows[0])//2,i,prefer)])
        return w if prefer else d.neg(w)
    return predict

def sat_from_predictor(d,rows,predict):
    n = len(rows[0])//2
    tautology = [1,1]+[0]*(2*n-2)
    prefix = []
    x = []
    for i in range(n):
        query = rows+prefix+[tautology]*(n-i)
        bit = predict(d,query,i)
        x.append(bit)
        prefix.append(pin(d,n,i,bit))
    return x,verify(d,rows,x)

def build(n,m,predict):
    assert n>=1 and m>=1
    d = DAG()
    rows = [[d.inp(f'c{i}_{j}') for j in range(2*n)] for i in range(m)]
    x,out = sat_from_predictor(d,rows,predict)
    return d,x,out

def check(n,m):
    models = [build(n,m,predictor_from_sat(reference_sat,b)) for b in (0,1)]
    counts = [0,0]
    by_forced = [0,0,0]
    for bits in product((0,1),repeat=2*n*m):
        good = set()
        for a in product((0,1),repeat=n):
            if all(any(bits[2*n*i+2*j+1-a[j]] for j in range(n)) for i in range(m)):
                good.add(a)
        counts[bool(good)] += 1
        if good:
            first = {a[0] for a in good}
            by_forced[2 if len(first)==2 else min(first)] += 1
        for d,x,out in models:
            v = d.evaluate(bits)
            assert v[out]==int(bool(good))
            if good: assert tuple(v[t] for t in x) in good
    print(f'n={n} m={m} UNSAT,SAT={counts} first forced 0,1,free={by_forced}')
    for b,(d,x,out) in enumerate(models):
        print('prefer',b,'gates',len(d.nodes)-2-2*n*m,'witness',x,'accept',out)
    return models[1]

if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--export',help='write the n=3,m=2 netlist as JSON')
    args=parser.parse_args()
    check(2,2)
    d,x,out=check(3,2)
    if args.export:
        with open(args.export,'w') as f:
            json.dump(dict(n=3,m=2,nodes=d.nodes,witness=x,accept=out),f,indent=1)
