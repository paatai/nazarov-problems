# Curated by Paata Ivanisvili
# Evidence only (no proof uses it): numerical values of the pressure p_1 and of the rate function J.
# Periodic model: f_L(x) = sum_j c_j zeta_j exp(i k_j x), k_j = 2 pi j/L, c_j^2 = sqrt(2 pi)/L exp(-k_j^2/2); w_L = winding number.
# p_1(theta) = lim L^{-1} log E exp(theta w_L).  Under dQ_theta ~ exp(theta w_L) dP:  p_1'(theta) = E_theta w_L / L.
# Metropolis chains; proposals preserve the best Gaussian tilt (variances s(k), see Proposition 11) and are corrected exactly.
import numpy as np, math, sys, time
from scipy.optimize import brentq
rng = np.random.default_rng(76)
L = float(sys.argv[1]); nch = int(sys.argv[2]); nsweep = int(sys.argv[3])
kmax = 7.5
J = int(math.ceil(kmax*L/(2*math.pi)))
j = np.arange(-J, J+1); k = 2*math.pi*j/L
c = np.sqrt(math.sqrt(2*math.pi)/L)*np.exp(-k*k/4)
M = int(math.ceil(28*L)); x = np.arange(M)*L/M
E = np.exp(1j*np.outer(k, x))*c[:, None]
c1 = 2.6123753486854883/(4*math.sqrt(math.pi))
K = np.linspace(-12, 14, 260001); dK = K[1]-K[0]
def J_G(d):
    a = (K-d)*np.exp(-K*K/2); lmax = 1/a.max()
    B = lambda u: (a/(1-u*a)).sum()*dK
    lam = brentq(B, 0, lmax*(1-1e-9)) if d > 0 else 0.0
    s = 1/(1-lam*a)
    return (s-1-np.log(s)).sum()*dK, lam, s
def tilt(theta):
    # maximize theta*d - J_G(d): lam = theta/int s exp(-k^2/2)
    if theta == 0: return 0.0, np.ones(len(k))
    def g(d):
        val, lam, s = J_G(d)
        return lam*(s*np.exp(-K*K/2)).sum()*dK - theta
    d = brentq(g, 1e-4, 8.0, xtol=1e-6)
    val, lam, s = J_G(d)
    return d, 1/(1-lam*(k-d)*np.exp(-k*k/2))
def cn(shape): return (rng.standard_normal(shape)+1j*rng.standard_normal(shape))/math.sqrt(2)
def wind(f): return np.rint(np.angle(np.roll(f, -1, axis=1)*np.conj(f)).sum(axis=1)/(2*math.pi))
if len(sys.argv) > 4 and sys.argv[4] == "fine": thetas = [0.0, 0.5, 1.0, 1.5, 2.0, 3.0, 4.0, 5.0, 6.0]
else: thetas = [0.0, 0.5, 1.0, 1.5, 2.0, 2.5, 3.0, 4.0, 5.0, 6.0, 7.0, 8.0, 9.0, 10.0, 12.0, 14.0, 16.0]
from numpy.polynomial import polynomial as PP
p = 0.0; hist = []; z = None; sold = np.ones(len(k)); t0 = time.time()
print(f"L={L} chains={nch} modes={len(j)} grid={M} sweeps={nsweep}")
print(" theta  delta=2pi*E[w]/L   se     2pi*p_1    J(delta)  d^2/(2c1)  (2/3)d^3   J_G(d)   d_Gauss  drift  acc")
for th in thetas:
    dG, s = tilt(th)
    if z is None: z = cn((nch, len(k)))     # later values of theta start from the previous state
    f = z@E; w = wind(f); inv = 1/s-1
    e = th*w + (np.abs(z)**2*inv).sum(axis=1)
    acc = 0.0; ms = []
    for it in range(nsweep):
        r = rng.integers(3)
        if r == 0: b = 0.25*np.ones(len(k))
        elif r == 1:
            a = rng.integers(0, len(k)); b = 0.6*(np.abs(np.arange(len(k))-a) <= max(1, int(L/6)))
        else:
            a = rng.integers(0, len(k)); b = 1.0*(np.arange(len(k)) == a)
        zn = np.sqrt(1-b*b)*z + b*np.sqrt(s)*cn(z.shape)
        fn = zn@E; wn = wind(fn); en = th*wn + (np.abs(zn)**2*inv).sum(axis=1)
        ok = np.log(rng.random(nch)) < en-e
        z[ok] = zn[ok]; f[ok] = fn[ok]; w[ok] = wn[ok]; e[ok] = en[ok]
        acc += ok.mean()/nsweep; ms.append(w.copy())
    ms = np.array(ms); h = nsweep//3
    W = ms[h:].mean(axis=0)/L; m = W.mean(); se = W.std()/math.sqrt(nch)
    drift = 2*math.pi*(ms[2*h:].mean()-ms[h:2*h].mean())/L
    if th > 0:
        hist.append((th, m)); H = np.array(hist)
        if len(hist) >= 5: xs, ys = H[-5:, 0], H[-5:, 1]
        else:
            xs = np.concatenate([-H[:0:-1, 0], H[:, 0]]); ys = np.concatenate([-H[:0:-1, 1], H[:, 1]])
        q = PP.polyfit(xs, ys, min(3, len(xs)-1)); Qp = PP.polyint(q)
        p += PP.polyval(th, Qp) - PP.polyval(hist[-2][0], Qp)
    else: hist = [(0.0, 0.0)]
    d = 2*math.pi*m
    jg = J_G(d)[0] if d > 1e-3 else 0.0
    print(f"{th:6.2f}  {d:9.4f}  {2*math.pi*se:8.4f}  {2*math.pi*p:9.4f}  {th*d-2*math.pi*p:9.4f}  {d*d/(2*c1):9.4f}  {2*d**3/3:9.4f}  {jg:9.4f}  {dG:7.3f}  {drift:7.4f}  {acc:.2f}", flush=True)
print("time", time.time()-t0)
