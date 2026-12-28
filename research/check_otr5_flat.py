"""Check the infix counterexample and a small flat-agreement table."""
from itertools import product
w=10
S=''
starts=[]
clauses=list(product(range(2),repeat=3))
assert not any(all(any(a!=s for a,s in zip(vals,c)) for c in clauses) for vals in clauses)
def token(t):
    global S
    starts.append(len(S))
    S+=t
for j,clause in enumerate(clauses):
    if j:token('11111')
    for i,neg in enumerate(clause):
        if i:token('11000')
        S+='00000'
        token('01001' if neg else '01000')
        S+=''.join('0'+b for b in format(i+1,'010b'))+'00000'
assert len(S)==955
S=S.ljust(1024,'0')
assert len(starts)==47
p=starts[-1]
starts[-1]-=3
assert starts==sorted(set(starts))
assert S[p-3:p+2]=='00001'
print('1-based last starts:',p+1,p-2)
for offset in range(1,8):
    end=p-3-offset
    assert end-2*w+1>=0
    bits=S[end-2*w+1:end+1]
    print(offset,bits)
# Verify a tiny example of a Boolean table with no affine hyperplane restriction.
k=6
def f(z):return sum((z>>i&3)==3 for i in range(0,k,2))%2
mx=max(sum(f(z)==((z&a).bit_count()%2)^c for z in range(64) if (z&b).bit_count()%2==e)
       for b in range(1,64) for a in range(64) for c,e in product(range(2),repeat=2))
print('maximum affine matches on 5-flats',mx,'of 32')
assert mx==20
