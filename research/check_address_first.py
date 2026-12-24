from itertools import product
def rank(rows):
    pivots = {}
    for a in rows:
        while a:
            i = a.bit_length()
            if i not in pivots:
                pivots[i] = a
                break
            a ^= pivots[i]
    return len(pivots)

count = 0
for rows in product(range(8), repeat=4):
    # two coordinates, two outputs, three physical pins
    rho = rank(rows)
    kernel = [p for p in range(8) if all((p & a).bit_count()%2 == 0 for a in rows)]
    assert len(kernel) == 2**(3-rho)
    upper = rank(rows[:2])+rank(rows[2:])
    assert rho <= upper
    if not ((rows[0]|rows[1]) & (rows[2]|rows[3])):
        assert rho == upper
    count += 1
print(count, "linear maps passed")
