"""Reproduce the model-scope screen. Does not certify all underlying proofs.
Run from the repository root: python3 latex/forbidden_region_audit_2026-12-22/ledger.py
"""
import csv
import re
import subprocess
from pathlib import Path
from collections import Counter
OUT = Path(__file__).resolve().parent
BASE = "bfca3722506712fe6e92a3da0f263989c1b1210c"
INDEX = "07e923e86b9a68f1bb8507bc77fd927d4be0d546"
ROOT = OUT.parent.parent
def source(path, revision=BASE):
    return subprocess.check_output(["git", "show", f"{revision}:{path}"], cwd=ROOT, text=True)

SCOPE = {
    "00": "Show same total function is the NP decision (or is uniformly reducible with subcritical length); prove superpolynomial rather than linear or relative hardness.",
    "01": "Match the promise and correctness/optimality condition with the actual solver and its inputs.",
    "02": "Show compulsory nonlinear gate basis or charge an unrestricted conversion.",
    "03": "Show compulsory circuit structure, depth, formula or restricted gate basis.",
    "04": "Match tape/RAM model; independently bound space, state, reconstruction, time and other charged costs.",
    "05": "Show a compulsory branching/decision representation with paid conversion.",
    "06": "Show actual solver must perform the specified charged observations/anti-checker task.",
    "07": "Show compulsory information cut, stored record, decoding/query interface and scale.",
    "08": "Show compulsory tensor/rank/width representation and cost under unrestricted sharing.",
    "09": "Show compulsory algebraic representation, degree or field conversion with paid cost.",
    "10": "Prove coverage by the specified proof/certificate/verification task at the required budget.",
    "11": "Match source, clock, uniformity, physical length and independently justified admission.",
    "12": "Preserve observation/access/navigation/game model through a charged reduction.",
    "13": "Show compulsory combinatorial cover/partition/counting representation for actual decision.",
    "14": "Charge input/output expansion and establish required compiler or reduction exponent.",
    "15": "Verify the stated additional model and structural prerequisites."
}
rows = re.findall(r"^(LB\d{6})\s*\|\s*([^|]+?)\s*\|\s*(.+)$", source("LowerBounds/LowerBounds.txt"), re.M)
assert len(rows) == len({r[0] for r in rows}) == 1691
counts = Counter(r[0][2:4] for r in rows)
assert counts == dict(zip((f"{i:02d}" for i in range(16)), (17,33,53,65,172,21,207,159,141,230,182,164,19,140,64,24)))
with (OUT/"registry_screen.csv").open("w", newline="", encoding="utf-8") as f:
    writer=csv.writer(f)
    writer.writerow(["id","source_id","registry_statement","primary_class","model_transfer_question","original_proof","review_level"])
    for lb, uid, statement in rows:
        code=lb[2:4]
        writer.writerow([lb,uid,statement,code,SCOPE[code],f"https://github.com/j15marti/pvsnp/blob/{BASE}/LowerBounds/{code}/{lb}.md","Class-level screen; original hypotheses required"])
index = source("unconditional.txt", INDEX)
pattern = r"(?m)^\[?U(\d{4})\]?\s*(?:[—–:-]\s*)?([^\n]+)"
recent = [(int(m.group(1)),m.group(2)) for m in re.finditer(pattern,index) if 3389<=int(m.group(1))<=3660]
assert set(i for i,_ in recent)==set(range(3389,3661))
# U3392 has two historical index records, retain both without renumbering.
assert len(recent)==273
with (OUT/"newer_index_screen.csv").open("w",newline="",encoding="utf-8") as f:
    writer=csv.writer(f)
    writer.writerow(["id","index_statement","review_level","index_snapshot"])
    for i,statement in recent:
        reviewed = i in {3419,3521,3523,3524,3527,3529,3613,3627,3633,3638,3640,3642,3645,3646,3647,3648,3650,3651,3652,3653,3654,3655,3656,3657,3658,3659,3660}
        writer.writerow([f"U{i:04d}",statement,"Selected for closer source/scale screening" if reviewed else "Index inventory only; no automatic transfer",f"https://github.com/j15marti/pvsnp/blob/{INDEX}/unconditional.txt"])
print(f"{len(rows)} unique LB entries across {len(counts)} classes")
print(f"{len(recent)} newer U-index records ({len(set(i for i,_ in recent))} distinct IDs); includes algorithms and equivalences")
print("U3392 appears twice in the source index; both records preserved for provenance.")
print("No inference of unrestricted lower-bound applicability from classification alone.")
