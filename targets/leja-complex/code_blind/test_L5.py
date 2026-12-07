"""L5: y_0=0, y_j=e^{2 pi i (j-1) alpha}. Checks the identity I_1(y) = min over compositions of q-1 of prod P_{l_i}(alpha)
against the exact I_tau dynamic program, then computes f(N) = min_{compositions of N} prod P_{l_i}(alpha) for the golden
ratio up to N = NMAX by an O(N^2) dynamic program, and reports its growth.

frac(d alpha) is computed exactly modulo 2^64 from A = round(alpha 2^64) (error <= d 2^-65), as a signed residue, so
||d alpha|| has full relative precision.
"""
import sys
import numpy as np
from mpmath import mp, sqrt, floor
from itau import log_I_tau

mp.prec = 200
NMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 20000


def signed_frac_golden(n):
    alpha = (sqrt(5) - 1) / 2
    A = int(floor(alpha * mp.mpf(2) ** 64 + mp.mpf(1) / 2))
    d = np.arange(1, n + 1, dtype=np.uint64)
    with np.errstate(over="ignore"):
        r = d * np.uint64(A)  # wraps mod 2^64
    return r.view(np.int64).astype(np.float64) / 2.0**64  # in [-1/2,1/2)


def logP_table(n):
    x = signed_frac_golden(n)
    lg = np.log(2 * np.abs(np.sin(np.pi * x)))
    return np.concatenate([[0.0], np.cumsum(lg)])  # logP[l], l=0..n


def comp_dp(logP, n):
    """logf[N] = min over compositions of N of sum logP[l_i]; also last part."""
    logf = np.full(n + 1, np.inf)
    last = np.zeros(n + 1, dtype=np.int64)
    logf[0] = 0.0
    for N in range(1, n + 1):
        cand = logP[1:N + 1] + logf[N - 1::-1]  # l=1..N : logP[l] + logf[N-l]
        k = int(np.argmin(cand))
        logf[N] = cand[k]
        last[N] = k + 1
    return logf, last


def parts(last, N):
    out = []
    while N > 0:
        out.append(int(last[N]))
        N -= last[N]
    return out[::-1]


if __name__ == "__main__":
    # identity check against the exact I_1 dynamic program (small q, double precision angles)
    alpha = float((sqrt(5) - 1) / 2)
    logP_small = logP_table(400)
    logf_small, _ = comp_dp(logP_small, 400)
    maxerr = 0.0
    for q in range(1, 300):
        y = np.concatenate([[0.0], np.exp(2j * np.pi * np.arange(q) * alpha)])
        maxerr = max(maxerr, abs(log_I_tau(y, 1.0) - logf_small[q - 1]))
    print("identity: max |log I_1(y) - log f(q-1)| for q<=299:", maxerr)

    logP = logP_table(NMAX)
    print("min_{1<=l<=NMAX} P_l(golden) =", np.exp(logP[1:].min()), "at l =", 1 + int(np.argmin(logP[1:])))
    logf, last = comp_dp(logP, NMAX)
    F = [1, 2]
    while F[-1] + F[-2] <= NMAX + 1:
        F.append(F[-1] + F[-2])
    print(" m  F_m      P_{F_m}     f(F_m-1)   log f(F_m-1)/log F_m   #parts  max_{N<F_m} f(N)  parts(F_m-1) (first 12)")
    for m, Fm in enumerate(F):
        if Fm - 1 < 1 or Fm - 1 > NMAX:
            continue
        N = Fm - 1
        pp = parts(last, N)
        mx = np.exp(logf[1:N + 1].max())
        print(f"{m:2d} {Fm:7d} {np.exp(logP[Fm]) if Fm <= NMAX else float('nan'):10.4f} {np.exp(logf[N]):11.4f}"
              f" {logf[N] / np.log(Fm):10.4f} {len(pp):8d} {mx:14.4f}   {pp[:12]}")
    # running maximum of f
    print("running max of f(N) at N = 10^k:")
    for k in range(1, 8):
        N = 10**k
        if N > NMAX:
            break
        print(f"  N<={N:8d}: max f = {np.exp(logf[1:N + 1].max()):.4f} at N={1 + int(np.argmax(logf[1:N + 1]))}")
    np.save("/tmp/l5_logf.npy", logf)
