"""Paper audit 1: the inequalities between the parameters in the proofs of Theorem 1.5, Corollaries 1.3 and 1.4, Remark 4.4 and Theorem 1.7,
tested at random parameters (log-uniform).  Evidence only; each of them is checked by hand in the report."""
import random, math
rnd = random.Random(3); U = lambda a, b: math.exp(rnd.uniform(math.log(a), math.log(b))); eps = 1e-9
c1 = c2 = 0; mx = [0]*4
for _ in range(400000):
    n = rnd.randint(2, 10**6); x = U(1e-40, 2.0**-48); tau = U(1e-40, 2.0**-48); Lam = tau*n/x**2
    r = max(x**(1/3), tau**(1/6)); eta = 512*r**1.5; K = max(1, 128*eta/r)
    assert r <= 2**-8*(1+eps) and eta <= 1/8*(1+eps) and K <= 2**12*(1+eps)
    if Lam <= K*(n-1):
        u = max(math.sqrt(x), (Lam*x/(n-1))**(1/3)); assert u <= 16*x**(1/3)*(1+eps) <= .5; c1 += 1; continue
    c2 += 1; h = (n-1)/Lam; assert h < min(1, r/(128*eta))*(1+eps)
    d = min(r/256, eta**2*h*r/(2048*x)); q = 8*x/(eta**2*h)+1
    S = 4*x/eta+eta*h/2+2*d*q; assert S <= 7*r/256*(1+eps); mx[0] = max(mx[0], S/(r/32))
    m = max(x**(1/6), tau**(1/12)); assert 6*math.sqrt(2*r)+7.2*eta**(1/3) <= (9+57.6)*m*(1+eps)
    a = (2*x/eta)/d; assert a <= (x**(1/6)+tau**(1/12))*(1+eps); mx[1] = max(mx[1], a/m)
for _ in range(200000):                                   # Corollary 1.4: delta = y^(2/3)/m
    m = int(U(1, 1e6)); y = U(1e-12, 1); x = y/m; d = y**(2/3)/m
    t = math.sqrt(x+2*m*d)+x/d; assert t <= 3*y**(1/3)*(1+eps); mx[2] = max(mx[2], t/y**(1/3))
for _ in range(200000):                                   # Remark 4.4
    m = int(U(1, 1e6)); x = U(1e-12, 1)/(m+2); g = (1-x)/(m+1); assert g >= x*(1-eps)
    v = math.sqrt(m*x/g); assert v <= 2*m*math.sqrt(x)*(1+eps); mx[3] = max(mx[3], v/(m*math.sqrt(x)))
for _ in range(200000):                                   # Theorem 1.7: a choice of the constants for given c0, C
    c0 = U(1e-3, 1); C = U(1, 1e4); eta = min(1/8, (c0/57.6)**3); r = min(.25, (c0/48)**2/2); L = max(1, 16*C/(eta*c0))
    kap = min(.5, (c0/(4*C))**12, r/L, r/64/(4/eta+1)); x = U(1e-3, 1)*kap; h = x*x/kap*rnd.random()
    assert 4*x/eta+eta*h/2 <= r/64*(1+eps) and L*x <= r*(1+eps) and x*x/kap <= x*(1+eps) and C/L <= c0/8*(1+eps)
print(f'no violation; Theorem 1.5: case 1 {c1} times, case 2 {c2} times; |S_delta|/(r/32) <= {mx[0]:.3f} (7/8), |S|/delta <= {mx[1]:.3f} max(...) (2)')
print(f'Corollary 1.4: theta(E) <= {mx[2]:.3f} y^(1/3) (3); Remark 4.4: sum <= {mx[3]:.3f} m|E|^(1/2) (2)')
