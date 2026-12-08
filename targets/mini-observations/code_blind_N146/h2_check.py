"""Check (evidence only) of the H2 example u = (1/N) log|1-(1-x)^N|, delta = lambda/N,
lambda = -log(1-(1-a)^N), N >= log(1/c)/log((1-a)/(1-2a)).  E = [0,a]; F = [0, x_c]."""
import mpmath as mp

mp.mp.dps = 50
for c in [mp.mpf('0.05'), mp.mpf('0.5'), mp.mpf('0.95')]:
    for a in [mp.mpf('0.5'), mp.mpf('0.2'), mp.mpf('0.01'), mp.mpf('1e-4')]:
        if a == mp.mpf('0.5'):
            N = 1
        else:
            N = max(1, int(mp.ceil(mp.log(1 / c) / mp.log((1 - a) / (1 - 2 * a)))))
        lam = -mp.log(1 - (1 - a) ** N)
        delta = lam / N
        xE = 1 - (1 - mp.e ** (-lam)) ** (mp.mpf(1) / N)
        xF = 1 - (1 - mp.e ** (-c * lam)) ** (mp.mpf(1) / N)
        print(f"c={float(c):<5} a={float(a):<7} N={N:<7} delta={float(delta):.3e}  |E|/a={float(xE/a):.12f}  |F|/a={float(xF/a):.6f}")
