# Curated by Paata Ivanisvili
# v_p(0) (argument of the outer part of p at t=0, p = sum c_j e^{i d_j t}) versus V(R), R(w) = sum c_j/(1+d_j w):
# V = sum over zeros w_k of the signed triangle function T(arg(-w_k)), reflected for zeros in Re w > 0.
import sys, time
import numpy as np

def T(z):
    """angle of the zero seen from the imaginary axis: contribution to arg(value at 0 / value at infinity) after reflecting to Re<0.
    factor (w - w_k) ~ from -w_k (w=0) to w (infinity): arg(-w_k) in (-pi/2,pi/2) if Re w_k<0; reflect w_k -> -conj(w_k) otherwise"""
    z = np.where(z.real > 0, -np.conj(z), z)
    return np.angle(-z)

def vp0(d, c):
    co = np.zeros(d[-1] + 1, complex); co[d] = c
    r = np.roots(co[::-1]); b = np.abs(r)
    r = np.where(b < 1, 1 / np.conj(r), r)
    return np.angle(1 - 1 / r).sum()

def VR(d, c):
    # numerator of sum c_j / (1+d_j w)
    num = np.zeros(1, complex)
    for j in range(len(d)):
        q = np.array([c[j]], complex)
        for i in range(len(d)):
            if i != j:
                q = np.convolve(q, [d[i], 1.0])
        q = np.trim_zeros(q, 'f') if False else q
        L = max(len(num), len(q))
        num = np.concatenate([np.zeros(L - len(num)), num]) + np.concatenate([np.zeros(L - len(q)), q])
    # leading zero coefficients appear because d_0 = 0
    k = 0
    while abs(num[k]) < 1e-14 * np.abs(num).max():
        k += 1
    return T(np.roots(num[k:])).sum()

if __name__ == '__main__':
    rng = np.random.default_rng(1)
    for n, D in ((2, 1), (3, 3), (3, 9), (4, 8), (5, 12), (6, 15)):
        t0 = time.time(); k = 0; bad = 0; worst = (0,); mx = 0
        while time.time() - t0 < 12:
            k += 1
            d = np.concatenate([[0], np.sort(rng.choice(np.arange(1, D + 1), n - 1, replace=False))])
            c = (rng.normal(size=n) + 1j * rng.normal(size=n)) * np.exp(rng.normal(size=n) * rng.choice([0.3, 1.5]))
            if rng.random() < 0.5:   # near vertices: small value at 0
                c[0] = -c[1:].sum() * (1 + 0.1 * (rng.normal() + 1j * rng.normal()))
            a = vp0(d, c); b = VR(d, c)
            mx = max(mx, abs(a) / np.pi)
            g = abs(a) - abs(b)
            if g > 1e-6:
                bad += 1
                if g > worst[0]:
                    worst = (g, a / np.pi, b / np.pi, d.tolist())
        print('n', n, 'D', D, 'tests', k, 'violations of |v_p(0)|<=|V(R)|:', bad, 'worst', worst, 'max|v|/pi', round(mx, 3)); sys.stdout.flush()
