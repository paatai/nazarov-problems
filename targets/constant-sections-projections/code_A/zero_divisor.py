# Curated by Paata Ivanisvili
# Theorem 2 (d = 3): a zero divisor of the bilinear form B.
# a = odd polynomial of degree 9, A = a' = beta_*(y^2/w0), delta_*(w) = w (w-1)^2 (w-4/5).
# b(y) = sign(y) psi(y^2), psi = 0 for w <= w0.  B(a,b)=0 is equivalent to beta psi' = D^{1/2}( (mean beta) I^{1/2} psi' ) on (w0,1], and, as mean beta
# is a polynomial, the Leibniz rule for D^{1/2} gives the exact equation
#    delta psi' = (1/2)(mean beta)' psi + sum_{k>=2} binom(1/2,k) (mean beta)^{(k)} I^{k-1} psi .
# It is integrated from a point close to w0 with the leading asymptotics psi ~ exp(-kappa/(w-w0)); then the covariance
#    Cov( A(rho cos t), b'(rho cos t) ),  t uniform,
# (which is B(a,b)(u)/(2 pi <u,e>^2), rho^2 = 1-<u,e>^2) is computed by an independent quadrature.
import numpy as np
from math import comb
from numpy.polynomial import polynomial as Po
from scipy.integrate import solve_ivp
c = lambda j: comb(2*j, j)/4**j
w0 = 0.49
d1 = np.array([0, -0.8, 2.6, -2.8, 1.0])                 # delta_*
d = np.array([d1[j]/w0**j for j in range(5)])
beta = np.zeros(5); bbar = np.zeros(5)
for j in range(1, 5): beta[j] = d[j]/(1-c(j)); bbar[j] = beta[j]*c(j)
bh = [1.0]
for k in range(1, 6): bh.append(bh[-1]*(0.5-(k-1))/k)
ders = [bbar]
for k in range(1, 5): ders.append(Po.polyder(ders[-1]))
n = 3
E = np.array([0, -0.8/w0, 1/w0**2])/w0**2                # delta = (w-w0)^2 * E(w)
kap = 0.5*Po.polyval(w0, ders[1])/Po.polyval(w0, E)
def rhs(w, Y):
    s = 0.5*Po.polyval(w, ders[1])*Y[0]
    for k in range(2, 5): s += bh[k]*Po.polyval(w, ders[k])*Y[k-1]
    return np.array([s/((w-w0)**2*Po.polyval(w, E)), Y[0], Y[1], Y[2]])
st = w0+kap/25
Y0 = np.array([1.0, 0, 0, 0])
for i in range(1, 4): Y0[i] = Y0[i-1]*(st-w0)**2/kap
sol = solve_ivp(rhs, [st, 1.0], Y0, rtol=1e-12, atol=1e-30, method='DOP853', dense_output=True)
print("sigma/(2 w0) = %.6e, kappa = %.6e, psi(1)/psi(start) = %.3e" % (0.5*Po.polyval(w0, ders[1]), kap, sol.sol(1.0)[0]))
Bp = lambda y: 2*y*rhs(y*y, sol.sol(y*y))[0] if y*y > st else 0.0          # b'(y), y > 0
A = lambda y: Po.polyval(y*y, beta)
nrm = max(abs(Bp(y)) for y in np.linspace(0, 1, 400))
t, wt = np.polynomial.legendre.leggauss(500)
for rho in (0.72, 0.75, 0.8, 0.85, 0.9, 0.95, 1.0):
    al0 = np.arccos(np.sqrt(st)/rho); al = (t+1)/2*al0; w = wt*al0/2*2/np.pi
    m = Po.polyval(rho*rho, bbar); v = np.array([(A(rho*np.cos(x))-m)*Bp(rho*np.cos(x)) for x in al])/nrm
    print("rho = %.2f   covariance %+.2e    integral of the absolute value %.2e" % (rho, w@v, w@abs(v)))
