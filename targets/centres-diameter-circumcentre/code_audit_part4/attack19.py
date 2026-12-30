# Curated by Paata Ivanisvili
# N121 audit of Part 4: attempt to refute Theorem 19: S = conv(P u {x on the half sphere: <m,x> >= h}), density x3; maximize mean(<nu,x>)/(c_4 sin A) over shapes (A,eta), nu, h, tilt of the cap
import numpy as np, math
from scipy.spatial import ConvexHull
from scipy.optimize import minimize
from multiprocessing import Pool
c4 = 0.68964163521226
N = 1500; k = np.arange(N)+.5; ph = np.arccos(1-k/N); th = math.pi*(1+5**.5)*k; SPH = np.c_[np.cos(th)*np.sin(ph), np.sin(th)*np.sin(ph), np.cos(ph)]      # half sphere x3 >= 0
RIM = np.c_[np.cos(np.linspace(0, 2*math.pi, 240)), np.sin(np.linspace(0, 2*math.pi, 240)), np.zeros(240)]
def mom(S):
    H = ConvexHull(S, qhull_options='QJ'); m = S[H.vertices].mean(0); T = S[H.simplices]; A = T-m; vol = np.abs(np.einsum('ij,ij->i', A[:, 0], np.cross(A[:, 1], A[:, 2])))/6
    P = np.concatenate([T, np.repeat(m[None, None], len(T), 0)], 1); z = P[:, :, 2]; w = vol*z.sum(1)/4; return np.array([np.sum(vol*((P[:, :, j]*z).sum(1)+P[:, :, j].sum(1)*z.sum(1))/20) for j in range(3)])/w.sum()
def q(par, P, sA):
    t, f, h = par; h = min(max(h, .05), .97); m = np.array([math.sin(t)*math.cos(f), math.sin(t)*math.sin(f), abs(math.cos(t))]); ALL = np.vstack([SPH, RIM]); X = ALL[ALL @ m >= h]
    if len(X) < 4: return 0.
    # exact rim of the cap
    e1 = np.cross(m, [.3, .5, .8]); e1 /= np.linalg.norm(e1); e2 = np.cross(m, e1); s = np.linspace(0, 2*math.pi, 120); C = h*m+math.sqrt(1-h*h)*(np.cos(s)[:, None]*e1+np.sin(s)[:, None]*e2); X = np.vstack([X, C[C[:, 2] >= 0]])
    return -np.linalg.norm(mom(np.vstack([P, X])))/(c4*sA)          # best nu = direction of the mean
def job(a):
    A, eta = a; u = lambda t: [math.cos(t), math.sin(t), 0]; P = np.array([u(eta), u(math.pi-A), u(A-math.pi)]); best = (0,)
    for t0, f0 in ((0.05, .3), (.6, 0), (.6, math.pi), (.6, math.pi/2), (.9, -math.pi/2+A/2), (1.2, eta/2+math.pi)):
        r = minimize(q, [t0, f0, .75], args=(P, math.sin(A)), method='Nelder-Mead', options={'maxiter': 90, 'xatol': 1e-3, 'fatol': 1e-6}); best = min(best, (r.fun, *r.x))
    return A, eta, -best[0], best[1:]
if __name__ == '__main__':
    J = []
    for A in (60.001, 62, 65, 70, 75, 80, 84, 87, 88.5, 89.4):
        a = math.radians(A); em = min(3*a-math.pi, math.pi-a-.002)
        for s in (0, .5, 1): J.append((a, em*s))
    with Pool(8) as p: R = p.map(job, J, chunksize=1)
    for A, e, v, x in R: print('A=%.2f eta=%.2f A_3=%.2f deg: largest |mean|/(c_4 sin A) = %.5f (tilt %.2f, h %.2f)' % (math.degrees(A), math.degrees(e), math.degrees((math.pi-A-e)/2), v, x[0], x[2]))
    print('maximum %.5f' % max(r[2] for r in R))
