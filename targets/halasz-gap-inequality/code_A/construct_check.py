# Curated by Paata Ivanisvili
# Numerical check of the lattice construction for the two-sided Turan inequality.
# c(x) = sum_j b_j cos(lam_j x); K = 16n lattice, tau = 1/K, M = ceil(aK), D = 4n-1.
# Phi = projection of 1 onto {p in P_D : p(Y)=0} in L^2(Chebyshev weight); R = Phi^2 S.
import sys
import mpmath as mp

mp.mp.dps = 60

def cheb_vals(y, deg):
    # orthonormal Chebyshev basis values: T0, sqrt2*T_k
    out = [mp.mpf(1)]
    t0, t1 = mp.mpf(1), y
    if deg >= 1:
        out.append(mp.sqrt(2) * t1)
    for k in range(2, deg + 1):
        t0, t1 = t1, 2 * y * t1 - t0
        out.append(mp.sqrt(2) * t1)
    return out

def build(lams, a, n):
    K = 16 * n
    tau = mp.mpf(1) / K
    M = int(mp.ceil(a * K))
    D = 4 * n - 1
    ys = []
    for l in lams:
        y = mp.cos(l * tau)
        if all(abs(y - z) > mp.mpf(10) ** (-40) for z in ys):
            ys.append(y)
    d = len(ys)
    A = mp.matrix([cheb_vals(y, D) for y in ys])  # d x (D+1)
    e0 = mp.matrix([1] + [0] * D)
    # projection of e0 onto kernel of A
    AAt = A * A.T
    lam = mp.lu_solve(AAt, A * e0)
    phi = e0 - A.T * lam  # orthonormal coefficients of Phi
    # Gauss-Chebyshev quadrature nodes, exact to degree 2*Nq-1
    Nq = D + M + 5
    nodes = [mp.cos((2 * i + 1) * mp.pi / (2 * Nq)) for i in range(Nq)]
    def phi_at(y):
        v = cheb_vals(y, D)
        return sum(phi[k] * v[k] for k in range(D + 1))
    phiv = [phi_at(y) for y in nodes]
    # Gram matrix in orthonormal Chebyshev basis up to degree M-1, weight Phi^2 w
    basis = [cheb_vals(y, max(M - 1, 0)) for y in nodes]
    G = mp.matrix(M, M)
    for i in range(Nq):
        wgt = phiv[i] ** 2 / Nq
        for k in range(M):
            for l in range(M):
                G[k, l] += wgt * basis[i][k] * basis[i][l]
    rhs = mp.matrix([1] + [0] * (M - 1))  # int p w in orthonormal basis: only T0
    s = mp.lu_solve(G, rhs)
    Lam = sum(s[k] * rhs[k] for k in range(M))
    # Chebyshev coefficients of R = Phi^2 S (standard normalization R = sum Rhat_k T_k), degree <= 2D+M-1 <= K
    degR = 2 * D + M - 1
    Nq2 = degR + 5
    nodes2 = [mp.cos((2 * i + 1) * mp.pi / (2 * Nq2)) for i in range(Nq2)]
    Rv = []
    for y in nodes2:
        sv = cheb_vals(y, max(M - 1, 0))
        Sy = sum(s[k] * sv[k] for k in range(M))
        Rv.append(phi_at(y) ** 2 * Sy)
    Rhat = []
    for k in range(degR + 1):
        acc = mp.mpf(0)
        for i, y in enumerate(nodes2):
            acc += Rv[i] * mp.cos(k * (2 * i + 1) * mp.pi / (2 * Nq2))
        acc = acc / Nq2 * (1 if k == 0 else 2)
        Rhat.append(acc)
    return dict(K=K, M=M, D=D, d=d, ys=ys, phi=phi, Lam=Lam, Rhat=Rhat, tau=tau,
                phinorm2=sum(phi[k] ** 2 for k in range(D + 1)))

def check(lams, a, n, seed=0):
    import random
    random.seed(seed)
    out = build(lams, a, n)
    Rhat, M, K, tau = out["Rhat"], out["M"], out["K"], out["tau"]
    b = [mp.mpf(random.gauss(0, 1)) for _ in lams]
    c = lambda x: sum(bj * mp.cos(l * x) for bj, l in zip(b, lams))
    lhs = c(0)
    rhs = -sum(Rhat[k] * c(k * tau) for k in range(M, len(Rhat)))
    low = max(abs(Rhat[k]) for k in range(1, M)) if M > 1 else 0
    cost = sum(abs(Rhat[k]) for k in range(M, len(Rhat)))
    resid = max(abs(sum(Rhat[k] * mp.cos(k * l * tau) for k in range(len(Rhat)))) for l in lams)
    return out, lhs, rhs, low, cost, resid

if __name__ == "__main__":
    n = int(sys.argv[1]); a = float(sys.argv[2]); kind = sys.argv[3]
    import random
    random.seed(1)
    if kind == "rand":
        lams = [random.uniform(0, 3 * n) for _ in range(n)]
    elif kind == "clus":
        lams = [1e-3 * (j + 1) for j in range(n)]
    elif kind == "ap":
        lams = [j * 2 * mp.pi / (1 + a) for j in range(n)]
    elif kind == "geo":
        lams = [1.7 ** j for j in range(n)]
    else:
        lams = [random.uniform(0, 1) for _ in range(n // 2)] + [50 + random.uniform(0, 1) for _ in range(n - n // 2)]
    out, lhs, rhs, low, cost, resid = check([mp.mpf(l) for l in lams], mp.mpf(a), n)
    print(f"n={n} a={a} kind={kind} K={out['K']} M={out['M']} D={out['D']} d={out['d']} |Phi|^2={mp.nstr(out['phinorm2'],5)}")
    print(f"  Rhat0={mp.nstr(out['Rhat'][0],8)} max|Rhat_1..M-1|={mp.nstr(low,3)} resid(R(y_j))={mp.nstr(resid,3)}")
    print(f"  identity: c(0)={mp.nstr(lhs,10)} rhs={mp.nstr(rhs,10)}")
    print(f"  Lambda={mp.nstr(out['Lam'],5)} cost={mp.nstr(cost,6)} log(cost)={mp.nstr(mp.log(cost),5)} na={n*a}")
