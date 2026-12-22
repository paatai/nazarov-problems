# Hostile audit A, test 4. The weight of addition A4 for n=2, p=2 and the Riesz transform R_1 (without the factor 1/(2 pi)): kernel (x_1-y_1)/|x-y|^3, zero in the direction e_2.
# Nested squares Q_k = [-l/2,l/2]^2, l = 8^-k (ratio 8 instead of 16), a_k = 64^k = 1/|Q_k|. sigma0 = a_k/N on Q_k minus Q_{k+1}, a_kf on the last square (kf=K+2), 1/N off Q_0.
# For k<K=N/2: w = (1/sigma0) (delta+d_k)^-2 on B_k={d_k<1}, d_k=16 dist(x,s_k)/l, s_k = {x_1=0, .2 l<=x_2<=.4 l}, delta=1/(16 N^2) (the factor 16 makes the masses w(B_k) visible for small N).
# Norms on functions constant on rectangles; R_1 of a rectangle is explicit (as in two_half_lines.py); even and odd functions of x_1 are treated separately.
# Expected: ||R_1|| <= C N, [w] ~ N^3, ||A_S|| >= c N^2, S={Q_k: k<K}; so ||A_S||/([w]^(1/3)||R_1||) >= c.   Usage: python3 -u example_chain.py
import numpy as np
G = np.array([-1, 1])/np.sqrt(3)
def build(N):
    K = N//2; kf = K+2; dl = 1./(16*N**2); C = []   # cells: x0,x1,y0,y1,sigma0,l of the B-box or 0
    def box(xs, ys, s0, l=0.):
        for i in range(len(xs)-1):
            for j in range(len(ys)-1): C.append((xs[i], xs[i+1], ys[j], ys[j+1], s0, l))
    for k in range(kf):
        l = 8.**-k; s0 = 64.**k/N
        box(l*np.array([1/16, 1/8, 1/4, 1/2]), l*np.array([-.5, -.3, -.16, -1/16, 0, 1/16, .15, .25, .35, .43, .5]), s0)
        box(l*np.array([0, 1/32, 1/16]), l*np.array([-.5, -.3, -.16, -.09, -1/16]), s0); box(l*np.array([0, 1/32, 1/16]), l*np.array([1/16, .08, .11, .1375]), s0); box(l*np.array([0, 1/32, 1/16]), l*np.array([.4625, .5]), s0)
        if k < K:
            xs = [0, dl/2, dl]
            while xs[-1]*1.6 < .8: xs.append(xs[-1]*1.6)
            box(np.array(xs+[1.])*l/16, l*np.linspace(.1375, .4625, 14), s0, l)
        else: box(l*np.array([0, 1/32, 1/16]), l*np.linspace(.1375, .4625, 5), s0)
    l = 8.**-kf; box(l*np.array([0, 1/4, 1/2]), l*np.linspace(-.5, .5, 5), 64.**kf)
    ys = [-6, -4, -2, -1, -.5, -.25, 0, .25, .5, 1, 2, 4, 6]; box([.5, 1, 2, 4, 6], ys, 1/N); box([0, .25, .5], [-6, -4, -2, -1, -.5], 1/N); box([0, .25, .5], [.5, 1, 2, 4, 6], 1/N)
    return np.array(C), K, kf, dl
def run(N):
    C, K, kf, dl = build(N); x0, x1, y0, y1, s0, l = C.T; m = len(C)
    TX = ((x0+x1)/2)[:, None, None]+((x1-x0)/2)[:, None, None]*G[None, :, None]; TY = ((y0+y1)/2)[:, None, None]+((y1-y0)/2)[:, None, None]*G[None, None, :]
    TX, TY = np.broadcast_to(TX, (m, 2, 2)).reshape(-1), np.broadcast_to(TY, (m, 2, 2)).reshape(-1); Q = np.repeat((x1-x0)*(y1-y0)/4, 4)
    S0, L = np.repeat(s0, 4), np.repeat(l, 4); LL = np.where(L > 0, L, 1)
    d = 16*np.hypot(TX, np.maximum(np.abs(TY-.3*LL)-.1*LL, 0))/LL; W = np.where((L > 0) & (d < 1), np.maximum(1, (dl+d)**-2.), 1)/S0
    wt = W*Q; wc = wt.reshape(m, 4).sum(1); sc = (Q/W).reshape(m, 4).sum(1); vol = (x1-x0)*(y1-y0)
    F = lambda X, Y: -np.arcsinh(Y/np.maximum(np.abs(X), 1e-300))
    def pot(sg):
        A = np.empty((len(TX), m))
        for i in range(m):
            X0, X1, Y0, Y1 = TX-sg*x0[i], TX-sg*x1[i], TY-y0[i], TY-y1[i]; v = sg*(F(X0, Y0)-F(X1, Y0)-F(X0, Y1)+F(X1, Y1))
            Xc, Yc = (X0+X1)/2, (Y0+Y1)/2; r = np.hypot(Xc, Yc); far = r > 60*np.hypot(x1[i]-x0[i], y1[i]-y0[i])   # midpoint rule for small distant rectangles (cancellation)
            A[:, i] = np.where(far, vol[i]*Xc/np.maximum(r, 1e-300)**3, v)
        return A
    P, M = pot(1), pot(-1); nr = 0
    for sg in (1, -1):
        B = (P+sg*M)*(np.sqrt(wt)[:, None]/np.sqrt(wc)[None]); v = np.random.default_rng(1).normal(size=m)
        for _ in range(150): v = B.T@(B@v); nn = np.linalg.norm(v); v /= nn
        nr = max(nr, np.sqrt(nn))
    ls = 8.**-np.arange(kf+1); ind = np.array([(x1 <= a/2*(1+1e-9)) & (np.maximum(-y0, y1) <= a/2*(1+1e-9)) for a in ls]); area = ls**2/2   # half squares
    A2 = ((ind@wc)*(ind@sc)/area**2).max(); U = ind[:K]*1.   # A_S f = sum <f>_Q 1_Q on even functions, a matrix of rank K
    D = np.sqrt(wc)[None]*U; E = U*vol[None]/np.sqrt(wc)[None]/area[:K, None]; na = np.sqrt(np.max(np.abs(np.linalg.eigvals((D@D.T)@(E@E.T)))))
    print(f'N={N:2d} cells={2*m}: ||R_1||/N={nr/N:6.3f}  [w]/N^3>={A2/N**3:6.3f}  ||A_S||/N^2={na/N**2:6.3f}  ||A_S||/([w]^(1/3)||R_1||)={na/nr/A2**(1/3):7.4f}  ||A_S||/([w]^(1/4)||R_1||)={na/nr/A2**.25:7.4f}', flush=True)
if __name__ == '__main__':
    for N in (2, 4, 6, 8, 12, 16, 20): run(N)
