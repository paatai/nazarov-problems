# Curated by Paata Ivanisvili
# Numerical checks of Sections 4 and 5 of the paper: (1) the kernel (4.4) summed over point charges is the form (4.14) and the split form (5.4);
# (2) homogeneity of degree -A, antisymmetry; (3) condition (M): |G'|+|Phi_0| and |Phi_1| against the majorant (3.1) with the numbers (4.6) of Lemma 4.5, at random triples.
import numpy as np
rng = np.random.default_rng(1)
def pars(s, eps, case):
    s1 = 4-s-eps; l = (3*s-4)/2+eps; q = (s1-1)/2; p = (s+1)/2; lam = q if case == 'A' else 2-s
    return dict(s=s, s1=s1, l=l, q=q, p=p, n0=p-q, lam=lam, de=2*lam-2*q, al=s+2-s1+2*lam, A=s+s1+2*l)
CC = [(0.7, 0.3, 0.5), (0.4, 1.0, 2.0), (0.2, -0.6, 0.1)]
no = lambda v: np.sqrt((v**2).sum(-1))
def K(v, s): return v*no(v)[..., None]**(-s-1)
def parts(x, y, z, P):
    s, s1, l, q, n0, lam, de = P['s'], P['s1'], P['l'], P['q'], P['n0'], P['lam'], P['de']
    phi = lambda v: no(v)**(-2*q)/(2*q); X, Y, Z = no(x), no(y), no(z)
    G1 = 0.5*Y**-l*Z**-l*no(y-z)**(-s1-1)*((y-z)*(K(y-x, s)-K(z-x, s))).sum(-1)
    P0 = n0*no(x-y)**(-s-1)*Z**-l*(Y**-l*phi(y-z)-X**-l*phi(x-z))
    PP = lambda x, y: no(x)**(s1-s-2)*no(y)**(de-l)*sum(C*(no(y-a*x)**2+t*no(x)**2)**-lam for C, a, t in CC)
    P1 = Z**(de-l)*(PP(x, y)*no(y-z)**(-2*lam)-PP(y, x)*no(x-z)**(-2*lam))
    return G1, P0, P1
def major(x, y, z, P, eta, e0, tau, th):
    A, sg = P['A'], (P['s']+P['s1'])/2; b0 = A-2*sg; Q = sorted([x, y, z], key=lambda v: float(no(v))); R1, R2, R = [float(no(v)) for v in Q]
    r = sorted([float(no(x-y)), float(no(x-z)), float(no(y-z))])
    if R2 >= R/8 and R1 >= R/16: return R**-b0*(r[0]*r[1])**-sg*(r[0]/r[1])**eta
    if R2 >= R/8: return R**-A*(R/R1)**tau*(R/float(no(Q[1]-Q[2])))**e0
    qq = (R2/float(no(Q[0]-Q[1])))**e0 if R1 >= R2/8 else (R2/R1)**tau
    return R**-th*R2**(th-A)*qq
