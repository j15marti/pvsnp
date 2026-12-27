#!/usr/bin/env python3
"""Finite checks for the Hankel erasure shield and native OTR-5 switch."""
from itertools import product, combinations
from collections import Counter


def rank(rows):
    p = {}
    for w in rows:
        while w:
            j = w.bit_length() - 1
            if j in p:
                w ^= p[j]
            else:
                p[j] = w
                break
    return len(p)


def row_word(u, seed, n, r):
    v = 0
    for j in range(r):
        v |= (sum(((u >> i) & 1) * ((seed >> (i+j)) & 1)
                  for i in range(n)) % 2) << j
    return u | (v << n)


def check_shield(n=3, r=3):
    N = n+r
    seeds = range(1 << (N-1))
    words = [{row_word(u,s,n,r) for u in range(1,1<<n)} for s in seeds]
    for u in range(1,1<<n):
        counts = Counter(row_word(u,s,n,r) >> n for s in seeds)
        assert len(counts) == 1<<r and len(set(counts.values())) == 1
    menus = {}
    for h in (1,2):
        seen = set()
        max_fails = 0
        for rows in combinations(range(1,1<<N),h):
            if rank(rows) != h:
                continue
            space = {0}
            for row in rows:
                space |= {v ^ row for v in space}
            key = frozenset(space)
            if key in seen:
                continue
            seen.add(key)
            fails = sum(bool(w & (space-{0})) for w in words)
            assert fails * (1<<r) <= len(seeds) * ((1<<h)-1)
            max_fails = max(max_fails, fails)
        menus[h] = len(seen), max_fails, len(seeds)
    return menus


def enc(s):
    return ''.join('10' if c=='0' else '01' for c in s)


def inv(s):
    return ''.join('1' if c=='0' else '0' for c in s)


def bits(i,n):
    return format(i,f'0{n}b')


# roles: (name, op, operand1, operand2, fixed_value)
# op names are mapped to truth-table words; free bits self-read with AND control.
OPS={'zero':'00000','one':'11110','id':'00110','and':'00010',
     'xor':'01100','andnot':'00100','not':'11000'}

def build(t, x0, x1):
    roles=[]
    def add(name,op,a=0,b=0,fixed=None):
        roles.append((name,op,a,b,fixed))
        return name
    add('t','pin',fixed=t)
    add('beta','free')
    add('x0','pin',fixed=x0)
    add('x1','pin',fixed=x1)
    add('c0','not','beta')
    add('c1','id','beta')
    for i in (0,1):
        c=f'c{i}'
        add(f'a{i}', 'and', c, 'x0')
        add(f'b{i}', 'and', c, 'x1')
        add(f'w{i}', 'and', c, f'w{i}')
        if i==0:
            add('target0','id','a0')
        else:
            add('target1','and','a1','b1')
        add(f'diff{i}','xor',f'target{i}',f'w{i}')
        add(f'out{i}','xor',c,f'diff{i}')
        add(f'accept{i}','xor',f'out{i}',c,fixed=0)
    add('prune','andnot','t','beta',fixed=0)
    while len(roles)<128:
        add(f'pad{len(roles)}','zero',fixed=0)
    X=len(roles)
    ell=X.bit_length()
    k=12+2*ell
    B=2*k+9+4*(ell+2)
    index={role[0]:j+1 for j,role in enumerate(roles)}
    labels={i:'0'+'1'*10+'0'+enc(bits(i,ell)) for i in range(1,X+1)}
    labels[X+1]=labels[1]
    def addr(mode,d):
        assert 0<=d<1<<ell
        return enc(mode+bits(d,ell))
    def ref(a):
        return addr('00',index[a] if isinstance(a,str) else a)
    P=''
    starts={}
    for i,(name,op,a,b,fixed) in enumerate(roles,1):
        vals=(0,1) if fixed is None or op=='pin' else (fixed,)
        for z in vals:
            g='0'
            if op=='pin':
                # Shared pin in unused field of option zero.
                W=OPS['id']
                if z==0:
                    a1=addr('10',k)
                    g=str(fixed)
                else:
                    a1=addr('01',B-6-k)
                a2=ref(0)
            elif op=='free':
                W=OPS['one'] if z else OPS['zero']
                a1=ref(0); a2=ref(0)
            else:
                W=OPS[op]; a1=ref(a); a2=ref(b)
            p=len(P)+k
            starts[name,z]=p
            block=labels[i]+W+inv(labels[i+1])+g+str(z)+a1+a2+'01'
            assert len(block)==B
            P+=block
    return P, roles, index, labels, starts, k, ell


def verify(P,roles,index,labels,positions,k,ell):
    L=len(P); X=len(roles)
    def read(p,l):
        return ''.join(P[(p+i)%L] for i in range(l))
    values=[0]+[int(read(p+5+k+1,1)) for p in positions]+[0]
    def operand(p,field,i):
        v=field[1::2]
        mode=v[:2]; d=int(v[2:],2)
        if mode=='00': return values[d%(X+1)]
        if mode=='01': return int(read(p-1-d,1))
        if mode=='10': return int(read(p+5+d,1))
        return values[i+1]
    for i,p in enumerate(positions,1):
        if read(p-k,k)!=labels[i]: return False
        if i<X and inv(read(p+5,k))!=labels[i+1]: return False
        code=read(p,5); q=p+5+k
        a=operand(p,read(q+2,2*(ell+2)),i)
        b=operand(p,read(q+2+2*(ell+2),2*(ell+2)),i)
        ans=int(code[2*a+b]) ^ (int(code[4]) & values[i+1])
        if values[i]!=ans: return False
    return True


def check_switch():
    checks=0; size=None
    for x0,x1 in product((0,1),repeat=2):
        frames=[build(t,x0,x1) for t in (0,1)]
        P0,P1=frames[0][0],frames[1][0]
        assert len(P0)==len(P1)
        assert sum(a!=b for a,b in zip(P0,P1))==1
        for t,(P,roles,index,labels,starts,k,ell) in enumerate(frames):
            # Check every legal incoming label occurrence is an intended start.
            labelset=set(labels.values())
            observed=set()
            for p in range(len(P)-4):
                incoming=''.join(P[(p-k+i)%len(P)] for i in range(k))
                if incoming in labelset: observed.add(p)
            assert observed==set(starts.values())
            for beta,w0,w1 in product((0,1),repeat=3):
                vals={'t':t,'beta':beta,'x0':x0,'x1':x1,
                      'c0':1-beta,'c1':beta}
                for i,w in zip((0,1),(w0,w1)):
                    c=vals[f'c{i}']
                    vals[f'a{i}']=c&x0; vals[f'b{i}']=c&x1
                    vals[f'w{i}']=w
                    vals[f'target{i}']=vals[f'a{i}'] if i==0 else vals[f'a{i}']&vals[f'b{i}']
                    vals[f'diff{i}']=vals[f'target{i}']^w
                    vals[f'out{i}']=c^vals[f'diff{i}']
                    vals[f'accept{i}']=0
                vals['prune']=0
                pos=[starts[name,vals.get(name,0)] for name,*_ in roles]
                expected=(not(t and not beta) and
                          w0==((1-beta)&x0) and w1==(beta&x0&x1))
                assert verify(P,roles,index,labels,pos,k,ell)==expected
                checks+=1
            size=(len(roles),len(P))
    return checks,size

if __name__=='__main__':
    print('Hankel shield: codim -> (cut directions, max failed seeds, seeds):',check_shield())
    print('native OTR-5 switch cases, (roles, payload length):',check_switch())
