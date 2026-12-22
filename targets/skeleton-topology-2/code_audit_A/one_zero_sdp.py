"""Hostile audit A, check 3e: can a bulb contain exactly one zero?  Convex relaxation, solved to global optimality.

Bulb Omega = Phi(D), a = Phi(1), s = Phi(-1), area pi S, S = n+e, e = theta/(2 pi) in (0,1), theta the angle at a, zeros
beta_j.  Density |Phi'|^2 is relaxed to rho = sum X_kl zeta^k conj(zeta)^l with X >= 0 (a sum of squares), 0 <= k,l < d.
With c_m = (1/pi) int rho conj(zeta)^m dA:
   q(th) = e cot(th/2) - 2 Im sum c_m e^{i m th} + sum_j Im k_{beta_j}(e^{i th})   (derivative of U along the boundary)
   v_rr(s) = -2 rho(-1) - q'(pi).
A loop saddle needs q >= 0 on (0,pi), q <= 0 on (pi,2 pi), q(pi) = 0, v_rr(s) > 0.  All of this is linear in (X,e).
For n = 1 a Moebius map fixing +-1 brings the zero to beta = i y, 0 < y < 1 (p/q = 2y/(1-y^2) in the half plane), so the
question is a one-parameter family of semidefinite programmes:  maximise v_rr(s).  For n = 2 (test of the method): zeros +- i y."""
import sys, time
import numpy as np, cvxpy as cp
def solve(betas, d, emax=1.0, ngrid=70, verbose=False):
    n = len(betas); betas = np.array(betas, complex)
    t = np.unique(np.concatenate([np.logspace(-2.5, 0, ngrid//2), np.linspace(1, np.pi-.02, ngrid//2)]))
    phs = [abs(np.pi-abs(np.angle(b))) for b in betas]
    t = np.unique(np.concatenate([t]+[p+np.linspace(-.6, .6, 31) for p in phs])); t = t[(t > 1e-3) & (t < np.pi-1e-2)]
    Z = cp.Variable((2*d, 2*d), symmetric=True); e = cp.Variable()          # X = Z11+Z22 + i(Z21-Z12) >= 0 for Z >= 0
    XR = Z[:d, :d]+Z[d:, d:]; XI = Z[d:, :d]-Z[:d, d:]
    k = np.arange(d)
    ms = np.arange(1, d); CR = cp.hstack([sum(XR[l+m, l]/(l+m+1) for l in range(d-m)) for m in ms]); CI = cp.hstack([sum(XI[l+m, l]/(l+m+1) for l in range(d-m)) for m in ms])
    cons = [Z >> 0, e >= 0, e <= emax, cp.sum(cp.multiply(cp.diag(XR), 1.0/(k+1))) == n+e]
    ik = lambda th: sum(((1+np.conj(b)*np.exp(1j*th))/(1-np.conj(b)*np.exp(1j*th))).imag for b in betas)
    for sg in (1, -1):                                                    # th = pi - t (upper), pi + t (lower)
        th = np.pi-sg*t; Ec, Es = np.cos(np.outer(th, ms)), np.sin(np.outer(th, ms)); w = np.minimum(1/t, 5)*np.minimum(1, np.tan((np.pi-t)/2)+.02)
        q = (1/np.tan(th/2))*e-2*(Ec@CI+Es@CR)+ik(th)
        cons.append(cp.multiply(sg*w, q) >= 0)
    alt = (-1.0)**ms
    cons.append(-2*(alt@CI)+ik(np.pi) == 0)
    u = (-1.0)**k; rho = cp.sum(cp.multiply(np.outer(u, u), XR))
    dk = sum((2*np.conj(b)*(-1)/(1+np.conj(b))**2).real for b in betas)
    vrr = e/2+2*((ms*alt)@CR)-dk-2*rho
    pr = cp.Problem(cp.Maximize(vrr), cons); pr.solve(solver=cp.SCS, verbose=verbose, max_iters=40000, eps=1e-7)
    ev = np.linalg.eigvalsh(XR.value+1j*XI.value) if Z.value is not None else [np.nan]
    return pr.status, pr.value, e.value, ev[-3:]
if __name__ == "__main__":
    mode = sys.argv[1]; d = int(sys.argv[2]); ys = [float(v) for v in sys.argv[3].split(',')]
    for y in ys:
        t0 = time.time(); b = [1j*y] if mode == '1' else [1j*y, -1j*y]
        try: st, v, e, ev = solve(b, d)
        except Exception as ex: print(mode, d, y, 'solver:', str(ex)[:80]); continue
        if v is None or e is None: print(mode, d, y, st); continue
        print("n=%s d=%2d y=%.3f (p/q=%.2f): max v_rr(s) = %+.6f  %s  e=%.3f  largest eigenvalues of X %s  [%.0fs]" % (mode, d, y, 2*y/(1-y*y), v, st, e, np.round(ev, 4), time.time()-t0)); sys.stdout.flush()
