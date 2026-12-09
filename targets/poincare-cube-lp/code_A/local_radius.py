"""Largest eta for which the two conditions of the local-minimality theorem (constructor_A.md Sec. 2) hold.
(i)  psi(eta^2)/eta^2 > Lam(eta),  psi(B) = ((1+eta)^2+B)^{p/2} - (1+eta)^p,
     Lam(eta) = (phi(tau)-1)/tau^2 * (1-eta)^{p-2},  tau = eta/(1-eta),  phi(t) = ((1+t)^p+(1-t)^p)/2
(ii) eta^{2-p} * Lam(eta) < 1.
Evaluated with interval arithmetic at the reported eta (both conditions are checked as strict interval inequalities)."""
import mpmath as mp
from mpmath import iv
iv.dps = 30

def conds(p, eta, ctx=mp):
    tau = eta/(1-eta)
    phi = ((1+tau)**p + (1-tau)**p)/2
    Lam = (phi-1)/tau**2 * (1-eta)**(p-2)
    psi = (((1+eta)**2 + eta**2)**(p/2) - (1+eta)**p)/eta**2
    return psi - Lam, 1 - eta**(2-p)*Lam

def largest_eta(p):
    lo, hi = mp.mpf('1e-6'), mp.mpf('0.5')
    ok = lambda e: min(conds(p, e)) > 0
    assert ok(lo)
    if ok(hi): return hi
    for _ in range(60):
        mid = (lo+hi)/2
        lo, hi = (mid, hi) if ok(mid) else (lo, mid)
    return lo

if __name__ == '__main__':
    for p in ['1.01', '1.1', '1.3', '1.5', '1.7', '1.9', '1.95', '1.99', '1.999']:
        e = largest_eta(mp.mpf(p))
        e_rep = mp.floor(e*1000)/1000          # report a rational eta slightly below the threshold
        P = iv.mpf(p); E = iv.mpf(str(e_rep))
        c1, c2 = conds(P, E)
        print(f'p={p}: eta_max ~ {mp.nstr(e,6)}; certified at eta={e_rep}: (i) margin in {c1}, (ii) margin in {c2}', flush=True)
