"""Reproduce the HC69 controls. Run python3 check.py with Python 3.10+."""
from pathlib import Path
from subprocess import run
import sys
if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions.")
    root = Path(__file__).resolve().parent
    for script in ("select69.py", "forest69.py", "gates69.py", "project69.py"):
        print(script, flush=True)
        run([sys.executable, "-B", str(root / script)], check=True, cwd=root)
