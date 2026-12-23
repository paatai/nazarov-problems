# Curated by Paata Ivanisvili
# Blind reconstruction A2, test 1 (circle): locality of H, the quartic symbol, the sextic form on critical waves, two-sided bound.
# H(alpha) = int W log|a|^2 dtheta/2pi is computed from local terms h(alpha_n,...,alpha_{n+M}) (Taylor coefficients of
# log(1+conj(alpha_n) z f_{n+1})). For an N-periodic sequence H(2L periods)-H(L periods) = L*N*(mean energy) exactly. Evidence only.
import numpy as np, itertools
from check_circle_lib import H
rng = np.random.default_rng(1)

def weight(th, m):
    """Fourier coefficients W_j, j = -M..M, of prod (1-cos(theta-theta_k))^m_k ; index j+M"""
    c = np.array([1.0+0j])
    for t, k in zip(th, m):
        for _ in range(k): c = np.convolve(c, [-.5*np.exp(1j*t), 1, -.5*np.exp(-1j*t)])   # coefficients of e^{-i theta}, 1, e^{i theta}
    return c
def Wval(c, x): M = len(c)//2; return sum(c[j+M]*np.exp(1j*j*x) for j in range(-M, M+1)).real

def H_direct(al, c, n=4096):
    z = np.exp(2j*np.pi*np.arange(n)/n); f = np.zeros(n, complex); s = np.zeros(n)
    for x in al[::-1]: d = 1+np.conj(x)*z*f; s += 2*np.log(abs(d))-np.log(1-abs(x)**2); f = (x+z*f)/d
    return np.mean(Wval(c, 2*np.pi*np.arange(n)/n)*s)

print('Curated by Paata Ivanisvili')
c = weight([.3, 1.7, 4.0], [2, 1, 2]); al = .3*(rng.normal(size=12)+1j*rng.normal(size=12))/2
print('locality: H from local terms %.10f, from the integral over the circle %.10f' % (H(al, c), H_direct(al, c)))

def mean_energy(al, c, L=2): n = len(al); a1 = np.tile(al, L); return (H(np.tile(al, 2*L), c)-H(a1, c))/(L*n)
def taylor(fun, deg=8, tmax=.12):
    """coefficients of t^2, t^4, ... of an even function"""
    t = tmax*np.cos(np.pi*(np.arange(deg)+.5)/(2*deg)); A = np.array([[x**(2*k) for k in range(1, deg+1)] for x in t]); return np.linalg.solve(A, [fun(x) for x in t])
def kap(c, a, b, cc, d):
    W = [Wval(c, x) for x in (a, b, cc, d)]; ct = lambda x: 1/np.tan(x/2)
    return (W[0]*(1+ct(a-cc)*ct(a-d))+W[1]*(1+ct(b-cc)*ct(b-d))+W[2]*(1+ct(cc-a)*ct(cc-b))+W[3]*(1+ct(d-a)*ct(d-b)))/8
def kapreg(c, j, N, e=1e-3):
    """symbol at grid frequencies j=(a,b,c,d), by averaging over a small circle of complex-free perturbations (coincidences are removable)"""
    v = []
    for s in range(6):
        x = e*np.array([np.cos(s+.3), np.sin(1.7*s+1)*.9, np.cos(2.3*s+2)*.8]); x = np.append(x, x[0]+x[1]-x[2])
        v.append((kap(c, *(2*np.pi*np.array(j)/N+x))+kap(c, *(2*np.pi*np.array(j)/N-x)))/2)
    return np.mean(v)

