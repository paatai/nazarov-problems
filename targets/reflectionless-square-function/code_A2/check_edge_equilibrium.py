# Curated by Paata Ivanisvili
# K_p*x^{-(3-s)/2}=0 on (0,inf) (the principal value vanishes), and the finite-part constant of K_q*x^{-(3-s)/2}
from edge_forms import *
from scipy.special import gamma as G
for s in (1.4, 1.5, 1.6):
    p = s-1; al = (3-s)/2
    nodes = np.concatenate([[1e-16], np.geomspace(1e-16, 1e16, 4001)[1:]])
    hf = lambda y: np.where(y > 0, np.maximum(y, 1e-300)**(-al), 0.)
    x = np.array([1.3e-3, 0.137, 1.371, 13.1, 1.31e3])
    print('s=%.1f  K_p*h0 / x^{1-p-al}:' % s, np.array2string(conv(nodes, hf, x, p)/x**(1-p-al), precision=5))
    for q in (p+2*(2-s)+0.05, p+1.2):
        B = G(1-q)*(G(1-al)/G(2-al-q)-G(q+al-1)/G(al))
        print('   q=%.3f  K_q*h0/x^{1-q-al}:' % q, np.array2string(conv(nodes, hf, x, q)/x**(1-q-al), precision=5), ' exact B=%.5f' % B)
