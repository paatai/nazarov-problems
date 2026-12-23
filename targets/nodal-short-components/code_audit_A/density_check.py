# Hostile audit A, test 4. Absolute value of the density: nu_eta(0) = E D(x), D = (a_0^2-|a_2|^2) chi_eta(|gamma_0|)/(4 pi) (Lemma 4.2 with T=0), and the same for T=1,
# nu_eta(1) = E_phi e^{-w_1^2} E D(x+w'), by plain Monte Carlo over the modes. To be compared with the direct count in the plane.
import sys, numpy as np
from exact_loops import loop
from law_of_modes import mu, j
rng = np.random.default_rng(3); ks = np.arange(2, 13); m = np.array([mu(k) for k in ks]); N = int(float(sys.argv[1])); B = 100000
etas = (.3, .6, 1., 1.5); acc = {T: [] for T in (0., 1.)}
for b in range(N//B):
    a = rng.normal(size=B); z = (rng.normal(size=(B, 11))+1j*rng.normal(size=(B, 11)))/np.sqrt(2); phi = rng.random(B)*2*np.pi
    for T in acc:
        w1 = np.cos(phi+np.pi/2); aT = a+T*np.cos(phi); zT = z+T*np.cos(phi[:, None]+ks*np.pi/2)
        c = np.where((np.abs(zT)**2)@m <= 2.6*aT**2)[0]   # contains the event for eta <= 1.5 (test 2: Q <= 1.2 eta there)
        ex = loop(zT[c]/aT[c][:, None], ks)-2*np.pi*j; wt = np.exp(-(T*w1[c])**2)*(aT[c]**2-np.abs(zT[c][:, 0])**2)/(4*np.pi)
        acc[T].append([np.sum(wt*np.clip(np.where(np.isfinite(ex), (e-ex)/(e/2), 0), 0, 1))/B for e in etas])
for i, e in enumerate(etas):
    s = '  '.join(f'nu({T:g}) = {np.mean(np.array(v)[:, i]):.4e}+-{np.std(np.array(v)[:, i])/np.sqrt(len(v)):.1e}' for T, v in acc.items()); print(f'eta={e}: {s}')
