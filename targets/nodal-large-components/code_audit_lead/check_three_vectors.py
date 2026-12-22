"""Second route to Lemma E3 (ii) in the plane: sup over w of the measure of {(psi_2,psi_3,psi_4): |1+e^{i psi_2}+e^{i psi_3}+e^{i psi_4}+w|<=delta}
divided by delta^2 log(1/delta).  Integrating out psi_2, psi_3 exactly: for given v, the measure of |v+e^{ia}+e^{ib}|<=delta is computed from the
density of e^{ia}+e^{ib}, which is 1/(pi^2 r sqrt(4-r^2)) at distance r."""
import numpy as np
rng = np.random.default_rng(2)
def meas(w, d, N=400000):
    p = 2*np.pi*(np.arange(N)+.5)/N; v = abs(1+w+np.exp(1j*p))          # remaining sum of two unit vectors must be within d of -v
    # mass of a disc of radius d about distance v for the radial density f(r)=1/(pi^2 r sqrt(4-r^2)); radial mass function P(|.|<=r)=(2/pi) arcsin(r/2)
    lo, hi = np.clip(v-d, 0, 2), np.clip(v+d, 0, 2); ring = (2/np.pi)*(np.arcsin(hi/2)-np.arcsin(lo/2))
    ang = np.where(v > d, np.arcsin(np.clip(d/np.maximum(v, 1e-300), 0, 1))/np.pi, 1.0)   # fraction of directions: an upper bound
    return np.mean(ring*ang)
for d in (1e-1, 1e-2, 1e-3, 1e-4):
    ws = [0, -1, 1, -2, -3, 1j, -1+1j, -1-2j]+[3*(rng.random()+1j*rng.random())*np.exp(2j*np.pi*rng.random()) for _ in range(40)]
    m = [meas(w, d)/(d*d*np.log(1/d)) for w in ws]; i = int(np.argmax(m))
    print("delta=%.0e  sup_w measure/(delta^2 log(1/delta)) = %.3f at w=%s" % (d, m[i], np.round(ws[i], 3)))
