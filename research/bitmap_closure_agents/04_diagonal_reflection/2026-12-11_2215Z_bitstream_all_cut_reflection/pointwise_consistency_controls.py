"""Finite semantic controls for the pointwise-reflection corollary.

These are finite Boolean-mask checks, not tests of PA consistency, the native
PACD interpreter, a proof checker, or an asymptotic complexity theorem.
"""

import json


def run_controls(max_points=8):
    rows = []
    total_pairs = 0
    for points in range(1, max_points + 1):
        full = (1 << points) - 1
        pointwise_count = 0
        whole_slice_count = 0
        diagonal_count = 0
        strict_example = None
        for source_truth in range(1 << points):
            for admission in range(1 << points):
                total_pairs += 1
                pointwise = (admission & (~source_truth & full)) == 0
                whole_slice = admission == 0 or source_truth == full
                pointwise_count += pointwise
                whole_slice_count += whole_slice
                if pointwise and not whole_slice and strict_example is None:
                    strict_example = [source_truth, admission]
                if pointwise and source_truth == (full ^ admission):
                    assert admission == 0 and source_truth == full
                    diagonal_count += 1
        assert pointwise_count == 3**points
        assert whole_slice_count == 2 ** (points + 1) - 1
        assert diagonal_count == 1
        if points >= 2:
            assert strict_example is not None
        rows.append(
            {
                "points": points,
                "pointwise_admissible_pairs": pointwise_count,
                "whole_slice_admissible_pairs": whole_slice_count,
                "consistent_diagonal_pairs": diagonal_count,
                "strict_example_source_and_admission": strict_example,
            }
        )
    return {"examined_pairs": total_pairs, "rows": rows}


if __name__ == "__main__":
    print(json.dumps(run_controls(), indent=2, sort_keys=True))
