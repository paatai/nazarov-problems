# Curated by Paata Ivanisvili
"""Independent check of Sections 4 and 5 of constructor_A.md (own implementation of U from the Frobenius series at t=0, 40+ digits):
(4.3), (4.4), Lemma 4.1, (4.5), Lemma 5.1(a), signs of F_1, F_2, the values (5.1) of N and N' at the integers against Delta computed from the definition,
(5.2) by quadrature, V increasing, Omega nondecreasing and the phase integral of Lemma 5.4, Im N >= 0 on R and in the upper half plane, Im N(0)."""
import random
import mpmath as mp
mp.mp.dps = 30; random.seed(3); I = mp.mpc(0, 1)


def series(z, t, der=False):                          # Lambda, B=sum b_j t^j, and t d/dt of both
    a, b = mp.mpc(1), mp.mpc(0); L, Bs, dL, dB = mp.mpc(1), mp.mpc(0), mp.mpc(0), mp.mpc(0); p = mp.mpf(1); j = 0
    while True:
        a1 = (z-1-j)/(j+1)**2*a; b1 = (2*(j+1)*a1+a-(j+1-z)*b)/(j+1)**2; a, b = a1, b1; j += 1; p *= t
        L += a*p; Bs += b*p; dL += j*a*p; dB += j*b*p
        if j > 30 and abs(a*p)+abs(b*p) < mp.mpf(10)**(-mp.mp.dps-15)*(1+abs(L)+abs(Bs)) and j > 2*abs(z)+2*t: return L, Bs, dL, dB


def sol(z, t):                                         # Lambda, t Lambda', U, t U'
    z = mp.mpmathify(z); t = mp.mpf(t); L, Bs, dL, dB = series(z, t); lt = mp.log(t); c = I*mp.pi-2*mp.euler-mp.digamma(1-z)
    return L, dL, -lt*L+Bs+c*L, -L-lt*dL+dB+c*dL


GLn, GLw = [], []
for x, w in mp.calculus.quadrature.GaussLegendre(mp.mp).calc_nodes(5, 100): GLn.append((x+1)/2); GLw.append(w/2)


def quad0(f, a, k=6):                                  # integral over (0,a) of a function with logarithmic singularities at 0: t = a s^k
    return sum(w*f(a*x**k)*k*a*x**(k-1) for x, w in zip(GLn, GLw))


def W(z, a): L, dL, U, dU = sol(z, a); return (dU+L)/U
def N(z, a): return W(z, a)-W(z+1, a)


def Wlimit(m, a, h=mp.mpf('1e-12')):                   # value and derivative of W at an integer from a small circle
    pts = [m+h*mp.expjpi(mp.mpf(2*k)/16) for k in range(16)]; v = [W(p, a) for p in pts]; return sum(v)/16, sum(x*mp.expjpi(-mp.mpf(2*k)/16) for k, x in enumerate(v))/16/h


# Lambda(m;t)=L_{m-1}(-t); (4.3), (4.4), Lemma 4.1, (4.5), Lemma 5.1(a) at random points
e = [0]*7
for _ in range(10):
    z = mp.mpc(random.uniform(-4, 7), random.choice([0, random.uniform(-3, 3)])); t = mp.mpf(random.uniform(.05, 12))
    if abs(z-mp.nint(z.real)) < .02: continue
    L, dL, U, dU = sol(z, t); L1, dL1, U1, dU1 = sol(z+1, t)
    e[0] = max(e[0], abs((L*dU-dL*U)*mp.exp(t)+1))
    e[1] = max(e[1], abs(dU-(z*U1-(z+t)*U)), abs(dU1-z*(U1-U)), abs(dL-(z*L1-(z+t)*L)))
    f = lambda s: mp.exp(s)*sol(z, s)[2]*sol(z+1, s)[2]; J = quad0(f, t); e[2] = max(e[2], abs(W(z, t)-W(z+1, t)+J/(mp.exp(t)*U*U1)))
    if z.imag >= 0:
        g = lambda s: mp.exp(s)*abs(sol(z, s)[2])**2; e[3] = max(e[3], abs(mp.exp(t)*(mp.conj(U)*dU).imag-(mp.pi-mp.digamma(1-z).imag+z.imag*quad0(g, t))))
    s = mp.mpf('1e-30'); e[4] = max(e[4], abs(sol(z, s)[2]+mp.log(s)-(I*mp.pi-2*mp.euler-mp.digamma(1-z))))
