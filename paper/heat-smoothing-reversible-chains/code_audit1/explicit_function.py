# Curated by Paata Ivanisvili
# Section 4.4: the explicit function f of (4.5); all bounds of (a), (b), (c), the energy quotient, and the finite chain. Evidence only.
import numpy as np
def data(p, l, n=None):
    h = (p-2)/(4*p); n = n or int(np.ceil(l*l)); j0 = int(round(2*h*l/np.pi**2*np.log(2*l/np.pi))); V = np.pi*j0/l; K = n-j0+1
    Hc = np.zeros(K); Hc[0] = h*l/2; m = np.arange(1, K, 2); Hc[m] = -h*l/np.pi*4/np.pi/m**2                 # H(w) = sum Hc_m w^m
    c = np.zeros(K); c[0] = np.exp(Hc[0]); kh = np.arange(K)*Hc
    for k in range(1, K): c[k] = kh[1:k+1] @ c[k-1::-1][:k]/k                                                      # e^H
    r = np.exp(-np.pi/l); G0 = Hc @ r**np.arange(K); b = np.exp(-G0)*c*r**np.arange(K); return h, j0, V, G0, b, np.arange(j0, n+1)
for p in (3, 4, 6):
    for l in (10, 20, 40, 80):
        if round(2*(p-2)/(4*p)*l/np.pi**2*np.log(2*l/np.pi)) < 1: continue                                      # the text needs j_0 >= 1, true for large l
        h, j0, V, G0, b, j = data(p, l); x = np.pi*j/l; keep = np.abs(b) > 1e-17*np.abs(b).max(); S = 24000; s = (np.arange(S)+.5)*l/S; w = np.exp(s)*l/S
        O = np.zeros(S); f = np.zeros(S); Psi = np.zeros(S, complex); Nf = np.zeros(S); k = x+1/(4*x)
        for i in np.nonzero(keep)[0]:
            sn, cs = np.sin(x[i]*s), np.cos(x[i]*s); O += b[i]*sn; Psi += b[i]*(cs+1j*sn); e = np.exp(-s/2)*(cs+sn/(2*x[i])); f -= b[i]/k[i]*e; Nf -= b[i]/k[i]*(x[i]**2+.25)*e
        q = np.sum(w*np.abs(f)**(p-2)*f*Nf)/np.sum(w*np.abs(f)**p); q2 = (p-1)*np.sum(w*np.abs(f)**(p-2)*(np.exp(-s/2)*O)**2)/np.sum(w*np.abs(f)**p); i2 = s < 2
        at = np.cumsum(np.arctan(s))*l/S; lg = np.cumsum(np.log(1+s*s))*l/S; Oi = np.exp(2*h/np.pi*at)*np.sin(h/np.pi*lg)
        print('p=%d l=%3d j0=%2d G0=%.2f>=0 | max|Psi|e^{-hs}=%.4f max|b_j|/bound=%.3f max|O-O_inf| on [0,2]=%.3f | ||f\'||_p=%.3f ||f||_p=%.3f | I_p=%.4f (by parts %.4f) lambda_1=%.3f I_p/lambda_1=%.3f'
              % (p, l, j0, G0, np.max(np.abs(Psi)*np.exp(-h*s)), np.max(np.abs(b)*np.exp(-h*l+np.pi*(j-j0)/l)), np.max(np.abs(O-Oi)[i2]), np.sum(w*np.abs(np.exp(-s/2)*O)**p)**(1/p), np.sum(w*np.abs(f)**p)**(1/p), q, q2, x[0]**2+.25, q/(x[0]**2+.25)))
# the finite chain at the end of Section 4.4
l = 6.; M = 400; rho = l/(M+1); k = np.arange(M+1); N = np.zeros((M+1, M+1))
for i in range(M): N[i, i] += np.exp(rho)/rho**2; N[i, i+1] -= np.exp(rho)/rho**2; N[i+1, i+1] += 1/rho**2; N[i+1, i] -= 1/rho**2
for jj in (1, 2, 5):
    xj = np.pi*jj/l; v = np.exp(-rho*k/2)*(np.exp(rho/2)*np.sin((k+1)*rho*xj)-np.sin(k*rho*xj))/(rho*xj); lam = (1+np.exp(rho)-2*np.exp(rho/2)*np.cos(rho*xj))/rho**2; e = np.exp(-k*rho/2)*(np.cos(xj*k*rho)+np.sin(xj*k*rho)/(2*xj))
    print('finite chain, j=%d: residual %.1e, eigenvalue %.4f (limit %.4f), distance to e_j %.3f' % (jj, np.abs(N @ v-lam*v).max(), lam, xj**2+.25, np.abs(v-e).max()))
