# Curated by Paata Ivanisvili
"""Same model as ghost.py, but with the variables (a, log b):  a' = x_m + k(a^2-b^2)/2,  (log b)' = 2 - k a.
Exact as long as b << a:  X_a = x_m / cos^2(omega t), omega = sqrt(k x_m/2),  b = b_0 e^{2t} cos^2(omega t)."""
import numpy as np
from scipy.integrate import solve_ivp
k = 1.0
def run(xm, frac):
    om = np.sqrt(k*xm/2); ast = np.sqrt(2*xm/k)
    tw = frac*np.pi/2/om                       # wanted stop time, counted from the ghost a = 0
    lb0 = np.log(xm/np.cos(om*tw)**2/2) - 2*tw - 2*np.log(np.cos(om*tw))
    t0 = -0.9*np.pi/2/om                       # start before the ghost
    a0 = ast*np.tan(om*t0); lb = lb0 + 2*t0 + 2*np.log(np.cos(om*t0))
    def X(v):
        b = np.exp(v[1]); return xm + 0.5*k*(v[0]**2-b**2), b*(2-k*v[0])
    def rhs(t, v):
        A, B = X(v); return [A, 2-k*v[0]]
    def cR(v):
        A, B = X(v); w = A+1j*B; z = v[0]+1j*np.exp(v[1]); return ((1-k*z)*(w/abs(w))**2).real
    ev = lambda t, v: cR(v); ev.terminal = True; ev.direction = -1
    s = solve_ivp(rhs, (t0, 3*tw), [a0, lb], method='DOP853', rtol=1e-11, atol=1e-13, events=ev, max_step=tw/2000)
    x = np.array([np.hypot(*X(v)) for v in s.y.T]); a = s.y[0]; b = np.exp(s.y[1])
    F = 1-k*(a+1j*b); i = x.argmin(); cr = np.array([cR(v) for v in s.y.T])
    I = np.sum(0.5*np.diff(s.t)[i:]*((1-cr)[i:-1]+(1-cr)[i+1:]))
    r14 = np.max((1-np.abs(F))/np.sqrt(k*x))
    # Lemma 23(a): X_a versus X_a(t) + lambda' A, error in units of k*A^2 (allowed: K^3 * varpi * A with varpi >= A)
    q = a[-1]+1j*b[-1]; ea = np.exp(-0.5j*np.angle(1-k*q)); Xc = np.array([X(v)[0]+1j*X(v)[1] for v in s.y.T])
    if (np.conj(ea)*Xc[-1]).real < 0: ea = -ea
    d = (q-(a+1j*b))*np.conj(ea); A = d.real; Xa = (Xc*np.conj(ea)).real; Xb = (Xc*np.conj(ea)).imag
    lp = abs(1-k*q)-1
    j = A > 1e-3*A.max()
    e1 = np.max(np.abs(Xa-Xa[-1]-lp*A)[j]/(k*A[j]**2))
    e2 = np.max((np.abs(Xb)/Xa)[j]/(np.minimum(1, x[-1]**2/A[j]**2)+k*A[j]))
    return a[-1], x[-1], x[i], I, r14, s.t[-1]-s.t[i], e1, e2
print("  x_m    a_stop     x(t)      min_{[r,t]} x   x(t)/min x   int(1-c_R)   sup(1-|F|)/sqrt(k x)   time   err(X_a)/(kA^2)  |X_b|/X_a / bound")
for xm in (1e-6, 1e-8):
    for fr in (0.5, 0.8, 0.9, 0.95):
        r = run(xm, fr); print(f"{xm:.0e} {r[0]:9.2e} {r[1]:9.2e} {r[2]:12.2e} {r[1]/r[2]:12.1f} {r[3]:12.2f} {r[4]:14.2f} {r[5]:16.0f} {r[6]:12.2f} {r[7]:14.2f}")
