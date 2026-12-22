from itertools import product
q=4
sets=[frozenset(i for i in range(q) if m>>i&1) for m in range(1<<q)]
n=0
for A,B,J,u in product(sets,sets,product(range(q),repeat=q),range(q)):
    valid=u in A and all(J[r] in A-{u} for r in B) and len({J[r] for r in B})==len(B)
    bad=u not in A or any(J[r] not in A or J[r]==u for r in B) or any(r!=t and J[r]==J[t] for r in B for t in B)
    assert valid==(not bad) and (not valid or len(B)<len(A)); n+=1
print('Injection miter cases:',n)
P=['','0','1','00','01','10','11']; leaves=P[3:]; n=k=0
for bits,outs in product(product(range(2),repeat=4),product(range(2),repeat=7)):
    V=dict(zip(leaves,bits)); C=dict(zip(P,outs))
    def target(D,p): return V[p] if p in leaves else D[p+'0']|D[p+'1']
    def defects(D): return {p for p in P if D[p]!=target(D,p)}
    actual={p:int(any(v for l,v in V.items() if l.startswith(p))) for p in P}
    old=defects(C); assert (not old)==(C==actual); n+=1
    for node in old:
        D=C.copy()
        for i in range(len(node),-1,-1):
            p=node[:i]; D[p]=target(D,p)
        assert defects(D)<old; k+=1
print('Prefix correctness cases:',n,'; strict repairs:',k)
print('All checks passed; finite audit only.')
