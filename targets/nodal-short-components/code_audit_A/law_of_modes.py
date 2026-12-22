# Hostile audit A, test 1. The law (6.1) of the modes given a short component in the quadratic approximation:
#   density (a^2-R_2) exp(-a^2/2 - sum R_k) on { sum mu_k R_k <= t a^2 },  a=|a_0|, R_k=|a_k|^2, 2<=k<=n1.
# Checks: (i) mu_k from the length of the exact zero curve (finite differences), mu_1=0;
# (ii) scaling identities (6.3); (iii) <Phi> from (6.2), from the identity of Prop. 6.3, from an independent expansion of the
# Cameron-Martin factor (own formula A+C+B/3), and from finite T; (iv) the leading term -(Ne+No)^2+2No^2 with sharp pinning.
# Usage: python3 law_of_modes.py [sweeps]
import sys, numpy as np
from scipy.special import jv, jvp, jn_zeros, iv
j = jn_zeros(0, 1)[0]
def mu(k):
    L = jvp(k, j)/jv(k, j); return 2*np.pi/j*(k*k+1+2*j*L)*(jv(k, j)/jv(1, j))**2
def exact_length(s, th):   # s: dict k -> complex ratio a_k/a_0 ; zero curve of J_0(r)+sum 2 Re(s_k e^{ik th}) J_k(r)
    r = np.full_like(th, j)
    for _ in range(60):
        F = jv(0, r)+sum(2*np.real(v*np.exp(1j*k*th))*jv(k, r) for k, v in s.items())
        dF = -jv(1, r)+sum(2*np.real(v*np.exp(1j*k*th))*jvp(k, r) for k, v in s.items())
        r = r-F/dF
    x = r*np.exp(1j*th); h = np.fft.fft(x); m = np.fft.fftfreq(len(th), 1/len(th)); dx = np.fft.ifft(1j*m*h)
    return np.mean(np.abs(dx))*2*np.pi
def test_mu():
    th = np.arange(512)*2*np.pi/512
    print(' k   mu_k (formula)    from exact length')
    for k in range(1, 9):
        e = 1e-3/max(jv(k, j)/jv(1, j), 1e-12)
        print(f'{k:2d}   {mu(k):.8e}   {(exact_length({k: e+0j}, th)-2*np.pi*j)/e**2:.8e}')
def gibbs(t, n1, sweeps, rng, chains=400, burn=300):
    ks = np.arange(2, n1+1); m = np.array([mu(k) for k in ks]); nn = len(ks)
    R = np.minimum(rng.exponential(size=(chains, nn)), .3*t/(m*nn)); a = np.full(chains, np.sqrt(2.*3)); out = []
    for s in range(sweeps+burn):
        for i in range(nn):   # R_k | rest: exponential truncated at M (k=2: extra factor a^2-R_2, by rejection)
            M = np.maximum((t*a*a-(R@m-m[i]*R[:, i]))/m[i], 0)
            if ks[i] == 2:
                todo = np.ones(chains, bool)
                while todo.any():
                    q = np.where(todo)[0]; x = -np.log1p(-rng.random(len(q))*(-np.expm1(-M[q])))
                    ok = rng.random(len(q))*a[q]**2 < a[q]**2-x; R[q[ok], 0] = x[ok]; todo[q[ok]] = False
            else: R[:, i] = -np.log1p(-rng.random(chains)*(-np.expm1(-M)))
        # exact radial move: S=a^2/2+sum R is Gamma((2nn+3)/2), independent of the direction
        S = a*a/2+R.sum(1); S2 = rng.gamma((2*nn+3)/2, size=chains); a = a*np.sqrt(S2/S); R = R*(S2/S)[:, None]
        # a | R : density (a^2-R_2)exp(-a^2/2) on a>=amin, Metropolis steps
        amin = np.sqrt(np.maximum(R@m/t, 0))
        for _ in range(3):
            b = a+rng.normal(size=chains)*.7; good = (b >= amin) & (b*b > R[:, 0])
            lr = np.where(good, np.log(np.where(good, b*b-R[:, 0], 1)/(a*a-R[:, 0]))-(b*b-a*a)/2, -np.inf); acc = np.log(rng.random(chains)) < lr
            a = np.where(acc, b, a)
        if s >= burn: out.append((a.copy(), R.copy()))
    A = np.array([o[0] for o in out]); RR = np.array([o[1] for o in out]); return ks, m, A, RR
