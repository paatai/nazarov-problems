# Curated by Paata Ivanisvili
# Check (evidence only) of Sections 6 and 7: for alpha^eps = eps sum zeta_k chi(eps n) e^{i w_k n} - (eps^3/2) sum_sigma n_sigma chi^3 e^{i sigma n}
# the limit of eps^{-5} H(alpha^eps) is sum_k D_k [ |zeta_k|^2 int chi''^2 + 10 |zeta_k|^4 int chi^2 chi'^2 + 2 |zeta_k|^6 int chi^6 ].
import numpy as np
exec(open("check_circle.py").read().split("# ---- (1)")[0])
bump = lambda t: np.where(np.abs(t) < 1, np.exp(1 - 1 / np.maximum(1e-300, 1 - np.minimum(t ** 2, 1 - 1e-12))), 0.0)
tt = np.linspace(-1, 1, 400001); h = tt[1] - tt[0]; b0 = bump(tt); b1 = np.gradient(b0, h); b2 = np.gradient(b1, h)
I2, I11, I6 = np.sum(b2 ** 2) * h, np.sum(b0 ** 2 * b1 ** 2) * h, np.sum(b0 ** 6) * h
def run(w, zeta, corr=True):
    w = np.array(w); z = np.array(zeta); K = len(w)
    V = lambda t: np.prod([(2 - 2 * np.cos(t + wk)) ** 2 for wk in w], axis=0)       # theta_k = -w_k, all m_k = 2
    D = [np.prod([(2 - 2 * np.cos(w[k] - w[l])) ** 2 for l in range(K) if l != k]) for k in range(K)]
    lim = sum(D[k] * (abs(z[k]) ** 2 * I2 + 10 * abs(z[k]) ** 4 * I11 + 2 * abs(z[k]) ** 6 * I6) for k in range(K))
    ns = {}
    for a in range(K):
        for b in range(K):
            for c in range(K):
                s = (w[a] - w[b] + w[c]) % (2 * np.pi)
                if min(abs(np.exp(1j * s) - np.exp(1j * w))) < 1e-9: continue
                key = round(s, 9); ns.setdefault(key, 0)
                ns[key] += 0.5 * (1 + 1 / np.tan((s - w[a]) / 2) / np.tan((s - w[c]) / 2)) * z[a] * np.conj(z[b]) * z[c]
    for eps in (0.05, 0.025, 0.0125):
        n = np.arange(-int(1 / eps) - 1, int(1 / eps) + 2); chi = bump(eps * n)
        al = eps * chi * sum(z[k] * np.exp(1j * w[k] * n) for k in range(K))
        if corr: al = al - 0.5 * eps ** 3 * chi ** 3 * sum(v * np.exp(1j * s * n) for s, v in ns.items())
        print(f"  eps={eps}: H/eps^5 = {H_circle(al, V, 1 << 15) / eps ** 5:.5f}   predicted limit {lim:.5f}")
print("one frequency"); run([0.0], [1.0 + 0.5j])
print("two frequencies, with the cubic correction"); run([0.0, 2.1], [0.9 + 0.3j, 0.7 - 0.8j])
print("two frequencies, without it"); run([0.0, 2.1], [0.9 + 0.3j, 0.7 - 0.8j], corr=False)
print("three frequencies, with it"); run([0.0, 1.3, 2.9], [0.9 + 0.3j, 0.7 - 0.8j, 0.8j])
