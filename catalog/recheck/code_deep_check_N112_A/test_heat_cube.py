# Curated by Paata Ivanisvili
# Deep check N112 (reader A): Monte Carlo test (floating point) on the cube of the normalizations in Sections 15, 16, 22, 24 (balanced position, tr C_K = n):
#  a, H_f <= a, b, E_mu t = E_mu t^3 = 1/b, W_4 formula, Var Q bound, heat dissipation inequality 2H_f >= (1+(k-2)/n)^2 M_k^2 int dx/(D(x)-x M_k^2/n), k=4,
#  slices A_2, and ||T_4||^2 <= 28.223 n ((n+1)(n+2)/((n+3)(n+4)))^2.   Usage: python3 test_heat_cube.py
import numpy as np
from scipy.special import gammaln
rng = np.random.default_rng(0)
for n in (30, 100, 250):
    N = 60000 if n < 200 else 25000; lk = lambda k: k/2*np.log(np.pi)-gammaln(k/2+1)
    s = np.sqrt(3/(n+2)); y = rng.uniform(-s, s, (N, n))          # cube with C_K = Id (it is balanced by symmetry)
    logA = n*np.log(2*s)-lk(n); a = -logA; r = np.linalg.norm(y, axis=1); th = y/r[:, None]; t = s/np.abs(th).max(1)   # radial function in direction theta
    wt = 1/r; wt /= wt.sum()                                       # law mu: weight |y|^-1
    E = lambda f: (wt*f).sum(); m = n-1
    b_ = (n-1)/n*np.mean(1/r)                                      # I/A = E|y|^{-1} (n-1)/n
    logI = np.log(b_)+logA; Hf = E(m*np.log(t)-logI); X = np.sqrt(n)*th
    print('n=%d  a=%.4f  H_f=%.4f<=a  b=%.5f  E t*b=%.4f  E t^3*b=%.4f  a-H_f-(log b - m E log t)=%.1e (text prints n log b)' % (n, a, Hf, b_, E(t)*b_, E(t**3)*b_, a-Hf-(np.log(b_)-m*E(np.log(t)))))
    Q = (n+2)*r**2/n; print('   Var Q=%.5f <= (4+8d)/n=%.5f' % (Q.var(), 4/n))
    al = E((X**4).sum(1))/n; be = (n-al)/(n-1); S2 = n*(n-1)/(n+2); c4 = al-3*be; T4 = c4**2*S2; M = np.sqrt(T4); c = 1/np.sqrt(S2)*np.sign(c4)
    print('   ||T_4||^2=%.3f  per n: %.4f  bound %.3f' % (T4, T4/n, 28.223*((n+1)*(n+2)/((n+3)*(n+4)))**2))
    nx = n; t3 = E(((c*(X**3-3*nx*X/(n+2)))**2).sum(1)); 
    d = X**2; tr2 = c**2*((d**2).sum(1)-2*(n*d.sum(1)+2*(d*X**2).sum(1))/(n+2)+(n*n*n+4*n*n+4*n*n)/(n+2)**2); t2 = E(tr2); T = [1., 1., t2, t3]
    # check M = E P[X^4]
    p4 = c*((X**4).sum(1)-3*n*n/(n+2)); print('   M_4=%.4f  E P[X^4]=%.4f   slices A_2=%.3f A_3=%.3f' % (M, E(p4), t2, t3))
    k, h = 4, 3; mu = [i+2*i*(i-1)/n for i in range(h+1)]
    # solve dt_i/dtau = i^2 t_{i-1} - mu_i t_i numerically in x=e^{-tau}: t_h(x)
    xs = (np.arange(20000)+.5)/20000; tau = -np.log(xs); from math import prod
    def C(i, x): return prod(j*j for j in range(i+1, h+1))*sum(x**mu[j]/prod(mu[l]-mu[j] for l in range(i, h+1) if l != j) for j in range(i, h+1))*x**(-h-k*(k-2)/n)
    D = sum(T[i]*C(i, xs) for i in range(h+1)); integral = np.mean(1/(D-xs*M*M/n)); rhs = (1+(k-2)/n)**2*M*M*integral
    print('   heat: 2H_f=%.4f >= %.4f   ratio %.3f' % (2*Hf, rhs, rhs/(2*Hf)))
    # W_4/a two ways
    r4 = 3/((n-1)*(n+1)); l4 = 4*(n+2); d4 = n*(n+2)*(n+4)*(n+6); W4 = l4**2*r4**2*d4/(n**4*24)*T4
    # direct: ||Pi_4 f||^2 through the zonal kernel: E_{mu x mu} dim_4 P_4(theta.theta')
    pm = rng.permutation(N); i, j = pm[:9000], pm[9000:18000]; u = th[i] @ th[j].T; dim4 = np.exp(gammaln(n+4)-gammaln(5)-gammaln(n))-np.exp(gammaln(n+2)-gammaln(3)-gammaln(n))
    P4 = ((n+2)*(n+4)*u**4-6*(n+2)*u**2+3)/((n*n-1)); w1, w2 = wt[i]/wt[i].sum(), wt[j]/wt[j].sum(); V4 = dim4*(w1 @ P4 @ w2)
    print('   W_4=%.5f from the tensor formula, %.5f from the zonal kernel (Monte Carlo)' % (W4, l4**2*r4**2*V4))
