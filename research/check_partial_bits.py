"""Exhaustive small partial output matrices and block controls."""
from itertools import product


def rank(rows):
    piv = {}
    for v in rows:
        while v:
            i = v.bit_length()
            if i not in piv:
                piv[i] = v
                break
            v ^= piv[i]
    return len(piv)


def check():
    count = 0
    for rows in product(*[[v for v in range(16) if v >> i & 1]
                          for i in range(4)]):
        for mask in range(1, 16):
            sub = [v for i, v in enumerate(rows) if mask >> i & 1]
            assert len(sub) <= max(v.bit_count() for v in sub) * rank(sub)
            count += 1
    for k in range(1, 9):
        for d in range(k+1):
            h = 1 << (k-d)
            rows = [((1 << h)-1) << (z//h*h) for z in range(1 << k)]
            assert rank(rows) == 1 << d
            assert all(v.bit_count() == h and v >> z & 1
                       for z, v in enumerate(rows))
    return count


if __name__ == "__main__":
    print(check(), "matrix/subset cases")
