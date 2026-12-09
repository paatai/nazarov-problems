"""Hostile audit C: adversarial numerical tests of the ingredients of constructor_C.md
(evidence only; uses code_B/nb.py Body, 40-point Gauss-Legendre in sigma).

 T1  Lemma D  : 0 <= F - F o psi <= C_* F'^2 pointwise          (random bodies, d2 <= eta0)
 T2  Lemma S  : d2 <= C_S ||q - kappa|| for the best kappa        (random bodies with (N))
 T3  Lemma E  : ||E'|| <= C2 d3, ||E''|| <= C3 d4, osc(E - Psi2) <= C4 lam^2 d4  (d4 <= eta0)
 T4  Lemma R' : (a)-(e) pointwise at t = 1                         (d2 <= eta0)
 T5  Prop C'  : for arbitrary v (not only solutions) with d2 <= eta0 the proof gives
                ||N||          <= B_N   := [(C_l/2)d1 + (b0 + C_a d1)(1-db)^(-1/2) d2/lam + C_a d1/lam] ||v||
                ||M^-1 P_low N|| <= B_low := pi^2/(16 b0^2) [(C_l/2)d1 + (b0 + C_a d1)(1-db)^(-1/2) d2/lam] ||v||
                                   + (1/(2lam)) [C_a d1 (2pi^2 s_b/b0^2)(2b0 + C_aw lam d2) + C_aw lam d2 (2pi^2 s_a/b0^2)] ||v||
                on single modes (incl. |k| ~ pi/b0), mode pairs whose difference lies in S_low, random v.
"""
import os
import sys
import numpy as np

sys.dont_write_bytecode = True
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'code_B'))
from nb import Body  # noqa: E402

out = []


def say(s):
    print(s, flush=True)
    out.append(s)


ETA0, LAM0 = 0.01, 0.4
hp, hm = 1 + ETA0, 1 - ETA0
rm = hm
u0 = LAM0 * hp
Cp = u0 + ETA0
Sm = np.sqrt(1 - Cp ** 2)
kS = Cp / Sm
Cstar = 0.6069
CS = 7.8273
C2, C3, C4E = 1.2661, 2.3935, 2.5690
Cl = 2 * (1 + kS) + LAM0 ** 2 * (2 + ETA0) / Sm
Ca = (1 + LAM0) / Sm
Cw = 2 * hp * (1 + kS) / (rm * Sm ** 2) + 2 / Sm
sa = np.sqrt((2 * np.pi ** 2 / 6 - 3) / 128)
sb = np.sqrt(1 / 8 + 4 * sa ** 2)

NG = 1024
TH = np.pi * np.arange(NG) / NG          # pi-periodic grid
KK = np.fft.fftfreq(NG, 1.0 / NG) * 2    # even frequencies on [0, pi)


def dsp(f, n):
    return np.real(np.fft.ifft((1j * KK) ** n * np.fft.fft(f)))


def norms(body, upto):
    v = body.h(TH) - 1
    ds, acc = [], 0.0
    for j in range(upto + 1):
        acc += np.max(np.abs(body.h(TH, j) if j else v))
        ds.append(acc)
    return v, ds


def rand_body(rng, kmax, decay, target, which=2, with2=False):
    ks = list(range(2 if with2 else 4, kmax + 1, 2))
    coef = {k: (rng.normal() / k ** decay, rng.normal() / k ** decay) for k in ks}
    b = Body(coef)
    _, ds = norms(b, which)
    s = target / ds[which]
    return Body({k: (s * a, s * c) for k, (a, c) in coef.items()})


rng = np.random.default_rng(2026)

# ---------------------------------------------------------------- T1 Lemma D
worst_ratio, worst_neg = 0.0, 0.0
for trial in range(60):
    b = rand_body(rng, rng.choice([8, 16, 30]), rng.choice([0.0, 1.0, 2.0]), ETA0, which=2, with2=True)
    F = b.h(TH) * b.bfun(TH, 0 * TH)
    ps = b.psi(TH)
    Fps = b.h(ps) * b.bfun(ps, 0 * ps)
    F1 = dsp(F, 1)
    D = F - Fps
    worst_neg = min(worst_neg, D.min())
    m = F1 ** 2 > 1e-14
    worst_ratio = max(worst_ratio, np.max(D[m] / F1[m] ** 2))
say("T1 Lemma D (60 random bodies, d2 = eta0): min(F - F o psi) = %.2e (>= -roundoff), max (F - F o psi)/F'^2 = %.4f <= C_* = %.4f"
    % (worst_neg, worst_ratio, Cstar))

