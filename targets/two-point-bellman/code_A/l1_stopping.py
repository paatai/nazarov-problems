"""Dyadic obstruction for the L^1-Poincare constant (constructor A, target two-point-bellman, TP4').

Simple random walk W_k = eps_1 + ... + eps_k (eps_i fair signs) stopped at a stopping time tau <= N is a finite dyadic
martingale g = W_tau with mean 0 and square function S(g) = sqrt(tau).  We look for tau with
    E|W_tau| / E sqrt(tau)  >  sqrt(pi/2) = 1.2533...
by optimal stopping (maximise E|W_tau| - lam E sqrt(tau), lam = sqrt(pi/2)), then recompute both expectations for the
resulting explicit rule with mpmath at 50 digits.

Usage: python3 l1_stopping.py [N]   (default N = 400; single core, seconds)
"""
import sys
import numpy as np
import mpmath as mp

lam = float(np.sqrt(np.pi / 2))
N = int(sys.argv[1]) if len(sys.argv) > 1 else 400

# backward induction on (k, w), w in [-k, k] with parity of k
stop = {}
V_next = None
for k in range(N, -1, -1):
    w = np.arange(-k, k + 1, 2)
    payoff = np.abs(w) - lam * np.sqrt(k)
    if k == N:
        V = payoff
        st = np.ones_like(w, dtype=bool)
    else:
        cont = 0.5 * (V_next[:-1] + V_next[1:])  # V_{k+1}(w-1), V_{k+1}(w+1) for w on level k
        st = payoff >= cont
        V = np.where(st, payoff, cont)
    stop[k] = st
    V_next = V
print(f"N={N}: optimal value of E|W_tau| - sqrt(pi/2) E sqrt(tau) = {V_next[0]:.6e}")

# exact evaluation of the rule with mpmath
mp.mp.dps = 50
p = {0: mp.mpf(1)}  # distribution of W at time k among non-stopped paths
EW, ES = mp.mpf(0), mp.mpf(0)
for k in range(0, N + 1):
    newp = {}
    for wv, pr in p.items():
        idx = (wv + k) // 2
        if stop[k][idx]:
            EW += pr * abs(wv)
            ES += pr * mp.sqrt(k)
        else:
            for s in (-1, 1):
                newp[wv + s] = newp.get(wv + s, mp.mpf(0)) + pr / 2
    p = newp
    if not p:
        break
ratio = EW / ES
print(f"E|W_tau| = {mp.nstr(EW, 20)}, E sqrt(tau) = {mp.nstr(ES, 20)}")
print(f"ratio = {mp.nstr(ratio, 20)}   vs sqrt(pi/2) = {mp.nstr(mp.sqrt(mp.pi/2), 20)}  (Davis s_1 ~ 1.30693)")
print(f"implied bound on any two-point-certified c_1: c_1 <= 1/ratio = {mp.nstr(1/ratio, 12)} ; sqrt(2/pi) = {mp.nstr(mp.sqrt(2/mp.pi), 12)}")
# describe the stopping region: for each k, the stopping set {w : stop}
regions = []
for k in range(0, min(N, 60) + 1):
    w = np.arange(-k, k + 1, 2)
    ws = w[stop[k]]
    if len(ws):
        nonneg = ws[ws >= 0]
        regions.append((k, int(nonneg.min()) if len(nonneg) else None))
print("first stopping level |w| >= b_k (k<=60):", regions[:61])
