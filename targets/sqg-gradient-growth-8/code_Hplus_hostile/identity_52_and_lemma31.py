# Curated by Paata Ivanisvili
# (1) identity (5.2); (2) Lemma 3.1 (ii),(iii) for a model stream function with the signs of (Q1).
import numpy as np
from scipy import integrate, optimize
rng = np.random.default_rng(2)

# ---------- (1) identity (5.2): B increasing in s, arbitrary dependence on y
def B(s, y): return np.tanh(s*(1.2+0.4*np.sin(y)))+0.1*s*(1+0.3*np.cos(2*y))
def p_of(x, y, Z): return integrate.quad(lambda s: B(s, y), Z, x)[0]+(Z-x)*B(Z, y)   # (Z-x)Theta - int_x^Z B
worst = 0
for _ in range(300):
    x, y, x2, y2 = rng.normal(size=4)
    Z, Zf = rng.normal(size=2)*1.5
    if rng.random() < .3: Zf = x2                       # point outside D: Z^flat = x', Theta^flat = B(z')
    sg = x2-x
    lhs = (Z-x)*(B(Z, y)-B(Zf, y2))-integrate.quad(lambda s: B(s, y)-B(s+sg, y2), x, Z)[0]-(p_of(x, y, Z)-p_of(x2, y2, Zf))
    rhs = integrate.quad(lambda s: B(s, y2)-B(Zf, y2), Zf, Z+sg)[0]
    worst = max(worst, abs(lhs-rhs)); assert rhs > -1e-12 and p_of(x, y, Z) > -1e-12
print("(5.2): max |lhs-rhs| =", worst)

# ---------- (2) model: psi = arsinh(x) arsinh(y): psi_y>0 (x>0), psi_x>0 (y>0), psi_xy>0, lambda = 1
def rhs(s, v):
    X, Y, a, b = v                                     # (a,b) = d/dx of (X,Y)
    ax, ay, qx, qy = np.arcsinh(X), np.arcsinh(Y), np.hypot(1, X), np.hypot(1, Y)
    psi_y, psi_x = ax/qy, ay/qx
    psi_xy = 1/(qx*qy); psi_yy = -ax*Y/qy**3; psi_xx = -ay*X/qx**3
    return [psi_y, -psi_x, psi_xy*a+psi_yy*b, -psi_xx*a-psi_xy*b]
def h_axis(y, t, xp):                                  # h(y,t): h_t+U0 h_y=-A0 h, U0 = arsinh y
    # along the axis U0(Y)h is constant: h(y,t) = xp*U0(Y0)/U0(y), Y0 the backward point
    s = integrate.solve_ivp(lambda s, Y: [-np.arcsinh(Y[0])], (0, t), [y], rtol=1e-11, atol=1e-300).y[0, -1]
    return xp*(np.arcsinh(s)/np.arcsinh(y) if y > 0 else np.exp(-t))
xp = 1e-3
worst = np.inf; worst2 = 0
for _ in range(400):
    t = rng.uniform(0, 16); y = rng.choice([0, 1])*10**rng.uniform(-4, 1.3)
    x = 10**rng.uniform(-9, -3)
    h = h_axis(y, t, xp); H = h+min(x, 1)
    sol = integrate.solve_ivp(rhs, (0, t), [x, y, 1, 0], rtol=1e-10, atol=1e-14)
    X, Y, a, b = sol.y[:, -1]
    q = a*H/(xp+X); worst = min(worst, q)
    worst2 = max(worst2, abs(a)*H/(xp+min(X, 1)), abs(b)*H)
print("Lemma 3.1 (iii): min of d_xX(0)*H/(x_p+X(0)) over 400 points, H from 1e-10 to 1e-3:", worst)
print("Lemma 3.1 (ii), i=1,j=0: max of |d_xX|H/H_0 and |d_xY|H:", worst2)
