# Curated by Paata Ivanisvili
# Audit A (d=3), own code: nonlinear pair K1, K2 with P_{K1}=P_{K2} (exactly, by construction) and M_{K1}=M_{K2} (solved numerically),
# in the situation of the theorem: exact double zero of T(z)-z at y0, zeta flat at y0, one-dimensional kernel.
# usage: pair.py y0 profile amp n zeta_size [vmap floor cuts|lin]   ('lin': only store the linearised operator for pair_quad.py)
import sys, time, pickle
from rev3 import *
from design import design, track, prof
y0 = sys.argv[1]; pr = sys.argv[2]; amp = sys.argv[3]; n = int(sys.argv[4]); size = float(sys.argv[5]); vmap = float(sys.argv[6]) if len(sys.argv) > 6 else 0.15; flo = float(sys.argv[7]) if len(sys.argv) > 7 else 1e-5
t0 = time.time(); key = '/tmp/work/n109_design_%s_%s_%s.pkl' % (y0, pr.replace(':', '_'), amp)
try: r = pickle.load(open(key, 'rb'))
except Exception:
    r = design(float(y0), pr if pr.startswith('lp') else float(pr), float(amp)); pickle.dump(r, open(key, 'wb'))
de, be0 = prof(pr if pr.startswith('lp') else float(pr), float(y0)**-2)
wt = Weight(ld(mpf(y0)), de, be0); gr = Grid(wt, vmap); K1 = Body(r['H1'], gr); yy = np.linspace(-1, 1, 801).astype(LD); p, q, X = K1.pqX(yy)
print('K1: y0=%s amp=%s  min p %.3f  min q %.3f  x0=%.8f  nu0-1=%.4e t2=%.4e flat exponent %.5f (first order %.5f)  [%.0fs]' % (y0, amp, p.min(), q.min(), r['x0'], r['n0'] - 1, r['t2'], r['c'], wt.c0, time.time() - t0), flush=True)
nx = int(2.2*n); v = np.array([ld(mp.cos(mp.pi*(2*i + 1)/(2*nx))) for i in range(nx)])[::-1]; zc = gr.y0 + gr.uofv(v); xc = np.minimum(zc**2, LD(1) - LD('1e-6'))
keep = np.array([float(wt.E0(np.array([z - gr.y0]))[0]) > 1e-32 for z in zc]); zc, xc = zc[keep], xc[keep]; nx = len(xc)
key = '/tmp/work/n109_lin_%s_%s_%s_%d_%g.pkl' % (y0, pr.replace(':', '_'), amp, n, vmap)
try: M1, J = pickle.load(open(key, 'rb'))
except Exception:
    M1 = [K1.M(x) for x in xc]; J = np.array([K1.lin(x, m[1], n).sum(axis=0) for x, m in zip(xc, M1)]); pickle.dump((M1, J), open(key, 'wb'))
if len(sys.argv) > 8 and sys.argv[8] == 'lin': print('linear part stored [%.0fs]' % (time.time() - t0)); sys.exit()
eps = float(amp); E0c = np.array([float(wt.E0(np.array([z - gr.y0]))[0]) for z in zc]); mask = E0c > flo
# rows are divided by eps(1-x)E0: relative accuracy also in the flat region; where E0<flo the (quadratically small) residual is below rounding and is set to 0
scale = 1/(eps*np.asarray(1 - xc, float)*E0c); L = np.asarray(J*scale[:, None], float); U, S, V = np.linalg.svd(L, full_matrices=False)
print('linearized operator (%d directions, %d unknowns): singular values: max %.2e, ..., %.2e, %.2e, smallest %.2e   [%.0fs]' % (nx, n, S[0], S[-3], S[-2], S[-1], time.time() - t0), flush=True)
c0 = V[-1]; B = gr.zeta_nodes(n).reshape(n, -1); yg = gr.T.ravel(); z0 = c0@np.asarray(B, float); im = np.argmax(abs(z0)); c0 = c0*size/z0[im]; print('coefficients of P=E/E0 in the kernel (every 4th):', ' '.join('%.1e' % abs(v/c0[0]) for v in c0[::4]))
nf = np.asarray(B[:, im], float); fac = S[0]/np.linalg.norm(nf); Ua, Sa, Va = np.linalg.svd(np.vstack([L, nf*fac]), full_matrices=False); Li = lambda cut, b: Va.T@(np.where(Sa > cut, 1/np.maximum(Sa, 1e-300), 0)*(Ua.T@b))
print('kernel element: E(1)=%.3e, max |zeta| at y=%.4f, zeta(1)/max=%.4f' % (float(c0@np.asarray(gr.E(np.array([gr.u1]), n)[:, 0], float)), yg[im], (c0@np.asarray(B[:, np.argmax(yg)], float))/size))
def resid(c): 
    K2 = Body(r['H1'], gr, np.asarray(c, LD)); return K2, np.array([K2.M(x, m[1])[0] - m[0] for x, m in zip(xc, M1)])
c = np.asarray(c0, LD)
cuts = [float(v) for v in sys.argv[8].split(",")] if len(sys.argv) > 8 else [1e-6]*6
best = (9, None)
for it, cut in enumerate(cuts):
    K2, R = resid(c); print('   Newton %d (cut %.0e): max |M2-M1| at the collocation directions %.3e   weighted %.2e  [%.0fs]' % (it, cut, abs(R).max(), abs(R*scale*mask).max(), time.time() - t0), flush=True)
    if abs(R).max() < best[0]: best = (abs(R).max(), c.copy())
    elif abs(R).max() > 20*best[0]: break
    c = c - np.asarray(Li(cut, np.concatenate([np.asarray(R*scale*mask, float), [float(np.sum(LD(1)*nf*c) - LD(size))*fac]])), LD)
c = best[1]; K2, R = resid(c); pickle.dump(dict(H1=r['H1'], c=c, y0=y0, pr=pr, vmap=vmap, x0=r['x0'], amp=amp, de=de, be0=be0), open('/tmp/work/n109_pair_%s_%s_%s_%d_%g.pkl' % (y0, pr.replace(':', '_'), amp, n, size), 'wb'))
p, q, X = K2.pqX(yy); print('K2: min p %.3f min q %.3f' % (p.min(), q.min()))
print('test at other directions: x=1-<u,e>^2, M1, M2-M1, linear contribution of one cap alone, |M2-M1| if only zeta is scaled by 1/2 (not a solution)')
Kh = Body(r['H1'], gr, c/2)
for f in (0.004, 0.03, 0.08, 0.15, 0.25, 0.37, 0.5, 0.63, 0.76, 0.88, 0.96, 0.995):
    x = r['x0'] + (1 - r['x0'])*LD(f); m1, t1 = K1.M(x); m2 = K2.M(x, t1)[0]; mh = Kh.M(x, t1)[0]; l = K1.lin(x, t1, n)@c
    print('   %.5f  %.12f  %+.3e  %+.3e  %+.3e' % (x, m1, m2 - m1, l[0], mh - m1), flush=True)
