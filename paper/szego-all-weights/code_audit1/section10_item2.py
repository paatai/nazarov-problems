# Curated by Paata Ivanisvili
# Check of (10.1), made at the merger of the two paper audits: A_*=(2-x)^2, |Psi_A(s)-Psi_A^bullet(s)| <= C |s-s0|^2.  t = 2-x; own code, 40 digits.
import mpmath as mp
mp.mp.dps = 40
cat = {j: (0 if j % 2 else mp.binomial(j, j // 2) / (j // 2 + 1)) for j in range(12)}
N = [sum(mp.binomial(j, i) * mp.mpf(2) ** (j - i) * (-1) ** i * cat[i] for i in range(j + 1)) for j in range(9)]     # int t^j dsigma_0
zeta = lambda z: z / 2 - mp.sqrt(z / 2 - 1) * mp.sqrt(z / 2 + 1)
def I1(h): return zeta(2 + h) if h > 0 else mp.mpf(1)                       # int dsigma_0/(t+h)
def next2(e1, e2, P, Q):                                                    # moments 3,4 from int (t^2+Pt+Q) t^j dsigma = N[2+j]/r
    ir = (e2 + P * e1 + Q) / N[2]; e3 = ir * N[3] - P * e2 - Q * e1; e4 = ir * N[4] - P * e3 - Q * e2
    c = [mp.mpf(1), 2 - e1, 4 - 4 * e1 + e2, 8 - 12 * e1 + 6 * e2 - e3, 16 - 32 * e1 + 24 * e2 - 8 * e3 + e4]
    q, p2 = c[1], c[2] - c[1] ** 2; q1 = (c[3] - q ** 3 - 2 * q * p2) / p2
    return mp.matrix([q, 2 * (mp.sqrt(p2) - 1)]), mp.matrix([q1, mp.sqrt((c[4] - (q * q + p2) ** 2 - p2 * (q + q1) ** 2) / p2)])
def bullet(e1, e2):                                                          # roots t=-a,-b of rho^bullet (0<=a<=b), P=a+b, Q=ab; or Q=0 and a mass at t=0
    def J(j, a, b):                                                          # int t^j t^2/((t+a)(t+b)) dsigma_0 for j=0,1
        f = lambda x: (x * x * I1(x) if j == 0 else -x ** 3 * I1(x))         # int t^{j+2}/(t+x) = poly + (-x)^{j+2} I1(x)
        g = lambda x: (N[1] - x + f(x) if j == 0 else N[2] - x * N[1] + x * x + f(x))
        return (g(a) - g(b)) / (b - a) if b - a > mp.mpf(10) ** -30 else -mp.diff(g, a)
    F0 = lambda P: J(1, mp.mpf(0), P) * (e2 + P * e1) / N[2] - e1            # Q=0: r e1 = J1
    P = mp.findroot(F0, 2 * (e2 - 5) - 5 * (e1 - 2)); mass = 1 - J(0, mp.mpf(0), P) * (e2 + P * e1) / N[2]
    if mass >= 0: return P, mp.mpf(0), mass
    F = lambda a, b: [J(i, a, b) * (e2 + (a + b) * e1 + a * b) / N[2] - [1, e1][i] for i in (0, 1)]
    a, b = mp.findroot(F, (P / 10, P)); return a + b, a * b, mp.mpf(0)
print("Curated by Paata Ivanisvili\n   h        tau      |s-s0|   Q/P^2    (P-2h)/e^2   |Psi-Psi_bullet|/|s-s0|^2")
worst = 0
for h in ("1e-2", "1e-3", "1e-4", "1e-5"):
    for k in (0, .5, 1, 1.5, 2):
        h_ = mp.mpf(h); tau = mp.mpf(".3") * h_ ** k if k else mp.mpf("1e-3")
        g = lambda x: N[1] - x + x * x * I1(x)
        r = -mp.diff(g, h_) / (1 - tau); e1 = g(h_) / r - h_; e2 = N[2] / r - 2 * h_ * e1 - h_ ** 2      # sigma_s = t^2 sigma_0/(r(t+h)^2) + tau delta_{t=-h}
        s, psi = next2(e1, e2, 2 * h_, h_ ** 2); eps = mp.norm(s)
        if eps > .1: continue
        try: P, Q, m = bullet(e1, e2)
        except Exception as ex: print(h, k, "solver:", str(ex)[:50]); continue
        s2, psib = next2(e1, e2, P, Q); q = mp.norm(psi - psib) / eps ** 2; worst = max(worst, q)
        print("%8s %9s %9s %8s %10s %12s  %s" % (h, mp.nstr(tau, 2), mp.nstr(eps, 3), mp.nstr(Q / P ** 2, 3), mp.nstr((P - 2 * h_) / eps ** 2, 4), mp.nstr(q, 5), "mass" if m > 0 else ""))
print("largest:", mp.nstr(worst, 5))