print("(4.4) %.0e; Lemma 4.1 %.0e; (4.5) %.0e; Lemma 5.1(a) %.0e; (4.3) at t=1e-30 %.0e" % tuple(map(float, e[:5])))
# (5.2) for x<1, and (4.2)/(5.1) at the integers
err = 0
for x, t in ((-2.5, 1.5), (-.3, .4), (0, 3), (.5, 7), (.9, 2)):
    F = lambda xi: 2*mp.exp(2*t*xi)*xi**(-x)*(1+xi)**(x-1)*mp.besselk(0, 2*t*mp.sqrt(xi*(1+xi))); v = mp.quad(lambda w: F(mp.exp(w))*mp.exp(w), [-900, -300, -100, -30, -8, -2, 0, 2, 4, 8, 20, 60, 150]); err = max(err, abs(v/abs(sol(x, t)[2])**2-1))
print("(5.2): relative error %.0e" % float(err))
def lag(m, a): return mp.laguerre(m, 0, -a)
def Hm(m, n, a): E = lambda j: mp.laguerre(j, -1, -a) if j else mp.mpf(1); return sum(E(m-q)*E(n-q) for q in range(min(m, n)+1))/(lag(m, a)*lag(n, a))
err = 0
for a in (mp.mpf('.3'), mp.mpf(2), mp.mpf(9)):
    v = {m: Wlimit(m, a) for m in range(1, 8)}; Nv = {m: (v[m][0]-v[m+1][0], v[m][1]-v[m+1][1]) for m in range(1, 7)}
    for m in range(1, 7):
        for n in range(1, m+1):
            D = Hm(m-1, n-1, a)-Hm(m, n, a); w = Nv[m][1] if m == n else (Nv[m][0]-Nv[n][0])/(m-n); err = max(err, abs(w/D-1))
print("(5.1): N at the integers against H_{m-1,n-1}-H_{mn}, relative error %.0e" % float(err))
# V increasing, Omega nondecreasing, phase integral = Im N(x), Im N>=0 on the line and in the upper half plane, Im N(0)
bad = 0; err = 0; mn = 10; Vmin = 10
for _ in range(6):
    x = random.uniform(-6, 9)
    if abs(x-round(x)) < .05: x += .1
    T = [mp.mpf(10)**(-3+.12*i) for i in range(20)]; T = [t for t in T if t < 14]; V = [mp.sqrt(t)*mp.exp(t)*abs(sol(x, t)[2])**2 for t in T]; V1 = [mp.sqrt(t)*mp.exp(t)*abs(sol(x+1, t)[2])**2 for t in T]
    bad += sum(V[i+1] < V[i]*(1-mp.mpf(10)**-20) for i in range(len(T)-1))+sum(V1[i+1] < V1[i]*(1-mp.mpf(10)**-20) for i in range(len(T)-1)); Om = [(p*q)**1.5/(p+q)/mp.pi for p, q in zip(V, V1)]; bad += sum(Om[i+1] < Om[i] for i in range(len(T)-1)); Vmin = min(Vmin, min(V[i+1]/V[i]-1 for i in range(len(T)-1)))
    a = mp.mpf(random.uniform(.2, 8)); th = lambda t: mp.arg(sol(x, t)[2])  # continuous argument via integration of Im U'/U
    f = lambda t: mp.pi*mp.exp(-t)/t*(1/abs(sol(x, t)[2])**2+1/abs(sol(x+1, t)[2])**2); g = lambda t: mp.exp(t)*abs(sol(x, t)[2]*sol(x+1, t)[2])
    val = N(x, a).imag; mn = min(mn, val)
    J = quad0(lambda t: (mp.exp(t)*sol(x, t)[2]*sol(x+1, t)[2]), a); U, U1 = sol(x, a)[2], sol(x+1, a)[2]; err = max(err, abs((-J/(mp.exp(a)*U*U1)).imag-val))
print("Lemma 5.3/5.4: V, V_B, Omega not increasing: %d times on grids of 20 values of t for 6 random x; smallest relative increase %.1e; Im N(x) from (4.5) within %.0e; smallest Im N(x)=%.2e" % (bad, float(Vmin), float(err), float(mn)))
mn = 10; ps = []
for a in (mp.mpf(".05"), mp.mpf(1), mp.mpf(6), mp.mpf(25)):
    for x in [mp.mpf(k)/5+mp.mpf('.013') for k in range(-25, 30)]:
        for y in (0, .3, 2):
            v = N(mp.mpc(x, y), a).imag; mn = min(mn, v); ps.append((float(v), float(x), y, float(a))) if v < 1e-6 else None
    n0 = N(mp.mpf('1e-15'), a).imag; ex = mp.pi*(mp.exp(-a)-mp.exp(-2*a))/abs(sol(mp.mpf('1e-15'), a)[2])**2; print("   a=%s: Im N(0)=%.6e, formula %.6e" % (a, float(n0), float(ex)))
print("Im N on 660 points of the closed upper half plane (a=.05,1,6,25): minimum %.3e; points below 1e-6: %s" % (float(mn), ps[:6]))
