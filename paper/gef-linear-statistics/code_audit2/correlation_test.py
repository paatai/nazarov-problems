# Curated by Paata Ivanisvili
# Paper audit 2, gef-linear-statistics: numerical test of Lemma 3.1 for finite systems.
# (a) Phi(w) = log E prod (|V_i|^2+eps^2)^{-w_i/2} for complex Gaussian vectors in C^3, computed from the mixture formula (3.1) by quadrature in log u;
#     Phi(w'+a) - Phi(w') - Phi(w+a) + Phi(w) >= 0 for w <= w', a >= 0.
# (b) E[ prod (|V_i|^2+eps1^2)^{b_i/2} prod (|V_i|^2+eps2^2)^{-w_i/2} ] <= E[prod ...^{b}] E[prod ...^{-w}] in C^2, by quadrature with the density of (|V_1|,|V_2|).
import numpy as np
from scipy.special import gammaln, ive, logsumexp
rng = np.random.default_rng(3); print('Curated by Paata Ivanisvili\n')
def Phi_factory(G, eps):
    x = np.arange(-17, np.log(60/eps**2), .4); u = np.exp(x); lw = lambda wk: np.log(np.where(np.arange(len(x)) == 0, .2+2/wk, .4))  # for u < e^{-17} the function g is constant in u; the first node carries this tail exactly
    A, B, C = np.meshgrid(u, u, u, indexing='ij')
    g12, g13, g23 = (abs(G[0, 1])**2, abs(G[0, 2])**2, abs(G[1, 2])**2); a, b, c = G[0, 0].real, G[1, 1].real, G[2, 2].real
    det3 = (a*b*c+2*(G[0, 1]*G[1, 2]*G[2, 0]).real-a*g23-b*g13-c*g12)
    det = 1+A*a+B*b+C*c+A*B*(a*b-g12)+A*C*(a*c-g13)+B*C*(b*c-g23)+A*B*C*det3
    lg = -np.log(det)-eps**2*(A+B+C)
    def Phi(w):
        w = np.maximum(w, 1e-12); idx = w > 1e-9; l = lg
        if not idx.all():  # zero weight: integrate that variable out by setting u_i = 0
            keep = np.where(idx)[0]; H = G[np.ix_(keep, keep)]; UU = np.meshgrid(*[u]*len(keep), indexing='ij')
            if len(keep) == 0: return 0.
            if len(keep) == 1: l = -np.log(1+UU[0]*H[0, 0].real)-eps**2*UU[0]
            else: l = -np.log(1+UU[0]*H[0, 0].real+UU[1]*H[1, 1].real+UU[0]*UU[1]*(H[0, 0]*H[1, 1]-H[0, 1]*H[1, 0]).real)-eps**2*(UU[0]+UU[1])
            sh = [[-1 if i == j else 1 for i in range(len(keep))] for j in range(len(keep))]; return logsumexp(l+sum((w[k]/2*x+lw(w[k])).reshape(q) for k, q in zip(keep, sh)))-sum(gammaln(w[k]/2) for k in keep)
        t = [w[k]/2*x+lw(w[k]) for k in range(3)]; return logsumexp(l+t[0][:, None, None]+t[1][None, :, None]+t[2][None, None, :])-gammaln(w/2).sum()
    return Phi
low, worst_b = 1e9, -1e9
for trial in range(80):
    M = rng.normal(size=(3, 3))+1j*rng.normal(size=(3, 3)); M = M@np.diag(rng.uniform(.02, 1, 3)); G = M@M.conj().T; d = np.sqrt(np.diag(G).real); G = G/np.outer(d, d)*np.outer(*[np.sqrt(rng.uniform(.3, 2, 3))]*2) if trial % 2 else G/np.outer(d, d)
    eps = float(rng.choice([1., .3, .05])); Phi = Phi_factory(G, eps)
    if trial == 0:
        L = np.linalg.cholesky(G); V = L@((rng.normal(size=(3, 400000))+1j*rng.normal(size=(3, 400000)))/np.sqrt(2)); w = np.array([.7, 1.1, .4]); mc = np.prod((abs(V)**2+eps**2)**(-w[:, None]/2), 0)
        print('check of the quadrature against direct sampling: %.4f  %.4f +- %.4f' % (np.exp(Phi(w)), mc.mean(), mc.std()/np.sqrt(mc.size)))
    for _ in range(3):
        w = rng.uniform(.05, 1.5, 3)*(rng.uniform(size=3) < .8); wp = w+rng.uniform(0, 2, 3)*(rng.uniform(size=3) < .7); a = rng.uniform(.05, 2, 3)*(rng.uniform(size=3) < .7)
        low = min(low, Phi(wp+a)-Phi(wp)-Phi(w+a)+Phi(w))
print('(a) smallest value of Phi(w\'+a)-Phi(w\')-Phi(w+a)+Phi(w) in 240 random cases: %.3e (must be >= 0 up to rounding)' % low)
print('    quadrature error for one variable of variance 1 and weights 0.05, 1.5 with eps = 0.3: %.1e' % max(abs(Phi_factory(np.eye(3)+0j, .3)(np.array([q, 0, 0]))-np.log(np.sum((np.linspace(0, 40, 400001)+.09)**(-q/2)*np.exp(-np.linspace(0, 40, 400001)))*1e-4-.5e-4*(.09**(-q/2)))) for q in (.05, 1.5)))
r = np.linspace(0, 9, 1801)[1:]; dr = r[1]-r[0]; R, S = np.meshgrid(r, r, indexing='ij')
for trial in range(200):
    rho2 = rng.uniform(0, .97); s2 = 1-rho2; z = 2*np.sqrt(rho2)*R*S/s2; f = 4*R*S/s2*np.exp(-(R-S)**2/s2-2*R*S*(1-np.sqrt(rho2))/s2)*ive(0, z); f /= f.sum()
    e1, e2 = rng.choice([1., .2, .02], 2); b, w = rng.uniform(0, 4, 2), rng.uniform(0, 2.5, 2)
    P = (R**2+e1**2)**(b[0]/2)*(S**2+e1**2)**(b[1]/2); Q = (R**2+e2**2)**(-w[0]/2)*(S**2+e2**2)**(-w[1]/2); worst_b = max(worst_b, np.log((f*P*Q).sum()/((f*P).sum()*(f*Q).sum())))
print('(b) largest value of log(left side/right side) in 200 random cases: %.3e (must be <= 0)' % worst_b)
