# Curated by Paata Ivanisvili
# Sanity checks (floating point, evidence only) for constructor_A.md, target strong-ap0-infinite (N002).
import numpy as np
from scipy.linalg import toeplitz, eigh

def g(beta, N):
    """Fourier coefficients of w(s)=|cot(s/2)|^beta, normalised by hat w(0)=1/cos(pi beta/2).
    With F(z)=((1+z)/(1-z))^beta = sum f_n z^n one has w = Re F / cos(pi beta/2), so g_0=1, g_n=f_n/2."""
    f = np.zeros(max(N, 2)); f[0] = 1; f[1] = 2*beta      # (1-z^2)F' = 2 beta F
    for n in range(1, len(f)-1):
        f[n+1] = (2*beta*f[n]+(n-1)*f[n-1])/(n+1)
    c = f/2; c[0] = 1
    return c[:N]

def haar_check(beta, N):
    """build W = D G D on the 2^N dyadic cells and compute everything from the definition"""
    G = toeplitz(g(beta, N)); Gi = np.linalg.inv(G); M = 2**N
    r = np.array([[1 if (t >> (N-1-k)) & 1 else -1 for k in range(N)] for t in range(M)], float)
    W = r[:, :, None]*G[None]*r[:, None, :]; Wi = r[:, :, None]*Gi[None]*r[:, None, :]
    A2 = 0; strong = 0; blocks = []; H = []
    rng = np.random.default_rng(1)
    for m in range(N+1):
        L = 2**(N-m)
        for i in range(2**m):
            sl = slice(i*L, (i+1)*L)
            A = W[sl].mean(0); B = Wi[sl].mean(0)
            A2 = max(A2, np.max(np.real(np.linalg.eigvals(A@B))))
            Ys = rng.normal(size=(20, N))
            for y in Ys:      # strong (A_{2,0}) constant, random y
                lhs = np.exp(0.5*np.mean(np.log(np.einsum('i,tij,j->t', y, Wi[sl], y))))
                strong = max(strong, lhs/np.sqrt(y@np.linalg.solve(A, y)))
            if m < N:
                h = np.zeros(M); h[i*L:i*L+L//2] = -1; h[i*L+L//2:(i+1)*L] = 1
                H.append(h*np.sqrt(2.0**m)); blocks.append(A)
    H = np.array(H); n = len(H)
    # M_W and D_W on the Haar space, measure 1/M per cell
    MW = np.einsum('at,bt,tij->aibj', H, H, W, optimize=True).reshape(n*N, n*N)/M
    DW = np.zeros_like(MW)
    for a in range(n):
        DW[a*N:(a+1)*N, a*N:(a+1)*N] = blocks[a]
    K = eigh(MW, DW, eigvals_only=True, subset_by_index=[n*N-1, n*N-1])[0]
    return A2, strong, K

print("dyadic weight W=DGD from the definition")
for beta in (0.25, 0.5, 0.75):
    for N in (2, 4, 6):
        A2, st, K = haar_check(beta, N)
        Q = 1/np.cos(np.pi*beta/2)**2
        lam = np.linalg.eigvalsh(toeplitz(g(beta, N)))[-1]
        print(f" beta={beta} N={N}: A2={A2:.4f} <= {Q:.4f}; strong const >= {st:.4f} <= {np.sqrt(Q):.4f}; "
              f"K_N(W)={K:.4f}, ||G||={lam:.4f}, lower (2/pi^2)N^beta={2/np.pi**2*N**beta:.4f}, upper C_Q N^beta={2*np.e*2**beta*(1+np.sqrt(1-1/Q))/(1-np.sqrt(1-1/Q))*N**beta:.2f}")

print("Gram matrix level: A2, K_N = ||G||/g_0, alternating multiplier")
for beta in (0.1, 0.25, 0.5, 0.75, 0.9):
    for N in (16, 64, 256):
        G = toeplitz(g(beta, N)); Gi = np.linalg.inv(G); q = np.max(np.diag(G)*np.diag(Gi))
        for m in range(1, N):
            L = np.linalg.cholesky(G[:m, :m]); q = max(q, np.linalg.eigvalsh(L.T@Gi[:m, :m]@L)[-1])
        e = np.ones(N); a = (-1.0)**np.arange(N); S = np.diag(a)
        full = np.sqrt(eigh(S@G@S, G, eigvals_only=True)[-1])
        print(f" beta={beta} N={N}: A2={q:.4f} <= Q={1/np.cos(np.pi*beta/2)**2:.4f}; ||G||={np.linalg.eigvalsh(G)[-1]:.3f}; "
              f"alternating multiplier norm={full:.3f}, test vector {np.sqrt((e@G@e)/(a@G@a)):.3f}, N^beta/pi={N**beta/np.pi:.3f}")

print("all intervals, lacunary characters")
def lac(beta, N, R, trials=4000):
    G = toeplitz(g(beta, N)); Gi = np.linalg.inv(G); rng = np.random.default_rng(2)
    eta = rng.choice([-1, 1], N); mu = eta*np.array([2*np.pi*R**(k+1) for k in range(N)], float); best = 0
    for _ in range(trials):
        ell = np.exp(rng.uniform(np.log(1e-2/R**(N+1)), np.log(10)))
        X = (mu[:, None]-mu[None])*ell; S = np.sinc(X/np.pi)
        best = max(best, np.max(np.real(np.linalg.eigvals((G*S)@(Gi*S)))))
    return best
for beta in (0.25, 0.5, 0.75):
    s = np.sin(np.pi*beta/2)
    for N in (4, 8):
        print(f" beta={beta} N={N}: sampled A2(R)={lac(beta, N, 2.0**12):.4f}, bound (1+rho)/(1-rho)={(1+s)/(1-s):.4f}")

print("two-dimensional example W_delta")
t = np.linspace(0, np.pi, 200001)[1:-1]
for d in (1e-1, 1e-2, 1e-3):
    lhs = np.exp(np.mean(0.5*np.log(np.cos(t)**2/d**2+np.sin(t)**2))); rhs = np.sqrt(2/(1+d*d))
    worst = 0; rng = np.random.default_rng(3)
    for _ in range(3000):
        a = rng.uniform(0, np.pi); L = np.exp(rng.uniform(np.log(1e-4), np.log(20)))
        if rng.random() < .5: a = rng.uniform(-1, 1)*L
        u = np.linspace(a, a+L, 20001); w = np.sin(u)**2+d*d*np.cos(u)**2
        worst = max(worst, np.mean(w)/np.exp(np.mean(np.log(w))))
    print(f" delta={d}: strong constant on [0,pi] >= {lhs/rhs:.2f}; sampled scalar A_infinity constant {worst:.3f}")

print("W(t) = I + r(t) r(t)^T : uniform scalar A_infinity without strong (A_{2,0})")
def rank_one(N, trials=400):
    M = 2**N; r = np.array([[1 if (t >> (N-1-k)) & 1 else -1 for k in range(N)] for t in range(M)], float)
    rng = np.random.default_rng(4); worst = 0; strong = 0
    for q in range(trials):
        kind = q % 4
        x = rng.normal(size=N) if kind == 0 else rng.normal(size=N)*np.exp(rng.normal(size=N)*3) if kind == 1 else \
            np.ones(N) if kind == 2 else rng.choice([-1, 1], N)*rng.random(N)**4
        w = (r@x)**2+x@x; lw = np.log(w)
        for m in range(N+1):
            A = w.reshape(2**m, -1).mean(1); L = np.exp(lw.reshape(2**m, -1).mean(1)); worst = max(worst, (A/L).max())
    for m in range(1, N):
        rr = r[0, :m]; y = np.zeros(N); y[:m] = rr/np.sqrt(m)
        cell = r[:2**(N-m)]
        rs = np.sqrt(1-(cell@y)**2/(N+1)); strong = max(strong, np.exp(np.mean(np.log(rs)))*np.sqrt(1+m))
    return worst, strong
for N in (4, 8, 12):
    w, s = rank_one(N); print(f" N={N}: sampled scalar constant {w:.3f}; strong constant >= {s:.3f}; K_N(W) >= {(N+1)/2}")
