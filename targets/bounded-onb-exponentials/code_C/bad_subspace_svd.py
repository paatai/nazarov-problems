"""Structure of the remainder space R = H (-) P_{n-1} for two clusters, L = 3 (weight W_3), Lambda = 3D/2.

In the U-basis, r_l = sum_{k>=n} X_{kl} U_k with X_{kl} = c_{k-l} - c_{k+l+2}, c_m = i^m J_m(Lambda) (J_{-m} = (-1)^m J_m).
Let Xb = (X_{kl})_{n<=k<K, l<n} (K large: rows beyond K are negligible).  R = column space of Xb; its Gram matrix is
Xb^* Xb = I - X^*X.  Left singular vectors of Xb = principal ONB (rho_j) of R, singular values s_j = |r|-sizes.
The span of {rho_j : s_j < tau} is stable in double precision when there is a gap at tau (backward-stable SVD).
Reports: counts of small s_j, the Christoffel function K_b(t) = sum_{s_j<tau} |rho_j(t)|^2 on I (|t|<=1/3) and on [-1,1],
sup_I of the good rho_j, and where the bad subspace lives.  Evidence only."""
import sys, os, time
import numpy as np
from scipy.special import jv

def build_Xb(n, D):
    Lam = 1.5 * D
    K = int(n + Lam + 25 * Lam ** (1 / 3) + 80)
    m = np.arange(0, K + 2 * n + 4)
    J = jv(m, Lam)
    def c(mm):
        mm = np.asarray(mm)
        a = np.abs(mm)
        val = J[a] * np.where((mm < 0) & (a % 2 == 1), -1.0, 1.0)
        return (1j) ** (mm % 4) * val
    k = np.arange(n, K)[:, None]
    l = np.arange(n)[None, :]
    Xb = c(k - l) - c(k + l + 2)
    Xt = c(np.arange(n)[:, None] - l) - c(np.arange(n)[:, None] + l + 2)
    return Xb, Xt, K

def U_table(K, t):
    """U_k(t), k < K, for a vector t (rows k)."""
    T = np.zeros((K, t.size))
    T[0] = 1.0
    if K > 1:
        T[1] = 2 * t
    for k in range(2, K):
        T[k] = 2 * t * T[k - 1] - T[k - 2]
    return T

def analyse(n, D, taus=(0.5, 0.2), ngrid=1201):
    Xb, Xt, K = build_Xb(n, D)
    # Parseval check: Xb^*Xb + Xt^*Xt = I
    err = np.abs(Xb.conj().T @ Xb + Xt.conj().T @ Xt - np.eye(n)).max()
    Usv, s, Vh = np.linalg.svd(Xb, full_matrices=False)
    t = np.linspace(-1, 1, ngrid)
    T = U_table(K, t)[n:K]          # U_k(t), n <= k < K
    rho = Usv.T @ T                  # rho_j(t), rows j (ordered by decreasing s)
    inI = np.abs(t) <= 1 / 3 + 1e-12
    out = {"n": n, "D/n": D / n, "parseval": err, "s_min": s.min(), "s": s}
    for tau in taus:
        bad = s < tau
        Kb = (np.abs(rho[bad]) ** 2).sum(axis=0)
        out[f"nbad({tau})"] = int(bad.sum())
        out[f"supI_Kb({tau})"] = Kb[inI].max() if bad.any() else 0.0
        out[f"supI_bad_rho({tau})"] = np.abs(rho[bad][:, inI]).max() if bad.any() else 0.0
        out[f"supI_good_rho({tau})"] = np.abs(rho[~bad][:, inI]).max()
        # where does the bad subspace live: smallest |t| where Kb exceeds 1
        big = np.where(Kb > 1.0)[0]
        out[f"Kb>1 for |t|>=({tau})"] = np.abs(t[big]).min() if big.size else None
        out[f"tot Kb mass on |t|<=1/3 ({tau})"] = None
    return out

if __name__ == "__main__":
    ns = [int(a) for a in sys.argv[1].split(",")]
    rs = [float(a) for a in sys.argv[2].split(",")]
    tag = sys.argv[3] if len(sys.argv) > 3 else ""
    path = os.path.join(os.path.dirname(os.path.abspath(__file__)), f"bad_subspace_svd{tag}.txt")
    with open(path, "a") as f:
        def say(x):
            print(x, flush=True); f.write(x + "\n"); f.flush()
        say("# n, D/n, #(s<0.5), #(s<0.2), pred 0.424n/c, s_min, supI K_b(0.5), supI K_b(0.2), supI|bad rho|(0.5), "
            "supI|good rho|(0.5), min|t| with K_b(0.5)>1, Parseval err")
        for n in ns:
            for r in rs:
                t0 = time.time()
                o = analyse(n, r * n)
                say(f"n={n:4d} D/n={r:5.2f} nbad={o['nbad(0.5)']:4d} {o['nbad(0.2)']:4d} pred={0.424*n/r:6.1f} "
                    f"smin={o['s_min']:.1e} KbI={o['supI_Kb(0.5)']:.2e} {o['supI_Kb(0.2)']:.2e} "
                    f"badrhoI={o['supI_bad_rho(0.5)']:.2e} goodrhoI={o['supI_good_rho(0.5)']:.3f} "
                    f"tKb>1={o['Kb>1 for |t|>=(0.5)']} pars={o['parseval']:.1e} ({time.time()-t0:.1f}s)")
