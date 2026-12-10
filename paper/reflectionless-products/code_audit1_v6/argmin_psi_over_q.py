"""Audit 1 of version 6 (evidence only).

Item (q) states for check_window.py and for part A of check_hostile_F.py that min_r Psi(r)/Q(r) is attained at
r = g; the stored outputs print the minimum but not where it is attained.  This script reruns both computations
from the unchanged files in ../code, with one added line in each that records the grid point of the minimum, and
prints that point next to g.  No other quantity is changed or added.  Single thread; about 12 seconds.

    OMP_NUM_THREADS=1 python3 argmin_psi_over_q.py
"""
import os
import sys
import types

CODE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "code")


def load(name, patches):
    with open(os.path.join(CODE, name)) as fh:
        src = fh.read()
    for old, new in patches:
        assert src.count(old) == 1, (name, old)
        src = src.replace(old, new)
    mod = types.ModuleType(name[:-3])
    mod.__file__ = os.path.join(CODE, name)
    if CODE not in sys.path:
        sys.path.insert(0, CODE)
    exec(compile(src, name, "exec"), mod.__dict__)
    return mod


window = load("check_window.py", [
    ("        worst_sharp = min(worst_sharp, P / Q)\n",
     "        if P / Q < worst_sharp:\n            arg_sharp = r\n        worst_sharp = min(worst_sharp, P / Q)\n"),
    ("    Kb = 2 ** beta",
     "    print(f'    AUDIT argmin of P/Q: r = {arg_sharp!r}; g = {g!r}; smallest grid point = {rs[0]!r}; "
     "attained at g: {arg_sharp == g}')\n    Kb = 2 ** beta"),
])

hostile = load("check_hostile_F.py", [
    ("        ms = min(ms, P / Q)\n",
     "        if P / Q < ms:\n            arg_ms = r\n        ms = min(ms, P / Q)\n"),
    ("    if g <= 1 / 16:\n",
     "    print(f'   AUDIT argmin of P/Q: r = {arg_ms!r}; g = {g!r}; smallest grid point = {rs_grid[0]!r}; "
     "attained at g: {arg_ms == g}')\n    if g <= 1 / 16:\n"),
])

if __name__ == "__main__":
    print("##### check_window.py")
    for beta in [0.3, 0.5, 0.8]:
        window.run(beta)
    print("\n##### check_hostile_F.py, part A")
    sys.argv = ["check_hostile_F.py", "A"]
    hostile.main()
