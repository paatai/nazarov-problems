# Curated by Paata Ivanisvili
# Lemma P (one atom), Section 6 of the report.  For J = {j_1<...<j_n}, k > max J, a > 0: q_j = orthonormalization of L_j (j in J), then L_k, in L^2([a,oo), e^{-(t-a)}dt).
# x = q_k(a), y = q_k'(a); h = sum over J of q_j(a)^2, t = sum over J of q_j(a) q_j'(a), h' = h^2+2t-h, kappa = k-h-2ah'.  Theta(a) = squared distance of L_k e^{-t/2} from the span in L^2(a,oo), phi = x sqrt(Theta), Y = (y+hx) sqrt(Theta).
# Checks: (i) phi' = Y-phi/2, (aY)' = aY/2-kappa phi, (ii) H = Theta-phi^2: (H-aY^2/kappa)' = (a kappa'-(a-1)kappa) Y^2/kappa^2, (iii) J = {0..n-1}: H >= aY^2/(k-n), (iv) search for x^2 > 1, (v) sign of kappa.
import mpmath as mp, random
mp.mp.dps = 120; random.seed(3)
def orth(J, a):
    N = J[-1]; d = [mp.mpf(1)]; s = mp.mpf(0); t = mp.mpf(0)
    for q in range(1, N+1): s += d[q-1]; t += s; d.append(-a*t/q)                      # exp(-a z/(1-z))
    E = []; X = []; D = []; T = []
    for k in J:
        v = [d[k-i] if i <= k else mp.mpf(0) for i in range(N+1)]                       # L_k(a+s) = sum_i d_{k-i} L_i(s)
        for _ in range(2):
            for e in E: c = mp.fdot(v, e); v = [p-c*q for p, q in zip(v, e)]
        n = mp.fdot(v, v); e = [z/mp.sqrt(n) for z in v]; E.append(e); T.append(n); X.append(mp.fsum(e)); D.append(-mp.fsum(i*z for i, z in enumerate(e)))
    return X, D, T
def state(J, k, a):
    X, D, T = orth(J+[k], a); h = mp.fdot(X[:-1], X[:-1]); t = mp.fdot(X[:-1], D[:-1]); hp = h*h+2*t-h; Th = T[-1]*mp.e**(-a); r = mp.sqrt(Th); return X[-1]*r, (D[-1]+h*X[-1])*r, Th, k-h-2*a*hp, X[-1]
er = [0]*3; mn = 9; neg = []
for _ in range(60):
    n = random.randint(0, 4); J = sorted(random.sample(range(0, 9), n)); k = (J[-1] if J else -1)+random.randint(1, 5); a = mp.mpf(10)**random.uniform(-1.5, 1.6); e = mp.mpf(10)**-16
    if k == n: continue                                                                  # dense case: x = 1, Y = 0, kappa = 0
    p, q, r = state(J, k, a-e), state(J, k, a), state(J, k, a+e); dd = lambda f: (f(r, a+e)-f(p, a-e))/(2*e); phi, Y, Th, kap, x = q; kp = dd(lambda s, b: s[3])
    er[0] = max(er[0], abs(dd(lambda s, b: s[0])-(Y-phi/2))/(abs(Y)+abs(phi))); er[1] = max(er[1], abs(dd(lambda s, b: b*s[1])-(a*Y/2-kap*phi))/(abs(a*Y)+abs(kap*phi)))
    er[2] = max(er[2], abs(dd(lambda s, b: s[2]-s[0]**2-b*s[1]**2/s[3])-(a*kp-(a-1)*kap)*Y**2/kap**2)/(Th+a*Y*Y/kap))
print('identities (i), (ii): largest relative errors', [mp.nstr(t, 3) for t in er])
for _ in range(400):
    n = random.randint(0, 6); k = n+random.randint(0, 20); a = mp.mpf(10)**random.uniform(-2, 2.3)
    if k == n: continue
    phi, Y, Th, kap, x = state(list(range(n)), k, a); assert abs(kap-(k-n)) < mp.mpf(10)**-25; mn = min(mn, (Th-phi**2-a*Y*Y/(k-n))/Th)
print('(iii) J = {0..n-1}: smallest value of (H - aY^2/(k-n))/Theta in 400 random cases:', mp.nstr(mn, 5))
mk = (mp.inf,); mx = (0,)
for _ in range(6000):
    n = random.randint(1, 5); J = sorted(random.sample(range(0, random.choice([8, 16, 30])), n)); k = J[-1]+random.choice([1, 1, 2, 3, 7]); a = mp.mpf(10)**random.uniform(-2, 2.5); phi, Y, Th, kap, x = state(J, k, a); mk = min(mk, (kap, J, k, mp.nstr(a, 5))); mx = max(mx, (x*x, J, k, mp.nstr(a, 5)) if k > n else (0,))
print('(iv), (v): 6000 random (J,k,a): largest x^2 (k > n) =', mp.nstr(mx[0], 8), mx[1:], '; smallest kappa =', mp.nstr(mk[0], 6), mk[1:])
e0 = ei = 0
for _ in range(40):                                                                     # (vi) behaviour at both ends: (1-|q_i|^2)/a -> 2(k_i-i) as a -> 0, a(1-|q_i|^2) -> 2(k_i-i) as a -> oo
    n = random.randint(1, 5); K = [0]+sorted(random.sample(range(1, 15), n)); a = mp.mpf(10)**-9; X = orth(K, a)[0]; e0 = max(e0, max(abs((1-x*x)/a-2*(k-i)) for i, (k, x) in enumerate(zip(K, X)))); a = mp.mpf(10)**8; X = orth(K, a)[0]; ei = max(ei, max(abs((1-x*x)*a-2*(k-i)) for i, (k, x) in enumerate(zip(K, X))))
print('(vi): largest deviation from 2(k_i-i): at a = 1e-9', mp.nstr(e0, 3), ', at a = 1e8', mp.nstr(ei, 3))

