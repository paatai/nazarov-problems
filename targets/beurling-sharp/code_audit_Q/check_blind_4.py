# Curated by Paata Ivanisvili
"""Checks for Sections 4.2-4.4 of the blind reconstruction (audit, Section 8).
Lemma B (own proof of the step): phi=G_d(K_m), m = largest even integer <= 1+12/rho, d=floor(N rho/48), N>=80 n/rho:
  phi <= 0.26 exp(-beta n) for rho<=|x|<=pi,  1-phi <= exp(-beta N) for |x|<=rho exp(-3-32 beta/rho),  degree <= N/2."""
import numpy as np, math, random
random.seed(3); ok = True; cnt = 0; room = 0; tight = []
for _ in range(400):
    beta = 10 ** random.uniform(-2, 0); n = int(max(480, 5 / beta) * 10 ** random.uniform(0, 1)); rho = math.exp(-random.choice([1, random.uniform(1, 9)])); N = int(80 * n / rho * 10 ** random.choice([0, random.uniform(0, 2)])) + 1
    m = 2 * int((1 + 12 / rho) / 2); d = int(N * rho / 48); deg = (2 * d - 1) * (m - 1); x = np.concatenate([np.geomspace(rho, math.pi, 20000), rho + np.linspace(0, 12 * rho, 4000)]); x = x[x <= math.pi]
    K = (np.sin(m * x / 2) / (m * np.sin(x / 2))) ** 2; lphi = (d - 1) * math.log(4) + d * math.log(K.max())                # G_d(y) <= 4^(d-1) y^d (the exact value underflows)
    lx = math.log(rho) - 3 - 32 * beta / rho; lq = math.log((m * m - 1) / 12) + 2 * lx; l1 = (d - 1) * math.log(4) + d * lq        # 1-phi <= 4^(d-1)(1-K)^d, 1-K <= (m^2-1)x^2/12
    ok &= bool(lphi <= math.log(.26) - beta * n and l1 <= -beta * N and deg <= N / 2 and 11 / rho <= m <= 13 / rho); cnt += 1; tight.append(((-l1) / (beta * N), -lphi / (beta * n + 1.35)))
print('Lemma B: %d random cases, all bounds hold: %s; smallest quotients (needed >= 1): near 0 %.2f, away from 0 %.2f' % (cnt, ok, min(t[0] for t in tight), min(t[1] for t in tight)))
# 4.2: S(Lambda') <= 1/10 for lambda'_n = beta n_i+2, Lambda' = beta n_(j0)+2, j0=floor(1/(15 beta))
w = 0
for _ in range(3000):
    beta = 10 ** random.uniform(-3.5, math.log10(1 / 30)); j0 = int(1 / (15 * beta)); n = [max(480, math.ceil(5 / beta))]
    for _ in range(j0 - 1): n.append(n[-1] * random.choice([2, 2, 3, 100]))
    tail = lambda N: 1 / (N - .5); S = sum((beta * a + 2) * (tail(a) - tail(b)) for a, b in zip(n, n[1:])) + (beta * n[-1] + 2) * tail(n[-1]); w = max(w, S)
print("4.2: largest S(Lambda') over 3000 random sequences: %.4f (<= 0.1 needed)" % w)
e5 = math.exp(-5); print('4.2: constants: i<j0: %.4f (<=0.15), i>=j0: %.4f (<=0.28), arc: %.4f (<=0.271)' % (math.exp(-2) + (math.exp(-2) + .271 * 1.0001) * e5, .271 * 1.0001, 2 * math.exp(-2)))
# 4.3(b): (36+D)e^b >= b+3+32 beta e^b+D for b>=1, D>=0, 0<beta<=1
print('4.3(b): inequality of the last step:', all((36 + D) * math.exp(b) >= b + 3 + 32 * be * math.exp(b) + D for D in (0, 1, 5, 20, 100) for b in np.linspace(1, 300, 600) for be in (.001, .1, 1)))
# upper and lower recursion for very large gaps: shift of the index, c = 1/256 (S1 of the blind reconstruction S)
for beta in (1., .3, .1, .03):
    c = 1 / 256; D = 1.
    while c * beta * math.exp(D) < 36 + D or math.exp(-D) > c * beta ** 2: D += .01
    b = [1.]
    while b[-1] < 600: b.append(b[-1] + 3 + 32 * beta * math.exp(b[-1]))
    a = [1 + D]
    while a[-1] < 600: a.append(c * beta * math.exp(a[-1]))
    print('beta %.2f: D=%.1f, b_j: %s ...; lower solution from 1+D: %s ...; a>=b+D at every step: %s' % (beta, D, ' '.join('%.3g' % v for v in b[:5]), ' '.join('%.3g' % v for v in a[:4]), all(x >= y + D - 1e-9 for x, y in zip(a, b))))
