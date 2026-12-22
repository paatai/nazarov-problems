"""Curated by Paata Ivanisvili
Lemma 1 and the potentials H_j on real solutions (evidence only).  By homogeneity the lemma is tested with lambda of the size of the solution.
gap(d) = min over k-n+2d = 3 lambda (t-s) of H_k(t) - H_n(s) + (lambda^3/2)(t-s) + 3 lambda A : Lemma 1 says gap >= -(C/w)(lambda^3/2)(t-s) - w A^2 exp(-d/w).
Also: the excess X(c) = max_{j<k} sum (u_i^2-c^2)/2 for data with a large initial block (amplitude 3 on 40 sites, background <= 1): it must stay <= C A^2 and decrease."""
import numpy as np
rng = np.random.default_rng(1)
def rhs(u, f): a = np.concatenate([[np.sqrt(f)], u[:-1]]); b = np.concatenate([u[1:], [u[-1]]]); return a*a-u*b
def run(u, force, T, dt=.01, every=20):
    n = len(u); H = -np.concatenate([[0.], np.cumsum(u*u)/2])[:-1]; out = []
    for i in range(int(T/dt)+1):
        if i % every == 0: out.append((i*dt, H.copy(), u.copy()))
        f = force(i*dt); k1 = rhs(u, f); k2 = rhs(u+dt/2*k1, f); k3 = rhs(u+dt/2*k2, f); k4 = rhs(u+dt*k3, f); up = lambda v: np.concatenate([[np.sqrt(f)], v[:-1]])**2*v
        H = H+dt/6*(up(u)+2*up(u+dt/2*k1)+2*up(u+dt/2*k2)+up(u+dt*k3)); u = u+dt/6*(k1+2*k2+2*k3+k4)
    return out
if __name__ == '__main__':
    n = 700
    cases = {'zero data, f=1': (np.zeros(n), lambda t: 1.), 'random 0/1 blocks': (np.repeat((rng.random(n//7+1) < .5)*1., 7)[:n], lambda t: float(int(t/3) % 2)), 'random': (rng.random(n), lambda t: 0.)}
    for name, (u0, force) in cases.items():
        o = run(u0, force, 120.); A = max(x[2][:500].max() for x in o); err = max(abs((x[1][:-1]-x[1][1:]-x[2][:-1]**2/2)[:500]).max() for x in o)
        for lam in (.5, 1., 1.4):
            for d in (0, 5):
                g = 1e9
                for i in range(0, len(o), 6):
                    for l in range(i+6, len(o), 6):
                        tau = o[l][0]-o[i][0]; m = int(round(3*lam*tau-2*d))
                        if m < 0 or m >= 480: continue
                        nn = np.arange(0, 480-m); g = min(g, (o[l][1][nn+m]-o[i][1][nn]).min()+lam**3/2*tau+3*lam*A)
                print(f'{name}: A={A:.3f} lambda={lam} d={d}: gap = {g:.3f}   (check H_j-H_j+1 = u_j^2/2: {err:.1e})', flush=True)
    u0 = rng.random(n); u0[100:140] = 3.; o = run(u0, lambda t: .5, 60., .004, 1250); c = 1.5
    for t, H, u in o:
        w = np.concatenate([[0.], np.cumsum(u[:560]**2-c*c)/2]); X = (w-np.minimum.accumulate(w)).max(); print(f'  large block, t={t:5.1f}: X({c}) = {X:8.3f}, max u = {u[:560].max():.3f}')
