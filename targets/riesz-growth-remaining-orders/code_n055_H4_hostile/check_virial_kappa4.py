# Curated by Paata Ivanisvili
# Test of [V, Corollary 3.6] with kappa = 4 (used in Lemma 6.1 of the fourth report of constructor H, N055):
# L = int int K(x-y).(Y(x)-Y(y)) dmu dmu >= eta int int (N(x)N(y))^{-2}|x-y|^{1-s} dmu dmu, Y = N^{-4}x, N^2 = |x|^2+1, eta = 1-4/(s-1),
# for positive measures mu = sum w_i N(p_i, tau_i^2), all dimensions d (also d large, s about d/2).
import numpy as np
from scipy.special import gammaln
rng = np.random.default_rng(7)
x0, w0 = np.polynomial.legendre.leggauss(44)
def nodes(a, b):
    U = 0.5*(b-a)*x0+0.5*(a+b); return np.exp(U), 0.5*(b-a)*w0
def E(d, s, P, w, tau):
    l1, W1 = nodes(-16, 8); l2, W2 = nodes(-16, 8); t, Wt = nodes(-14, 14)
    A1 = l1[:, None, None]; A2 = l2[None, :, None]; T = t[None, None, :]; lam = (s-1)/2
    base = np.log(W1*l1)[:, None, None]+np.log(W2*l2)[None, :, None]+np.log(Wt)[None, None, :]+lam*np.log(T)-gammaln(lam)-A1-A2
    tot = 0.0
    for i in range(len(w)):
        for j in range(len(w)):
            gi, gj = 1/(2*tau[i]**2), 1/(2*tau[j]**2); pii, pjj, pij = P[i] @ P[i], P[j] @ P[j], P[i] @ P[j]
            a = A1+T+gi; c = A2+T+gj; det = a*c-T*T
            q = (c*gi*gi*pii+a*gj*gj*pjj+2*T*gi*gj*pij)/det-gi*pii-gj*pjj
            tot += w[i]*w[j]*np.sum(np.exp(base+0.5*d*(np.log(gi)+np.log(gj)-np.log(det))+q))
    return tot
def L(d, s, P, w, tau):
    l, Wl = nodes(-16, 8); t, Wt = nodes(-14, 14); lam = (s-1)/2; tot = 0.0
    # K*G_j = (2 c/(s-1)) int t^{lam+1} (1+2 t tau^2)^{-d/2-1} exp(-t|x-p|^2/(1+2 t tau^2)) (x-p) dt/t
    for i in range(len(w)):
        g = 1/(2*tau[i]**2)
        for j in range(len(w)):
            den = 1+2*t*tau[j]**2; b = t/den
            lf = np.log(2/(s-1))-gammaln(lam)+(lam+1)*np.log(t)-(0.5*d+1)*np.log(den)+np.log(Wt)
            A = l[:, None]+b[None, :]+g; B = b[None, :]
            pii, pjj, pij = P[i] @ P[i], P[j] @ P[j], P[i] @ P[j]
            m2 = (B*B*pjj+g*g*pii+2*B*g*pij)/A**2; mp = (B*pjj+g*pij)/A
            ex = -(B*pjj+g*pii)+A*m2
            tot += w[i]*w[j]*np.sum(np.exp(2*np.log(l)[:, None]+np.log(Wl)[:, None]-l[:, None]+lf[None, :]+0.5*d*np.log(g/A)+ex)*(d/(2*A)+m2-mp))
    return 2*tot
print("d s | eta = 1-4/(s-1) | min of L/E over 60 random positive measures (clusters, collinear, rings)")
for d, s in [(8, 6), (9, 7), (12, 6), (20, 6), (20, 10), (24, 12), (40, 6), (40, 20), (40, 26), (60, 30)]:
    mn = 1e9
    for trial in range(60):
        K = int(rng.integers(1, 6)); kind = trial % 4
        P = rng.normal(size=(K, d))/np.sqrt(d)*np.exp(rng.uniform(-1.5, 3, size=(K, 1)))
        if kind == 1: P = np.outer(np.exp(np.linspace(0, 3, K)), P[0]/np.linalg.norm(P[0]))
        if kind == 2: P = P/np.linalg.norm(P, axis=1)[:, None]*np.exp(rng.uniform(0, 2))
        if kind == 3: P[0] *= 0
        tau = np.exp(rng.uniform(-2.5, 0.3, K)); w = np.exp(rng.uniform(-3, 3, K))*tau**((s-1)/2)
        mn = min(mn, L(d, s, P, w, tau)/E(d, s, P, w, tau))
    print(d, s, "| %.4f | %.4f" % (1-4/(s-1), mn))
