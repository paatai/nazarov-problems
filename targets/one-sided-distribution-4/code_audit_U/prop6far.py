# Curated by Paata Ivanisvili
# Evidence for Propositions 5 and 6 (discrete Fourier model on a circle, both cut points sparse).
# Computes max ||P_-(g 1_S)||^2 / (||g||^2 + eps^-2 ( ||g^ 1_{R_- \ Sigma}||^2 + ||g 1_{small set}||^2 )).
import numpy as np, scipy.linalg as sl
def run(N, h, Eints, Sints, S, small, eps_list, name):
    x = (np.arange(N) - N // 2) * h; xi = np.fft.fftfreq(N, d=h); dxi = 1 / (N * h)
    F = np.exp(-2j * np.pi * np.outer(np.sort(xi), x)) / np.sqrt(N); xi = np.sort(xi)
    inn = lambda v, I: np.any([(v > a) & (v < b) for a, b in I], axis=0) if I else np.zeros(len(v), bool)
    Sig = inn(xi, Sints); neg = xi < 0; E = inn(x, Eints)
    Pm = (F.conj().T * neg) @ F                       # projection on the negative frequencies
    Pbad = (F.conj().T * (neg & ~Sig)) @ F
    s = inn(x, [S]); sm = small(x) & ~E
    A = Pm * np.outer(s, s)
    out = []
    for eps in eps_list:
        B = np.eye(N) + (Pbad + np.diag(sm.astype(float))) / eps**2
        lam = sl.eigh(A, B, eigvals_only=True, subset_by_index=[N - 1, N - 1])[0]
        out.append(np.sqrt(max(lam, 0)))
    r = [np.log(out[i + 1] / out[i]) / np.log(eps_list[i + 1] / eps_list[i]) for i in range(len(out) - 1)]
    print('%-46s |E|=%.3f |Sigma|=%.3f product %.3f' % (name, E.sum() * h, Sig.sum() * dxi, E.sum() * h * Sig.sum() * dxi), ' max||P_-(g1_S)||:', ' '.join('%.2e' % v for v in out), ' local exponents:', ' '.join('%.2f' % v for v in r))
eps = [1e-2, 1e-3, 1e-4, 1e-5, 1e-6]
N, h = 1536, 1 / 24      # x in (-32,32), xi in (-12,12)
left = lambda x: x < 0
run(N, h, [(-20.25, -20.0)], [(-1.0, -0.5), (-6.0, -5.5)], (-21.5, -18.75), left, eps, 'Prop.6: E of length .25, 20 left of 0, b = 1')
run(N, h, [(-20.25, -20.0)], [(-1.0, -0.5), (-6.0, -5.5), (-3.2, -1.2)], (-21.5, -18.75), left, eps, 'the same, b = 3')
