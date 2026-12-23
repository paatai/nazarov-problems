# Curated by Paata Ivanisvili
# Independent checks of Theorem 5 (hostile audit A): W(t) = D(t) G D(t)^*, D = diag(exp(i mu_k t)), mu_k = (-1)^k 2 pi R^(k+1).
# Averages over I=[c-l,c+l] are exact (sinc factors).  The half-length l is scanned over the full range, including resonances of one scale.
import numpy as np
from scipy.linalg import eigh, toeplitz
def gram(beta, N):          # Fourier coefficients of |cot(s/2)|^beta from ((1+z)/(1-z))^beta by power series multiplication
    a = np.array([1.]+[0.]*(N-1)); b = a.copy()
    for n in range(1, N): a[n] = a[n-1]*(beta-n+1)/n; b[n] = b[n-1]*(beta+n-1)/n
    f = np.convolve(a, b)[:N]; g = f/2; g[0] = 1; return toeplitz(g)/np.cos(np.pi*beta/2)
def a2max(beta, N, L, npts=6000):
    G = gram(beta, N); Gi = np.linalg.inv(G); R = 2.**L; mu = np.array([(-1)**k*2*np.pi*R**(k+1) for k in range(N)]); best = 0; arg = None
    diff = mu[:, None]-mu[None]
    for l in np.exp(np.linspace(np.log(1e-3/R**(N+1)), np.log(30.), npts)):
        S = np.sinc(diff*l/np.pi); v = np.linalg.eigvals((G*S)@(Gi*S)).real.max()
        if v > best: best, arg = v, l
    for l in arg*np.linspace(.7, 1.4, 4001):
        S = np.sinc(diff*l/np.pi); best = max(best, np.linalg.eigvals((G*S)@(Gi*S)).real.max())
    return best
print("beta  N   L  sampled A2      (1+rho)/(1-rho)   Q=1/(1-rho^2)   ||H|| lower bound (test vectors)   N^beta/pi")
for beta in (0.05, 0.2, 0.5, 0.8):
    rho = np.sin(np.pi*beta/2)
    for N, L in ((2, 6), (2, 14), (4, 6), (4, 14), (8, 10)):
        G = gram(beta, N); o = np.ones(N); a = (-1.)**np.arange(N)
        print(f"{beta:4.2f} {N:2d} {L:3d}  {a2max(beta, N, L):10.5f}   {(1+rho)/(1-rho):12.5f}   {1/(1-rho**2):12.5f}   {np.sqrt((o@G@o)/(a@G@a)):10.4f}   {N**beta/np.pi:10.4f}", flush=True)
print("smallest bound for the A_2 constant that Theorem 5 allows, and the exponent it gives (epsilon -> 0): Q0 -> beta = (2/pi) arcsin((Q0-1)/(Q0+1))")
for Q0 in (1.01, 1.1, 2, 10, 100): print(f"  Q0={Q0}: beta={2/np.pi*np.arcsin((Q0-1)/(Q0+1)):.4f}")
print("direct Hilbert transform test on a fine periodic grid (n=3): f = sum (-1)^k e^{i mu_k t} phi e_k")
beta, N, L = .5, 3, 3; G = gram(beta, N); R = 2**L; mu = np.array([(-1)**k*2*np.pi*R**(k+1) for k in range(N)])
M = 2**15; T = 16.; t = (np.arange(M)-M/2)*T/M; phi = np.sinc(t/(2*np.pi))**2*np.exp(-0*t)      # Fourier support in [-1,1]
phi = phi*(np.cos(np.pi*t/T)**2); f = np.array([(-1)**k*np.exp(1j*mu[k]*t)*phi for k in range(N)])
F = np.fft.fft(f, axis=1); xi = np.fft.fftfreq(M); Hf = np.fft.ifft(-1j*np.sign(xi)*F, axis=1)
Dt = np.exp(1j*np.outer(mu, t)); nrm = lambda h: np.sqrt(np.einsum('kt,kl,lt->', np.conj(Dt.conj()*h), G, Dt.conj()*h).real)
o = np.ones(N); a = (-1.)**np.arange(N); print("  ratio ||Hf||/||f|| =", nrm(Hf)/nrm(f), " predicted", np.sqrt((o@G@o)/(a@G@a)))
