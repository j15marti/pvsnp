#!/usr/bin/env python3
"""Run the six exact, deterministic audits accompanying the research report.

Python 3.10+; standard library only. Output JSON is written beside this file.
"""

from __future__ import annotations

import hashlib
import json
from pathlib import Path
import subprocess
import sys


CASES = (
    ("hash/exact_jet_audit.py", "hash/exact_jet_results.json", "failures"),
    ("poly_index_audit.py", "poly_index_results.json", "discrepancies"),
    ("affine_labels/affine_label_audit.py", "affine_labels/affine_label_results.json", "discrepancies"),
    ("hash/root_factor_audit.py", "hash/root_factor_audit.json", "failures"),
    ("index/pc_macro_audit.py", "index/pc_macro_results.json", "failures"),
    ("resource/resource_hash_audit.py", "resource/resource_hash_audit.json", "discrepancies"),
)


def main() -> int:
    root = Path(__file__).resolve().parent
    output = {"arithmetic": "exact integers and rational numbers", "audits": []}
    failed = False
    for script, result_file, error_key in CASES:
        completed = subprocess.run(
            [sys.executable, str(root / script)],
            cwd=root,
            capture_output=True,
            text=True,
            check=False,
        )
        item = {"script": script, "result": result_file, "returncode": completed.returncode}
        if completed.returncode:
            failed = True
            item["stderr"] = completed.stderr
            item["stdout"] = completed.stdout
        else:
            raw = (root / result_file).read_bytes()
            result = json.loads(raw)
            error_count = result.get(error_key)
            item["discrepancies"] = error_count
            item["result_sha256"] = hashlib.sha256(raw).hexdigest()
            if error_count != 0:
                failed = True
        output["audits"].append(item)
        print(json.dumps(item, sort_keys=True))
    output["all_passed"] = not failed
    output["scope"] = (
        "Exact finite implementation controls for the stated mathematical interfaces. "
        "No inference of universal solver-to-index conversion or P versus NP separation."
    )
    (root / "audit_manifest.json").write_text(json.dumps(output, indent=2) + "\n", encoding="utf-8")
    return int(failed)


if __name__ == "__main__":
    raise SystemExit(main())
