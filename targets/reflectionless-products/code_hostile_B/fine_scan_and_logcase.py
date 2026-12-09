"""Hostile audit B:
(1) fine sign scan of delta0(lam, .) on (beta/2, 1+beta) (step 0.002) to test the 'exactly one sign change' claim (N4);
(2) B1u, gamma = beta - 1: W(t) = A log t + B on (0, inf); prediction A = 1 (residue of N at gamma = beta-1).
    Compute W(e) - W(1) = int_0^inf [k(e - tau) - k(1 - tau)] tau^{beta-1} dtau.
"""
import mpmath as mp
import selfsimilar_check as S

mp.mp.dps = 20


def scan(lam, b, step=mp.mpf("0.002")):
    k = b / 2 + step / 2
    vals = []
    while k < 1 + b - step / 2:
        vals.append((k, S.delta0(lam, k, b)))
        k += step
    changes = [(mp.nstr(a[0], 5), mp.nstr(c[0], 5)) for a, c in zip(vals[:-1], vals[1:]) if a[1] * c[1] < 0]
    return changes, min(v for _, v in vals[: len(vals) // 3])


def log_case(b):
    b = mp.mpf(b)
    kk = lambda x: x ** (-b) if x > 0 else -((-x) ** (-b))
    e = mp.e
    f = lambda tau: (kk(e - tau) - kk(1 - tau)) * tau ** (b - 1)
    return mp.quad(f, [0, 1, e, 2 * e, 10, 100, mp.inf])


if __name__ == "__main__":
    for b in ["0.3", "0.5", "0.8"]:
        b = mp.mpf(b)
        for lam in ["1.05", "2", "100"]:
            ch, mn = scan(lam, b)
            print(f"beta={b} lam={lam}: sign changes of delta0 in (beta/2, 1+beta): {ch}")
    for b in ["0.3", "0.5", "0.8"]:
        print(f"gamma = beta-1, beta={b}: W(e) - W(1) = {mp.nstr(log_case(b), 12)}  (prediction A = 1)")
