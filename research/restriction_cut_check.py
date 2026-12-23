from math import comb, factorial

def avoid(n, history):
    T = 0
    path = []
    for t in range(n):
        def score(i):
            U = T | 1 << i
            return sum(factorial(n-t-1) if S == T and i == v else
                       factorial(S.bit_count()-t-1)*factorial(n-S.bit_count()-1)
                       if U & S == U else 0 for S,v in history)
        i = min((j for j in range(n) if not (T >> j & 1)), key=score)
        path.append((T,i))
        T |= 1 << i
    assert not set(path).intersection(history)
    return path

for n in range(1,5):
    for d in range((n-1)//2+1):
        N = 2**n
        optimum = 10**9
        for a in range(1,1<<(N-1),2):
            bad = [(s,i) for s in range(N) for i in range(n)
                   if not s>>i&1 and a>>s&1 and not a>>(s|1<<i)&1]
            if all(d <= s.bit_count() < n-d for s,i in bad):
                optimum = min(optimum,len(bad))
        K = n*comb(n-1,d)
        assert optimum == K
        history = []
        for j in range(K):
            history.append(avoid(n,history)[d])
        assert len(set(history)) == K
        print(n,d,K)
