# Curated by Paata Ivanisvili
# Independent numerical test of the analytic part of Lemma 14 (E_1), m=2, and of Lemma 13 (E_M), m=2,3.
# nu = sum of point masses m_k at z_k.  w(x,t) = sum_{k,l} m_k m_l H(x-z_k,x-z_l,t), where the kernel H is
# (2 sqrt(pi))^{-1} sum_j sum_n a^{(j)}_n [rho^n] ( (1-rho^2)L_j t^2 + a^2-2 rho a b+b^2 )^{-1/2}.
import random, mpmath as mp
from audit_c13 import b, c
mp.mp.dps = 40
N = 230
L = [1, 2, 5, 13, 37]
bb = [mp.mpf(b[n].str(60, radius=False)) for n in range(N+1)]
def cc(n, j):
    q = c(n, j); return mp.mpf(int(q.p))/int(q.q)
A = [[(bb[n] + (sum(cc(n, j) for j in range(1, 5)) if n else 0)) for n in range(N+1)]]
for j in range(1, 5): A.append([(-cc(n, j) if n else mp.mpf(0)) for n in range(N+1)])
def H(a, bq, t):
    # coefficients of D^{-1/2}, D = d0 - d1 rho - d2 rho^2
    s = mp.mpf(1)/2; tot = mp.mpf(0); r2 = a*a+bq*bq
    for j in range(5):
        top = N if j < 2 else 24
        d0 = r2+L[j]*t*t; x1 = 2*a*bq/d0; x2 = L[j]*t*t/d0
        p2 = mp.mpf(0); p1 = mp.mpf(1); S = A[j][0]*p1
        for n in range(1, top+1):
            p = ((n-1+s)*x1*p1+(n-2+2*s)*x2*p2)/n; S += A[j][n]*p; p2, p1 = p1, p
        tot += S/mp.sqrt(d0)
    return tot/(2*mp.sqrt(mp.pi))
def w(x, t, Z):
    return sum(m1*m2*H(x-z1, x-z2, t) for z1, m1 in Z for z2, m2 in Z)
al = mp.mpf(7)/5; be = 2*mp.sqrt(2)-al*(1+mp.sqrt(2))
def Tnu(x, Z):       # x = y_1; y_2, y_3 run over the masses; kernels K^{13} = (y1-y3)/B, K^{12} = (y1-y2)/B
    s = mp.mpf(0)
    for y2, m2 in Z:
        for y3, m3 in Z:
            B = ((y3-x)**2+(y3-y2)**2)**mp.mpf(1.5)
            s += m2*m3*(al*(x-y3)+be*((x-y2)-(x-y3)))/B
    return s/(2*mp.sqrt(mp.pi))
random.seed(5)
h = mp.mpf(10)**(-8); worst = mp.inf; wm = mp.inf; err = 0
for trial in range(60):
    k = random.choice([1, 2, 2, 3, 4])
    Z = [(mp.mpf(random.uniform(-1, 1)), mp.mpf(10)**random.uniform(-2, 1)) for _ in range(k)]
    x = mp.mpf(random.uniform(-1.5, 1.5)); t = mp.mpf(10)**random.uniform(-1.5, 0.7)
    w0 = w(x, t, Z)
    lap = (w(x+h, t, Z)+w(x-h, t, Z)+w(x, t+h, Z)+w(x, t-h, Z)-4*w0)/h**2
    wt = (w(x, t+h, Z)-w(x, t-h, Z))/(2*h)
    s_lower = sum(m1*m2*t*(t*t+(x-z1)**2+(x-z2)**2)**mp.mpf(-1.5) for z1, m1 in Z for z2, m2 in Z)
    scale = s_lower/t
    worst = min(worst, lap/scale); wm = min(wm, -wt/s_lower*400*mp.sqrt(mp.pi)/1)
    vx = -(w(x+h, 0, Z)-w(x-h, 0, Z))/(2*h); T = Tnu(x, Z); err = max(err, abs(vx-T)/abs(T))
print("Lemma 14, 60 random configurations:")
print("  min (w_xx+w_tt)/(scale) =", mp.nstr(worst, 6), "(must be >= 0)")
print("  min -w_t/(c_1 * right side of (E1)), c_1 = 1/(400 sqrt(pi)) =", mp.nstr(wm, 6), "(must be >= 1)")
print("  max relative error of -w_x(x,0) against T nu =", mp.nstr(err, 3))
# Lemma 13: w = c (S+t^2)^{-(m-1)/2}-type kernel: int (4 pi tau)^{-m/2} e^{-S/4tau} tau^{-1/2} e^{-t^2/4tau} dtau
for m in (2, 3):
    cst = (4*mp.pi)**(-mp.mpf(m)/2)*mp.mpf(4)**(mp.mpf(m-1)/2)*mp.gamma(mp.mpf(m-1)/2)
    import itertools
    def W(x, t, Z):
        return sum(mp.fprod(z[1] for z in comb)*cst*(sum((x-z[0])**2 for z in comb)+t*t)**(-mp.mpf(m-1)/2) for comb in itertools.product(Z, repeat=m))
    mn = mp.inf; er = 0
    for trial in range(60):
        k = random.choice([1, 2, 3, 4]); Z = [(mp.mpf(random.uniform(-1, 1)), mp.mpf(10)**random.uniform(-2, 1)) for _ in range(k)]
        x = mp.mpf(random.uniform(-1.5, 1.5)); t = mp.mpf(10)**random.uniform(-1.5, 0.7)
        lap = (W(x+h, t, Z)+W(x-h, t, Z)+W(x, t+h, Z)+W(x, t-h, Z)-4*W(x, t, Z))/h**2
        mn = min(mn, lap/W(x, t, Z))
        cm = mp.mpf(1)/2*(4*mp.pi)**(-mp.mpf(m)/2)*mp.mpf(4)**(mp.mpf(m+1)/2)*mp.gamma(mp.mpf(m+1)/2)
        V = -(W(x+h, t, Z)-W(x-h, t, Z))/(2*h)
        V2 = cm*sum(mp.fprod(z[1] for z in comb)*sum(x-z[0] for z in comb)*(sum((x-z[0])**2 for z in comb)+t*t)**(-mp.mpf(m+1)/2) for comb in itertools.product(Z, repeat=m))
        er = max(er, abs(V-V2)/abs(V2))
    print("Lemma 13, m=%d: min Laplace(w)/w = %s, max rel. error of the formula for V = %s" % (m, mp.nstr(mn, 5), mp.nstr(er, 3)))
