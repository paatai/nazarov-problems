# Curated by Paata Ivanisvili
# B12, (1.1), second test, WITHOUT division by 1+k^+/p, with growing M and with partially filled layers S.
# dev := Psi-C_2-Pi-y-f(k^+)-2k^-   for states (lam,S): S empty, S = random half, S = all sites but one.
# Printed: extrema of dev/(p^2+k^+) for |z|<=1 and for 1<|z|<=3, there with the index truncated at M (text)
# and not truncated (repair).  The claim of the text is |dev| <= C_a (p^2 (log p)^2 + k^+) with an absolute C_a.
import numpy as np
rng = np.random.default_rng(3)
P0 = 24.0

def logP(w, p, b):
    # log|prod_c (1-w/c)|, |c|=1:  P(w) = 2 b^p w^{p/2} T_p((w^{1/2}+w^{-1/2})/(2b))
    s = np.sqrt(w.astype(complex)); z = (s + 1 / s) / (2 * b)
    e = z + np.sqrt(z - 1) * np.sqrt(z + 1); e = np.where(np.abs(e) < 1, 1 / e, e); le = np.log(e)
    return p * np.log(b) + p / 2 * np.log(np.abs(w)) + p * le.real + np.log(np.abs(1 + np.exp(-2 * p * le)) + 1e-300)

def run(p, M):
    al = 2 / np.sqrt(p); b = np.cos(al / 2); lX = np.log(1 + P0 / p); q0 = p * lX
    t = 2 * np.arccos(b * np.cos(np.pi * (np.arange(p) + .5) / p)); sites = np.exp(1j * t)
    lr = (np.arange(M) - M) * lX
    mid = np.concatenate([(t[1:] + t[:-1]) / 2, [al, al + .3 * (t[0] - al)]])
    if len(mid) > 40:
        mid = np.append(mid[np.linspace(0, len(mid) - 1, 40).astype(int)], al)
    ang, lz = [], []
    for l in np.unique((np.array([0, .01, .05, .2, .5, .8, 1]) * (M - 1)).astype(int)):
        ang += list(mid); lz += [lr[l]] * len(mid)
    for x in np.concatenate([np.linspace(-1.5, 10, 40), np.linspace(10, M, 60)]):
        ang.append(np.pi); lz.append((x - M) * lX)
    ni = len(ang)
    for x in np.linspace(.02, np.log(3), 12):
        ang.append(np.pi); lz.append(x)
    ang = np.array(ang); lz = np.array(lz)
    big = lz - lr[0] > 500
    L = np.where(big, (lz - lr[0]) + 1j * (ang - np.pi), np.log(1 - np.exp(np.minimum(lz - lr[0], 600) + 1j * ang))) / lX
    Psi = (q0 / 2 * (L ** 2 + L) - 2 * L).real
    mu = np.maximum(lz - lr[0], 0) / lX
    lams = set(np.unique(np.linspace(0, M - 1, 30).astype(int))) | {1, 2, 3}
    Sum = np.zeros(len(lz)); ext = dict(inn=[9e9, -9e9], tr=[9e9, -9e9], un=[9e9, -9e9])
    for lam in range(M):
        w = np.exp(np.clip(lz - lr[lam], -300, 300) + 1j * ang); far = lz - lr[lam] > 300
        if lam in lams:
            for S in (np.zeros(p, bool), rng.random(p) < .5, np.arange(p) != rng.integers(p)):
                if S.all(): S[0] = False
                cs = sites[S]
                uS = np.where(far, S.sum() * (lz - lr[lam]), np.log(np.abs(1 - w[:, None] / cs[None, :])).sum(1)) if S.any() else 0.0
                rest = sites[~S]
                y = -2 * lam - (np.log(np.abs(1 - rest[:, None] / cs[None, :])).sum(1).max() if S.any() else 0.0)
                for name, k, sl in (("inn", mu - lam, slice(0, ni)), ("tr", np.minimum(mu, M) - lam, slice(ni, None)), ("un", mu - lam, slice(ni, None))):
                    kp = np.maximum(k, 0)
                    dev = (Psi - Sum - uS - y - q0 / 2 * (kp ** 2 + kp) - 2 * np.maximum(-k, 0)) / (p ** 2 + kp)
                    ext[name][0] = min(ext[name][0], dev[sl].min()); ext[name][1] = max(ext[name][1], dev[sl].max())
        Sum = Sum + np.where(far, p * (lz - lr[lam]), logP(w, p, b))
    return ext

print("extrema of dev/(p^2+k^+);  P_0 = 24")
for p in [32, 64, 128]:
    for M in [3 * p, 12 * p, 48 * p]:
        e = run(p, M)
        print("p=%4d M=%5d | |z|<=1: [%.3f,%.3f] | 1<|z|<=3: truncated index (text) max %7.2f ; not truncated [%.3f,%.3f]"
              % (p, M, *e["inn"], e["tr"][1], *e["un"]), flush=True)
