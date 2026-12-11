#!/usr/bin/env python3
"""Exact controls for the resource and indexed-query statements.

This is a finite mathematical audit, not a measured SAT benchmark.
"""
from pathlib import Path
from random import Random
import json


def minimum_cm(T, cap, growth):
    # State: current occupied bits, largest attained footprint.
    states = {(0, 0): 0}
    for _ in range(T):
        nxt = {}
        for (s, peak), cost in states.items():
            for z in range(min(cap, s+growth)+1):
                key = z, max(peak,z)
                val = cost+1+s
                nxt[key] = min(nxt.get(key,val),val)
        states = nxt
    return min(cost for (s,peak),cost in states.items() if peak == cap)


def audit():
    rng = Random(20261211)
    counts = {'exact_growth_minima': 0,
              'sparse_hidden_defect_controls': 0,
              'streaming_profile_controls': 0}
    for T in range(1,16):
        for growth in range(1,4):
            for cap in range(min(15,T*growth)+1):
                q = max(0,(cap-1)//growth)
                asserted = T+q*cap-growth*q*(q+1)//2
                actual = minimum_cm(T,cap,growth)
                assert actual == asserted,(T,growth,cap,actual,asserted)
                counts['exact_growth_minima'] += 1

    # An adaptive verifier's behavior on the zero oracle fixes one path.
    # Unread one-sparse defects reproduce that path, for any fixed certificate.
    for M in range(2,20):
        for q in range(M):
            for _ in range(5):
                seed = rng.randrange(1 << 30)  # arbitrary fixed certificate
                def run(nonzero_at):
                    state = seed
                    transcript = []
                    for step in range(q):
                        pos = (state ^ (state >> 9) ^ (step*2654435761)) % M
                        val = int(pos == nonzero_at)
                        transcript.append((pos,val))
                        state = ((state*1103515245+12345) ^ (val*1610612741)) & ((1<<31)-1)
                    return transcript
                zero = run(None)
                read = {i for i,v in zero}
                missing = next(i for i in range(M) if i not in read)
                assert run(missing) == zero
                counts['sparse_hidden_defect_controls'] += 1

    examples = []
    for R in [16,32,64,128,256,512,1024,2048,4096]:
        h = R.bit_length()
        # Exact injective local record labels, encoded to a common h-bit width.
        labels = [format(i, '0%db' % h) for i in range(R)]
        assert len(set(labels)) == R
        output_bits = R*h
        # Unit-growth initialization, then one output bit per charged step.
        duration = h+output_bits
        peak = h
        cm = h+h*(h-1)//2 + output_bits*(1+h)
        retained_min = output_bits+output_bits*(output_bits-1)//2
        assert cm < retained_min
        examples.append(dict(records=R,label_bits=h,output_bits=output_bits,
                             time=duration,peak_workspace=peak,
                             cumulative_workspace=cm,
                             minimum_if_all_output_bits_retained=retained_min))
        counts['streaming_profile_controls'] += 1
    result = {'arithmetic':'exact integer', 'seed':20261211,
              'counts':counts,'total_controls':sum(counts.values()),
              'examples':examples,'discrepancies':0,
              'scope':'Growth is bounded; CM counts workspace. Oracle controls do not apply to white-box algebraic index code.'}
    Path(__file__).with_name('resource_hash_audit.json').write_text(json.dumps(result,indent=2)+'\n')
    print(json.dumps(result,indent=2))


if __name__ == '__main__': audit()
