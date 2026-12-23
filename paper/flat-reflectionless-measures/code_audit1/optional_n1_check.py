# Curated by Paata Ivanisvili
# Checks of the algebra in optional_dimension_one.diff (n = 1, Menger curvature); discrete measures, not part of the proof.
import numpy as np
rng = np.random.default_rng(3)
def Ke(z, eps): r = np.maximum(np.linalg.norm(z, axis=-1, keepdims=True), eps); return z/r**2
def curv2(x, y, z):
    a, b, c = np.linalg.norm(y-z), np.linalg.norm(x-z), np.linalg.norm(x-y); s = (a+b+c)/2; return 16*max(s*(s-a)*(s-b)*(s-c), 0)/(a*b*c)**2
def s_eps(x, y, z, e): return Ke(x-y, e)@Ke(x-z, e)+Ke(y-x, e)@Ke(y-z, e)+Ke(z-x, e)@Ke(z-y, e)
err = 0
for d in (2, 3, 5):
    for _ in range(2000):
        x, y, z = rng.normal(size=(3, d)); c2 = curv2(x, y, z); err = max(err, abs(s_eps(x, y, z, 0)-c2/2)/(1+c2))
print(f"Melnikov's identity, sum of products = c^2/2: relative error {err:.1e}")
bad = 0                                                       # |s_eps| <= 8 max(eps,|x-z|)^-2 if |x-y| < eps ; |s_eps| <= 8 max(eps,|x-y|)^-2 if |y-z| < eps ; Lipschitz bound of K_eps
for _ in range(200000):
    e = np.exp(rng.uniform(-4, 0)); u = rng.normal(size=3); u *= e*rng.random()/np.linalg.norm(u); x = rng.normal(size=3)*np.exp(rng.uniform(-4, 1)); z = rng.normal(size=3)*np.exp(rng.uniform(-4, 1))
    bad = max(bad, abs(s_eps(x, x+u, z, e))*max(e, np.linalg.norm(x-z))**2, abs(s_eps(x, z, z+u, e))*max(e, np.linalg.norm(x-z))**2)
    lip = np.linalg.norm(Ke(x, e)-Ke(z, e))/np.linalg.norm(x-z)*max(e, min(np.linalg.norm(x), np.linalg.norm(z)))**2
    assert lip <= 1+1e-9
print(f"max |s_eps| max(eps,.)^2 near the diagonals: {bad:.2f} (claimed <= 8); Lipschitz bound of K_eps holds")
N, d, R, e = 90, 3, 9.0, 0.3; P = rng.normal(size=(N, d))*7; w = rng.random(N); r = np.linalg.norm(P, axis=1); ph0 = lambda t: np.clip(2-t, 0, 1)
phi, chi, E = ph0(r/4), ph0(r/R), (r < 4*R)*1.0; D = Ke(P[:, None]-P[None], e)
p, q, qE = np.einsum('yxk,x->yk', D, phi*w), np.einsum('yzk,z->yk', D, chi*w), np.einsum('yzk,z->yk', D, E*w); F = chi[:, None]*p
S = np.einsum('xyk,xzk->xyz', D, D); S = S+np.einsum('yxk,yzk->xyz', D, D)+np.einsum('zxk,zyk->xyz', D, D)
lhs = np.einsum('xyz,x,y,z->', S, phi*w, chi*w, chi*w); rhs = (phi*w*(q**2).sum(1)).sum()+2*(w*(F*q).sum(1)).sum(); print(f"triple sum = int phi|q|^2+2 int F.q : {abs(lhs-rhs)/abs(lhs):.1e}")
a = (w[:, None]*F).sum(0); print(f"a = int F = -int phi q : {np.abs(a+((phi*w)[:, None]*q).sum(0)).max():.1e}")
half = 0.5*np.einsum('y,z,yzk,yzk->', E*w, E*w, D, F[:, None]-F[None]); print(f"int F.q_E = (1/2) iint K_eps(y-z).(F(y)-F(z)) : {abs((w*(F*qE).sum(1)).sum()-half):.1e}")
# Two crossing lines (AD-regular, not reflectionless): int_{B_1} iint_{B_R^2} c^2 grows like log R, so the bound (8.2) does detect them.
def cross(R, h=0.05, m=700):
    t = np.concatenate([np.geomspace(1e-3, R, m)]); dt = np.gradient(t); t = np.concatenate([-t[::-1], t]); dt = np.concatenate([dt[::-1], dt])
    Y = np.concatenate([np.c_[t, 0*t], np.c_[0*t, t]]); W = np.concatenate([dt, dt]); x = np.array([0.5, 0.0]); b = Y-x; nb = (b**2).sum(1)
    A2 = (b[:, 0][:, None]*b[:, 1][None]-b[:, 1][:, None]*b[:, 0][None])**2; dd = ((Y[:, None]-Y[None])**2).sum(-1); ok = (dd > 1e-12)&(nb[:, None] > 1e-12)&(nb[None] > 1e-12)
    return (np.where(ok, 4*A2/np.where(ok, dd*nb[:, None]*nb[None], 1), 0)*W[:, None]*W[None]).sum()
v = [cross(R) for R in (10, 100, 1000)]; print("crossing lines, iint_{B_R^2} c(x,.,.)^2 at x=(1/2,0) for R = 10, 100, 1000:", np.round(v, 2), " increments", np.round(np.diff(v), 2))
