# Curated by Paata Ivanisvili
# Paper audit 1: small attacks on Lemma 2.1 and Lemma 2.2 (Hardy's inequality with z = 0) for random atomic measures.
# Common atoms and atoms at z are allowed.  Evidence only; it proves nothing.
import numpy as np
rng = np.random.default_rng(3)

def A(xs, s, xw, w):
    """the constant A(sigma,w) of (2.1); open intervals with end points next to the atoms"""
    pts = np.unique(np.concatenate([xs, xw])); e = 1e-9
    cuts = np.sort(np.concatenate([pts-e, pts+e])); b1 = b2 = 0
    for i in range(len(cuts)):
        for j in range(i+1, len(cuts)):
            a, b = cuts[i], cuts[j]; L = b-a; c = (a+b)/2
            ins = (xs > a) & (xs < b); inw = (xw > a) & (xw < b)
            b1 = max(b1, w[inw].sum()*(s[~ins]/(L+abs(xs[~ins]-c))**2).sum())
            b2 = max(b2, s[ins].sum()*(w[~inw]/(L+abs(xw[~inw]-c))**2).sum())
    return (b1+b2)**.5

hardy = pairs = 0
for t in range(200):
    n, m = rng.integers(3, 9, 2)
    xs = np.round(np.exp(rng.normal(0, 2, n))*rng.choice([-1, 1], n), 2)
    xw = np.round(np.exp(rng.normal(0, 2, m))*rng.choice([-1, 1], m), 2)
    if rng.random() < .6: xw[:2] = xs[:2]                 # common atoms
    if rng.random() < .5: xs[0] = 0
    if rng.random() < .5: xw[0] = 0
    s, w = np.exp(rng.normal(0, 2, n)), np.exp(rng.normal(0, 2, m)); a = A(xs, s, xw, w)
    D = np.maximum(abs(xw)[:, None], abs(xs)[None, :]); off = xw[:, None] != xs[None, :]
    L = np.where(off, 1/np.where(D > 0, D, 1), 0)         # the kernel L_z of Lemma 2.2
    hardy = max(hardy, np.linalg.norm(np.sqrt(w)[:, None]*L*np.sqrt(s)[None, :], 2)/a)
    length = max(xs.max(), xw.max())-min(xs.min(), xw.min())
    pairs = max(pairs, (np.outer(w, s)*off).sum()/(a*length)**2)
print("Lemma 2.2: largest norm/A = %.2f" % hardy)
print("Lemma 2.1: largest (w x sigma){x != y}/(A^2|I|^2) = %.2f (bound 64)" % pairs)