# ---------------------------------------------------------------- T2 Lemma S
wS = 0.0
for trial in range(200):
    b = rand_body(rng, rng.choice([6, 10, 20, 40]), rng.choice([0.0, 1.0, 2.0, 3.0]), ETA0 * rng.uniform(0.1, 1), which=2)
    v, ds = norms(b, 2)
    q = b.r(TH) * b.h(TH) ** 3
    kap = 0.5 * (q.max() + q.min())
    wS = max(wS, ds[2] / np.max(np.abs(q - kap)))
for k in range(4, 41, 2):           # single modes: v = A cos k t
    b = Body({k: (ETA0 / (1 + k + k * k), 0.0)})
    v, ds = norms(b, 2)
    q = b.r(TH) * b.h(TH) ** 3
    wS = max(wS, ds[2] / (0.5 * np.ptp(q)))
say("T2 Lemma S (200 random + single modes): max d2/||q - kappa*|| = %.4f <= C_S = %.4f" % (wS, CS))

# ---------------------------------------------------------------- T3 Lemma E
res = {lam: [0.0, 0.0, 0.0] for lam in (0.4, 0.2, 0.05)}
for trial in range(25):
    b = rand_body(rng, rng.choice([6, 10, 16]), rng.choice([1.0, 2.0, 3.0]), ETA0, which=4)
    v, ds = norms(b, 4)
    for lam in res:
        E = b.E(lam, TH)
        Psi2 = b.h(TH) ** 3 * 2 * b.Xi(TH, 0 * TH) / 12
        res[lam][0] = max(res[lam][0], np.max(np.abs(dsp(E, 1))) / ds[3])
        res[lam][1] = max(res[lam][1], np.max(np.abs(dsp(E, 2))) / ds[4])
        res[lam][2] = max(res[lam][2], np.ptp(E - Psi2) / (lam ** 2 * ds[4]))
for lam, (a, bb, c) in res.items():
    say("T3 Lemma E lam=%.2f (25 random bodies, d4 = eta0): ||E'||/d3 = %.4f <= %.4f ; ||E''||/d4 = %.4f <= %.4f ; osc(E-Psi2)/(lam^2 d4) = %.4f <= %.4f"
        % (lam, a, C2, bb, C3, c, C4E))

# ---------------------------------------------------------------- T4 Lemma R'
wa = wb = wc = wd = we1 = we2 = 0.0
for trial in range(40):
    b = rand_body(rng, rng.choice([6, 12, 24]), rng.choice([0.0, 1.0, 2.0]), ETA0, which=2)
    v, ds = norms(b, 2)
    d1, d2 = ds[1], ds[2]
    for lam in (0.4, 0.2, 0.05):
        b0 = np.arcsin(lam)
        u1 = lam * b.h(TH)
        tm = b.beta_plus(TH, u1)
        tp = b.beta_plus(TH, -u1)
        ell = b.ell(TH, u1)
        wa = max(wa, np.max(np.abs(ell - 2 * np.cos(b0))) / (Cl * d1))
        wb = max(wb, max(np.max(np.abs(tm - (TH + np.pi / 2 - b0))), np.max(np.abs(tp - (TH + np.pi / 2 + b0)))) / (Ca * d1))
        db = (1 + LAM0) * d2 / (rm * Sm)
        dm = dsp(tm - TH, 1)
        dp = dsp(tp - TH, 1)
        wc = max(wc, max(np.max(np.abs(dm)), np.max(np.abs(dp))) / db)
        wd = max(wd, np.max(np.abs(tp - tm - 2 * b0)) / (Cw * lam * d2))
        # (e): inverse maps on a common beta grid
        beta = TH + np.pi / 2
        inv_m = np.interp(beta, np.concatenate([tm - np.pi, tm, tm + np.pi]), np.concatenate([TH - np.pi, TH, TH + np.pi]))
        inv_p = np.interp(beta, np.concatenate([tp - np.pi, tp, tp + np.pi]), np.concatenate([TH - np.pi, TH, TH + np.pi]))
        dlm = inv_m - (beta - np.pi / 2 + b0)
        dlp = inv_p - (beta - np.pi / 2 - b0)
        Caw = (Cw + 2 * (b0 / lam) * (1 + LAM0) / (rm * Sm)) / (1 - db)
        we1 = max(we1, max(np.max(np.abs(dlm)), np.max(np.abs(dlp))) / (Ca * d1))
        we2 = max(we2, np.max(np.abs(dlm - dlp)) / (Caw * lam * d2))
say("T4 Lemma R' (40 random bodies x lam in {0.4,0.2,0.05}, d2 = eta0): worst ratio actual/bound: "
    "(a) %.3f (b) %.3f (c) %.3f (d) %.3f (e1) %.3f (e2) %.3f   (all must be <= 1)" % (wa, wb, wc, wd, we1, we2))

# ---------------------------------------------------------------- T5 Prop C'


def mk(lam, k):
    b0 = np.arcsin(lam)
    return np.cos(b0) + np.cos(k * np.pi / 2) * np.sin(k * b0) / (k * np.sin(b0))


