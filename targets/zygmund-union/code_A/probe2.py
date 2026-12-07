"""Structured unions (evidence only).  Usage: python3 probe2.py m"""
import os
os.environ.setdefault("OMP_NUM_THREADS", "2")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "2")
import sys
import numpy as np
from probe import erdos_turan, R_of, adversarial


def build(p, kind, rng):
    A = erdos_turan(p)
    N = int(A.max()) + 1
    if kind == "dil2":
        B = 2 * A + 1
    elif kind == "refl":
        B = N + 7 - A
    elif kind == "mod3":
        B = A + (A % 3) + 1
    elif kind == "blocks":
        w = max(1, N // p)
        B = A + (A // w) % p + 1
    elif kind == "shift_sq":                     # shift by x^2 mod small q
        B = A + ((np.arange(p) ** 2) % 7) + 1
    else:
        raise ValueError(kind)
    B = np.array(sorted(set(B.tolist()) - set(A.tolist())))
    return A, B


if __name__ == "__main__":
    m = float(sys.argv[1]) if len(sys.argv) > 1 else 0.5
    G = 1 << 15
    rng = np.random.default_rng(7)
    kinds = ["dil2", "refl", "mod3", "blocks", "shift_sq"]
    print(f"m={m}; columns: p, then for each kind lambda_min [R(B), R(AuB)]")
    for p in [11, 17, 23, 31, 41, 53, 61]:
        out = []
        for kd in kinds:
            A, B = build(p, kd, rng)
            S = np.concatenate([A, B])
            lam = adversarial(S, m, G, rng)
            out.append(f"{kd}:{lam:.3e}[{R_of(B)},{R_of(S)}]")
        print(p, " ".join(out), flush=True)
