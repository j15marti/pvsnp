from random import Random
from functools import lru_cache
from collections import deque
rng=Random(6102026)
S,F=-1,-2

def test(n, groups, init, sign, edges, ports):
    # DAG: a future door has not been crossed, so group commitment suffices.
    def obs(s):
        i,c=s
        if i<0:return ('S' if i==S else 'F',)
        return (groups[i],init[i] if c[groups[i]]<0 else c[groups[i]])
    def step(s,a):
        i,c=s
        if i<0 or (a==1 and obs(s)[1]==0):return None
        if a==1 and c[groups[i]]<0:
            c=list(c);c[groups[i]]=sign[i];c=tuple(c)
        return edges[i][a],c
    roots=[(i,(-1,)*(1+max(groups))) for i in ports]
    @lru_cache(None)
    def sig(s,l):
        o=obs(s)
        if not l:return (o,)
        return (o,)+tuple(None if step(s,a) is None else sig(step(s,a),l-1) for a in (0,1))
    layers=[set(roots)]
    for i in range(n):layers.append({t for s in layers[-1] for a in (0,1) if (t:=step(s,a)) is not None})
    full=[{sig(s,n) for s in layer} for layer in layers]
    L=next(l for l in range(n+1) if all(len({sig(s,l) for s in layer})==len(f) for layer,f in zip(layers,full)))
    R=sum(map(len,full))
    # Learner receives only replay observations. It never accesses state keys.
    attempts=clock=0
    def replay(p,w):
        nonlocal attempts,clock
        attempts+=1;s=roots[p];trace=[obs(s)]
        for a in w:
            t=step(s,a)
            if t is None:trace.append(('STOP',));break
            clock+=1;s=t;trace.append(obs(s))
        return tuple(trace)
    def fingerprint(p,w):
        from itertools import product
        return tuple(replay(p,w+v)[len(w):] for v in product((0,1),repeat=L))
    # The suffix starts with current observation (index len(w)).
    found={}; todo=deque(); accepting=False
    def add(p,w):
        nonlocal accepting
        f=fingerprint(p,w);key=(len(w),f)
        if key not in found:found[key]=(p,w);todo.append(key)
        if f[0][0]==('S',):accepting=True
    for p in range(len(ports)):add(p,())
    while todo:
        key=todo.popleft();p,w=found[key];o=key[1][0][0]
        if o[0] in ('S','F'):continue
        for a in (0,1):
            if a==0 or o[1]:add(p,w+(a,))
    assert accepting==any(s[0]==S for layer in layers for s in layer)
    assert len(found)==R
    assert attempts<=(len(ports)+2*R)*(1<<L)
    assert clock<=n*attempts
    return R,L,attempts,clock

def main():
    count=totalR=totalA=totalC=0;maxL=0
    for n in range(1,9):
        for _ in range(500):
            groups=[rng.randrange(min(n,4)) for i in range(n)]
            init=[rng.randrange(2) for i in range(n)]
            sign=[rng.randrange(2) for i in range(n)]
            edges=[tuple(rng.choice([S,F]+list(range(i+1,n))) for _ in range(2)) for i in range(n)]
            ports=[0,rng.randrange(n)]
            R,L,A,C=test(n,groups,init,sign,edges,ports)
            count+=1;totalR+=R;totalA+=A;totalC+=C;maxL=max(maxL,L)
    print(dict(cases=count,quotient_states=totalR,replays=totalA,traversed_splits=totalC,max_radius=maxL,discrepancies=0))
if __name__=='__main__':main()
