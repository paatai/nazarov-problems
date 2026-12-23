"""Random plane wave: constants in the mode estimates and in the estimate for the second chaos at the nodal level.
(i) T=(J_{k-l}(D))_{|k|,|l|<=K}: sup_D of tau D/K, kappa^2 D/K^2, and of max|T|^2 D for D>=16K (tau = maximal square sum of a row, kappa = norm).
(ii) s(eta)=sum_{|k|<=K} sigma_k cos(k eta), sigma_{-k}=sigma_k, s(0)=0; V = (1/2) int |FT of 1_{B_R}|^2(2 sin(eta/2)) s(eta)^2 d eta/(2 pi).
Claim V <= C R K^3 (1/2) sum sigma_k^2 : the largest quotient over all sigma is an eigenvalue of a K x K matrix (basis cos(k eta)-1, k=1..K)."""
import numpy as np
from scipy.special import j1, jv
from scipy.linalg import eigh
for K in (1, 2, 5, 10, 20):
    k = np.arange(-K, K+1); r = [0, 0, 0]
    for D in np.concatenate([np.linspace(.2, 40*K, 1500), np.geomspace(40*K, 40*K*K+100, 300)]):
        T = jv(k[:, None]-k[None, :], D); tau = (T**2).sum(0).max(); kap = np.linalg.norm(T, 2)
        r[0] = max(r[0], tau*D/K); r[1] = max(r[1], kap**2*D/K**2); r[2] = max(r[2], (T**2).max()*D if D >= 16*K else 0)
    print("K=%3d  sup tau D/K=%.2f  sup kappa^2 D/K^2=%.2f  sup_{D>=16K} max|J|^2 D=%.3f" % (K, *r))
for K in (2, 5, 10, 20):
    for R in (30, 300, 3000):
        e = (np.arange(120000)+.5)*np.pi/120000; z = 2*np.sin(e/2); h2 = (2*np.pi*R*j1(R*z)/z)**2
        q = np.arange(1, K+1); B = np.cos(np.outer(q, e))-1                       # sigma_k=sigma_{-k}=c_k (k>=1), sigma_0=-2 sum c_k
        A = 4*(B*h2)@B.T*(np.pi/120000)/(2*np.pi)                                  # (1/2)*2*int_0^pi, s=2 sum c_k(cos(k eta)-1)
        N = 0.5*(2*np.eye(K)+4*np.ones((K, K)))                                     # (1/2) sum sigma_k^2
        print("K=%3d R=%5d  largest V/(R K^3 (1/2)sum sigma^2) = %.4f" % (K, R, eigh(A, N, eigvals_only=True)[-1]/(R*K**3)))
