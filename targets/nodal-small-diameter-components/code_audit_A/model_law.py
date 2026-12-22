# Hostile audit A, test 4. The model law of Section 5 (density proportional to D_{S_0,eta}) for very small eta, with the index sets of the audited file.
# Own sampler (diam_law.py). Output: 3<Phi_{S_0}> directly from X^4-12X^2Y+12Y^2 and from the right side of (6.1); the leading order 6 o^2-3 Y^2 (threshold modes
# small, equivalent to Proposition N: 24b/nu=-2(V_e^2+2V_eV_o-V_o^2), V_e=2e, V_o=2o); the upper bound max p(z), 0<=z<=1.1 o; Lemma 5.1(a): mean and variance of
# Sigma against 2Y and 4Y; Lemma 5.3: distribution function of the sum of the odd |a_k|^2 against the Gamma law; (5.4).    Usage: python3 -u model_law.py seed
import sys, numpy as np
from math import log, lgamma
from scipy.stats import gamma
from diam_law import *
def lJ(k):
    s, t = 0., 1.
    for i in range(60): s += t; t *= -(j/2)**2/((i+1)*(k+i+1))
    return k*log(j/2)-lgamma(k+1)+log(s)
lmu = lambda k: log(2*np.pi/j)+log(k*k+1+2*j*Lam(k))+2*(lJ(k)-log(J1))
def run(L, chains, burn, sweeps, rng):
    K = 2
    while lJ(K+1) >= -L: K += 1
    lK = log(K); ke = max(k for k in range(2, 3*K+20, 2) if lJ(k) >= -L-1.9*lK); ko = max(k for k in range(3, 3*K+20, 2) if lmu(k) >= -L-5.9*lK)
    Ev = list(range(2, ke+1, 2)); Od = list(range(3, ko+1, 2)); ks = np.array(Ev+Od); e = .5+len(Ev); o = 1.+len(Od); Y = e+o; ev = ks % 2 == 0
    S = Model(ks, np.exp(-L), chains, rng); [S.sweep() for _ in range(burn)]; dirc, form, Sg, Ro, pin, ath = [], [], [], [], [], []
    P = [i for i, k in enumerate(ks) if k not in (ke, ko, ko-2)]
    for it in range(sweeps):
        S.sweep()
        if it % 2: continue
        R = np.abs(S.a)**2; a2 = S.a0**2; v = 0; off = rng.random(chains)*2*np.pi
        for q in range(4):
            zr = np.real(S.a*np.exp(1j*np.outer(off+2*np.pi*q/4+.3*q, ks)))
            for p in np.pi*(np.arange(5)+.5)/5: X = S.a0*np.cos(p)+2*(zr@np.cos(p+ks*np.pi/2)); Yp = np.cos(p)**2*e+np.sin(p)**2*o; v = v+(X**4-12*X*X*Yp+12*Yp**2)/20
        c, s = a2+2*R[:, ev].sum(1)-2*e, 2*R[:, ~ev].sum(1)-2*o
        dirc.append(v); form.append(3*(3*c*c+3*s*s+2*c*s)/8-.75*a2**2-2.25*(R**2).sum(1)); Sg.append(a2+2*R.sum(1)); Ro.append(R[:, ~ev].sum(1)); pin.append(np.abs(S.a[:, P]).sum(1)/S.a0); ath.append(np.stack([R[:, list(ks).index(k)] for k in (ke, ko-2, ko)], 1))
    m = lambda x: (np.mean(x), np.std(np.mean(x, 0), ddof=1)/np.sqrt(chains)); Sg = np.array(Sg); Ro = np.array(Ro).ravel(); z = np.linspace(0, 1.1*o, 999); g = gamma(len(Od))
    print(f'log(1/eta)={L}: K={K}, k_e={ke}, k_o={ko}, e={e}, o={o:.0f}, Y/o={Y/o:.3f}\n   3<Phi>: directly {m(dirc)[0]:.1f}+-{m(dirc)[1]:.1f}, from (6.1) {m(form)[0]:.1f}+-{m(form)[1]:.1f}; leading order 6o^2-3Y^2 = {6*o*o-3*Y*Y:.1f}; bound max p = {(6*(o-z)**2-9/7*(Y-z)**2-9/8*z*z).max():.1f}')
    print(f'   Sigma: mean {Sg.mean():.2f} (2Y={2*Y:.0f}), variance {Sg.var():.1f} (4Y={4*Y:.0f});  mean |a_ke|^2, |a_(ko-2)|^2, |a_ko|^2 = '+', '.join(f'{x:.3f}' for x in np.array(ath).reshape(-1, 3).mean(0))+f';  sum over pinned |a_k|/|a_0|: mean {np.mean(pin):.3f}, max {np.max(pin):.3f}')
    print('   P(sum of odd |a_k|^2 <= r), sampled / Gamma law: '+', '.join(f'r={r}: {(Ro <= r).mean():.3f}/{g.cdf(r):.3f}' for r in (1, 2, 3, 5, 8)), flush=True)
if __name__ == '__main__':
    rng = np.random.default_rng(int(sys.argv[1]))
    for L, ch, bu, sw in ((10, 200, 200, 600), (20, 200, 300, 600), (50, 120, 400, 500), (100, 60, 500, 400)): run(L, ch, bu, sw, rng)
