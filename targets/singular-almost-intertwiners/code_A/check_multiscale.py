# Curated by Paata Ivanisvili
# Floating point check (evidence only) of the multi-scale construction in constructor_A.md (N013):
# norm of X, rank of the commutator, and E_N = (D_N z,1) at the scales N_i and at the gap scales.
import sys, numpy as np
from check_pattern import quantiles
a = lambda y: y**2+y
b = lambda y: y**2-y
c = lambda y: -y**4/2-y**3+y**2/2+2*y

def build(Ms, eps=1e-2):
    L = len(Ms); m = np.cumprod([1.0]+[1.0/M for M in Ms]); lam = [0.1]
    for i in range(1, L):                      # lambda_{i+1}: sigma_i M_i/lambda_i about eps
        lam.append((eps*lam[-1]/Ms[i-1])**2*m[i])
    kap = [lam[i]/m[i] for i in range(L)]
    dig = np.array(np.meshgrid(*[np.arange(M) for M in Ms], indexing='ij')).reshape(L, -1)
    S = [quantiles(M) for M in Ms]
    s = np.array([S[i][dig[i]] for i in range(L)]); y = s*(-1.0)**dig
    n = dig.shape[1]; d = lambda v: v[None, :]-v[:, None]       # d[out,in] = v(in)-v(out)
    t = sum(lam[i]*d(s[i]) for i in range(L))
    sq = np.sqrt(kap); B = [sq[i]*b(y[i]) for i in range(L)]
    k = np.zeros((n, n))
    for i in range(L):
        tail = sum(B[i:]); k += kap[i]*d(c(y[i]))+sq[i]*tail[:, None]*d(a(y[i]))
        if i: k -= sq[i]*d(np.sum(B[:i], axis=0))*a(y[i])[None, :]
    x = sum(lam[i]*s[i] for i in range(L)); z = np.exp(1j*x)
    np.fill_diagonal(t, 1.0); X = k/(z[:, None]*np.expm1(1j*t))/n; np.fill_diagonal(X, 0); np.fill_diagonal(t, 0.0)
    return Ms, lam, kap, t, k, X, z

def E(N, t, k):
    with np.errstate(divide='ignore', invalid='ignore'):
        F = np.where(t == 0, N, np.sin(N*t/2)**2/np.sin(t/2)**2/N)
    return np.sum(F*k)/k.shape[0]**2

if __name__ == "__main__":
    print("limit value 64/(15 pi) = %.4f" % (64/(15*np.pi)))
    for Ms in ([40], [40, 40], [12, 12], [12, 12, 12]):
        Ms, lam, kap, t, k, X, z = build(Ms); sv = np.linalg.svd(k/k.shape[0], compute_uv=False)
        print("M =", Ms, " lambda =", ["%.1e" % v for v in lam])
        print("   ||X|| = %.4f ; singular values of K: %s" % (np.linalg.norm(X, 2), " ".join("%.1e" % v for v in sv[:5])))
        for i, M in enumerate(Ms):
            print("   level %d: E_N at N lambda = sqrt(M): %.4f ;  N lambda = 0.02: %.4f ; N lambda = 200 M: %.4f"
                  % (i+1, E(np.sqrt(M)/lam[i], t, k), E(.02/lam[i], t, k), E(200*M/lam[i], t, k)))
    # the identity for D_N, from the definition, small case
    Ms, lam, kap, t, k, X, z = build([10, 6], eps=.5); N = 700; n = len(z); D = np.zeros_like(X)
    for r in range(N): D += (z.conj()**r)[:, None]*X*(z**r)[None, :]
    for r in range(1, N+1): D -= (z**r)[:, None]*X*(z.conj()**r)[None, :]
    print("D_N from the definition: (D_N z,1) = %.6f%+.1ei ; formula E_N = %.6f" % ((D/N@z).sum().real/n, (D/N@z).sum().imag/n, E(N, t, k)))
    print("commutator check |XU-UX-K| = %.1e" % np.abs(X*z[None, :]-z[:, None]*X-(k-np.diag(np.diag(k)))/n).max())
    # the Cesaro mean of the conjecture itself, by brute force, one level, N = N_1
    Ms, lam, kap, t, k, X, z = build([40]); N = int(np.ceil(np.sqrt(40)/lam[0])); S = np.zeros_like(X)
    for r in range(1, N+1):
        W = (z**r)[:, None]*(z.conj()**r)[None, :]; S += W*X-W.conj()*X
    print("conjecture's mean at N_1=%d from the definition: %.4f ; -E_N = %.4f" % (N, ((S/N)@z).sum().real/len(z), -E(N, t, k)))
