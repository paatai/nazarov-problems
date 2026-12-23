# Curated by Paata Ivanisvili
# Numerical check of the beam formula used in the proof of Theorem 2 (evidence only).
# h(x) = A * int gamma(s) cos(x1 cos(s/W) + x2 sin(s/W)) ds, gamma = standard normal density;
# claim: h(x) = A Re(e^{i x1} Gamma(x)) + O(A/W) on |x| <= W^2/100, Gamma = (1+2ia)^{-1/2} exp(-b^2/(2(1+2ia))), a = x1/(2W^2), b = x2/W;
# and ||h||^2 = (sqrt(pi)/2) A^2 W.
import numpy as np
A = 1.0
s = np.linspace(-12, 12, 24001); ds = s[1]-s[0]; g = np.exp(-s**2/2)/np.sqrt(2*np.pi)
for W in (20.0, 50.0, 100.0):
    R = W**2/100; rng = np.random.default_rng(1); worst = 0.0
    for _ in range(400):
        r = R*np.sqrt(rng.random()); th = 2*np.pi*rng.random(); x1, x2 = r*np.cos(th), r*np.sin(th)
        h = A*np.sum(g*np.cos(x1*np.cos(s/W)+x2*np.sin(s/W)))*ds
        a, b = x1/(2*W**2), x2/W
        G = (1+2j*a)**-0.5*np.exp(-b**2/(2*(1+2j*a)))
        worst = max(worst, abs(h - A*np.real(np.exp(1j*x1)*G)))
    # norm: psi(t) = pi A W [gamma(Wt)+gamma(W(t-pi))], ||h||^2 = (1/2pi) int psi^2 dt
    t = np.linspace(-np.pi, np.pi, 400001); dt = t[1]-t[0]
    psi = np.pi*A*W*(np.exp(-(W*t)**2/2)+np.exp(-(W*(np.abs(t)-np.pi))**2/2))/np.sqrt(2*np.pi)
    norm2 = np.sum(psi**2)*dt/(2*np.pi)
    print('W=%5.0f  R=W^2/100=%6.0f  max |h - beam| over 400 points = %.2e (A/W = %.2e)   ||h||^2/(A^2 W) = %.4f (sqrt(pi)/2 = %.4f)' % (W, R, worst, A/W, norm2/(A**2*W), np.sqrt(np.pi)/2))