def report(eta, n1, sweeps, rng):
    ks, m, a, R = gibbs(eta, n1, sweeps, rng); ev = ks % 2 == 0
    De = (1-R[..., ev]).sum(-1); Do = (1-R[..., ~ev]).sum(-1); D = De+Do; a2 = a*a; n = len(ks)
    def ms(x): c = x.mean(0); return c.mean(), c.std(ddof=1)/np.sqrt(len(c))
    p = a2-1-2*De; q = 1+Do
    phi1 = (3*p*p-4*p*q+12*q*q)/8-a2*a2/4-.75*(R**2).sum(-1)
    phi2 = -a2*De+De**2+Do**2+Do+(.5-.75*R**2).sum(-1)+.5
    Do1 = Do+1   # own formula: mode 1 (pinned at 0) is counted among the odd ones
    A = (a2**2-6*a2+3)/24-.5*(a2-1)*De+.5*De**2-.25*(R[..., ev]**2).sum(-1)
    C = .5*Do1**2-.25*(R[..., ~ev]**2).sum(-1); B = -.5*(a2-1)*Do1+De*Do1
    phi3 = 3*(A+C+B/3); second = .5*(a2-1)-De-Do1
    print(f'eta={eta:g}, modes 2..{n1}: 3b/nu: (6.2) {ms(phi1)[0]:.3f}+-{ms(phi1)[1]:.3f} | Prop 6.3 {ms(phi2)[0]:.3f}+-{ms(phi2)[1]:.3f} | own formula {ms(phi3)[0]:.3f}+-{ms(phi3)[1]:.3f} | second order {ms(second)[0]:.3f}+-{ms(second)[1]:.3f}')
    r1 = ms(a2-3-2*D); r2 = ms(a2**2-5*a2-2*a2*D); r3 = ms(a2*D-2*D**2-5*D+2*n)
    print(f'     scaling identities (should be 0): {r1[0]:.3f}+-{r1[1]:.3f}, {r2[0]:.3f}+-{r2[1]:.3f}, {r3[0]:.3f}+-{r3[1]:.3f};   <R_k>, k=2..: '+' '.join(f'{x:.2f}' for x in R.reshape(-1, n).mean(0)[:9]))
    ph = (np.arange(16)+.5)*np.pi/32
    for T in (.3, .5):
        val = np.zeros_like(a)
        for f in ph:
            se, so = T*np.cos(f), T*np.sin(f); s2 = np.where(ev, se, so)
            val += np.cosh(se*a)*np.exp(-se*se/2-so*so)*np.prod(iv(0, 2*s2*np.sqrt(R))*np.exp(-s2**2), -1)/len(ph)
        v = ms((val-1)*8/T**4); print(f'     T={T}: 8(nu(T)/nu(0)-1)/T^4 = {v[0]:.3f}+-{v[1]:.3f}   (tends to 3b/nu as T->0)')
if __name__ == '__main__':
    rng = np.random.default_rng(5); sweeps = int(sys.argv[1]) if len(sys.argv) > 1 else 300
    test_mu()
    for eta, n1 in ((.3, 12), (.1, 12), (.03, 13), (.01, 14), (.003, 14), (1e-5, 16), (1e-8, 18), (1e-12, 20), (1e-20, 26)): report(eta, n1, sweeps, rng)
    print('sharp pinning of 2..K (others free): 3b/nu = -(Ne+No)^2+2No^2-5Ne/2+3No/2+1/2:')
    for K in range(1, 12):
        Ne, No = K//2, (K-1)//2; print(f'  K={K}: {-(Ne+No)**2+2*No**2-2.5*Ne+1.5*No+.5:.1f}', end='')
    print()
