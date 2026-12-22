# Curated by Paata Ivanisvili
# Blind reconstruction A, test 2: the covariance formula of Lemma 2.1, the matrix of Lemma 2.2, the potential of Lemma 2.4 (segments), numbers used in Section 3.
import numpy as np
from math import lgamma, sqrt, log, pi, exp
def frame(w, K, J):  # coefficients: xi_k^w = sum_j M[k,j] xi_j , T_w f(z) = f(z+w) exp(-z conj(w) - |w|^2/2)
    M = np.zeros((K, J), complex); aw = abs(w); u = w/aw if aw else 1
    for j in range(J):
        for k in range(K):
            s = 0
            for i in range(min(j, k)+1):   # z^i from (z+w)^j, z^{k-i} from exp(-z conj w)
                p = j-i; q = k-i
                if aw == 0 and (p or q): continue
                lg = .5*lgamma(k+1)-.5*lgamma(j+1)+lgamma(j+1)-lgamma(i+1)-lgamma(p+1)-lgamma(q+1)+((p+q)*log(aw) if p+q else 0)-aw*aw/2
                s += exp(lg)*u**p*(-np.conj(u))**q if lg > -700 else 0
            M[k, j] = s
    return M
def formula(w, v, K, gauss=True):   # gauss=False: without the factor exp(-|w-v|^2/2)
    om = w-v; C = np.zeros((K, K), complex); pre = np.exp(1j*(w*np.conj(v)).imag-(abs(om)**2/2 if gauss else 0))
    for k in range(K):
        for l in range(K):
            C[k, l] = pre*sum(np.exp(.5*lgamma(k+1)+.5*lgamma(l+1)-lgamma(i+1)-lgamma(k-i+1)-lgamma(l-i+1))*(-np.conj(om))**(k-i)*om**(l-i) for i in range(min(k, l)+1))
    return C
w, v = 1.3-.4j, -.7+1.1j; A, B = frame(w, 7, 90), frame(v, 7, 90)
print('orthonormality of (xi_k^w)_k: error %.1e' % abs(A@A.conj().T-np.eye(7)).max(), '; covariance of two frames against the formula: error %.1e' % abs(A@B.conj().T-formula(w, v, 7)).max())
worst = -1e9
for a in (1., 1.5, 2., 3.):
    K = int(a*a)+1
    for r in (10., 12., 15., 20.):
        for t in np.linspace(0, 6, 7):
            C = formula(r*a*np.exp(1j*t), 0, K, False); worst = max(worst, (np.log(abs(C)+1e-300)-(r*a)**2/4).max())
print('Lemma 2.1: max of log|cov| + |w-w\'|^2/4 for |w-w\'| >= 10a: %.1f <= 0' % worst)
# Lemma 2.4 for segments E of length 2h >= a/2 inside |z| <= a = 1: p(z) = log(h |u + sqrt(u^2-1)|/2), u = (z-c)/(h e^{i t})
rng = np.random.default_rng(1); lo = 9; hi = -9
th = np.linspace(0, 2*pi, 721); disc = (np.linspace(0, 1, 60)[:, None]*np.exp(1j*th)[None]).ravel(); circ = 4*np.exp(1j*th)
for _ in range(400):
    h = rng.uniform(.25, 1)/1; c = rng.uniform(0, max(0, 1-h))*np.exp(1j*rng.uniform(0, 2*pi)); t = rng.uniform(0, pi)
    if max(abs(c+h*np.exp(1j*t)), abs(c-h*np.exp(1j*t))) > 1: continue
    def v(z):
        u = (z-c)/(h*np.exp(1j*t)); q = u+np.sqrt(u-1)*np.sqrt(u+1); p = np.log(h*abs(q)/2); return (log(3)-p)/(log(3)-log(h/2))
    lo = min(lo, v(disc).min()); hi = max(hi, v(circ).max())
print('Lemma 2.4, segments: min of v on |z| <= a: %.4f >= 1/8 ; max of v on |z| = 4a: %.4f <= 0 ; log(3/2)/log 24 = %.5f' % (lo, hi, log(1.5)/log(24)))
print('Section 3: 1/200 + 9/400 = %.5f <= 1/36 = %.5f ; 1/36 - 0.99/8 = %.5f <= -1/12 = %.5f' % (1/200+9/400, 1/36, 1/36-.99/8, -1/12))
print('Section 2.5: 1.2 sqrt(e/10) = %.4f <= 0.63 ; 1/(1-0.63) = %.3f <= 2.8 ; -10 log 0.63 = %.3f >= 4.6' % (1.2*sqrt(exp(1)/10), 1/.37, -10*log(.63)))
