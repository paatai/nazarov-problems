# Curated by Paata Ivanisvili
# Harmonic model: P > 0 on the torus T^n, mean 1, v = grad (-Delta)^{-1/2} P (Riesz transforms).  Is mean Re(P+i|V0+v|)^q >= Re(1+i|V0|)^q ?
import numpy as np, sys
from scipy.optimize import minimize
n, G, kmax, seeds = int(sys.argv[1]), int(sys.argv[2]), float(sys.argv[3]), int(sys.argv[4])
qs = [float(z) for z in sys.argv[5].split(',')]; ys = [float(z) for z in sys.argv[6].split(',')]; A0 = float(sys.argv[7]) if len(sys.argv) > 7 else 3.0
k1 = np.fft.fftfreq(G, 1.0/G); K = np.meshgrid(*([k1]*n), indexing='ij'); k2 = sum(k*k for k in K)
mask = (k2 <= kmax**2); ki = np.where(k2 > 0, 1/np.sqrt(np.maximum(k2, 1e-9)), 0.0); N = G**n
F = np.fft.fftn; I = lambda z: np.real(np.fft.ifftn(z))
def ev(x, q, y, raw=False):
    al = I(F(x[:N].reshape((G,)*n))*mask); d = x[N:]; nd = np.linalg.norm(d); e = d/nd
    z = np.exp(al); mz = z.mean(); P = z/mz; Ph = F(P)
    V = np.array([y*e[j]+I(-1j*K[j]*ki*Ph) for j in range(n)]); R = np.sqrt((V**2).sum(0)+1e-14)
    Z = (P+1j*R)**q; dZ = q*(P+1j*R)**(q-1); val = Z.real.mean()-((1+1j*y)**q).real
    size = q*np.mean(P*np.log(P)+1-P)
    if raw: return val/size, size/q, P.min(), P.max()
    lP = dZ.real; lV = -dZ.imag*V/R
    g = lP+sum(I(1j*K[j]*ki*F(lV[j])) for j in range(n)); g = P*(g-np.mean(g*P)); gs = q*np.log(P); gs = P*(gs-np.mean(gs*P))
    r = val/size; gr = I(F((g-r*gs)/size)*mask)/N
    ex = np.maximum(np.abs(al)-A0, 0); r2 = r+5*np.mean(ex**2); gr = gr+I(F(10*ex*np.sign(al))*mask)/N
    gY = y*np.array([lV[j].mean() for j in range(n)]); gd = (gY-(gY @ e)*e)/nd/size
    return r2, np.concatenate([gr.ravel(), gd])
for q in qs:
    for y in ys:
        out = []
        for sd in range(seeds):
            rng = np.random.default_rng(sd); x0 = np.concatenate([I(F(rng.normal(size=(G,)*n))*mask/(1+k2)**0.5).ravel()*3, rng.normal(size=n)])
            r = minimize(ev, x0, args=(q, y), jac=True, method='L-BFGS-B', options=dict(maxiter=400, maxcor=20)); out.append(ev(r.x, q, y, True))
        b = min(out); print('n=%d q=%.2f |V0|=%.2f: min gain/(q*entropy) %.4f  (entropy %.3g, P %.2g..%.3g); all %s' % (n, q, y, *b, ' '.join('%.3f' % o[0] for o in out)), flush=True)
