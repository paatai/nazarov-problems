# Floating point exploration (not part of a proof): the quotient tau_m Z^2/(2 t m), t = c-1, of section 3 of blind_reconstruction_A2.md for all M = max w and all admissible t.
# usage: explore_all_M.py d1 d2 ...
import sys, warnings, numpy as np
warnings.filterwarnings("ignore")
def tau(m):                                        # m * mean of the torsion function of the hemisphere of S^m
    n = 200000; t = (np.arange(n)+.5)*np.pi/2/n; s = np.sin(t)**(m-1); A = np.cumsum(s)*(np.pi/2/n)-s*(np.pi/2/n)/2; k = s > 1e-280; return m*(A[k]**2/s[k]).sum()/s.sum()
def low(d, M):                                     # (l)
    m = d-1; u = np.linspace(.0005, .9995, 4000); return ((2-(1-M)/u**m)*(1-u*u)**(m/2)).max()
def upp(d, M):                                     # (u)
    m = d-1; q = ((1-M)/(1+M))**(1/m); x = np.linspace(-1, 1, 200001); w = (1-x*x)**((m-1)/2); return (1+M)*w[x >= -q].sum()/w.sum()
def psi(d, M):                                     # (psi)
    m = d-1; um = (1-M)**(1/m); best = 0
    for u1 in 1-(1-um)*np.exp(-.06*np.arange(1, 100)):
        t1 = np.arccos(u1); t = t1+(np.pi/2-t1)*(np.arange(400)+.5)/400; s = np.sin(t)**(m-1); l = np.sin(t1)**(m-1)/m*np.exp(-.07*np.arange(120))[:, None]; q = np.minimum(m*l/s, 1); best = max(best, (l[:, 0]*(1-(1-M)/u1**m)-(s*(1-np.sqrt(1-q*q))).mean(1)*(np.pi/2-t1)).max())
    x = np.linspace(0, np.pi/2, 20001); return best/np.trapezoid(np.sin(x)**(m-1), x)
def deficit(d, M, t, nw=241, ng=161, it=2000):     # iteration of Lemma A
    m = d-1; w = np.tanh(np.linspace(-1, 1, nw)*np.arctanh(M))[:, None]; ap, am = 1+w, 1-w; b = 1-M; gm = np.minimum(ap*np.sqrt(np.maximum((ap/b)**(2/m)-1, 0)), am*np.sqrt(np.maximum((am/b)**(2/m)-1, 0))); g = gm*np.linspace(0, 1, ng)[None, :]**1.5
    Qp, Qm = 1+(g/ap)**2, 1+(g/am)**2; Hp, Hm = ap*Qp**(-m/2), am*Qm**(-m/2); Ap, Am = ap*Qp**(d/m), am*Qm**(d/m); G = np.maximum(Ap+Am-2*(1+d*g*g/(1-w*w))**(1/m), 0); X = np.full(nw, 1+M); xs = w[:, 0]
    for k in range(it):
        y = np.minimum(2*t+np.interp(1-Hm, xs, X), 2+2*t-Hm); z = (Am*(1-(1+y/Hm)**(-1/m))-G)/Ap; xi = np.where(z > 0, Hp*(1-(1+np.maximum(z, 0))**(-m)), 0).max(1); new = np.minimum(X, np.maximum.accumulate(xi[::-1])[::-1])
        if np.abs(new-X).max() < 1e-6*new.max(): return xs, new
        X = new
    return xs, X
def quotient(d, M, t, T, nw=300, ng=161):          # Lemma B
    m = d-1; xs, X = deficit(d, M, t); w = np.tanh(np.linspace(0, 1, nw+1)*np.arctanh(M))[:, None]; am = 1-w; g = am*np.sqrt(np.maximum((am/(1-M))**(2/m)-1, 0))*np.linspace(0, 1, ng)[None, :]; Q = 1+(g/am)**2; Hm = am*Q**(-m/2)
    y = np.minimum(2*t+np.interp(1-Hm, xs, X), 2+2*t-Hm); La = am*(1+d/m*(Q-1))-am*Q**(d/m)*(1+y/Hm)**(-1/m); e0 = 1/np.sqrt(1-w[:, 0]**2)
    def ok(Z):
        V = 1.
        for i in range(nw+1):
            V = max(V, e0[i])
            if La[i, 0]*m*V > Z: return False
            if i < nw: V *= np.exp(max(((La[i, 1:]-Z/(m*V))/np.maximum(g[i, 1:]**2, 1e-300)).max(), 0)*(w[i+1, 0]-w[i, 0]))
        return True
    lo, hi = 0., 1.
    while not ok(hi) and hi < 1e4: hi *= 2
    for _ in range(25): z = (lo+hi)/2; lo, hi = (lo, z) if ok(z) else (z, hi)
    return T*hi*hi/(2*t*m), X.max()/np.sqrt(2*t)
if __name__ == "__main__":
    for d in map(int, sys.argv[1:] or ("4", "5", "6", "7", "8")):
        T = tau(d-1); print("d = %d" % d)
        for M in (.3, .5, .7, .8, .9, .95, .97, .99, .995, .999, .9995):
            lo = max(low(d, M)-1, psi(d, M)); hi = upp(d, M)-1
            if lo > hi: print("  M=%.4f impossible" % M); break
            print("  M=%.4f c-1 in [%.5f,%.4f]: quotient" % (M, lo, hi), " ".join("%.3f" % quotient(d, M, t, T)[0] for t in np.geomspace(lo, hi, 5)), flush=True)
