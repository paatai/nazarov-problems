# Curated by Paata Ivanisvili
# Sanity check of S5: derivatives of M_f at 0 for random symmetric generators and signed f.
import mpmath as mp, random
mp.mp.dps = 50
random.seed(5)

def chain(n):
    pi = [mp.mpf(random.randint(1, 9)) for _ in range(n)]; t = sum(pi); pi = [a/t for a in pi]
    J = mp.zeros(n)
    for i in range(n):
        for j in range(i):
            c = mp.mpf(random.randint(1, 20))/20
            J[i, j] = c/pi[i]; J[j, i] = c/pi[j]
    N = mp.zeros(n)
    for i in range(n):
        for j in range(n):
            if i != j:
                N[i, j] = -J[i, j]; N[i, i] += J[i, j]
    return pi, J, N

def M(sig, f, al, pi, N, r, s):
    n = len(pi); P = mp.expm(-sig*N)
    u = r.copy(); it = 0
    # fixed point of the Euler-Lagrange equations: v ~ P(f a^al), u ~ P(f a^(al-1) b)
    while True:
        a = P*u
        v = P*mp.matrix([f[i]*a[i]**al for i in range(n)])
        nv = mp.sqrt(sum(pi[i]*v[i]**2 for i in range(n))); v = v/nv
        b = P*v
        w = P*mp.matrix([f[i]*a[i]**(al-1)*b[i] for i in range(n)])
        nw = mp.sqrt(sum(pi[i]*w[i]**2 for i in range(n))); w = w/nw
        d = max(abs(w[i]-u[i]) for i in range(n)); u = w; it += 1
        if d < mp.mpf(10)**(-45) or it > 4000: break
    a = P*u
    v = P*mp.matrix([f[i]*a[i]**al for i in range(n)])
    return mp.log(mp.sqrt(sum(pi[i]*v[i]**2 for i in range(n))))

def derivs(F, h):
    # values at 0,h,..,6h -> derivatives at 0 of the interpolation polynomial
    k = 7; V = mp.matrix(k, k); y = mp.matrix(k, 1)
    for i in range(k):
        y[i] = F(i*h)
        for j in range(k): V[i, j] = mp.mpf(i)**j
    c = mp.lu_solve(V, y)
    return c[1]/h, 2*c[2]/h**2, 6*c[3]/h**3

for trial in range(3):
    n = 4; al = mp.mpf(random.choice([1, 2, 3, 4]))/5
    pi, J, N = chain(n)
    s = [1, -1, 1, 1 if trial else -1]
    r = mp.matrix([mp.mpf(random.randint(5, 20))/10 for _ in range(n)])
    q = mp.sqrt(sum(pi[i]*r[i]**2 for i in range(n))); r = r/q
    f = [s[i]*r[i]**(1-al) for i in range(n)]
    sr = mp.matrix([s[i]*r[i] for i in range(n)])
    E = [(al*(N*r)[i]+s[i]*(N*sr)[i])/r[i] for i in range(n)]
    e1 = sum(pi[i]*r[i]**2*E[i] for i in range(n)); e2 = sum(pi[i]*r[i]**2*E[i]**2 for i in range(n))
    d = derivs(lambda x: M(x, f, al, pi, N, r, s), mp.mpf(10)**(-5))
    print("general", mp.nstr(al, 3), "M':", mp.nstr(d[0], 12), mp.nstr(-e1, 12), " M'':", mp.nstr(d[1], 12), mp.nstr(2/(1-al)*(e2-e1**2), 12))

# constant E: positive eigenvectors of al*N + s N s
found = 0
while found < 3:
    n = 4; al = mp.mpf(random.randint(1, 9))/10
    pi, J, N = chain(n); s = [1, -1, 1, 1]
    # symmetrize with sqrt(pi)
    B = mp.matrix(n, n)
    for i in range(n):
        for j in range(n):
            B[i, j] = mp.sqrt(pi[i]/pi[j])*(al+s[i]*s[j])*N[i, j]
    ev, Q = mp.eigsy(B)
    for k in range(n):
        r = mp.matrix([Q[i, k]/mp.sqrt(pi[i]) for i in range(n)])
        if all(x > 0 for x in r) or all(x < 0 for x in r):
            r = mp.matrix([abs(x) for x in r])
            f = [s[i]*r[i]**(1-al) for i in range(n)]
            A = [(N*r)[i]/r[i] for i in range(n)]
            T = al*sum(pi[i]*J[i, j]*r[i]*r[j]*(1+al*s[i]*s[j])*(A[i]-A[j])**2 for i in range(n) for j in range(n) if i != j)
            d = derivs(lambda x: M(x, f, al, pi, N, r, s), mp.mpf(10)**(-5))
            print("E const", mp.nstr(al, 3), "M'+E:", mp.nstr(d[0]+ev[k], 5), "M'':", mp.nstr(d[1], 5), "M''':", mp.nstr(d[2], 10), "formula:", mp.nstr(T, 10)); found += 1
