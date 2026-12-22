# Hostile audit A, test 4. The weight of addition A4 for n=2, p=2 and the Riesz transform R_1 (without the factor 1/(2 pi)): kernel (x_1-y_1)/|x-y|^3, zero in the directions +-e_2.
# Tree on the axis {x_1=0} with ratio 8 instead of 16: I^- = a+[l/8,l/4], I^+ = a+[3l/4,7l/8]; Q_I = [-l/2,l/2] x I, a_k = 32^k (so a_k |Q_I| = 2^-k).
# sigma0 = a_k/N on Z_I, a_kf on the last cubes (generation kf=K+2), 1/N off Q_[0,1); for generations k<K=N/2: w = (1/sigma0) (delta+d_I)^-2 on B_I={d_I<1}, d_I=16 dist(x,s_I)/l,
# s_I = segment of length l/4 on the axis at the centre of I, delta=1/(16 N^2) (the factor 16 makes the masses w(B_I) visible for small N).
# Norms on functions constant on rectangles; R_1 of a rectangle is explicit (as in two_half_lines.py); even and odd functions of x_1 are treated separately.
# Expected: ||R_1|| <= C N, [w] ~ N^3, ||A_S|| >= c N^2, S={Q_I: k<K}; so ||A_S||/([w]^(1/3)||R_1||) >= c.   Usage: python3 -u example_A4.py
import numpy as np
G = np.array([-1, 1])/np.sqrt(3); WG = np.array([1., 1.])
def build(N):
    K = N//2; kf = K+2; dl = 1./(16*N**2); C = []   # cells: x0,x1,y0,y1,sigma0,(ybeg,l) of the B-box or 0
    def box(xs, ys, s0, zl=(0., 0.)):
        for i in range(len(xs)-1):
            for j in range(len(ys)-1): C.append((xs[i], xs[i+1], ys[j], ys[j+1], s0)+zl)
    cubes = []
    def tree(a, l, k):
        cubes.append((a, l, k))
        if k == kf: box([0, l/4, l/2], a+l*np.linspace(0, 1, 3), 32.**k); return
        s0 = 32.**k/N; box(l*np.array([1/16, 1/8, 1/4, 1/2]), a+l*np.linspace(0, 1, 9), s0)
        for g, h in ((0, 1/8), (1/4, 1/16), (11/16, 1/16), (7/8, 1/8)): box([0, l/32, l/16], a+l*(g+h*np.array([0, 1/4, 3/4, 1])), s0)
        if k < K:
            xs = [0, dl/2, dl]
            while xs[-1]*1.6 < .8: xs.append(xs[-1]*1.6)
            box(np.array(xs+[1.])*l/16, a+l*np.linspace(5/16, 11/16, 13), s0, (a+l/2, l))
        else: box([0, l/32, l/16], a+l*np.linspace(5/16, 11/16, 4), s0)
        tree(a+l/8, l/8, k+1); tree(a+3*l/4, l/8, k+1)
    tree(0., 1., 0); box([.5, 1, 2, 4, 6], [-5.5, -3.5, -1.5, -.5, 0, .25, .5, .75, 1, 1.5, 2.5, 4.5, 6.5], 1/N); box([0, .25, .5], [-5.5, -3.5, -1.5, -.5, 0], 1/N); box([0, .25, .5], [1, 1.5, 2.5, 4.5, 6.5], 1/N)
    return np.array(C), cubes, K, dl
def run(N):
    C, cubes, K, dl = build(N); x0, x1, y0, y1, s0, z, l = C.T; m = len(C)
    TX = ((x0+x1)/2)[:, None, None]+((x1-x0)/2)[:, None, None]*G[None, :, None]; TY = ((y0+y1)/2)[:, None, None]+((y1-y0)/2)[:, None, None]*G[None, None, :]
    TX, TY = np.broadcast_to(TX, (m, 2, 2)).reshape(-1), np.broadcast_to(TY, (m, 2, 2)).reshape(-1); Q = np.repeat((x1-x0)*(y1-y0)/4, 4)
    S0, Z, L = np.repeat(s0, 4), np.repeat(z, 4), np.repeat(l, 4); LL = np.where(L > 0, L, 1)
    d = 16*np.hypot(TX, np.maximum(np.abs(TY-Z)-LL/8, 0))/LL; W = np.where((L > 0) & (d < 1), np.maximum(1, (dl+d)**-2.), 1)/S0
    wt = W*Q; wc = wt.reshape(m, 4).sum(1); sc = (Q/W).reshape(m, 4).sum(1); vol = (x1-x0)*(y1-y0)
    F = lambda X, Y: -np.arcsinh(Y/np.maximum(np.abs(X), 1e-300))
    def pot(sg):
        A = np.empty((len(TX), m))
        for i in range(m):
            X0, X1, Y0, Y1 = TX-sg*x0[i], TX-sg*x1[i], TY-y0[i], TY-y1[i]; A[:, i] = sg*(F(X0, Y0)-F(X1, Y0)-F(X0, Y1)+F(X1, Y1))
        return A
    P, M = pot(1), pot(-1); nr = 0
    for sg in (1, -1):
        B = (P+sg*M)*(np.sqrt(wt)[:, None]/np.sqrt(wc)[None]); v = np.random.default_rng(1).normal(size=m)
        for _ in range(80): v = B.T@(B@v); nn = np.linalg.norm(v); v /= nn
        nr = max(nr, np.sqrt(nn))
    # sparse operator: A f = sum <f>_Q 1_Q on even functions; characteristic on the cubes Q_I
    ind = np.array([(x0 < a_l/2) & (y0 >= a-1e-15) & (y1 <= a+a_l+1e-15) for a, a_l, k in cubes]); kk = np.array([k for *_, k in cubes]); area = np.array([a_l**2/2 for _, a_l, _ in cubes])
    A2 = (ind@wc)*(ind@sc)/area**2; J = kk < K; U = ind[J]*1.; v = np.ones(m)   # matrix in L^2(w): sqrt(w-mass) U^T (1/area) U vol/sqrt(w-mass)
    D = np.sqrt(wc)[None]*U; E = U*vol[None]/np.sqrt(wc)[None]/area[J][:, None]
    T = D@D.T; H = E@E.T; na = np.sqrt(np.max(np.abs(np.linalg.eigvals(T@H)))); a2 = A2.max()
    print(f'N={N} cells={2*m}: ||R_1||/N={nr/N:6.3f}  [w]/N^3>={a2/N**3:6.3f}  ||A_S||/N^2={na/N**2:6.3f}  ||A_S||/||R_1||^2={na/nr**2:7.4f}  ||A_S||/([w]^(1/3)||R_1||)={na/nr/a2**(1/3):6.3f}  ||A_S||/([w]^(1/4)||R_1||)={na/nr/a2**.25:6.3f}', flush=True)
if __name__ == '__main__':
    for N in (2, 4, 6, 8): run(N)
