# Curated by Paata Ivanisvili
# Independent check of (6.5)-(6.6) and of the density step in Theorem 2 (hostile audit A), and of the Abel means.
# phi, psi: random functions of the first digit; N in the range of the second scale. Then the report predicts
#   (A_N^{+-} z phi, psi) = -i (phi,psi) * mean_R b_2(+-R tau_2) + (contribution of the first scale, -> 0 by Wiener).
import numpy as np
from multi_scale import build, averages, pair, L

rng = np.random.default_rng(7)
Ms, lam = [20, 24], [1/16, 3e-8]
o = build(Ms, lam, 2); z = o['z'].astype(complex); n = o['n']
d1 = o['dig'][0]


def b2_mean(sign, N, M, tau, samples=400001):
    # mean over R of b(sign R tau); for large N an average over equally spaced R
    th, vt = M**-.5, M**-.25
    k = np.arange(-(M-1), M); k = k[k != 0]
    w = (1-np.abs(k)/M)/k*(np.exp(1j*th*k)-np.exp(1j*vt*k))
    # exact geometric sums, summation over R = 1..N (sign +) or 0..N-1 (sign -)
    q = np.exp(1j*sign*k*tau)
    r = np.exp(1j*sign*k*tau*N)
    g = (1-r)/(1-q)*(q if sign > 0 else 1)
    return (w*g).sum()/N


tau2 = lam[1]/Ms[1]
print('second scale of Theorem 2, random vectors depending on the first digit')
for N in (int(np.ceil(Ms[1]**-.25/tau2)), int(np.ceil(1/tau2)), int(np.ceil(5/tau2)), int(np.ceil(50/tau2))):
    Ap, Am = averages(o, N)
    for _ in range(2):
        f = (rng.normal(size=Ms[0])+1j*rng.normal(size=Ms[0]))[d1]
        g = (rng.normal(size=Ms[0])+1j*rng.normal(size=Ms[0]))[d1]
        ip = (f*g.conj()).mean()
        print('  N=%d future %s predicted %s | past %s predicted %s' % (
            N, np.round(pair(Ap.astype(complex), z*f, g), 4), np.round(-1j*ip*b2_mean(1, N, Ms[1], tau2), 4),
            np.round(pair(Am.astype(complex), z*f, g), 4), np.round(-1j*ip*b2_mean(-1, N, Ms[1], tau2), 4)))

print('Theorem 1, Abel means (1-r) sum r^n (U^nXU^-n - U^-n X U^n) on (z,1), r = 1-1/N, one scale')
for M in (40, 160, 640):
    o = build([M], [1/16], 1)
    z = o['z'].astype(complex); X = o['X'].astype(complex); t = o['t'].astype(float)
    N = int(np.ceil(M**.5*16)); r = 1-1/N
    w = np.exp(1j*t)
    ab = X*(1-r)*(1/(1-r*np.conj(w))-1/(1-r*w))
    ces = X*0
    S = sum(np.exp(1j*k*t) for k in range(1, N+1))/N
    ces = X*(np.conj(S)-S)
    print('  M=%d N=%d Abel %.4f Cesaro (summed directly) %.4f' % (M, N, pair(ab, z, np.ones(M)).real, pair(ces, z, np.ones(M)).real))
