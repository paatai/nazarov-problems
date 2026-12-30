# Curated by Paata Ivanisvili
# Own test of Section 2 (paper audit 2). For f = sum of Poisson kernels the function F = f+iHf is rational.
# (A) Pi(0) computed from the kernel (polar coordinates) against the identity (2.6):
#     Pi(0) = int omega [cos(phi)(f+theta Hf)(0) + cos(phi)T/2 + sin(phi)V/2] dphi ;
# (B) the inequality (2.11) with the area term and the weight W; (C) T' against (2.7), V' against (2.8).
import numpy as np
rng = np.random.default_rng(1)
gx, gw = np.polynomial.legendre.leggauss(80)

def case(c, a, e):
    F = lambda w: sum((1j/np.pi)*cj/(w+1j*ej-aj) for cj, aj, ej in zip(c, a, e))
    dF = lambda w: sum(-(1j/np.pi)*cj/(w+1j*ej-aj)**2 for cj, aj, ej in zip(c, a, e))
    f = lambda x: F(x+0j).real
    th = lambda x: np.angle(F(x+0j))
    # (A) left side: (1/2pi) int dr/r int f(r cos) theta(r sin)(sin-cos)
    s = np.linspace(-16, 16, 6401); r = np.exp(s); n = 4000
    P = 0*s
    for i, ri in enumerate(r):
        # substitution that resolves f near u = 0 for large r
        if ri < 30:
            t = (np.arange(n)+.5)*2*np.pi/n
            P[i] = np.mean(f(ri*np.cos(t))*th(ri*np.sin(t))*(np.sin(t)-np.cos(t)))*2*np.pi
        else:
            v = np.linspace(-9, 9, 3001); u = np.sinh(v); jac = np.cosh(v)
            u = u[np.abs(np.sinh(v)) < .9999*ri]; jac = jac[np.abs(np.sinh(v)) < .9999*ri]
            q = np.sqrt(ri**2-u**2); h = v[1]-v[0]
            P[i] = np.sum(jac*f(u)*(th(q)*(q-u)+th(-q)*(-q-u))/(ri*q))*h
    Pi0 = np.trapz(P, s)/(2*np.pi)
    # right side of (2.6)
    da = 0.002; A = np.arange(-20, 20, da)
    def TV(phi):
        wp = 1j*np.exp(A+1j*phi); wm = 1j*np.exp(A-1j*phi)
        Fp, Fm = F(wp), F(wm); Lp, Lm = dF(wp)/Fp*wp, dF(wm)/Fm*wm
        T = np.sum((Fp-Fm)*(Lp-Lm)).real*da
        V = -np.sum((np.conj(Fp)*Lp-np.conj(Fm)*Lm).imag)*da
        Tp = 2*np.sum((Fp-Fm)*Lp*Lm).imag*da
        Vp = 2*np.sum(Fp.real*abs(Lp)**2+Fm.real*abs(Lm)**2)*da
        return T, V, Tp, Vp
    f0, H0, t0 = F(0j).real, F(0j).imag, th(0.0)
    # phi = arcsin(sin(al)/sqrt2): omega dphi = dal/(pi cos phi)
    al = gx*np.pi/2; wal = gw*np.pi/2
    phi = np.arcsin(np.sin(al)/np.sqrt(2))
    tv = np.array([TV(p) for p in phi])
    R26 = np.sum(wal/(np.pi*np.cos(phi))*(np.cos(phi)*(f0+t0*H0)+.5*np.cos(phi)*tv[:, 0]+.5*np.sin(phi)*tv[:, 1]))
    # (B)
    def W(ps):
        a0 = np.arcsin(np.sqrt(2)*np.sin(ps)); x = (np.pi/2-a0)/2*gx+(np.pi/2+a0)/2
        ph = np.arcsin(np.sin(x)/np.sqrt(2))
        return 2*np.sum(gw*(np.pi/2-a0)/2/(np.pi*np.cos(ph))*np.sin(ph-ps))/np.cos(ps)
    ps = (gx+1)*np.pi/8; wps = gw*np.pi/8
    area = sum(wi*W(p)*TV(p)[3]/2 for p, wi in zip(ps, wps))
    # (C)
    h = 1e-3; p = 0.5
    T1, V1 = TV(p+h)[:2]; T0, V0 = TV(p-h)[:2]; Tp, Vp = TV(p)[2:]
    return Pi0, R26, f0+t0*H0+area, area, (T1-T0)/(2*h)-Tp, (V1-V0)/(2*h)-Vp, abs(Tp) <= np.tan(p)*Vp

for k in range(6):
    m = int(rng.integers(1, 5))
    c = rng.uniform(.2, 2, m); a = rng.uniform(-3, 3, m); e = 10**rng.uniform(-.7, .5, m)
    r = case(c, a, e)
    print("m=%d  Pi(0)=%.6f  (2.6)=%.6f  (2.11) right side=%.6f  area=%.4f  holds:%s  dT err %.1e dV err %.1e |T'|<=tan V': %s"
          % (m, r[0], r[1], r[2], r[3], r[0] >= r[2]-1e-5, r[4], r[5], r[6]))
