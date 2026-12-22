"""Test of Section 3.3-3.5 (winding identity, crossings, separation) for prescribed divergence-free flows
u = (-d2 psi, d1 psi) in the symmetry class (S1)-(S3), psi = 0 on |x2| = pi/2.  No SQG here: only the topology is tested.
(1) -int_S Delta_T alpha dx  versus  2 pi int_0^T psi(O,t) dt.
(2) on the segment x1 = 0, 0 < |x2| <= pi/2: number of alternations of Theta0 o Phi_T^{-1} between >= 2v and 0,
    compared with the lower bound J/2 - 1 of the proof (J computed from the smallest Delta_T alpha found in N1 u N2)."""
import numpy as np
cases = {
 'steady   psi = cos x2 (1+0.3 cos 2x1)': (lambda t: 0.3, lambda t: 0.0),
 'unsteady psi = cos x2 (1+0.4 sin t cos 2x1) + 0.15 cos(1.7t) cos 3x2 cos 4x1': (lambda t: 0.4*np.sin(t), lambda t: 0.15*np.cos(1.7*t)),
}
def vel(x1, x2, t, a, b):
    A, B = a(t), b(t)
    u1 = np.sin(x2)*(1+A*np.cos(2*x1))+3*B*np.sin(3*x2)*np.cos(4*x1)
    u2 = -2*A*np.cos(x2)*np.sin(2*x1)-4*B*np.cos(3*x2)*np.sin(4*x1)
    return u1, u2
def gradal(x1, x2):   # grad alpha = Im/Re parts of d/dz log sin(z/2) = cot(z/2)/2 : alpha_1 = Im, alpha_2 = Re
    c = 0.5/np.tan((x1+1j*x2)/2); return c.imag, c.real
rho = 0.05; q = lambda x1: (np.abs((x1+np.pi/2) % np.pi-np.pi/2) < rho)
for name, (a, b) in cases.items():
    for T in (30., 90.):
        n = int(T*200); dt = T/n
        # (1) particles on a midpoint grid of S
        m1, m2 = 180, 90; g1 = (np.arange(m1)+.5)*2*np.pi/m1; g2 = (np.arange(m2)+.5)*np.pi/m2-np.pi/2
        X, Y = [w.ravel() for w in np.meshgrid(g1, g2, indexing='ij')]; X0, Y0 = X.copy(), Y.copy(); al = np.zeros_like(X)
        def f(X, Y, t): u = vel(X, Y, t, a, b); g = gradal(X, Y); return u[0], u[1], u[0]*g[0]+u[1]*g[1]
        for i in range(n):
            t = i*dt; k1 = f(X, Y, t); k2 = f(X+dt/2*k1[0], Y+dt/2*k1[1], t+dt/2); k3 = f(X+dt/2*k2[0], Y+dt/2*k2[1], t+dt/2); k4 = f(X+dt*k3[0], Y+dt*k3[1], t+dt)
            X = X+dt/6*(k1[0]+2*k2[0]+2*k3[0]+k4[0]); Y = Y+dt/6*(k1[1]+2*k2[1]+2*k3[1]+k4[1]); al += dt/6*(k1[2]+2*k2[2]+2*k3[2]+k4[2])
        lhs = -al.mean()*2*np.pi**2; tt = np.linspace(0, T, 4001); psiO = np.array([1+a(s)+b(s) for s in tt]); rhs = 2*np.pi*np.trapezoid(psiO, tt)
        r1 = X0 % np.pi; inN = (r1 > rho) & (r1 < np.pi-rho) & (np.abs(Y0) < np.pi/2-rho); worst = -al[inN].min()*-1
        J = int(np.floor(-al[inN].min()/np.pi))
        # (2) backward flow from the segment x1 = 0
        tot = []
        for sg in (1, -1):
            s = np.geomspace(1e-3, np.pi/2, 60001) if True else None
            Xb = np.zeros_like(s); Yb = sg*s
            for i in range(n):
                t = T-i*dt; k1 = vel(Xb, Yb, t, a, b); k2 = vel(Xb-dt/2*k1[0], Yb-dt/2*k1[1], t-dt/2, a, b); k3 = vel(Xb-dt/2*k2[0], Yb-dt/2*k2[1], t-dt/2, a, b); k4 = vel(Xb-dt*k3[0], Yb-dt*k3[1], t-dt, a, b)
                Xb = Xb-dt/6*(k1[0]+2*k2[0]+2*k3[0]+k4[0]); Yb = Yb-dt/6*(k1[1]+2*k2[1]+2*k3[1]+k4[1])
            r = Xb % np.pi; hi = (r > rho) & (r < np.pi-rho) & (np.abs(Yb) < np.pi/2-rho); lo = (np.minimum(r, np.pi-r) < rho/2)
            lab = np.where(hi, 1, np.where(lo, 0, -1)); lab = lab[lab >= 0]; ch = np.count_nonzero(np.diff(lab) != 0); tot.append(ch)
        print(f"{name}  T={T:.0f}: -int Delta alpha={lhs:9.3f}  2pi int psi(O)={rhs:9.3f}   J={J}  bound J/2-1={J/2-1:.1f}  alternations on upper/lower half={tot}", flush=True)
