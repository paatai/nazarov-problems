# Curated by Paata Ivanisvili
# Numerical test of the construction in Section 11 (Prop. 11.1), degree D = 0 and D = 1.
# Goldberg's matrices, r = m+1.  All geometry in high precision, final matrices in double precision.
import sys, itertools
import numpy as np
import mpmath as mp

def build(r, eps_pow, dec_pow, d1=mp.mpf(1)/16):
    m = r-1
    nodes = [(i, k) for i in range(m+1) for k in range(2**i)]      # interval [k,k+1)2^-i, longer first
    M = len(nodes)
    mp.mp.prec = 200 + 3*dec_pow*M
    eps = mp.mpf(2)**(-eps_pow)
    d = {}
    for n, I in enumerate(nodes):
        d[I] = d1*mp.mpf(2)**(-dec_pow*n)
    def inright(I, J):                                              # I contained in right half of J
        (i, k), (j, l) = I, J
        return i > j and (k >> (i-j-1)) == 2*l+1
    t = {I: eps*mp.fsum(d[J] for J in nodes if inright(I, J)) for I in nodes}
    leaves = [(m, k) for k in range(2**m)]
    # Goldberg matrices
    Cc = np.pi**2*7/6
    A = {}
    def rad(j, i, k):                                               # value of r_j on [k,k+1)2^-i, j<=i
        return (-1.0)**(k >> (i-j))
    for (i, k) in nodes:
        phi = np.zeros(r)
        for j in range(i+1):
            phi[j] = rad(j, i, k)/(i+1-j)
        A[(i, k)] = 0.5*2.0**(-i)*np.outer(phi, phi)/Cc + 4.0**(-m-1)*np.eye(r)
    f = np.array([[rad(j, m, k) for j in range(r)] for (_, k) in leaves])/np.sqrt(r)
    return m, nodes, leaves, d, t, A, f

def run(r, eps_pow, dec_pow, D):
    m, nodes, leaves, d, t, A, f = build(r, eps_pow, dec_pow)
    # Carleson condition and embedding sum
    carl = 0
    for (i, k) in nodes:
        S = sum(A[(a, b)] for (a, b) in nodes if a >= i and (b >> (a-i)) == k)
        carl = max(carl, np.linalg.eigvalsh(S)[-1]*2**i)
    emb = 0
    for (i, k) in nodes:
        idx = [q for q, (a, b) in enumerate(leaves) if (b >> (a-i)) == k]
        av = f[idx].mean(axis=0)
        emb += av @ A[(i, k)] @ av
    E = lambda x: mp.expjpi(2*x)
    tau = [E(t[L]) for L in leaves]
    c = [E(t[I]-d[I]) for I in nodes]
    posc = [t[I]-d[I] for I in nodes]; post = [t[L] for L in leaves]
    sq = {I: np.linalg.cholesky(A[I]).T for I in nodes}             # A = sq^T sq
    # normalized blocks:  (d_I/|I|) sq_I * 2^{-m/2}/(c_I - rho tau_L)
    order = sorted([(p, 'c', n) for n, p in enumerate(posc)]+[(p, 't', n) for n, p in enumerate(post)])
    N = len(order)
    res = []
    dlist = [d[I] for I in nodes]
    rhos = [mp.mpf(1)] + [1-dlist[q]*s for q in range(len(dlist)) for s in (mp.mpf(1)/4, 1, 4)] + [mp.mpf(1)/2]
    if len(rhos) > 26: rhos = rhos[:1]+rhos[1:-1:max(1, len(rhos)//24)]+rhos[-1:]
    for rho in rhos:
        K = np.array([[complex(d[I]*2**I[0]*mp.mpf(2)**(-mp.mpf(m)/2)/(c[n]-rho*tau[q])) for q in range(len(leaves))] for n, I in enumerate(nodes)])
        T = np.zeros((len(nodes)*r, len(leaves)*r), complex)
        for n, I in enumerate(nodes):
            for q in range(len(leaves)):
                T[n*r:(n+1)*r, q*r:(q+1)*r] = K[n, q]*sq[I]
        nrm = np.linalg.norm(T, 2)
        # tests on 1_G p, p of degree <= D in conj(zeta); G = arcs = cyclic intervals of support points
        tt = ts = 0
        # scaled w-norm factors: g = 1_G q ; column vectors in L2(w): d_I/|I| sq_I q(c_I)
        for a in range(N):
            for ln in range(1, N+1):
                sel = [order[(a+b) % N] for b in range(ln)]
                Lsel = [n for (_, ty, n) in sel if ty == 't']
                Csel = [n for (_, ty, n) in sel if ty == 'c']
                if Lsel:
                    B = np.zeros((len(leaves)*r, r*(D+1)), complex)
                    for q in Lsel:
                        for j in range(D+1):
                            B[q*r:(q+1)*r, j*r:(j+1)*r] = 2**(-m/2)*np.eye(r)*(complex((tau[q]-tau[Lsel[0]])/scale_t(tau, Lsel))**j)
                    tt = max(tt, gen(T @ B, B))
                if Csel:
                    n0 = min(Csel)
                    B = np.zeros((len(nodes)*r, r*(D+1)), complex); W = 0
                    for n in Csel:
                        w = complex(d[nodes[n]]/d[nodes[n0]])*2**nodes[n][0]
                        for j in range(D+1):
                            B[n*r:(n+1)*r, j*r:(j+1)*r] = w*sq[nodes[n]]*(complex((c[n]-c[n0])/scale_c(c, Csel, n0))**j)
                    ts = max(ts, gen(T.conj().T @ B, B))
        res.append((float(1-rho), nrm, tt, ts))
    return carl, np.sqrt(emb), res

def scale_t(tau, L):
    s = max(abs(tau[q]-tau[L[0]]) for q in L)
    return s if s > 0 else mp.mpf(1)
def scale_c(c, L, n0):
    s = max(abs(c[n]-c[n0]) for n in L)
    return s if s > 0 else mp.mpf(1)

def gen(X, B):
    # sup |X v|/|B v| (columns of B may be dependent)
    U, s, Vh = np.linalg.svd(B, full_matrices=False)
    keep = s > 1e-9*s[0]
    Y = X @ (Vh.conj().T[:, keep]/s[keep])
    return np.linalg.norm(Y, 2)

if __name__ == "__main__":
    for r, ep, dp in [(2, 5, 30), (3, 6, 30), (4, 7, 30)]:
        carl, emb, res = run(r, ep, dp, 0)
        print("r", r, "Carleson const %.3f  embedding %.4f  emb/2pi %.4f" % (carl, emb, emb/2/np.pi))
        print("   rho=1: norm %.4f  t %.4f  t* %.4f" % res[0][1:], "| max over rho: norm %.4f t %.4f t* %.4f" % tuple(max(x[k] for x in res) for k in (1, 2, 3)), flush=True)
