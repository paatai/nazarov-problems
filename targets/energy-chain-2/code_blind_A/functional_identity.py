"""Curated by Paata Ivanisvili
(1) The exact formula for J' (Section 4 of the report) with both boundary terms, for J = sum_{0<=j<k} g_j eta(u_j), random states, both functionals.
(2) Lemma 1: L' >= -(lambda^3/2)(1+C/w) for the two-sided exponential weights, random and structured states: the smallest C.
(3) Lemma 2 along a real solution: J(t) minus the accumulated boundary terms must not increase."""
import numpy as np
from pair_inequalities import parts, k_low, rho
rng = np.random.default_rng(5)
def rhs(u, f): a = np.concatenate([[np.sqrt(f)], u[:-1]]); b = np.concatenate([u[1:], [u[-1]]]); return a*a-u*b
c = 1.
def eta(u, l, kap): m = parts(u, l, kap)[0]; return (1-rho(u, kap))/kap-c*m+c*c
def test_identity():
    worst = 0.
    for _ in range(400):
        n = 14; k = 9; l = 30.; kap = 10**rng.uniform(-5, -3.); u = rng.random(n)*10**rng.uniform(-1, 1.8, n); u[0] = rng.random()*.5; f = rng.random()
        h = np.concatenate([[0.], -np.cumsum(u*u-c*c)/2]); up = np.concatenate([[np.sqrt(f)], u[:-1]]); du = rhs(u, f); g = np.exp(kap*(h[:n]-h[:n].max())); dh = up**2*u-c**3
        e = 1e-6; d_eta = (eta(u+e*(1+u), l, kap)-eta(u-e*(1+u), l, kap))/(2*e*(1+u))
        lhs = (g[:k]*(kap*dh[:k]*eta(u[:k], l, kap)+d_eta[:k]*du[:k])).sum()
        m, mp, q, r = parts(u, l, kap); a, b = u[:k-1], u[1:k]
        Pi = r[:k-1]*(kap*(a*a*b-c**3)*(m[1:k]-c)+mp[1:k]*a*a+q[1:k])-mp[:k-1]*a*b-q[:k-1]
        left = g[0]*(dh[0]*(1-c*kap*(u[0]-c))-c*f-c*q[0]); right = -g[k]*dh[k]+c*g[k-1]*(mp[k-1]*u[k-1]*u[k]+q[k-1])
        val = -c*(g[:k-1]*Pi).sum()+left+right; scale = (g[:k]*np.abs(kap*dh[:k]*eta(u[:k], l, kap))).sum()+(g[:k]*np.abs(d_eta[:k]*du[:k])).sum()+1e-12
        worst = max(worst, abs(lhs-val)/scale)
    print('(1) largest relative error of the formula for J\':', '%.2e' % worst)
def test_L():
    for w in (10., 40., 160.):
        N = int(30*w); x = np.arange(-N, N+1); C = -9.
        for trial in range(300):
            lam = 1.; X = rng.random(); F = lambda y: np.where(y < 0, .5*np.exp(np.minimum(y, 0)/w), 1-.5*np.exp(-np.maximum(y, 0)/w)); p = F(x+1-X)-F(x-X); q = np.exp(-np.abs(x+1-X)/w)/(2*w); qm = np.exp(-np.abs(x-X)/w)/(2*w)
            t = trial % 5
            if t == 0: u = np.full(len(x), rng.uniform(0, 2))
            elif t == 1: u = rng.random(len(x))*10**rng.uniform(-1, 1.5)
            elif t == 2: L = rng.integers(1, 60); u = np.repeat(rng.random(len(x)//L+1)*3, L)[:len(x)]
            elif t == 3: u = 1+rng.uniform(-1, 1)*np.sin(rng.uniform(0, 1)*x)
            else: u = np.where(rng.random(len(x)) < .1, 30*rng.random(len(x)), rng.random(len(x)))
            a = np.concatenate([[u[0]], u[:-1]]); b = np.concatenate([u[1:], [u[-1]]])
            Lp = (p*a*a*u-1.5*lam*q*u*u+3*lam*p*(a*a-u*b)-9*lam**2*(q-qm)*u).sum(); C = max(C, (-Lp/(lam**3/2)-1)*w)
        print(f'(2) w = {w:g}: largest value of w*(-2L\'/lambda^3-1) = {C:.4f}')
def test_solution():
    global c
    n = 400; k = 330; u = np.where(rng.random(n) < .5, rng.random(n), 0.); u[60:75] = 6.; f = .7; A = 8.; kap = .1/A**2; l = 1e9; h = np.concatenate([[0.], -np.cumsum(u*u-c*c)/2])[:n]; dt = .002; acc = 0.; vals = []
    for step in range(20000):
        if step % 200 == 0: g = np.exp(kap*(h-h[k])); vals.append(((g[:k]*eta(u[:k], l, kap)).sum()-acc))
        up = np.concatenate([[np.sqrt(f)], u[:-1]]); m, mp, q, r = parts(u, l, kap); g = np.exp(kap*(h-h[k])); dh = up**2*u-c**3
        acc += dt*(g[0]*(dh[0]*(1-c*kap*(u[0]-c))-c*f-c*q[0])-g[k]*dh[k]+c*g[k-1]*(u[k-1]*u[k]+q[k-1])-kap*dh[k]*(g[:k]*eta(u[:k], l, kap)).sum())
        k1 = rhs(u, f); u2 = u+dt*k1; k2 = rhs(u2, f); up2 = np.concatenate([[np.sqrt(f)], u2[:-1]]); h = h+dt/2*(dh+up2**2*u2-c**3); u = u+dt/2*(k1+k2)
    vals = np.array(vals); print('(3) J - boundary terms along a solution: start %.2f, end %.2f, largest increase between samples %.2e, max u at the end %.3f' % (vals[0], vals[-1], np.diff(vals).max(), u[:k].max()))
if __name__ == '__main__': test_identity(); test_L(); test_solution()