def form(P, d, n=7):
    y = rng.normal(size=(n, d))*0.8; w = rng.normal(size=n); e = np.zeros(d); e[0] = 1; s, s1, l, q, p, n0, lam, de, al = [P[k] for k in ('s', 's1', 'l', 'q', 'p', 'n0', 'lam', 'de', 'al')]
    m = no(y)**-l*w; lhs = 0; cA = 0; quad = 0
    k = lambda y: sum(C*((y[0]-a)**2+(y[1:]**2).sum()+t)**-lam for C, a, t in CC); N = lambda v: float(no(v))
    ks = lambda y: N(y)**(l-al)*k(y/N(y)**2); phi = lambda v: N(v)**(-2*q)/(2*q)
    c = sum(m[i]*phi(y[i]-e) for i in range(n)); c1 = sum(m[i]*N(y[i])**de*N(y[i]-e)**(-2*lam) for i in range(n))
    for i in range(n):
        for j in range(n):
            if i == j: continue
            g = parts(e, y[i], y[j], P); lhs += w[i]*w[j]*(g[0]+g[1]+g[2]); D = N(y[i]-y[j]); X = N(y[i]-e)**2; T = N(y[j]-e)**2
            K0 = (X**-p-T**-p)*(X-T)/(4*D**(2*q+2))+p/(4*q)*(X**-p+T**-p)/D**(2*q)-n0/(4*q)*(X**-p*T**-q+T**-p*X**-q)
            cA += m[i]*m[j]*(K0+0.5*(k(y[i])+k(y[j]))*N(y[i])**de*N(y[j])**de*D**(-2*lam))
            quad += m[i]*m[j]*(-(K(y[i]-e, s)*(-(y[i]-y[j])*D**(-s1-1))).sum()+n0*phi(y[i]-y[j])/N(y[i]-e)**(s+1)+k(y[i])*N(y[i])**de*N(y[j])**de*D**(-2*lam))
    # the diagonal terms i = j are omitted everywhere; in the terms with c and c' they are subtracted
    lin1 = sum(m[i]*n0*N(y[i])**l*(c-m[i]*phi(y[i]-e))/N(y[i]-e)**(s+1) for i in range(n)); lin2 = sum(m[i]*ks(y[i])*(c1-m[i]*N(y[i])**de*N(y[i]-e)**(-2*lam)) for i in range(n))
    G0 = sum(m[i]*n0*(N(y[i])**l-1)/N(y[i]-e)**(s+1)*(c-m[i]*phi(y[i]-e)) for i in range(n))
    return lhs, quad-lin1-lin2, cA-G0-lin2
for case, s in [('A', 1.34), ('A', 1.37), ('B', 1.38), ('B', 1.4012)]:
    P = pars(s, 0.001, case); assert 2 < P['s1'] < 4-s and 3*s < P['A'] < 2+2*s and max(P['s1']-2, s-1-P['l']) < 2*P['lam'] <= P['s1']-1+1e-15
    for d in (3, 5):
        a, b, c = form(P, d); print('%s s=%.4f d=%d  kernel %.12g  (4.14) %.12g  (5.4) %.12g' % (case, s, d, a, b, c)); assert abs(a-b) < 1e-9*(1+abs(a)) and abs(a-c) < 1e-9*(1+abs(a))
    x, y, z = rng.normal(size=(3, 4)); g = parts(x, y, z, P); h = parts(3*x, 3*y, 3*z, P); g2 = parts(y, x, z, P)
    print('   degree', [round(float(np.log(b/a)/np.log(3)), 9) for a, b in zip(g, h)], -P['A'], ' antisymmetry', float(g[1]+g2[1]), float(g[2]+g2[2]))
    sg = (s+P['s1'])/2; l, de, al, s1, lam = P['l'], P['de'], P['al'], P['s1'], P['lam']
    n1 = n2 = (min((s1-s)/2, P['n0']), max(s, s1-1), max(l-de, s+2-s1), min(al, l+s1-1))
    for nn in (n1, n2): assert nn[0] > 0 and nn[1] < sg and 0 <= nn[2] < P['A']-2*s and nn[3] > s, nn
    for d in (3, 4):
        mx = [0, 0]; 
        for t in range(60000):
            c = rng.integers(0, 3); u = [rng.normal(size=d) for _ in range(3)]; u = [v/no(v) for v in u]; r1, r2 = np.exp(-rng.uniform(0, 14, 2)*rng.integers(0, 2, 2))
            if c == 0: T = [u[0], u[0]+r1*u[1], u[0]+r1*r2*u[2]]
            elif c == 1: T = [r1*u[0], u[1], u[1]+r2*u[2]]
            else: T = [r1*u[0], r1*r2*u[1], u[2]] if rng.random() < .5 else [r1*u[0], r1*u[0]+r1*r2*u[1], u[2]]
            T = [T[i] for i in rng.permutation(3)]
            if min(no(T[0]-T[1]), no(T[0]-T[2]), no(T[1]-T[2]), no(T[0]), no(T[1]), no(T[2])) < 1e-12: continue
            g = parts(*T, P); mx = [max(mx[0], (abs(g[0])+abs(g[1]))/major(*T, P, *n1)), max(mx[1], abs(g[2])/major(*T, P, *n2))]
        print('   d=%d  max of (|G\'|+|Phi_0|)/M: %.3f   max of |Phi_1|/M: %.3f' % (d, *mx))