def propC_test(b, lam):
    v, ds = norms(b, 2)
    d1, d2 = ds[1], ds[2]
    b0 = np.arcsin(lam)
    vhat = np.fft.fft(v) / NG
    vL2 = np.sqrt(np.sum(np.abs(vhat) ** 2))
    ik = KK.astype(int)
    mult = np.array([mk(lam, k) if k != 0 else 0.0 for k in ik])
    Lv = np.real(np.fft.ifft(mult * vhat * NG))
    Phi1 = 0.5 * (np.arcsin(lam) / lam + np.sqrt(1 - lam ** 2))
    Nf = b.Phi(lam, TH) - Phi1 - Lv
    Nhat = np.fft.fft(Nf) / NG
    Nl2 = np.sqrt(np.sum(np.abs(Nhat) ** 2))          # includes the mean of N (stricter)
    low = np.array([(k % 4 == 2) and 6 <= abs(k) <= np.pi / b0 for k in ik])
    Rlow = np.sqrt(np.sum(np.abs(Nhat[low] / mult[low]) ** 2))
    db = (1 + LAM0) * d2 / (rm * Sm)
    Caw = (Cw + 2 * (b0 / lam) * (1 + LAM0) / (rm * Sm)) / (1 - db)
    n12part = (Cl / 2) * d1 + (b0 + Ca * d1) * d2 / (lam * np.sqrt(1 - db))
    BN = (n12part + Ca * d1 / lam) * vL2
    Blow = (np.pi ** 2 / (16 * b0 ** 2)) * n12part * vL2 + (1 / (2 * lam)) * (
        Ca * d1 * (2 * np.pi ** 2 * sb / b0 ** 2) * (2 * b0 + Caw * lam * d2) + Caw * lam * d2 * (2 * np.pi ** 2 * sa / b0 ** 2)) * vL2
    return Nl2 / BN, (Rlow / Blow if Blow > 0 else 0.0), lam ** 2 * Rlow / (d2 * vL2), Rlow, Nl2


cases = []
for lam in (0.4, 0.2, 0.1, 0.05):
    b0 = np.arcsin(lam)
    kb = 2 * int(np.pi / b0 / 2)          # largest even k <= pi/b0
    for d2t in (ETA0, min(ETA0, 0.026 * lam ** 2)):
        for k in sorted(set([4, 6, 8, 10, 12, kb - 4, kb - 2, kb, kb + 2, kb + 4, kb + 6])):
            if k < 4:
                continue
            A = d2t / (1 + k + k * k)
            cases.append(('mode %d' % k, lam, d2t, Body({k: (A, 0.0)})))
        for a in (4, 6, 8, 12, 20):
            for gap in (6, 10, 14):
                for c, ph in ((1.0, 0.0), (0.3, 0.7), (3.0, 1.9)):
                    coef = {a: (1.0, 0.0), a + gap: (c * np.cos(ph), c * np.sin(ph))}
                    bb = Body(coef)
                    _, ds = norms(bb, 2)
                    s = d2t / ds[2]
                    cases.append(('pair %d+%d c=%.1f' % (a, a + gap, c), lam, d2t,
                                  Body({k: (s * x, s * y) for k, (x, y) in coef.items()})))
        for trial in range(12):
            cases.append(('random', lam, d2t, rand_body(rng, rng.choice([10, 20, 40]), rng.choice([0.0, 1.0, 2.0]), d2t, which=2)))

worst = {}
for name, lam, d2t, b in cases:
    rN, rlow, Keff, Rlow, Nl2 = propC_test(b, lam)
    key = (lam, d2t == ETA0)
    w = worst.setdefault(key, [0, '', 0, '', 0, ''])
    if rN > w[0]:
        w[0], w[1] = rN, name
    if rlow > w[2]:
        w[2], w[3] = rlow, name
    if Keff > w[4]:
        w[4], w[5] = Keff, name
say("T5 Prop C' remainder bounds over %d adversarial v (single modes incl. |k| ~ pi/b0, S_low-difference pairs, random):" % len(cases))
say("   lam    d2        max ||N||/B_N [case]                 max ||M^-1 P_low N||/B_low [case]        max lam^2||M^-1P_low N||/(d2||v||) (K_low = 17.22)")
for (lam, full), w in sorted(worst.items(), key=lambda z: (-z[0][0], not z[0][1])):
    say("   %.2f   %-8s  %.4f [%s]%s %.4f [%s]%s %.4f [%s]" % (
        lam, 'eta0' if full else '.026lam^2', w[0], w[1], ' ' * max(1, 22 - len(w[1])), w[2], w[3],
        ' ' * max(1, 22 - len(w[3])), w[4], w[5]))
open(__file__.replace('.py', '.txt'), 'w').write("\n".join(out) + "\n")
