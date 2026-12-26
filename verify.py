"""Build, validate the three Lean axiom reports and run independent checks."""
from pathlib import Path
import re
import subprocess
import sys

root = Path(__file__).resolve().parent


def main():
    subprocess.run(["lake", "build"], cwd=root, check=True)
    result = subprocess.run(["lake", "env", "lean", "-DwarningAsError=true",
                             "Zagreb.lean"], cwd=root, encoding="utf-8",
                            stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    print(result.stdout, flush=True)
    result.check_returncode()
    expected = {"chemical_witness", "unrestricted_witness", "witness_comparison"}
    reports = set(re.findall(
        r"'Zagreb\.(\w+)' does not depend on any axioms", result.stdout))
    if reports != expected:
        raise SystemExit(f"Missing or unexpected reports: {reports ^ expected}")
    print("PASS. All three certificates are axiom-free.", flush=True)
    subprocess.run([sys.executable, "check.py"], cwd=root, check=True)


if __name__ == "__main__":
    main()
