from collections import defaultdict, deque
from itertools import product

def build(m, target, sat):
    kinds, edges, door = {}, defaultdict(list), {}
    def node(name,kind):
        assert name not in kinds
        kinds[name]=kind
        return name
    def link(s,t,gate=None,slot=None):
        idx=len(edges[s]); edges[s].append((t,gate,slot))
        if gate is not None: door[(s,idx)]=gate
    ports=[node(('port',i),'port') for i in range(2)]
    entry=node(('entry',),'merge')
    for i,p in enumerate(ports): link(p,entry,slot=i)
    inj=[node(('inject',i),'Y') for i in range(1,m+1)]
    A={(i,j):node(('A',i,j),'Y') for i in range(m) for j in range(m+1)}
    B={(i,j):node(('B',i,j),'Y') for i in range(m) for j in range(m+1)}
    C={(i,j):node(('C',i,j),'Y') for i in range(m) for j in range(m+1)}
    E={(i,j):node(('E',i,j),'Y') for i in range(m) for j in range(m+1)}
    M={(i,j):node(('M',i,j),'merge') for i in range(m) for j in range(m+1)}
    F=[node(('final',j),'Y') for j in range(m+1)]
    link(entry,inj[0]);
    for i,s in enumerate(inj,1):
        link(s,A[0,i],(('I',i),0,1))
        link(s,inj[i] if i<m else A[0,0])
    for i in range(m):
        for j in range(m+1):
            a,b,c,e=A[i,j],B[i,j],C[i,j],E[i,j]
            link(a,b,(('P',i),1,1));link(a,c)
            j1=(j+(1!=target[i]))%(m+1)
            j0=(j+(0!=target[i]))%(m+1)
            link(b,M[i,j1],(('N',i),1,0),1);link(b,node(('failB',i,j),'failure'))
            link(c,e,(('P',i),1,0));link(c,node(('failC',i,j),'failure'))
            link(e,M[i,j0],(('N',i),1,1),0);link(e,node(('failE',i,j),'failure'))
            link(M[i,j],A[i+1,j] if i+1<m else F[j])
    # success collector with binary merges; no legal continuation from a failure sink.
    collector=[node(('leaf',j),'corridor') for j in range(m+1)]
    for j,s in enumerate(F):
        link(s,collector[j],(('H',),int(sat and j==0),1));link(s,node(('failF',j),'failure'))
    k=0
    while len(collector)>1:
        nxt=[]
        for i in range(0,len(collector),2):
            if i+1==len(collector):nxt.append(collector[i]);continue
            t=node(('collect',k),'merge');k+=1
            link(collector[i],t,slot=0);link(collector[i+1],t,slot=1);nxt.append(t)
        collector=nxt
    t=node(('exit',),'success');link(collector[0],t)
    indeg=defaultdict(int)
    for s,outs in edges.items():
        for v,_,_ in outs:indeg[v]+=1
    assert len(door)==4*m*m+6*m+1
    for s,kind in kinds.items():
        outs=edges[s]
        assert indeg[s]+len(outs)<=3
        if kind=='Y': assert indeg[s]==1 and len(outs)==2 and outs[0][1] is not None and outs[1][1] is None
        elif kind=='merge':assert indeg[s]==2 and len(outs)==1 and outs[0][1] is None
        elif kind in ('success','failure'):assert not outs
        else:assert len(outs)==1 and outs[0][1] is None
    deg=dict(indeg);queue=deque(s for s in kinds if deg.get(s,0)==0);seen=0
    while queue:
        s=queue.popleft();seen+=1
        for v,_,_ in edges[s]:
            deg[v]-=1
            if not deg[v]:queue.append(v)
    assert seen==len(kinds)
    return kinds,edges,door,ports

def simulate(graph,word,abort=None,port=0):
    kinds,edges,doors,ports=graph
    bits={d:g[1] for d,g in doors.items()}; commitments={}; crossed=set()
    s=ports[port];slot=None;trace=[];clock=0
    while True:
        kind=kinds[s];outs=edges[s]
        if kind=='Y':
            clock+=1;d=(s,0);label,_,op=doors[d];trace.append(('Y',label,bits[d]))
            if s[0]=='inject':choice=1
            elif s[0]=='A':choice=0 if word[s[1]] else 1
            elif s[0] in ('B','C','E'):choice=1 if abort==(s[0],s[1]) else 0
            else:choice=0 if bits[d] else 1
            if choice==0:
                assert bits[d]==1 and d not in crossed
                if label not in commitments:
                    commitments[label]=op
                    for other,g in doors.items():
                        if other!=d and g[0]==label and other not in crossed:bits[other]=op
                bits[d]=0;crossed.add(d)
            s,_,slot=outs[choice]
        elif kind in ('success','failure'):
            trace.append((kind,));return trace,clock
        else:
            trace.append((kind,slot) if kind=='merge' else (kind,))
            s,_,slot=outs[0]

def check():
    full=early=structures=0
    for m in range(1,6):
        words=list(product((0,1),repeat=m));base=build(m,(0,)*m,False);structures+=1
        for target in words:
            alt=build(m,target,True);structures+=1
            for word in words:
                for port in (0,1):
                    ref,clock=simulate(base,word,port=port)
                    got,cost=simulate(alt,word,port=port)
                    assert clock==cost==m+sum(2 if a else 3 for a in word)+1
                    if word==target:
                        assert got[-1]==('success',) and got[:len(ref)-2]==ref[:-2]
                        assert got[len(ref)-2]==('Y',('H',),1) and ref[-2]==('Y',('H',),0)
                    else:assert got==ref
                    full+=1
                    for i,a in enumerate(word):
                        for stage in (('B',) if a else ('C','E')):
                            x,c=simulate(base,word,(stage,i),port)
                            y,d=simulate(alt,word,(stage,i),port)
                            assert x==y and c==d and x[-1]==('failure',)
                            early+=1
    print(f'{structures} graph checks, {full} complete transcript pairs, {early} early-failure pairs; all passed')
if __name__=='__main__':check()
