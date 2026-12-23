# Independent check of Lemmas 2.1-2.5 of the paper on random data (exact divided differences, 60 digits).
import mpmath as mp, random
from math import factorial
mp.mp.dps = 60
random.seed(20261222)

def disc(R):
    return mp.mpc(mp.sqrt(random.random())*R)*mp.expjpi(2*random.random())
def centred(k, R):
    v = [disc(R) for _ in range(k)]
    c = sum(v)/k
    return [a-c for a in v]
def prod(it):
    p = mp.mpc(1)
    for a in it: p *= a
    return p
def dd_exp(x, pts):
    """divided difference of z -> exp(xz) at distinct points = int over the simplex of x^N exp(x<t,pts>)"""
    s = mp.mpc(0)
    for i, a in enumerate(pts):
        s += mp.exp(x*a)/prod(a-b for j, b in enumerate(pts) if j != i)
    return s

def remainder(vals, mu):
    """coefficients of the polynomial of degree < n that takes the values vals at mu"""
    n = len(mu)
    A = mp.matrix(n, n)
    for i in range(n):
        for k in range(n): A[i, k] = mu[i]**k
    return list(mp.lu_solve(A, mp.matrix(vals)))

worst = {'formula': mp.mpf(0), 'L2.2': mp.mpf(0), 'L2.3': mp.mpf(0), 'L2.5': mp.mpf(-10)}
K = 48
for trial in range(60):
    n = random.randint(1, 5); N = n+random.randint(0, 5)
    mu = centred(n, 1) if n > 1 else [mp.mpc(0)]
    zz = centred(N, random.choice([0.2, 1, 3])) if N > 1 else [mp.mpc(0)]
    m1 = max(abs(a) for a in mu); m2 = max(abs(a) for a in zz)
    M = max(2*m1, mp.mpf('0.05')); rho = max(2*m2, mp.mpf('0.05'))
    if M*rho > mp.mpf(N+1)/2: continue
    f = mp.sqrt(mp.mpf(N+1)/2/(M*rho))**random.random(); M *= f; rho *= f     # M rho <= (N+1)/2
    circ = [mp.expjpi(2*(mp.mpf(i)+mp.mpf('0.137'))/K) for i in range(K)]
    Q = lambda x: prod(x-a for a in mu); B = lambda z: prod(z-a for a in zz)
    Qp = max(abs(Q(M*e)) for e in circ); Qm = min(abs(Q(M*e)) for e in circ); Bp = max(abs(B(rho*e)) for e in circ)
    c = [disc(1) for _ in range(n)]
    pk = [sum(c[i]*mu[i]**k for i in range(n)) for k in range(n)]
    Phi = mp.mpf(0); LHS = mp.mpf(0)
    for iw in range(0, K, 6):
        w = rho*circ[iw]
        F = remainder([dd_exp(a, zz+[w]) for a in mu], mu)
        # Lemma 2.1: p[z_1..z_N,w] = sum F_k(w) p^(k)(0)
        dd = sum(c[i]*dd_exp(mu[i], zz+[w]) for i in range(n))
        worst['formula'] = max(worst['formula'], abs(dd-sum(F[k]*pk[k] for k in range(n)))/(abs(dd)+mp.mpf(10)**-30))
        LHS = max(LHS, sum(abs(F[k])*factorial(k)/rho**k for k in range(n))*Bp)
        for iz in range(0, K, 3):
            ze = M*circ[iz]
            b = [mp.re(ze*a) for a in [w]+zz]
            val = factorial(N)*mp.re(dd_exp(mp.mpf(1), b))
            Phi = max(Phi, val)
            bound = prod(1/(1-x/(N+1)) for x in b).real
            worst['L2.3'] = max(worst['L2.3'], val/bound)
    S = Qp/Qm*Bp/rho**N*Phi*sum((n-k)*(M*rho)**(N-k)*mp.mpf(factorial(k))/factorial(N) for k in range(n))
    worst['L2.2'] = max(worst['L2.2'], LHS/S)
    s1 = sum(abs(a)**2 for a in mu); s2 = sum(abs(a)**2 for a in zz); u = M*rho/(N+1)
    rhs = 2*s1/M**2+s2/rho**2+u+u**2+M**2*s2/(N+1)**2
    worst['L2.5'] = max(worst['L2.5'], mp.log(Qp/Qm*Bp/rho**N*Phi)-rhs)
print('Lemma 2.1, largest relative error of the formula         :', mp.nstr(worst['formula'], 3))
print('Lemma 2.2, largest (sum |F_k| k! rho^-k B_+)/S, must be <=1:', mp.nstr(worst['L2.2'], 6))
print('Lemma 2.3, largest left side/right side, must be <= 1     :', mp.nstr(worst['L2.3'], 6))
print('Lemma 2.5, largest left side - right side, must be <= 0   :', mp.nstr(worst['L2.5'], 6))

# Lemma 2.4
bad = 0; r = mp.mpf(0)
for beta in (mp.mpf(1)/60, mp.mpf(1)/10, 1/(2*mp.e)):
    for n in list(range(1, 41))+[80, 160]:
        for q in (0, 1, 2, 5, 11, 30):
            s = sum((n-k)*(beta*n)**(n+q-k)*mp.factorial(k)/mp.factorial(n+q) for k in range(n))
            r = max(r, s/(4*mp.e*beta**(q+1)))
print('Lemma 2.4, largest left side/right side, must be <= 1     :', mp.nstr(r, 6))

# constants of Steps 1 and 2, worst cases
L = mp.log
print('Step 1: 480+240+1/15 =', mp.nstr(720+mp.mpf(1)/15, 8), '<= 721;  beta+beta^2 =', mp.nstr(mp.mpf(1)/60+mp.mpf(1)/3600, 6), '<= 0.017;  log(4e/60) =', mp.nstr(L(4*mp.e/60), 7), ';  log 60-1/4 =', mp.nstr(L(60)-mp.mpf(1)/4, 7))
print('        r=1/450, q=0: 721/450-1.69 =', mp.nstr(mp.mpf(721)/450-mp.mpf('1.69'), 5), ';  3.84*190 =', mp.nstr(mp.mpf('3.84')*190, 6), '> 721')
print('Step 2: 64e^4 =', mp.nstr(64*mp.e**4, 8), ';  1/4+1/16+1/3494+1/2-3/2 =', mp.nstr(mp.mpf(1)/4+mp.mpf(1)/16+mp.mpf(1)/3494-1, 6), ';  -0.68*3+3/4 =', mp.nstr(mp.mpf('-0.68')*3+mp.mpf('0.75'), 4))
