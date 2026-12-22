"""Finite controls for paired SAT and ranked macro-support semantics."""
import itertools
import random

def clause_true(clause, mask):
    return any(bool(mask & (1 << (abs(l)-1))) == (l>0) for l in clause)

def test_pairs():
    cases=0
    for a,b,truth in itertools.product(range(2),range(2),range(16)):
        x,y,z=[[1,2],[3,4],[5,6]]
        clauses=[(x[a],),(y[b],)]
        for pair in (x,y,z):
            clauses.append((-pair[0],-pair[1]))
        for i,j in itertools.product(range(2),repeat=2):
            out=(truth >> (2*i+j))&1
            clauses.append((-x[i],-y[j],z[out]))
        actual=(truth >> (2*a+b))&1
        for o in range(2):
            f=clauses+[(-z[1-o],)]
            models=[m for m in range(64) if all(clause_true(c,m) for c in f)]
            assert len(models)==int(o==actual)
            if models:
                assert models[0]==sum(1<<(v-1) for v in [x[a],y[b],z[actual]])
            cases+=1
    return cases

def least(rules,pins):
    reached=set(pins)
    for v,rs in enumerate(rules):
        if any(set(r)<=reached for r in rs):
            reached.add(v)
    return reached

def valid_local(v, outer, local, rules, pins):
    return (v in local and all(u<=v for u in local)
            and all(u in pins or (u<v and u in outer)
                    or any(set(r)<=local for r in rules[u]) for u in local))

def test_macro():
    rng=random.Random(1701)
    instances=0
    sound=0
    for _ in range(180):
        n=rng.randrange(1,8)
        subsets=[{i for i in range(n) if m>>i&1} for m in range(1<<n)]
        rules=[]
        for v in range(n):
            cand=[()]+[(i,) for i in range(v)]+list(itertools.combinations(range(v),2))
            rules.append([r for r in cand if rng.random()<.18])
        pins={i for i in range(n) if rng.random()<.15}
        reached=least(rules,pins)
        for outer in subsets:
            ok=all(any(valid_local(v,outer,local,rules,pins) for local in subsets) for v in outer)
            assert ok==(outer<=reached)
            sound+=1
        instances+=1
    return instances,sound

def main():
    print("Paired unique-model checks:",test_pairs())
    a,b=test_macro()
    print("Ranked DAG instances:",a)
    print("Exhaustive outer-mask checks across instances:",b)
if __name__=="__main__":
    main()
