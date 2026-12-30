# Curated by Paata Ivanisvili
# Example 5.2(b): A_P bounded, tests on 1_R bounded (T and T*), norm -> oo.  k = (x_1-y_1)/|x-y|^{n+1}, N = n+1, d = 1 line in {x_1 = 0}.
# w_0 = Cantor measure of level J (ratio 1/4) on a line in {x_1 = 0}; sigma = sum 2^j 4^{-2Nj} delta at the centres of the gaps of level j < J;
# w = (J h^2)^{-1} sum_{l=1..J} 4^l w_0 x (delta_{2^-l h}+delta_{-2^-l h})/2.
import numpy as np
def run(n, J):
    N = n+1; lev = [np.array([.5])]
    for j in range(J): q = 4.0**-(j+1); lev.append(np.sort(np.r_[lev[-1]-.5*4.0**-j+q/2, lev[-1]+.5*4.0**-j-q/2]))
    u = lev[J]; w0 = np.full(len(u), 2.0**-J); v = np.concatenate(lev[:J]); s = np.concatenate([np.full(2**j, 2.0**j*4.0**(-2*N*j)) for j in range(J)])
    o = np.argsort(v); v = v[o]; s = s[o]; h = .5*np.abs(u[:, None]-v[None]).min()
    ht = np.array([sg*h*2.0**-l for l in range(1, J+1) for sg in (1, -1)]); wh = np.array([.5*4.0**l for l in range(1, J+1) for sg in (1, -1)])/(J*h*h)
    p = np.argsort(ht); ht = ht[p]; wh = wh[p]; D2 = (u[:, None]-v[None])**2
    k = np.array([t/(t*t+D2)**(N/2) for t in ht])                      # heights x u x v
    A = (np.sqrt(wh)[:, None, None]*np.sqrt(w0)[None, :, None]*k*np.sqrt(s)[None, None]).reshape(-1, len(v)); norm = np.linalg.norm(A, 2)
    c = np.concatenate([np.zeros(k.shape[:2]+(1,)), np.cumsum(k*s, axis=2)], axis=2); cs = np.r_[0, np.cumsum(s)]; F = 0
    for a in range(len(v)):
        X = c[:, :, a+1:]-c[:, :, a:a+1]; F = max(F, ((X**2*w0[None, :, None]*wh[:, None, None]).sum((0, 1))/np.array([s[a:b].sum() for b in range(a+1, len(v)+1)])).max())
    G = 0
    for a in range(len(ht)):
        for b in range(a+1, len(ht)+1):
            M = np.tensordot(wh[a:b], k[a:b], 1)*w0[:, None]; C = np.r_[np.zeros((1, len(v))), np.cumsum(M, 0)]; W = wh[a:b].sum()
            for i in range(len(u)): X = C[i+1:]-C[i]; G = max(G, ((X**2*s).sum(1)/(W*2.0**-J*np.arange(1, len(u)-i+1))).max())
    h2 = (wh*ht**2).sum(); a1 = a2 = 0                                      # A_P^2 up to constants: intervals spanned by points
    for i in range(len(u)):
        for j in range(i, len(u)): L = u[j]-u[i]; m = (u[i]+u[j])/2; a1 = max(a1, h2*w0[i:j+1].sum()*(s/(L+np.abs(v-m))**(2*N)).sum())
    for i in range(len(v)):
        for j in range(i, len(v)): L = v[j]-v[i]; m = (v[i]+v[j])/2; a2 = max(a2, h2*s[i:j+1].sum()*(w0/(L+np.abs(u-m))**(2*N)).sum())
    g = np.repeat(ht, len(u)); K = k.reshape(-1, len(v)); ww = (wh[:, None]*w0[None]).ravel(); t = K.T @ (ww*g); lin = (t*t*s).sum()/(ww*g*g).sum()
    print("n=%d J=%d: norm^2 %9.2f (/J %.2f); T on 1_R: %.2f; T* on 1_R: %.2f; A_P^2 terms: %.2f, %.2f; T* on x_1 1_R (R = all): %.2f" % (n, J, norm**2, norm**2/J, F, G, a1, a2, lin), flush=True)
for n in (2, 3):
    for J in (1, 2, 3, 4, 5, 6): run(n, J)
