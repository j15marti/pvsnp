import random, collections
rng=random.Random(20261213)
def span(bs):
    v=[0]
    for b in bs:v += [x^b for x in v]
    return v
def basis(cols):
    p={}
    for v in cols:
        for h in sorted(p):
            if v>>h&1:v^=p[h]
        if v:
            h=(v&-v).bit_length()-1
            for j in list(p):
                if p[j]>>h&1:p[j]^=v
            p[h]=v
    return tuple(p[h] for h in sorted(p))
def red(v,bs):
    for b in bs:
        if v>>((b&-b).bit_length()-1)&1:v^=b
    return v
def normalize(k,b,A,B,C):
    U=basis(B);W=basis([red(x,U) for x in A])
    return k,U,W,red(red(b,U),W),tuple(red(x,U) for x in C)
def sc(cols,mask):
    v=0
    for j,x in enumerate(cols):
        if mask>>j&1:v^=x
    return v
def evnorm(key):
    k,U,W,c,C=key;true=False;ct=0
    for a in span(W):
        bad=False
        for t in range(1<<k):
            z=c^a^sc(C,t)
            for u in span(U):
                v=z^u;ct+=1
                if not(v>>(2*k)&1) and all((t>>i&1)==((v>>(2*i)&1)&(v>>(2*i+1)&1)) for i in range(k)):bad=True
        if not bad:true=True
    return true,ct
def evdirect(key):
    k,U,W,c,C=key
    assert all(x&((1<<(2*j+2))-1)==0 for j,x in enumerate(C))
    vals=[];ct=0
    for a in span(W):
        row=[]
        for u in span(U):
            v=c^a^u
            for j,x in enumerate(C):
                if ((v>>(2*j))&1) and ((v>>(2*j+1))&1):v^=x
            row.append(v>>(2*k)&1);ct+=1
        vals.append(all(row))
    return any(vals),ct
def mkc(na,ny,ng):
    g=[('a',i) for i in range(na)]+[('y',i) for i in range(ny)]+[('c',0),('c',1)]
    for _ in range(ng):
        op=rng.choices(['x','n','m'],weights=[4,2,2])[0];i=rng.randrange(len(g));j=rng.randrange(len(g))
        if op=='m' and sum(x[0]=='m' for x in g)>=5:op='x'
        g.append((op,i,j) if op!='n' else (op,i))
    return g,len(g)-1
def forward(gs,out,na,ny):
    arr=[];obs=[];k=0
    for g in gs:
        op=g[0]
        if op=='a':v=1<<(1+g[1])
        elif op=='y':v=1<<(1+na+g[1])
        elif op=='c':v=g[1]
        elif op=='x':v=arr[g[1]]^arr[g[2]]
        elif op=='n':v=1^arr[g[1]]
        else:obs.extend([arr[g[1]],arr[g[2]]]);v=1<<(1+na+ny+k);k+=1
        arr.append(v)
    obs.append(arr[out]);cols=[sum((v>>j&1)<<i for i,v in enumerate(obs)) for j in range(1+na+ny+k)]
    return k,cols[0],cols[1:1+na],cols[1+na:1+na+ny],cols[1+na+ny:]
def reverse(gs,out,na,ny):
    ands=[i for i,g in enumerate(gs) if g[0]=='m'];k=len(ands);am={v:i for i,v in enumerate(ands)};vec=[0]*len(gs);vec[out]^=1<<(2*k)
    for i,j in enumerate(ands):vec[gs[j][1]]^=1<<(2*i);vec[gs[j][2]]^=1<<(2*i+1)
    A=[0]*na;B=[0]*ny;C=[0]*k;b=0
    for i in range(len(gs)-1,-1,-1):
        g=gs[i];op=g[0];v=vec[i]
        if op=='a':A[g[1]]^=v
        elif op=='y':B[g[1]]^=v
        elif op=='c':
            if g[1]:b^=v
        elif op=='x':vec[g[1]]^=v;vec[g[2]]^=v
        elif op=='n':vec[g[1]]^=v;b^=v
        else:C[am[i]]^=v
    return k,b,A,B,C
def orig(gs,out,a,y):
    v=[]
    for g in gs:
        op=g[0]
        if op=='a':x=a>>g[1]&1
        elif op=='y':x=y>>g[1]&1
        elif op=='c':x=g[1]
        elif op=='x':x=v[g[1]]^v[g[2]]
        elif op=='n':x=1^v[g[1]]
        else:x=v[g[1]]&v[g[2]]
        v.append(x)
    return v[out]
st=collections.Counter()
for _ in range(4000):
    na=rng.randrange(5);ny=rng.randrange(5);ng=rng.randrange(1,22);gs,out=mkc(na,ny,ng)
    f=forward(gs,out,na,ny);assert f==reverse(gs,out,na,ny)
    k,b,A,B,C=f;key=normalize(*f);got,ct=evnorm(key)
    values=[[orig(gs,out,a,y) for y in range(1<<ny)] for a in range(1<<na)]
    expected=any(all(row) for row in values)
    direct,ct2=evdirect(key);assert direct==got
    k0,U,W,c,D=key;assert normalize(k0,c,W,U,D)==key
    st['direct_tuples']+=ct2;st['idempotent']+=1
    assert got==expected
    st['circuits']+=1;st['original_assignment_domain']+=(1<<na)*(1<<ny);st['normalized_tuples']+=ct;st['true']+=int(expected)
    aa=list(A)+[sc(A,rng.randrange(1<<len(A))) for _ in range(2)];bb=list(B)+[sc(B,rng.randrange(1<<len(B))) for _ in range(2)]
    aa=[v^sc(B,rng.randrange(1<<len(B))) for v in aa];rng.shuffle(aa);rng.shuffle(bb)
    b2=b^sc(A,rng.randrange(1<<len(A)))^sc(B,rng.randrange(1<<len(B)));C2=[v^sc(B,rng.randrange(1<<len(B))) for v in C]
    assert key==normalize(k,b2,aa,bb,C2);st['invariance']+=1
print(dict(st))
gs=[('a',0),('y',0),('y',1),('m',1,2),('x',0,3)];key=normalize(*forward(gs,4,1,2));badkey=(*key[:4],tuple(red(c,key[2]) for c in key[4]));print('cut counterexample',evnorm(key),evnorm(badkey));assert not evnorm(key)[0] and evnorm(badkey)[0]
def family(k,tag):
    gs=[('a',0)]+[('y',i) for i in range(k)]+[('c',0),('c',1)];ts=[]
    for i in range(k):gs.append(('m',k+1+(tag>>i&1),1+i));ts.append(len(gs)-1)
    v=ts[0]
    for t in ts[1:]:gs.append(('x',v,t));v=len(gs)-1
    gs.append(('m',0,v));m=len(gs)-1;gs.append(('x',0,v));z=len(gs)-1;gs.append(('x',z,m));return gs,len(gs)-1
for k in range(1,11):
    keys=set()
    for t in range(1<<k):
        gs,out=family(k,t);keys.add(normalize(*reverse(gs,out,1,k)))
        assert orig(gs,out,1,0)==1
    assert len(keys)==1<<k
print('distinct tagged keys (summed over k=1..10):',sum(1<<k for k in range(1,11)))
