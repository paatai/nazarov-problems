# Curated by Paata Ivanisvili
# Blind reconstruction A.  Statement 3: weighted polynomial approximation of phi(w) = Psi(w) - e^{w/2} - e^{-h-w/2} on the real line (evidence only).
# q_k = (orthonormal polynomials for the weight e^{-|w|/2}) * e^{-|w|/4}, computed by the Stieltjes procedure on a fine grid.  Printed: sup |p - phi| e^{-|w|/4},
# which bounds |u(x)| e^{x^2/4} up to the term (1/n) e^{-n(h+x^2)} and a constant, and |u(iy) - (1/n) log(...)| e^{y^2/4} up to a factor e^h.
# usage: python3 statement3.py
import numpy as np
w = np.concatenate([-np.exp(np.linspace(np.log(2600), np.log(1e-4), 150000)), np.exp(np.linspace(np.log(1e-4), np.log(2600), 150000))]); dw = np.gradient(w); W = np.exp(-np.abs(w)/4)
def phi(h, n):
    """phi(w) e^{-|w|/4}; the two branches use the two formulas for Psi, so that no large terms cancel"""
    f = np.empty_like(w); P = w > -h; a = np.abs(w)/4
    f[P] = np.expm1(np.log1p(np.exp(-n*(h+w[P])))/n)*np.exp(w[P]/2-a[P])-np.exp(-h-w[P]/2-a[P])
    f[~P] = np.expm1(np.log1p(np.exp(n*(h+w[~P])))/n)*np.exp(-h-w[~P]/2-a[~P])-np.exp(w[~P]/2-a[~P]); return f
def basis(N):
    q0 = W/np.sqrt(np.sum(W*W*dw)); q = [q0]; b = 0; prev = 0*w
    for k in range(N):
        v = w*q[-1]-b*prev; a = np.sum(v*q[-1]*dw); v = v-a*q[-1]; nb = np.sqrt(np.sum(v*v*dw)); prev = q[-1]; q.append(v/nb); b = nb
    return q
N = 640; q = basis(N); print("orthonormality check: %.1e" % max(abs(np.sum(q[i]*q[j]*dw)-(i == j)) for i in (0, 5, 100, 400, 640) for j in (0, 5, 100, 400, 640)))
print("  h  n  | sup error e^{-|w|/4}|p-phi| for degree 10, 40, 160, 640 | bump (1/n)e^{-nh}")
for h in (1., 2., 3.):
    for n in (1, 2, 4, 8):
        f = phi(h, n); s = 0*w; row = []
        for k in range(N+1):
            s = s+np.sum(f*q[k]*dw)*q[k]
            if k in (10, 40, 160, 640): row.append(np.max(np.abs(s-f)))
        print("  %.0f %2d  | %s | %.1e" % (h, n, "  ".join("%.4f" % v for v in row), np.exp(-n*h)/n), flush=True)
