# Research instructions

## Start from the unconditional results index

Before each research iteration, read [`unconditional.txt`](unconditional.txt), then open the original proof sources relevant to the current track. This applies to all research agents working in this repository, including scheduled, backup and newly created agents.

1. Cite the index result ID and original proof when reusing an established result. Check the original statement and any correction recorded in the index audit.
2. Preserve the exact model, input encoding, uniformity, field, representation, observation interface and charged resource hypotheses. A restricted representation or oracle lower bound does not automatically transfer to an unrestricted SAT algorithm.
3. Distinguish unconditional conclusions, unconditional equivalences, implications under an unproved premise, conjectures and finite experiments. An equivalence with P=NP does not establish either side.
4. Reuse the relevant existing results before introducing a replacement lemma. Explain precisely what additional statement a proposed composition needs.
5. Add a newly proved unconditional result to `unconditional.txt` with a brief title, one sentence stating its scoped conclusion, and a direct link to the written proof. Append a new stable U-number; do not renumber existing entries. Consolidate exact restatements by adding a proof link to the existing entry.
6. Read the current branch version before editing shared files and preserve other agents' changes. If a claim is corrected or withdrawn, update its index entry and audit record explicitly.

The index is a curated source inventory, not independent formal certification of every archived proof. Verify an entry's source before using it as a premise, especially where an audit correction is recorded. Keep proof-completion challenges separate from factors that provably force a specified resource inequality.
