"""Test of the simplification S1 of the report (evidence only): Theorem 2 with a DETERMINISTIC shift.

h(x) = Re sqrt(C0) int ghat(t) c0(t) e^{i x.xi(t)} dt,  g smooth, = 1 on |s| <= (1-1/A)W, = 0 on |s| >= (1+1/A)W,  c0 a cut-off at |t| < 1.
Then h = sqrt(C0) cos(x_1) g(x_2) + o(1) on D(R) when q = A^2 R/W^2 -> 0, and |h|_H^2 = pi C0 int |ghat c0|^2 dt <= (C0/2) int g^2 <= 1.0x C0 W.
(1) size of the o(1) term and of the norm; (2) loss of components in a disc against the cost |h|^2/2.
"""
import numpy as np
from simulate_strip import Wave, count

def bump_int(n=4001):
    s = np.linspace(-1, 1, n); b = np.where(np.abs(s) < 1, np.exp(-1/np.maximum(1 - s*s, 1e-12)), 0); c = np.concatenate([[0], np.cumsum((b[1:] + b[:-1])/2)]); return s, c/c[-1]
S_, C_ = bump_int()
def g_fun(s, W, A): return np.interp((W - np.abs(s))*A/W, S_, C_)                                        # 0 for |s| > W(1+1/A), 1 for |s| < W(1-1/A)

def spectrum(W, A, tmax, nt):
    t = np.linspace(-tmax, tmax, nt); s = np.linspace(-(1 + 1/A)*W, (1 + 1/A)*W, 8001); ds = s[1] - s[0]; g = g_fun(s, W, A)
    gh = np.array([np.sum(g*np.cos(s*x)) for x in t])*ds/(2*np.pi); return t, gh, np.sum(g*g)*ds

for R, W, A in ((1e3, 300., 3.), (1e4, 3000., 3.), (1e5, 30000., 3.), (1e5, 30000., 10.)):
    tm = min(.9, 60*A/W); t, gh, g2 = spectrum(W, A, tm, 6001); dt = t[1] - t[0]; err = derr = 0
    rng = np.random.default_rng(3)
    for _ in range(400):
        r = R*np.sqrt(rng.random()); a = rng.random()*2*np.pi; x1, x2 = r*np.cos(a), r*np.sin(a)
        if rng.random() < .7: x2 = (2*rng.random() - 1)*1.5*W; x1 = (2*rng.random() - 1)*np.sqrt(max(R*R - x2*x2, 0))
        e = gh*np.exp(1j*(x1*np.cos(t) + x2*np.sin(t))); v = e.sum()*dt; d2 = (e*1j*np.sin(t)).sum()*dt; w = np.exp(1j*x1)*g_fun(x2, W, A)
        err = max(err, abs(v - w)); derr = max(derr, abs(d2))
    print(f"R={R:.0e} W={W:.0f} A={A}: q={A*A*R/W**2:.4f}  sup|h/sqrt(C0) - e^(i x1) g(x2)| = {err:.4f}  sup|d_2 h|/sqrt(C0) = {derr:.4f};  |h|_H^2/(C0 W) = {np.pi*(gh**2).sum()*dt/W:.4f} (bound (1/2W) int g^2 = {g2/2/W:.4f})")

rng = np.random.default_rng(21); R, W, A = 360., 90., 2.5; h_ = .45; xs = np.arange(-R, R + h_, h_); mask = xs[None]**2 + xs[:, None]**2 < R*R; Wv = Wave(xs, xs, 1100)
t, gh, g2 = spectrum(W, A, .9, 4001); dt = t[1] - t[0]; keep = np.abs(gh) > 1e-7*np.abs(gh).max(); t, gh = t[keep], gh[keep]
E1 = np.exp(1j*np.outer(xs, np.cos(t))); E2 = np.exp(1j*np.outer(xs, np.sin(t))); H0 = ((E2*(gh*dt)[None])@E1.T).real                          # rows x_2, columns x_1
base = [Wv.sample(rng) for _ in range(6)]; n0 = np.mean([count(F, mask) for F in base]); kap = n0/(np.pi*R*R); cost0 = .5*np.pi*(gh**2).sum()*dt
for C0 in (2., 4., 8., 16., 32.):
    n1 = np.mean([count(F + np.sqrt(C0)*H0, mask) for F in base]); dn = n0 - n1
    print(f"disc R=360, W=90: C0={C0:5.1f}: cost |h|^2/2 = {C0*cost0:6.1f} = {C0*cost0/R:.3f} R; mean N {n1:.0f} against {n0:.0f}: loss = {dn/(kap*4*W*R):.2f} * kappa*4WR; relative loss/(eta) = {dn/n0*kap/(C0*cost0/R):.5f}")
