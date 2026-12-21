"""Enumerate shared circuits by their available wire functions, adapted from TR76."""
from collections import defaultdict

def pairs(m,s):
    d=1<<m
    mask=(1<<d)-1
    start=frozenset([0,mask]+[sum(((i>>j)&1)<<i for i in range(d)) for j in range(m)])
    states={start}
    out=defaultdict(set)
    for level in range(s+1):
        nxt=set()
        for wires in states:
            for v in wires:
                if d<=3*v.bit_count()<=2*d:
                    out[v].update(wires)
            if level<s:
                new={mask^x for x in wires}|{x&y for x in wires for y in wires}|{x|y for x in wires for y in wires}
                nxt.update(wires|{z} for z in new-wires)
        states=nxt
    return out

