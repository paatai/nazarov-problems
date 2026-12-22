# Curated by Paata Ivanisvili
# Audit A (d=3): Newton's method for M_{K2}=M_{K1} with the residual M2-M1 computed in 113-bit arithmetic directly from the geometry (quad.cpp),
# in the situation of Theorem 1: exact double zero of T(z)-z at y0, zeta flat at y0.  The linear part comes from pair.py (stored matrix).
# usage: pair_quad.py y0 profile amp n vmap size(max|zeta|) iterations [nsub: use only the first nsub basis functions]
import sys, pickle, subprocess, time
from rev3 import *
from design import prof
y0, pr, amp = sys.argv[1:4]; n = int(sys.argv[4]); vmap = float(sys.argv[5]); size = float(sys.argv[6]); nit = int(sys.argv[7]); nsub = int(sys.argv[8]) if len(sys.argv) > 8 else n; t0 = time.time()
r = pickle.load(open('/tmp/work/n109_design_%s_%s_%s.pkl' % (y0, pr.replace(':', '_'), amp), 'rb')); de, be0 = prof(pr if pr.startswith('lp') else float(pr), float(y0)**-2)
wt = Weight(ld(mpf(y0)), de, be0); gr = Grid(wt, vmap); K1 = Body(r['H1'], gr)
nx = int(2.2*n); v = np.array([ld(mp.cos(mp.pi*(2*i + 1)/(2*nx))) for i in range(nx)])[::-1]; zc = gr.y0 + gr.uofv(v); xc = np.minimum(zc**2, LD(1) - LD('1e-6'))
keep = np.array([float(wt.E0(np.array([z - gr.y0]))[0]) > 1e-32 for z in zc]); zc, xc = zc[keep], xc[keep]; nx = len(xc)
M1, J = pickle.load(open('/tmp/work/n109_lin_%s_%s_%s_%d_%g.pkl' % (y0, pr.replace(':', '_'), amp, n, vmap), 'rb'))
eps = float(amp); E0c = np.array([float(wt.E0(np.array([z - gr.y0]))[0]) for z in zc]); mask = E0c > 1e-9; xq = xc[mask]; scale = 1/(eps*np.asarray(1 - xc, float)*(E0c + 1e-5)); srel = 1e-5/(eps*np.asarray(1 - xc, float)*E0c)   # main rows, and weakly weighted rows relative to E0 (they fix the behaviour in the flat region)
n0 = n; n = nsub; J = J[:, :n]; L = np.vstack([np.asarray(J*scale[:, None], float), np.asarray(J*srel[:, None], float)]); U, S, V = np.linalg.svd(L, full_matrices=False); print('singular values: %.1e ... %.1e %.1e | %.1e' % (S[0], S[-3], S[-2], S[-1]))
B = gr.zeta_nodes(n0)[:n]; gr.cache[n] = B; c0 = V[-1]; z0 = c0@np.asarray(B.reshape(n, -1), float); im = np.argmax(abs(z0)); c0 = c0*size/z0[im]; nf = np.asarray(B.reshape(n, -1)[:, im], float); fac = S[0]/np.linalg.norm(nf)
Ua, Sa, Va = np.linalg.svd(np.vstack([L, nf*fac]), full_matrices=False); Li = lambda b: Va.T@((Ua.T@b)/Sa)
q = lambda a: np.format_float_scientific(a, precision=24)
C = __import__('rev3')._C
def call(which, c, xs, ts):
    Z = C@np.tensordot(np.asarray(c, LD), B, axes=(0, 0)); s = [str(which), str(len(r['H1']))] + [q(a) for a in r['H1']] + [q(gr.y0), str(len(gr.hl)), str(Z.shape[0] - 1)] + [q(a) for a in gr.ub] + [q(a) for a in Z.ravel()] + [str(len(xs))] + [q(a) for a in xs] + [t if isinstance(t, str) else q(t) for t in ts]
    out = subprocess.run(['nice', '-n', '10', '/tmp/work/n109_quad'], input=' '.join(s), capture_output=True, text=True).stdout.split('\n'); return [l.split() for l in out if l.strip()]
def ref(xs, ts, tag):
    k = '/tmp/work/n109_ref_%s_%s_%d_%g_%s.pkl' % (pr.replace(':', '_'), amp, n0, vmap, tag)
    try: return pickle.load(open(k, 'rb'))
    except Exception: o = call(1, c0, xs, ts); pickle.dump(o, open(k, 'wb')); return o
def run(c, xs, rf): O = call(2, c, xs, [f[1] for f in rf]); return [[None, mpf(f[0]), None, mpf(o[0]), None, mpf(o[0]) - mpf(f[0])] for f, o in zip(rf, O)]
c = np.asarray(c0, LD); ts = ref(xq, [m[1] for m, k in zip(M1, mask) if k], 'col'); print('reference values M1 in 113 bits done [%.0fs]' % (time.time() - t0), flush=True)
for it in range(nit + 1):
    O = run(c, xq, ts); R = np.zeros(nx); R[mask] = [float(o[5]) for o in O]; w = np.concatenate([R*scale, R*srel])     # where E0<1e-9 the residual (quadratically small) is below 1e-34 and is set to 0
    print('Newton %d: max|M2-M1| = %.3e at the collocation directions   (weighted %.1e)   |correction so far|/|c| = %.1e   [%.0fs]' % (it, abs(R).max(), abs(w).max(), float(np.linalg.norm(np.asarray(c - c0, float))/np.linalg.norm(c0)), time.time() - t0), flush=True)
    if it == nit: break
    c = c - np.asarray(Li(np.concatenate([w, [float(np.sum(LD(1)*nf*c) - LD(size))*fac]])), LD)
pickle.dump(dict(c=c, n=n, vmap=vmap, y0=y0, pr=pr, amp=amp, size=size, x0=r['x0']), open('/tmp/work/n109_pairq_%s_%d_%g.pkl' % (pr.replace(':', '_'), n, size), 'wb'))
fs = (0.01, 0.05, 0.1, 0.17, 0.26, 0.36, 0.47, 0.58, 0.69, 0.79, 0.88, 0.95, 0.985, 0.999, 1.0); xt = [r['x0'] + (1 - r['x0'])*LD(f) for f in fs]; tt = [K1.tau(x) if f < 1 else LD(0) for x, f in zip(xt, fs)]; rt = ref(xt, tt, 'test'); O = run(c, xt, rt); Oh = run(c/2, xt, rt)
print('other directions: x=1-<u,e>^2 | M1 | M2-M1 | same for zeta/2 | linear contribution of the cap y>0 alone')
for x, t, o, oh in zip(xt, tt, O, Oh): print('  %.6f  %s  %s  %s  %.2e' % (x, mp.nstr(o[1], 20), mp.nstr(o[5], 3), mp.nstr(oh[5], 3), float(K1.lin(x, t, n)[0]@c)), flush=True)
