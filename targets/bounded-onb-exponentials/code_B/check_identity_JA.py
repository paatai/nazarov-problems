"""Checks (mpmath, 50 digits):
 (a) S_n(t) := sum_{k<n} c_k U_k(t), c_k = (2/Lam) i^k (k+1) J_{k+1}(Lam), equals
     A_{n-1}(phi) - i^n J_n U_{n-2}(t) - i^{n+1} J_{n+1} U_{n-1}(t),  t = cos phi,
     where A_m(phi) = sum_{|k|<=m} i^k J_k(Lam) e^{ik phi} (Jacobi-Anger partial sum).
 (b) Lemma JA: if Lam * min_{|psi-phi|<=delta} sin(psi) >= m then
     |A_m(phi)| <= (2/pi)[log cot(delta/4) + delta + sqrt(2 delta / sin(delta/2))];
     tested on grids; reports the worst ratio |A_m| / bound.  Evidence only."""
import os
import mpmath as mp
mp.mp.dps = 50
out = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "check_identity_JA.txt"), "w")
def say(s=""):
    print(s, flush=True); out.write(s + "\n")

def U(k, phi):
    if k == -1: return mp.mpf(0)
    if k == -2: return mp.mpf(-1)
    return mp.sin((k + 1) * phi) / mp.sin(phi)

def A(m, Lam, phi):
    return mp.besselj(0, Lam) + 2 * mp.fsum((1j) ** k * mp.besselj(k, Lam) * mp.cos(k * phi) for k in range(1, m + 1))

worst = 0
for n in (1, 2, 3, 7, 20):
    for Lam in (mp.mpf("0.7"), mp.mpf(5), mp.mpf(31.3)):
        for phi in (mp.mpf("0.4"), mp.mpf("1.3"), mp.mpf("2.9")):
            S = mp.fsum((2 / Lam) * (1j) ** k * (k + 1) * mp.besselj(k + 1, Lam) * U(k, phi) for k in range(n))
            rhs = A(n - 1, Lam, phi) - (1j) ** n * mp.besselj(n, Lam) * U(n - 2, phi) \
                - (1j) ** (n + 1) * mp.besselj(n + 1, Lam) * U(n - 1, phi)
            worst = max(worst, abs(S - rhs))
say(f"(a) identity: max |S_n - (A_(n-1) - boundary)| = {mp.nstr(worst, 3)}")

def bound(delta):
    return (2 / mp.pi) * (mp.log(mp.cot(delta / 4)) + delta + mp.sqrt(2 * delta / mp.sin(delta / 2)))

say("(b) Lemma JA: worst |A_m(phi)|/bound over admissible (m, Lam, phi), for several delta")
for delta in (mp.mpf("0.1"), mp.mpf("0.3"), mp.mpf("0.6"), mp.mpf("1.0")):
    w, arg = 0, None
    for Lam in (3, 10, 40, 160, 640):
        for j in range(1, 60):
            phi = mp.pi * j / 60
            if not (delta < phi < mp.pi - delta): continue
            s1 = min(mp.sin(phi - delta), mp.sin(phi + delta))
            mmax = int(mp.floor(Lam * s1))
            for m in sorted(set([0, mmax // 2, max(mmax - 1, 0), mmax])):
                val = abs(A(m, mp.mpf(Lam), phi))
                r = val / bound(delta)
                if r > w: w, arg = r, (Lam, mp.nstr(phi, 4), m, mp.nstr(val, 4))
    say(f"  delta = {mp.nstr(delta, 2)}: bound = {mp.nstr(bound(delta), 5)}, worst ratio = {mp.nstr(w, 4)} at (Lam, phi, m, |A|) = {arg}")
# sup of |A_m| on the critical line Lam sin(phi) = m (no delta margin) for growth check
say("(c) |A_m(phi)| at the turning point m = floor(Lam sin phi), phi = pi/2 (no margin): ")
for Lam in (10, 100, 1000, 3000):
    m = int(Lam)
    say(f"  Lam = {Lam}: |A_m(pi/2)| = {mp.nstr(abs(A(m, mp.mpf(Lam), mp.pi / 2)), 5)}")
out.close()
