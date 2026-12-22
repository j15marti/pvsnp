#!/usr/bin/env python3
"""Exhaustive finite semantic checks, and two literal gate-list/CNF miters."""
from itertools import product
from pathlib import Path
import json

HERE=Path(__file__).resolve().parent
states=banks=exact=0
for v in range(1,4):
    levels=[[''.join(x) for x in product('01',repeat=i)] for i in range(v+1)]
    inner=sum(levels[:-1],[]); leaves=levels[-1]; nodes=inner+leaves
    for flags in product((0,1),repeat=len(nodes)):
        C=dict(zip(nodes,flags)); sat=[q for q in leaves if C[q]]
        if any(C[p] and not (C[p+'0'] or C[p+'1']) for p in inner): continue
        states+=1
        def defect(D):return {(p,b) for p in inner for b in '01' if not D[p] and D[p+b]}
        old=defect(C); parents={p for p,b in old}
        maximal={p for p in parents if not any(q!=p and q.startswith(p) for q in parents)}
        minsize=len(sat)+1
        for bits in product((0,1),repeat=len(sat)):
            bank=[a for a,k in zip(sat,bits) if k]
            E={p:any(a.startswith(p) for a in bank) for p in nodes}
            D={p:C[p] or E[p] for p in nodes}
            new=defect(D)
            assert new=={(p,b) for p,b in old if not E[p]}
            assert all(not D[p] or any(a.startswith(p) for a in sat) for p in nodes)
            assert all(not D[p] or D[p+'0'] or D[p+'1'] for p in inner)
            assert (not new)==all(bool(D[p])==any(a.startswith(p) for a in sat) for p in nodes)
            if not new: minsize=min(minsize,len(bank))
            banks+=1
        assert minsize==len(maximal);exact+=1
print('One-sided states:',states)
print('Bank augmentation cases:',banks)
print('Exact minima:',exact)

# Fixed genuine width-three F=(x1 or x2 or x3). Circuit inputs are a binary
# length (0..3), canonical padded prefix a1,a2,a3, and the edge choice b.
class Circuit:
    def __init__(self): self.inputs=['l1','l0','a1','a2','a3','b']; self.gates=[]
    def gate(self,op,*args):
        idx=len(self.inputs)+len(self.gates)+1;self.gates.append((idx,op,args));return idx
    def NOT(self,a):return self.gate('NOT',a)
    def AND(self,a,b):return self.gate('AND',a,b)
    def OR(self,a,b):return self.gate('OR',a,b)
    def all(self,*xs):
        q=xs[0]
        for x in xs[1:]:q=self.AND(q,x)
        return q
    def any(self,*xs):
        q=xs[0]
        for x in xs[1:]:q=self.OR(q,x)
        return q
    def trace(self,values):
        d=dict(enumerate(values,start=1))
        for z,op,ar in self.gates:
            a=d[ar[0]];d[z]=(1-a if op=='NOT' else (a&d[ar[1]] if op=='AND' else a|d[ar[1]]))
        return d
    def cnf(self,out):
        clauses=[]
        for z,op,ar in self.gates:
            a=ar[0]
            if op=='NOT':clauses.extend([[-z,-a],[z,a]])
            elif op=='AND':
                b=ar[1];clauses.extend([[-z,a],[-z,b],[z,-a,-b]])
            else:
                b=ar[1];clauses.extend([[z,-a],[z,-b],[-z,a,b]])
        return clauses+[[out]]
    def write(self,name,out):
        clauses=self.cnf(out)
        (HERE/(name+'.cnf')).write_text('p cnf %d %d\n'%(len(self.inputs)+len(self.gates),len(clauses))+''.join(' '.join(map(str,c))+' 0\n' for c in clauses))
        (HERE/(name+'.json')).write_text(json.dumps({'inputs':self.inputs,'gates':self.gates,'output':out,'source_formula':[[1,2,3]]},indent=2)+'\n')

# Build explicit C(parent), C(child), and validity on all possible legal edges.
for repaired in (False,True):
    G=Circuit();l1,l0,a1,a2,a3,b=range(1,7)
    k0=G.all(G.NOT(l1),G.NOT(l0));k1=G.all(G.NOT(l1),l0);k2=G.all(l1,G.NOT(l0));k3=G.all(l1,l0)
    valid=G.any(G.all(k0,G.NOT(a1),G.NOT(a2),G.NOT(a3)),G.all(k1,G.NOT(a2),G.NOT(a3)),G.all(k2,G.NOT(a3)))
    parent=G.AND(k3,G.any(a1,a2,a3));child=G.AND(k2,G.any(a1,a2,b))
    if repaired:parent=G.OR(parent,G.NOT(k3));child=G.OR(child,G.OR(k0,k1))
    out=G.all(valid,G.NOT(parent),child);name='repaired' if repaired else 'defective';G.write(name,out)
    accepted=0;cnf=G.cnf(out)
    for raw in product((0,1),repeat=6):
        tr=G.trace(raw);sat=all(any(bool(tr[abs(l)])==(l>0) for l in c) for c in cnf)
        assert sat==bool(tr[out]);accepted+=sat
    assert accepted==(0 if repaired else 7)
    print(name,'miter:',len(G.gates),'gates;',len(cnf),'clauses;',accepted,'accepted primary assignments')
print('All finite checks passed; no test establishes infinite defects.')
