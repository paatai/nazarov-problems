# Evidence only: numerical sanity checks of the auxiliary inequalities of Section 4.
import numpy as np
from scipy.special import jv
rng = np.random.default_rng(1)
# (4.2): ||a_n||^2_{L^2(D(R))} <= C0 R ||psi||^2.  Largest eigenvalue of the kernel 1_D^(omega-omega')
# with respect to d sigma, divided by R (it does not depend on n).
for R in (10., 40., 160.):
    N = int(12*R)+200
    t = 2*np.pi*np.arange(N)/N
    d = 2*np.abs(np.sin((t[:, None]-t[None, :])/2))
    K = np.where(d > 0, 2*np.pi*R*jv(1, R*d)/np.where(d > 0, d, 1), np.pi*R*R)/N
    print("(4.2) R=%5.0f  C0 >= %.4f" % (R, np.linalg.eigvalsh(K)[-1]/R))
# (4.6): ratios of the two sides for random v, in the variable tau = log(1/(1-t)).
dt = 0.02; tau = np.arange(0, 60, dt)
k1 = np.exp(-tau/2)*2*(1-np.exp(-dt/2)); k = np.exp(-tau)*(1-np.exp(-dt))   # exact masses 2 and 1
best = [0, 0]
for trial in range(400):
    knots = np.sort(rng.uniform(0, 60, rng.integers(2, 40)))
    f = np.interp(tau, knots, np.abs(rng.normal(size=knots.size))**rng.choice([1, 3]))
    if trial == 0: f = np.ones_like(tau)
    nf = np.sum(f*f)*dt
    c1 = np.sum(f*np.convolve(k1, f)[:tau.size])*dt/nf
    kf = np.convolve(k, f)[:tau.size]
    c2 = np.sum(f*np.sqrt(np.convolve(k, kf**2)[:tau.size]))*dt/nf
    best = [max(best[0], c1), max(best[1], c2)]
print("(4.6) largest ratios found: %.3f (bound 2), %.3f (bound 1)" % tuple(best))
# (4.8): nu(D(zeta,r)) for nu = law of omega-omega'.
M = 4000000
z = np.exp(1j*rng.uniform(0, 2*np.pi, M))-np.exp(1j*rng.uniform(0, 2*np.pi, M))
c1 = c2 = 0
for r in (0.05, 0.02, 0.01):
    for a in (0.02, 0.05, 0.1, 0.3, 0.6, 1.0):
        c1 = max(c1, np.mean(np.abs(z-a) < r)/(r*min(1, r/a)))
    for a in (1.0, 1.5, 1.9, 1.99, 2.0, 2.005):
        c2 = max(c2, np.mean(np.abs(z-a) < r)/r**1.5)
print("(4.8) sup nu(D)/(r min(1,r/|zeta|)) = %.3f, sup nu(D)/r^{3/2} = %.3f" % (c1, c2))
# (4.5): HS norms of the 2nd and 3rd derivative of E phi(a+g), |phi| <= 1, in dimension m.
for m in (3, 9, 21):
    g = rng.normal(size=(400000, m)); w2 = w3 = 0
    for trial in range(6):
        A = rng.normal(size=(m, m)); A = A+A.T; b = rng.normal(size=m); u = b/np.linalg.norm(b)
        q = np.einsum('ij,jk,ik->i', g, A, g)-np.trace(A); lin = g@b
        for phi in (np.sign(q), np.sign(lin), np.sign(q*lin), np.sign(lin*(lin**2/np.dot(b, b)-3))):
            H2 = (g*phi[:, None]).T@g/len(g)-np.mean(phi)*np.eye(m)
            w2 = max(w2, np.linalg.norm(H2))
            gu = g@u
            T = (g*(phi*gu)[:, None]).T@g/len(g)-np.mean(phi*gu)*np.eye(m)
            v = (phi[:, None]*g).mean(0)
            T -= np.outer(u, v)+np.outer(v, u)
            w3 = max(w3, np.linalg.norm(T))
    print("(4.5) m=%2d  HS norms found: %.3f (bound 1.414), %.3f (bound 2.449)" % (m, w2, w3))
