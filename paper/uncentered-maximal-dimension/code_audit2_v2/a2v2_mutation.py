"""Mutation and unit tests of a2v2_verify.py: modified copies of the certificates are written to a
scratch directory outside the repository and checked."""
import json
import os
import sys

from a2v2_verify import run, L

SCRATCH = sys.argv[1] if len(sys.argv) > 1 else "/tmp/audit2v2_mut"
os.makedirs(SCRATCH, exist_ok=True)
D = 2 ** 20


def mutate(src, dst, changes=None, all_ones=False):
    lines = open(src).read().splitlines()
    data_idx = [k for k, s in enumerate(lines) if s.strip() and not s.startswith("#")]
    assert len(data_idx) == L
    mask = [s[3:].strip() for s in lines if s.startswith("#V ")]
    for i, k in enumerate(data_idx):
        row = [int(t) for t in lines[k].split()]
        if all_ones:
            row = [D if mask[i][j] == "1" else 0 for j in range(L)]
        for (ci, cj, dv) in (changes or []):
            if ci == i:
                row[cj] += dv
        lines[k] = " ".join(str(x) for x in row)
    open(dst, "w").write("\n".join(lines) + "\n")


cases = [
    ("inside", "+1 at (72,64)", [(72, 64, 1)], False),
    ("inside", "+3 at (73,65)", [(73, 65, 3)], False),
    ("inside", "+2^20 at (0,0)", [(0, 0, D)], False),
    ("cross", "+1 at (56,63)", [(56, 63, 1)], False),
    ("cross", "+1 at (72,64)", [(72, 64, 1)], False),
    ("inside", "w = 1 on V", None, True),
    ("cross", "w = 1 on V", None, True),
]
for mode, label, ch, ones in cases:
    src = f"../code/cert_{mode}_L128_g16_h1.txt"
    dst = os.path.join(SCRATCH, f"mut_{mode}_{len(label)}_{abs(hash(label)) % 10 ** 6}.txt")
    mutate(src, dst, ch, ones)
    r = run(dst, mode)
    print(json.dumps(dict(mode=mode, mutation=label, valid=r["valid"], violations=r["counts"]["violations"],
                          first_violations=r["violations_listed"][:4], max_Phi_side_ge_1=r["max_Phi_side_ge_1"],
                          seconds=r["seconds"])))
    os.remove(dst)
