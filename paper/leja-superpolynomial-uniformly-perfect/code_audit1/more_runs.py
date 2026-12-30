# Curated by Paata Ivanisvili
# Additional runs of the packaged program code/corridor_model.py (unchanged), made for the merge of the two paper audits.
# Usage: python3 more_runs.py ; it needs the compiled program leja_greedy in the folder code, see the head of corridor_model.py.
# Arguments of a run: p M X d eps Dmin theta start passive g (as in corridor_model.py).
import subprocess, os
here = os.path.dirname(os.path.abspath(__file__)); code = os.path.join(here, "..", "code")
runs = ["4 6 2.0 0.4 0.001 20 0.05 0 0 2", "4 7 2.0 0.5 0.001 20 0.05 11 0 2", "4 6 2.0 0.6 0.001 20 0.05 3 1 2",
        "6 5 1.8 0.6 0.001 20 0.05 3 0 2", "6 5 1.9 0.5 0.001 20 0.05 100 1 2", "6 6 1.7 0.5 0.001 20 0.05 0 0 2",
        "8 5 1.7 0.6 0.001 20 0.05 0 0 2", "8 4 1.7 0.8 0.001 20 0.05 17 0 2", "8 5 1.6 0.5 0.001 20 0.05 5 0 2",
        "12 4 1.6 0.9 0.001 20 0.05 0 0 2", "12 4 1.5 0.6 0.001 20 0.05 8 0 2", "12 5 1.3 0.6 0.001 20 0.05 0 0 2",
        "16 4 1.5 0.9 0.001 20 0.05 21 0 2", "16 4 1.4 0.6 0.001 20 0.05 0 0 2", "16 5 1.25 0.6 0.001 20 0.05 0 0 2"]
with open(os.path.join(here, "more_runs.txt"), "w") as f:
    f.write("Curated by Paata Ivanisvili\n")
    for r in runs:
        out = subprocess.run(["python3", "corridor_model.py"] + r.split(), cwd=code, capture_output=True, text=True)
        f.write("\narguments: " + r + "\n" + out.stdout + (out.stderr[-300:] if out.returncode else "")); f.flush()
