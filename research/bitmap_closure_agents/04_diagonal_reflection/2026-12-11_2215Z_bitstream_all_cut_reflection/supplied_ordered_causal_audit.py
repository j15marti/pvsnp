import random
from fractions import Fraction as F
rng=random.Random(20261211)
# Rows are bit masks. Matrix is tuple of row masks. Column vector is bit mask.
def dot(a,b):return (a&b).bit_count()%2
def rowmul(a,M):
    z=0
    for i,b in enumerate(M):
        if a>>i&1:z^=b
    return z
def mul(A,B):return tuple(rowmul(a,B) for a in A)
def apply(M,z):return sum(dot(a,z)<<i for i,a in enumerate(M))
def greedy(rows):
    piv={};out=[]
    for row,tag,pos in rows:
        x=row
        while x:
            j=x.bit_length()-1
            if j in piv:x^=piv[j]
            else:piv[j]=x;out.append((row,tag,pos));break
    return out
def summary(nodes,d):
    S=[]
    for node in nodes:
        if node[0]=='L':
            _,M,events=node;S.append((M,greedy((r,t,i) for i,(r,t) in enumerate(events)),len(events)))
        else:
            _,i,j=node;A,R,h=S[i];B,P,k=S[j]
            S.append((mul(B,A),greedy(R+[(rowmul(r,A),t,h+p) for r,t,p in P]),h+k))
    return S[-1]
def expand(nodes):
    words=[]
    for node in nodes:
        if node[0]=='L':words.append([node[1:]])
        else:words.append(words[node[1]]+words[node[2]])
    return words[-1]
def literal(word,z):
    pos=0;first=None
    for M,events in word:
        for r,t in events:
            if first is None and dot(r,z):first=(t,pos)
            pos+=1
        z=apply(M,z)
    return z,first
def contracted(S,z):
    M,rows,h=S
    return apply(M,z),next(((t,p) for r,t,p in rows if dot(r,z)),None)
counts={'grammars':0,'seed_pair_evaluations':0,'guarded_conflict_tests':0,'singular_leaf_controls':0,'symbolic_key_specializations':0}
for _ in range(800):
    d=rng.randrange(1,8);nodes=[]
    for j in range(4):
        M=tuple(rng.randrange(1<<d) for _ in range(d))
        events=[(rng.randrange(1<<d),rng.choice(['receive','reply','public'])) for _ in range(rng.randrange(1,5))]
        nodes.append(('L',M,events))
        if not all(apply(M,z)!=0 for z in range(1,1<<d)):counts['singular_leaf_controls']+=1
    for j in range(4,12):nodes.append(('C',rng.randrange(j),rng.randrange(j)))
    S=summary(nodes,d);word=expand(nodes)
    count1=count2=0;mask=rng.randrange(1<<d)
    for z in range(1<<d):
        a=literal(word,z);b=contracted(S,z);assert a==b
        counts['seed_pair_evaluations']+=1
        if dot(mask,z)==0:
            count1+=a[1] is not None and a[1][0]=='reply';count2+=b[1] is not None and b[1][0]=='reply'
    assert count1==count2;counts['guarded_conflict_tests']+=1;counts['grammars']+=1
# symbolic key: specialize shared key to different matrices and rows, preserving same topology
for _ in range(100):
    d=4
    table=[[(tuple(rng.randrange(16) for i in range(d)),[(rng.randrange(16),rng.choice(['receive','reply'])) for i in range(2)]) for key in range(8)] for leaf in range(3)]
    for key in range(8):
        nodes=[('L',*t[key]) for t in table]+[('C',0,1),('C',3,2),('C',4,3)]
        S=summary(nodes,d);word=expand(nodes)
        for z in range(16):assert literal(word,z)==contracted(S,z)
        counts['symbolic_key_specializations']+=1
# binary horizon repeated doubling, late first differing row
nodes=[('L',(1,2),[(1,'receive')]),('L',(1,2),[(2,'reply')])]
idx=0
for _ in range(100):nodes.append(('C',idx,idx));idx=len(nodes)-1
nodes.append(('C',idx,1));S=summary(nodes,2)
assert S[2]==2**100+1 and contracted(S,2)==(2,('reply',2**100))
# BW exact tree
c=F(623,500);e=F(623,1000);A=(F(1),c+e-1,1)
def rho(x):return c*(c+x[2]*e)*x[1]/(c+e)
def B(x,y):return (max(x[0],rho(x)*y[0]),1/(1/((c+e)*x[0])+1/(rho(x)*y[1])),y[2]+1)
X=B(A,A);Y=B(B(X,X),B(X,A));Z=B(Y,Y);T=B(Z,Z)
assert rho(T)<1 and c*T[0]*e<1
print(counts);print('huge horizon',S[2], 'retained rows',S[1]);print('BW',T,'rho',float(rho(T)),'c mu eps',float(c*T[0]*e))
# native fixed prefix control: bit flag, two equal registers, Thue-Morse loop.
# h=payload length, k=floor(log2(h+1)) for the finite test.
ct={'native_external_payloads':0,'native_accepting_co_source':0,'native_branch_checks':0,'causal_hardness_truth_tables':0}
for h in range(1,9):
    k=(h+1).bit_length()-1
    # homogeneous state (x,y,one); mismatch observation before update
    nodes=[('L',(1,2,4),[(3,'violation')]),('L',(5,6,4),[(3,'violation')])]
    a,b=0,1
    for j in range(k):
        nodes.extend([('C',a,b),('C',b,a)]);a,b=len(nodes)-2,len(nodes)-1
    nodes.append(('C',a,0));S=summary(nodes,3)
    word=expand(nodes);assert [int(M[0]==5) for M,_ in word[:-1]]==[i.bit_count()%2 for i in range(1<<k)]
    for payload in range(1<<h):
        flag=payload&1;co=True
        for seed in (0,1):
            z=4+3*seed;x=y=seed
            for i in range(1<<k):x^=i.bit_count()%2;y^=i.bit_count()%2
            assert contracted(S,z)==(4+x+2*y,None)
            accept=flag or (x!=y);co &= not accept;ct['native_branch_checks']+=1
        assert co==(flag==0);ct['native_external_payloads']+=1;ct['native_accepting_co_source']+=co
# Any nonzero C causes first-reply conflict for generator b*C(z).
for C in range(16):
    replies=[b*((C>>z)&1) for z in range(4) for b in (0,1)]
    assert (len(set(replies))==1)==(C==0);ct['causal_hardness_truth_tables']+=1
print(ct)
