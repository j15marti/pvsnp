# Reproduction files for the December 11 bitstream/reflection iteration

The parent [research note](../2026-12-11_2215Z_bitstream_all_cut_reflection.md) states the selected proof spine, the failed closing transfer, the new scoped results and all mandatory audits. P versus NP remains open.

## Proofs

- [All-cut nonlinear source counterexample](all_cut_proof.md): exact identities, ordinary source embedding and limits of response extraction.
- [Pointwise consistency-reflection proof](pointwise_reflection.md): direct and nested self-prefix quantifiers, effective portfolio, encoding costs and backup coverage audit.
- [Williams and GCCM audit](williams_audit.md): primary-source theorem hypotheses, exact achievable triples, newer space simulations and CMG accounting.
- [Source snapshot manifest](source_manifest.json): local source identities and supplied-file provenance.
- [Exact retrieved-source identity checks](retrieved_source_identity_results.json): eight fresh source texts matched their reported Git blobs.

## Complete reproducible audits

Use Python 3.10 or newer with its standard library. Run each command from this directory. These commands are independent.

```bash
python3 all_cut_nonlinear_source_audit.py --output all_cut_nonlinear_source_results.json
python3 pointwise_consistency_controls.py > pointwise_consistency_results.json
python3 buss_williams_certificate.py
python3 supplied_ordered_causal_audit.py > supplied_ordered_causal_stdout.txt
```

The first script performs concrete finite branch checks using ordinary existential acceptance, validates the local identities, tests wrong source/shared-choice variants, and checks a deliberately colliding exact-source ledger with retained reuse events. The second script tests finite semantic masks, not PA consistency. The third reconstructs published inference rules with exact fractions. The supplied script is preserved byte for byte.

## Results and limits

The JSON files contain exact counts and complete rational certificates. Source hashing identifies the inspected candidate; exact source/scope/inference/parent comparisons authorize reuse. Physical memory traffic and CM were not profiled from the Python implementation. The ordinary-machine resource bounds are written proofs, and no full canonical interpreter or PA/Lean formalization was executed.

No private source file, original manuscript, or other agent's proof is overwritten by this package.

