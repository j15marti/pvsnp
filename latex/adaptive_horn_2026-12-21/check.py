"""Finite tests for Adaptive Horn Refutations. Python 3.10+, no dependencies."""
from functools import cache
from itertools import combinations, product
import json

@cache
def worst_gap(length, rounds, k):
    if not rounds or length <= 1 or not k:
        return length
    # States consist of the two opposed endpoints of a still open gap.
    best = length
    for t in range(1, min(k, length-1)+1):
        for cuts in combinations(range(1,length),t):
            points = (0,) + cuts + (length,)
            # All answers that are a prefix of true values can select a gap.
            best = min(best, max(worst_gap(b-a,rounds-1,k)
                                 for a,b in zip(points,points[1:])))
    return best

def check_chains():
    result = []
    for r in range(5):
        for k in range(5):
            for n in range(1,21):
                scale = (k+1)**r
                assert worst_gap(n,r,k) == (n+scale-1)//scale
            result.append([r,k,20,worst_gap(20,r,k),(20+scale-1)//scale])
    return result

def check_cut():
    # Every assignment to the union of all checkpoint sets, including overlaps.
    # Positions 0 and 4 represent the boundary conditions.
    out = []
    for n in range(1,5):
        checkpoints = [set(i for i in range(n) if m>>i & 1)
                       for m in range(1,2**n)]
        count = repeated = 0
        for trace in product(checkpoints, repeat=3):
            union = set.union(*trace)
            for bits in range(2**n):
                if any(bits>>i & 1 for i in set(range(n))-union):
                    continue
                good = [True]+[all(bits>>i & 1 for i in S) for S in trace]+[False]
                j = good.index(False)
                assert good[j-1] and not good[j]
                if j<4:
                    assert any(not (bits>>i & 1) for i in trace[j-1])
                count += 1
                repeated += sum(map(len,trace)) > len(union)
        out.append([n,len(checkpoints)**3,count,repeated])
    return out

def check_learner():
    # Candidate i has first detected error at stage fail[i] or never fails.
    count = 0
    for fail in product(range(6),repeat=5):
        prev = 1
        for stage in range(1,7):
            pick = next((i for i,t in enumerate(fail,1) if i<=stage and
                         (not t or t>stage)), min(stage+1,6))
            assert pick>=prev
            prev=pick
        assert prev == next((i for i,t in enumerate(fail,1) if not t),6)
        count += 1
    return count

if __name__ == '__main__':
    print(json.dumps([check_chains(),check_cut(),check_learner()]))
