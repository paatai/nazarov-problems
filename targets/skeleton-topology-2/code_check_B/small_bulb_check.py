"""Independent check (B) of the bulbs with few zeros of Section 6.3 of audit_hostile_A.md.
Only the numbers (coefficients of Phi, zeros) are taken from the audit's json files; rounded to 4 decimals.

Phi(z) = lam * sum phi_j z^j, S = sum j phi_j^2 (for Phi) = n + 1/2, zeros beta = r e^{+-ip} in the disc,
v = log|z-1| + sum_beta (log|z-beta| + log|1-conj(beta) z|) - |Phi|^2/2 + Re H,  H = sum T_m z^m / m,
T_m = sum_b (2b+m) phi_{b+m} phi_b  ==>  dv/dr = 1/2 + n - S = 0 on |z| = 1, z != 1.
On the circle  dv/dtheta = sin(theta) F(x), x = cos(theta),
F(x) = 1/(2(1-x)) - 2 sum_m c_m U_{m-1}(x) + sum_pairs 4 r (A cos p - 2 r x)/((A - 2 r x cos p)^2 - 4 r^2 (1-x^2) sin^2 p),
c_m = sum_b b phi_{b+m} phi_b, A = 1 + r^2.
Loop saddle at z = -1  <=>  F > 0 on [-1,1)  and  F(-1) > 2 Phi'(-1)^2 (and Phi univalent on the closed disc).
F > 0 is proved with interval arithmetic for 2(1-x)F(x) on a partition of [-1,1]."""
import sys, json
import numpy as np
from mpmath import iv, mpf
iv.prec = 80
for fn in sys.argv[1:]:
    st = json.load(open(fn))
    p0 = [iv.mpf(str(round(v, 4))) for v in st['phi']]; d = len(p0)
    real = [iv.mpf(str(round(v, 4))) for v in st['b']]
    be = [(iv.mpf(str(round(r*np.cos(p), 4))), iv.mpf(str(round(r*np.sin(p), 4)))) for r, p in zip(st['r'], st['ph'])]
    n = 2*len(be) + len(real)
    S0 = sum((j+1)*p0[j]**2 for j in range(d)); lam2 = (iv.mpf(n)+iv.mpf('0.5'))/S0
    c = [lam2*sum(b*p0[b+m-1]*p0[b-1] for b in range(1, d-m+1)) for m in range(1, d)]
    def twoF(x):                                   # 2(1-x) F(x)
        U0, U1 = iv.mpf(1), 2*x
        s = c[0]*U0
        for m in range(2, d):
            s += c[m-1]*U1
            U0, U1 = U1, 2*x*U1-U0
        t = -2*s
        for a, b in be:                            # beta = a +- i b: a = r cos p, b = r sin p
            A = 1+a*a+b*b
            t += 4*(A*a-2*(a*a+b*b)*x)/((A-2*a*x)**2-4*(1-x*x)*b*b)
        for a in real:
            t += 2*a/(1+a*a-2*a*x)
        return 1+2*(1-x)*t
    K = 6000; worst = None; ok = True
    for k in range(K):
        x = iv.mpf([mpf(-1)+mpf(2*k)/K, mpf(-1)+mpf(2*k+2)/K])
        y = twoF(x)
        if not y.a > 0:                            # subdivide once more
            for q in range(20):
                xx = iv.mpf([mpf(-1)+mpf(2*k)/K+mpf(2*q)/(20*K), mpf(-1)+mpf(2*k)/K+mpf(2*q+2)/(20*K)])
                yy = twoF(xx)
                if not yy.a > 0: ok = False
                worst = yy.a if worst is None else min(worst, yy.a)
        else:
            worst = y.a if worst is None else min(worst, y.a)
    Fm1 = twoF(iv.mpf(-1))/4
    d1 = sum((j+1)*p0[j]*(-1)**j for j in range(d)); rhs = 2*lam2*d1**2
    # univalence: |Phi(z)-Phi(w)|/|z-w| on the torus, grid + Lipschitz bound (floating point, large margin)
    ph = np.array([float(v.mid) for v in p0])*np.sqrt(float(lam2.mid))
    N = 3000; Z = np.exp(2j*np.pi*np.arange(N)/N); mn = 9.; j = np.arange(1, d+1)
    P = Z[:, None]**j @ ph; dP = Z[:, None]**(j-1) @ (j*ph)
    for i in range(N//2+1):
        den = Z-Z[i]; den[i] = 1; q = (P-P[i])/den; q[i] = dP[i]; mn = min(mn, abs(q).min())
    L = np.sum(abs(ph)*j*(j-1)/2)*(2*np.pi/N)     # |D(z,w)-D(z',w')| <= L for |z-z'|,|w-w'| <= half a step each
    inside = all((a*a+b*b).b < 1 for a, b in be) and all(abs(a).b < 1 for a in real)
    print(f"{fn.split('/')[-1]}: n = {n}, area/pi = {float((lam2*S0).mid):.4f}; zeros inside the disc: {inside}")
    print(f"  min of 2(1-x)F(x) over [-1,1] (interval arithmetic) >= {float(worst):.5f}: positive = {ok}")
    print(f"  F(-1) - 2 Phi'(-1)^2 in [{float((Fm1-rhs).a):.6f}, {float((Fm1-rhs).b):.6f}] > 0: {bool((Fm1-rhs).a > 0)}")
    print(f"  univalence: min |Phi(z)-Phi(w)|/|z-w| on the grid {mn:.4f} > Lipschitz error {L:.4f}: {mn > L}")
    print("  ==> loop saddle with exactly %d zeros in the bulb: %s" % (n, bool(ok and (Fm1-rhs).a > 0 and mn > L and inside)))
