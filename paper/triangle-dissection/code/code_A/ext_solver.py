"""Run the standalone CaDiCaL binary on a clause list with a hard time limit (CPU seconds)."""
import os
import subprocess
import tempfile

CADICAL = "/tmp/cadical/build/cadical"


def run_cadical(clauses, nvars, time_limit=None):
    """Returns (True, model_set) / (False, None) / (None, None) for SAT / UNSAT / unknown."""
    fd, path = tempfile.mkstemp(suffix=".cnf", dir="/tmp")
    with os.fdopen(fd, "w") as f:
        f.write(f"p cnf {nvars} {len(clauses)}\n")
        for c in clauses:
            f.write(" ".join(map(str, c)) + " 0\n")
    # CaDiCaL 3.x omits some variables from the printed witness unless --modelalllits=true
    cmd = [CADICAL, "-q", "--modelalllits=true"] + (["-t", str(int(time_limit))] if time_limit else []) + [path]
    out = subprocess.run(cmd, capture_output=True, text=True).stdout
    os.remove(path)
    status, model = None, set()
    for line in out.splitlines():
        if line.startswith("s "):
            status = {"s SATISFIABLE": True, "s UNSATISFIABLE": False}.get(line.strip())
        elif line.startswith("v "):
            model.update(int(t) for t in line[2:].split() if int(t) > 0)
    return status, (model if status else None)
