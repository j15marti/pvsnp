# BT001 · Balanced series-cycle contraction

**Historical identifier** P3FCG13

**Scope** Scoped algorithm and exact family

**Assistant wording recovered from conversation search** “Constructive breakthrough: balanced series-cycle contraction” (2026-11-26 08:33 UTC)

## Statement and proof

Search the original planar three-dimensional matching incidence graph for a class of nonbridge edges that have the same nonzero incidence signature across a cycle basis over GF(2). Equal signatures imply that the pair lies in the cut space, since the cut and cycle spaces are orthogonal. The algorithm still checks that deleting the entire class yields blocks with a directed-cycle quotient, one incoming and one outgoing edge per block, all crossings in one owner color, and equal numbers of owners in all three colors in each block. It verifies the restored internal instance and original tuple identifiers.

Let x_i indicate whether block i's outgoing tuple is selected. Counting selected tuples by owners of an unaffected color gives the common local owner count m_i. Counting coverage of the crossing color gives m_i - x_i + x_(i-1). Exact coverage makes the two equal, so all x_i share one bit b. Restore each outgoing tuple's crossing endpoint to the incoming owner in its own block. An original cover gives local restored covers with the shared bit b. Conversely, union local covers with the same b and undo the rewiring. The two crossing adjustments cancel in each block's restored coverage. This is a bijection preserving literal guards on original tuples. Test the two values of b with at most 2k local calls for k blocks and combine checked witnesses. With exact local counts, sum the two products of local counts.

In the archived mixed-color family, each 10-tuple base block has one cover with the distinguished tuple selected and three without it. Its closed ring therefore has 1 + 3^k covers. The largest run used 96 blocks, 960 tuples and 192 local calls. The report gives the four base covers, the failed discriminator word in each orientation and the resulting lower bound ceil((3/2)^r) on explicit exact dual-discriminator contexts for k = 3r. That bound has the report's fixed port-coordinate hypotheses. The contraction theorem requires the verified block geometry and the stated local solver; arbitrary planar 3DM region acquisition remains open.

## Sources and proof artifacts

- [Original proof report](https://github.com/j15marti/pnp/blob/0e231284265ea163e289f7f34c97a8602663d05a/research/proof-spine-portfolio-2026-11-25/p3dm/finite-group-classification/2026-11-26_0030_P3FCG13/report.md)
- [cycle.py](https://github.com/j15marti/pnp/blob/0e231284265ea163e289f7f34c97a8602663d05a/research/proof-spine-portfolio-2026-11-25/p3dm/finite-group-classification/2026-11-26_0030_P3FCG13/cycle.py)
- [verify.py](https://github.com/j15marti/pnp/blob/0e231284265ea163e289f7f34c97a8602663d05a/research/proof-spine-portfolio-2026-11-25/p3dm/finite-group-classification/2026-11-26_0030_P3FCG13/verify.py)
- [summary.json](https://github.com/j15marti/pnp/blob/0e231284265ea163e289f7f34c97a8602663d05a/research/proof-spine-portfolio-2026-11-25/p3dm/finite-group-classification/2026-11-26_0030_P3FCG13/summary.json)