N = 7; c = weight([2*np.pi/7, 1.1, 2*np.pi*3/7], [2, 1, 1]); worst = 0
for _ in range(3):
    ze = (rng.normal(size=N)+1j*rng.normal(size=N))/3; al = np.array([sum(ze[k]*np.exp(-2j*np.pi*k*n/N) for k in range(N)) for n in range(N)])
    T = taylor(lambda t: mean_energy(t*al, c)); q2 = sum(Wval(c, 2*np.pi*k/N)*abs(ze[k])**2 for k in range(N)); q4 = 0
    for a, b, cc in itertools.product(range(N), repeat=3): d = (a+b-cc) % N; q4 += (kapreg(c, (a, b, cc, d), N)*np.conj(ze[a]*ze[b])*ze[cc]*ze[d]).real
    worst = max(worst, abs(T[0]-q2)/abs(q2), abs(T[1]-q4)/abs(q4)); print('mean energy: t^2 %.6f (formula %.6f), t^4 %.6f (formula with the symbol kappa_4 %.6f)' % (T[0], q2, T[1], q4))

print('sextic form on waves at critical points of multiplicity 2; prediction K6 = sum 2 w_k |z_k|^6 + sum_tau |N_tau|^2/W(tau)')
for N, crit, one in ((12, (0, 1, 4), ()), (12, (0, 3), (6,)), (9, (0, 2, 3), ()), (12, (1, 2, 3), (4,)), (10, (0, 1, 2, 5), ())):
    c = weight([2*np.pi*k/N for k in crit+one], [2]*len(crit)+[1]*len(one)); th = lambda k: 2*np.pi*k/N
    for _ in range(2):
        ze = {k: (rng.normal()+1j*rng.normal())/2 for k in crit}; q = sum(abs(z) for z in ze.values()); ze = {k: z/q for k, z in ze.items()}; al = sum(z*np.exp(-1j*th(k)*np.arange(N)) for k, z in ze.items())
        T = taylor(lambda t: mean_energy(t*al, c), deg=9, tmax=.2); Nt = {}
        for a, cc, d in itertools.product(crit, repeat=3):
            tau = (cc+d-a) % N
            if tau not in crit+one: Nt[tau] = Nt.get(tau, 0)+2*kapreg(c, (tau, a, cc, d), N)*np.conj(ze[a])*ze[cc]*ze[d]
        e = 1e-2; w = {k: (Wval(c, th(k)+e)+Wval(c, th(k)-e))/2/e**4 for k in crit}
        own = sum(2*w[k]*abs(ze[k])**6 for k in crit); non = sum(abs(v)**2/Wval(c, th(t)) for t, v in Nt.items())
        print('N = %2d, critical %s, simple %s: t^2 %.1e, t^4 %.1e, t^6 %.6f, prediction %.6f (own %.5f, non-critical targets %.5f)' % (N, crit, one, abs(T[0]), abs(T[1]), T[2], own+non, own, non))

# two-sided bound: slowly modulated critical waves plus an l^2 part; E = sum |D^m b|^2+|b|_{2m+2}^{2m+2} + |v|^2
th = [0, 2*np.pi/12, 2*np.pi*4/12, 2*np.pi*7/12]; m = [2, 2, 2, 1]; c = weight(th, m); R = []
for _ in range(60):
    n = np.arange(400); E = 0; al = np.zeros(400, complex)
    for t, k in zip(th, m):
        L = rng.choice([15, 40, 100]); bump = np.exp(-((n-200-60*rng.normal())/L)**2); b = .25*rng.random()*bump*np.exp(1j*(rng.normal()*n/L/2-t*n)); al += b; x = b.copy()
        for _k in range(k): x = np.append(x, 0); x = x[1:]-np.exp(-1j*t)*x[:-1]
        E += np.sum(abs(x)**2)+np.sum(abs(b)**(2*k+2))
    v = .02*rng.random()*(rng.normal(size=400)+1j*rng.normal(size=400))*np.exp(-((n-200)/80)**2); al += v; E += np.sum(abs(v)**2); R.append(H(al, c)/E)
print('H/E for 60 random sums of modulated critical waves and an l^2 part (weight with 3 double and 1 simple critical point): min %.4f, max %.3f' % (min(R), max(R)))
