# Curated by Paata Ivanisvili
# Hostile audit A of N132: the inequalities inside the proof of Lemma J, evaluated for adversarial pairs (H,E) with one negative dyadic interval (-2W,-W].
# Step 1: for x in E' = {|S_x| >= m/2, N(x) <= 8 pi B/m, eta(x) <= eta}:  log|H(x+(y+i)/W)| <= 4 pi + 16(1+Y^2)B/m + (m c_Y/4) log(4 eta/m), |y| <= Y,
#         mu(E') >= 5m/8 - eta; also the sharper Poisson-Jensen inequality log|q_x(y+i)| <= int log|q_x(t)| p_y(t) dt itself.
# Step 2: constant term of K, |K| <= max over the window, coefficients on (-2W,-W] damped by |chi^(kY/W)|, H' has no negative frequencies.
import numpy as np
from lemmaJ_attack import minimise, start, rng
print("Curated by Paata Ivanisvili")
def bump(t):
    out = np.zeros_like(t); i = np.abs(t) < 1; out[i] = np.exp(-1 / (1 - t[i] ** 2)); return out
tt = np.linspace(-1, 1, 4001); dt = tt[1] - tt[0]; chi = bump(tt); chi /= chi.sum() * dt
chat = lambda xi: (chi[None, :] * np.exp(-2j * np.pi * np.outer(np.atleast_1d(xi), tt))).sum(1) * dt
n, m, eps = 256, 0.5, 1e-6; M = int(m * n); bad = 0; mg = []; pj = []
for W in (2, 8, 32):
    fr = np.array(sorted(set(list(range(0, n)) + [-k for k in range(W, 2 * W)])))
    for _ in range(4):
        E = start(n, M)
        for _ in range(25):
            A, h = minimise(E, eps, fr, n); E = np.zeros(n); E[np.argsort(h, kind="stable")[:M]] = 1
        # recompute the minimiser for the final E, normalised to |H| = 1 in L2
        w = 1 + E / eps; kmax = int(fr.max() - fr.min()); ks = np.arange(-kmax, kmax + 1)
        cell = np.where(ks == 0, 1.0, (1 - np.exp(-2j * np.pi * ks / n)) / np.where(ks == 0, 1, 2j * np.pi * ks / n))
        G = ((np.fft.fft(w) / n)[ks % n] * cell)[(fr[:, None] - fr[None, :]) + kmax]
        b = (fr == 0).astype(complex); c = np.linalg.solve(G, b); c /= np.linalg.norm(c)
        NG = 8192; x = np.arange(NG) / NG
        ev = lambda c_, z: np.fft.ifft(np.bincount(fr % NG, weights=(c_ * np.exp(2j * np.pi * fr * z)).real, minlength=NG)
                                       + 1j * np.bincount(fr % NG, weights=(c_ * np.exp(2j * np.pi * fr * z)).imag, minlength=NG)) * NG
        H = np.abs(ev(c, 0)); inE = E[np.minimum((x * n).astype(int), n - 1)] > 0
        tau = (H * inE).mean(); eta = (2 * tau) ** .5; B = 1.0
        # windows [-1,1]/W on the grid
        r = NG // W; ker = np.zeros(NG); o = np.arange(-r, r + 1); ker[o % NG] += 1 / r
        conv = lambda f: np.fft.ifft(np.fft.fft(f) * np.conj(np.fft.fft(ker))).real
        S = conv(inE.astype(float)); etax = conv(H * inE)
        o = np.arange(-60 * r, 60 * r + 1); wt = 1 / (1 + (o / r) ** 2) / r; k2 = np.zeros(NG); np.add.at(k2, o % NG, wt)
        N = np.fft.ifft(np.fft.fft(H) * np.conj(np.fft.fft(k2))).real
        Ep = (S >= m / 2) & (N <= 8 * np.pi * B / m) & (etax <= eta)
        bad += Ep.mean() < 5 * m / 8 - eta - 0.01
        for Y in (1, 2, 4):
            cY = 1 / (np.pi * (1 + (Y + 1) ** 2))
            sup = max(np.abs(ev(c, (y + 1j) / W))[Ep].max() for y in np.linspace(-Y, Y, 33))
            bound = 4 * np.pi + 16 * (1 + Y * Y) * B / m + m * cY / 4 * np.log(4 * eta / m)
            mg.append(bound - np.log(sup)); bad += np.log(sup) > bound
        # Poisson-Jensen at y = 0 for some x
        lq = np.log(H + 1e-300); ko = np.arange(-400 * r, 400 * r + 1); pw = np.zeros(NG); np.add.at(pw, ko % NG, 1 / (np.pi * (1 + (ko / r) ** 2)) / r)
        rhs = np.fft.ifft(np.fft.fft(lq) * np.conj(np.fft.fft(pw / pw.sum()))).real
        lhs = np.log(np.abs(ev(c, 1j / W))) - 4 * np.pi
        pj.append((rhs - lhs).min()); bad += (rhs - lhs).min() < -1e-2
        # Step 2
        Y = 6.0; mult = np.exp(-2 * np.pi * fr / W) * chat(-fr * Y / W); K = c * mult
        neg = fr < 0
        assert abs(K[fr == 0] - c[fr == 0])[0] < 1e-6 and (np.abs(mult[fr > 0]) <= 1 + 1e-9).all()
        assert (np.abs(mult[neg]) <= np.exp(4 * np.pi) * np.abs(chat(-fr[neg] * Y / W)) + 1e-9).all()
print("violations:", int(bad), " smallest margin of the Step 1 bound (log scale): %.2f" % min(mg), " smallest margin of Poisson-Jensen: %.3f" % min(pj), " Step 2 assertions passed")
