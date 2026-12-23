# Curated by Paata Ivanisvili
# Hostile audit A: adversarial search with TRUE Orlicz norms, p = 2.
# Chain model: S-cubes of generation j have average x_j and relative measure th_j <= 1/2 inside generation j-1;
# the mass that leaves the chain at generation j sits at height h_j (any value), the rest of the space carries u = 0;
# v sits where u = 0, so only the constraints ||u||_{Phi,Q} v_Q <= 1 for the S-cubes matter, and the best v is explicit:
#   int H^2 v / u(R) = (1/x_0) sum_j (s_j^2 - s_{j-1}^2) min_{i<=j} m_i/||u||_{Phi,Q_i},  m_i = th_1...th_i, s_j = x_0+...+x_j.
# We maximise over (x_j, th_j, h_j) for growing length M.  If the theorem were false in this model the maximum would grow with M.
# usage: nice -n 10 python3 chain_opt.py [restarts]
import sys
import numpy as np
from scipy.optimize import minimize


def make(lphi):
    def value(z, M, full=False):
        z = z.reshape(3, M)
        q = 1 / (1 + np.exp(-z[0]))                       # fraction of the mass that stays in the chain
        lth = -np.log(2) - np.logaddexp(0, z[1])           # log th <= -log 2
        lx = np.concatenate([[0.0], np.cumsum(np.log(q) - lth)])
        lm = np.concatenate([[0.0], np.cumsum(lth)])
        # lost mass fraction 1-q_j of a cube of generation j at height h_j >= (1-q_j) x_j/(1-th_j)
        lmin = np.log1p(-q) + lx[:-1] - np.log1p(-np.exp(lth))
        lh = lmin + np.logaddexp(0, z[2]) * 1.0
        lmass = np.log1p(-q) + lx[:-1] + lm[:-1]           # total lost mass of generation j (root measure 1)
        lval = np.concatenate([lh, [lx[-1]]])
        lms = np.concatenate([lmass, [lx[-1] + lm[-1]]]) - lval   # total measure at this height
        # Luxemburg norms of the generation-i cubes
        a, b = lx - 1.0, np.full(M + 1, max(lval.max(), lx.max()) + 1.0)
        I = np.arange(M + 1)[:, None] <= np.arange(M + 1)[None, :]
        for _ in range(45):
            c = (a + b) / 2
            ex = lms[None, :] - lm[:, None] + lphi(lval[None, :] - c[:, None])
            tot = np.where(I, np.exp(np.minimum(ex, 50)), 0).sum(axis=1)
            big = tot > 1
            a = np.where(big, c, a)
            b = np.where(big, b, c)
        lcap = np.minimum.accumulate(lm - b)
        s = np.cumsum(np.exp(lx))
        s0 = np.concatenate([[0.0], s[:-1]])
        F = np.sum((s ** 2 - s0 ** 2) * np.exp(lcap))
        carl = np.sum(np.exp(2 * lx + lm - b))
        if full:
            return F, carl, lx, lm, b - lx
        return -np.log(F)
    return value


def lphi_log(beta):
    return lambda lt: lt + beta * np.log(1 + np.maximum(lt, 0.0))


def lphi_exp(lt):
    # Phi(t) = (e^t-1)/(e-1)
    t = np.exp(np.minimum(lt, 6.0))
    return np.where(lt < -3, lt - np.log(np.e - 1), np.log(np.maximum(np.expm1(np.minimum(t, 400.0)), 1e-300)) - np.log(np.e - 1))


if __name__ == '__main__':
    R = int(sys.argv[1]) if len(sys.argv) > 1 else 6
    rng = np.random.default_rng(1)
    for name, lp in (('t(1+log t)^2', lphi_log(2.0)), ('t(1+log t)^1.5', lphi_log(1.5)), ('exp', lphi_exp)):
        val = make(lp)
        prev = None
        for M in (3, 6, 12, 24):
            best = None
            for r in range(R):
                if prev is not None and r < 2:
                    # continue the best chain of the previous length
                    z0 = np.concatenate([np.interp(np.linspace(0, 1, M), np.linspace(0, 1, prev.shape[1]), prev[k]) for k in range(3)])
                    z0 = z0 + rng.normal(0, 0.3 * r, 3 * M)
                else:
                    z0 = np.concatenate([rng.normal(1, 2, M), rng.normal(-2, 2, M), np.abs(rng.normal(0, 6, M))])
                res = minimize(val, z0, args=(M,), method='L-BFGS-B', bounds=[(-12, 25)] * (2 * M) + [(-20, 60)] * M,
                               options=dict(maxiter=60, maxfun=8000))
                if best is None or res.fun < best.fun:
                    best = res
            prev = best.x.reshape(3, M)
            F, carl, lx, lm, lr = val(best.x, M, True)
            print('%-15s M=%2d  max testing constant %.4f  (Carleson sum there %.4f, ratio %.3f)  log2 rho:' % (name, M, F, carl, F / carl),
                  np.round(lr[:10] / np.log(2), 1), flush=True)
