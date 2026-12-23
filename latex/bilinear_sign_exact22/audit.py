#!/usr/bin/env python3
"""Finite checks for the bilinear spectrum and the two decision controls."""

from functools import cache


def dot(a, b):
    return (a & b).bit_count() % 2


def blocks(word, ranks):
    for rank in ranks:
        mask = (1 << rank) - 1
        yield word & mask, (word >> rank) & mask, (word >> (2 * rank)) & 1
        word >>= 2 * rank + 1


def labels(word, ranks):
    return sum((t ^ dot(a, c)) << i for i, (a, c, t) in enumerate(blocks(word, ranks)))


def walsh(signs):
    coeffs = list(signs)
    width = 1
    while width < len(coeffs):
        for start in range(0, len(coeffs), 2 * width):
            for left in range(start, start + width):
                right = left + width
                x, y = coeffs[left], coeffs[right]
                coeffs[left], coeffs[right] = x + y, x - y
        width *= 2
    return coeffs


def check_spectrum():
    ranks = (0, 1, 2)
    dimension = sum(2 * r + 1 for r in ranks)
    size = 1 << dimension
    label_vector = [labels(z, ranks) for z in range(size)]
    outer_size = 1 << len(ranks)
    cases = 0
    for values in range(1 << outer_size):
        h = [(-1) ** ((values >> i) & 1) for i in range(outer_size)]
        outer = walsh(h)
        lifted = walsh(h[x] for x in label_vector)
        for z, coefficient in enumerate(lifted):
            entries = list(blocks(z, ranks))
            if any(w == 0 and (u or v) for u, v, w in entries):
                assert coefficient == 0
            else:
                support = sum(w << i for i, (_, _, w) in enumerate(entries))
                weight = sum(rank * w for rank, (_, _, w) in zip(ranks, entries, strict=True))
                phase = sum(dot(u, v) for u, v, w in entries if w)
                predicted = outer[support] * (-1) ** phase * (size >> weight)
                assert coefficient * outer_size == predicted
            cases += 1
    print(f"Weighted spectrum: {cases} coefficients across every three-bit outer function")


def affine_masks(dimension):
    size = 1 << dimension
    return [sum(dot(freq, x) << x for x in range(size)) for freq in range(1, size)]


def optimum_hits(target, dimension):
    masks = affine_masks(dimension)

    @cache
    def best(inputs, budget):
        positives = (inputs & target).bit_count()
        negatives = inputs.bit_count() - positives
        if not budget or not min(positives, negatives):
            return max(positives, negatives)
        score = max(positives, negatives)
        partitions = set()
        for probe in masks:
            one = inputs & probe
            zero = inputs ^ one
            if not (one and zero):
                continue
            pair = tuple(sorted((one, zero)))
            if pair in partitions:
                continue
            partitions.add(pair)
            score = max(score, best(one, budget - 1) + best(zero, budget - 1))
        return score

    full_set = (1 << (1 << dimension)) - 1
    return lambda budget: best(full_set, budget)


def check_parity_curves():
    for rank in (1, 2):
        dimension = 2 * rank + 1
        size = 1 << dimension
        target = sum(labels(x, (rank,)) << x for x in range(size))
        best = optimum_hits(target, dimension)
        assert best(0) == size // 2
        for q in range(1, rank + 2):
            assert best(q) == size // 2 + (1 << (dimension + q - rank - 2))
    print("Balanced bilinear control: optimized every affine branch for ranks 1 and 2")


def check_conjunction():
    ranks = (1, 1)
    dimension = 6
    size = 1 << dimension
    yes = sum((labels(x, ranks) == 3) << x for x in range(size))
    masks = affine_masks(dimension)
    cells = {(1 << size) - 1}
    for codim in range(5):
        found = any(cell & yes == cell for cell in cells)
        assert found == (codim == 4)
        if codim == 4:
            break
        next_cells = set()
        for cell in cells:
            for mask in masks:
                child = cell & mask
                if child.bit_count() * 2 == cell.bit_count():
                    next_cells.update((child, cell ^ child))
        cells = next_cells
    print("Conjunction control: first accepting flat has codimension 4")


def main():
    check_spectrum()
    check_parity_curves()
    check_conjunction()


if __name__ == "__main__":
    main()
