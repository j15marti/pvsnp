"""Reproduce HC68 finite controls. Run python3 check.py with Python 3.10+."""
from pathlib import Path
from subprocess import run
import sys
if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions.")
    here = Path(__file__).resolve().parent
    for script in ("schedule68.py", "overlap68.py", "dictionary68.py", "refute68.py"):
        print(script, flush=True)
        run([sys.executable, str(here / script)], check=True, cwd=here)
