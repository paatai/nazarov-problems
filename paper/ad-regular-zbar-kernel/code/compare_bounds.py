"""Hostile auditor: do the constructor's claimed error bars (touching_T4.txt / touching_T4R.txt) contain the
40-digit multipole values of multipole_check.py?  Recomputes the constructor's quadrature at full float64
precision (copy of code_C/touching_T4.py in this folder) and compares |float64 value - multipole value| with the
constructor's bound eK (resp. eC).  Output: compare_bounds.txt
"""
import mpmath as mp

from touching_T4 import IFS as CIFS
import multipole_check as M


def main():
    out = ["== constructor quadrature (float64, eta=1e-10) vs 40-digit multipole; ratio = |diff| / claimed bound"]
    cons = {
        'T4': CIFS([(0.25, b, False) for b in [0, 0.25 + 0.25j, 0.75 + 0.75j, 0.75]]),
        'T4R': CIFS([(0.25, 0, False), (-0.25, 0.5 + 0.5j, False), (0.25, 0.75 + 0.75j, False), (0.25, 0.75, False)]),
    }
    mpsys = {
        'T4': M.IFS([(mp.mpf(1) / 4, 0), (mp.mpf(1) / 4, mp.mpc(1, 1) / 4), (mp.mpf(1) / 4, 3 * mp.mpc(1, 1) / 4),
                     (mp.mpf(1) / 4, mp.mpf(3) / 4)]),
        'T4R': M.IFS([(mp.mpf(1) / 4, 0), (-mp.mpf(1) / 4, mp.mpc(1, 1) / 2), (mp.mpf(1) / 4, 3 * mp.mpc(1, 1) / 4),
                      (mp.mpf(1) / 4, mp.mpf(3) / 4)]),
    }
    worst = 0.0
    for name in ('T4', 'T4R'):
        for ws in M.CONSTRUCTOR[name]:
            w = tuple(int(ch) for ch in ws)
            PK, eK, PC, eC, x = cons[name].cm(w, eta=1e-10)
            _, QK, tK, QC, tC, _ = mpsys[name].phi(w)
            dK = float(abs(mp.mpc(PK) - QK))
            dC = float(abs(mp.mpc(PC) - QC))
            worst = max(worst, dK / eK, dC / eC)
            out.append("%-3s w=%-4s |dK|=%.2e  bound eK=%.2e  ratio %.3f   |dC|=%.2e  bound eC=%.2e  ratio %.3f"
                       % (name, ws, dK, eK, dK / eK, dC, eC, dC / eC))
    out.append("worst ratio %.3f  (<1 means every claimed bound holds)" % worst)
    with open(__file__.replace('.py', '.txt'), 'w') as fh:
        fh.write('\n'.join(out) + '\n')
    print('\n'.join(out))


if __name__ == '__main__':
    main()
