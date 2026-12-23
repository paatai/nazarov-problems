# Curated by Paata Ivanisvili
# Proof of (a) in Section 8.5 of audit_hostile_Q.md, in logarithmic form. After every step (active or not) the last
# factor must give f_j <= exp(-B*n_j-2) for |x| <= exp(-b_j).
# Version 1: B = beta <= 1, constants (1, 80, 32), n_1 >= 480, B*n_1 >= 5.
# Version 2 (arbitrary sequences): B = 8*beta <= 8, constants (5, 640, 256), any n_1 >= 1; steps with n_j < 480 or
# beta*n_j < 5 are inactive.
import math, random
random.seed(5)
L = math.log(7.51)

def run(version, trials):
    ok = dict(level=True, error=True, degree=True); worst = 9.; active = 0; steps = 0
    for _ in range(trials):
        beta = 10 ** random.uniform(-3, 0)
        if version == 1:
            B, b1, thr, co = beta, 1., 80., 32.; n = float(max(480, math.ceil(5 / beta)))
        else:
            B, b1, thr, co = 8 * beta, 5., 640., 256.; n = float(random.choice([1, 2, 3, 10, 100, 480, 5000]))
        n1, b, d, bp = n, b1, None, None
        need, have = B * n + 2, 2 * n1 * (b + math.log(2)); ok['level'] &= have >= need
        for j in range(8):
            R = max(8., random.choice([8, 9, 20, 100, 1e3, 1e5, random.uniform(thr, 1.1 * thr) * math.exp(min(b, 200))]))
            nn = n * R
            if nn > 1e280: break
            steps += 1
            if R >= thr * math.exp(min(b, 700)) and n >= 480 and beta * n >= 5:
                active += 1; d = math.floor(nn * math.exp(-b) / 48); bp = b
                ok['error'] &= math.log(.25) - 1.11 * d <= math.log(.26) - B * n          # phi for |x| >= exp(-b_j)
                ok['degree'] &= (2 * d - 1) * 12 * math.exp(b) <= nn / 2 * (1 + 1e-12)
                b = b + 3 + co * B / (1 if version == 1 else 8) * math.exp(b)
            else:
                b = R * b
            n = nn; need = B * n + 2
            have = math.log(4) + 2 * d * (b - bp - L) if d else 2 * n1 * (b + math.log(2))
            ok['level'] &= have >= need; worst = min(worst, have / need)
    print('version %d: %d sequences, %d steps, %d active: level %s, error %s, degree %s; smallest quotient %.2f (needed >= 1)'
          % (version, trials, steps, active, ok['level'], ok['error'], ok['degree'], worst))

run(1, 20000); run(2, 20000)

# S3 is contained in (d): b_j + 5 <= exp^{(j-1)}(150), hence 80*exp(b_j) <= exp^{(j)}(150). Induction step:
# b + 8 + 32*exp(b) <= exp(b+5) for b >= 1.
print('S3 in (d): induction step holds on a grid:', all(b + 8 + 32 * math.exp(b) <= math.exp(b + 5) for b in [1 + .01 * k for k in range(60000)]))
# (d), induction step: (36+D)*exp(b) >= b+3+32*beta*exp(b)+D for b >= 1, beta <= 1, D >= 0; it is enough to take beta = 1.
print('(d): induction step holds on a grid:', all((36 + D) * math.exp(b) >= b + 3 + 32 * math.exp(b) + D for D in [0, 1, 5, 20, 100, 1e4] for b in [1 + .1 * k for k in range(5000)]))
