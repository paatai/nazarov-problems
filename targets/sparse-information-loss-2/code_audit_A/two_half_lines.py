# Hostile audit A, test 2. The weight of Theorem 4(b) for n=2 and the Riesz transform R_1 (without the factor 1/(2 pi)): kernel (x_1-y_1)/|x-y|^3,
# w = min(1,d+dist(x,L_-))^2 * min(1,d+dist(x,L_+))^(-2), L_-={x_1=0, x_2<=0}, L_+={x_1=0, x_2>=4}  (d = delta).
# Norm of R_1 on L^2(w), restricted to functions that are constant on rectangles (graded towards the x_2-axis) in |x_1|<6, -8<x_2<12. R_1 of a rectangle is explicit:
# with F(X,Y) = -asinh(Y/|X|) one has int int (x_1-y_1)/|x-y|^3 dy = alternating sum of F. R_1 exchanges even and odd functions of x_1, so two blocks of half size suffice.
# Expected: N^2 between c/d and (C/d) log(1/d), [w]_{A_2} >= c/d^2; so [w]/N^2 is unbounded.   Usage: python3 -u two_half_lines.py
import numpy as np
G, WG = np.polynomial.legendre.leggauss(3)
def grid(d):
    x = [0., d/2, d]
    while x[-1] < 6: x.append(min(6., x[-1]*1.45) if x[-1]*1.45 < 5 else 6.)
    y = np.concatenate([np.linspace(-8, -1, 11), np.linspace(-1, .8, 10)[1:], np.linspace(.8, 3.2, 7)[1:], np.linspace(3.2, 5, 10)[1:], np.linspace(5, 12, 11)[1:]]); return np.array(x), y
def weight(X, Y, d, which=0):
    dm = np.hypot(X, np.maximum(Y, 0)); dp = np.hypot(X, np.maximum(4-Y, 0)); wm = np.minimum(1, d+dm)**2; wp = np.minimum(1, d+dp)**-2.
    return wm*wp if which == 0 else (wm if which == 1 else wp)
def run(d):
    x, y = grid(d); nx, ny = len(x)-1, len(y)-1; hx, hy = np.diff(x), np.diff(y)
    tx = (x[:-1, None]+x[1:, None])/2+hx[:, None]/2*G; ty = (y[:-1, None]+y[1:, None])/2+hy[:, None]/2*G; qx = hx[:, None]/2*WG; qy = hy[:, None]/2*WG
    TX, TY = np.meshgrid(tx.ravel(), ty.ravel(), indexing='ij'); Q = (qx.ravel()[:, None]*qy.ravel()[None]).ravel(); TX, TY = TX.ravel(), TY.ravel()
    F = lambda X, Y: -np.arcsinh(Y/np.maximum(np.abs(X), 1e-300))
    def pot(sign):   # potential at the nodes (x_1>0) of all rectangles [x_i,x_{i+1}]x[y_k,y_{k+1}] reflected if sign=-1
        A = np.empty((len(TX), nx*ny))
        for i in range(nx):
            for k in range(ny):
                X0, X1 = TX-sign*x[i], TX-sign*x[i+1]; Y0, Y1 = TY-y[k], TY-y[k+1]; v = F(X0, Y0)-F(X1, Y0)-F(X0, Y1)+F(X1, Y1); A[:, i*ny+k] = v*sign
        return A   # sign: orientation of the interval after the reflection
    # int over the rectangle: X runs from X1 to X0 (sign=+1); antiderivative of X/(X^2+Y^2)^{3/2} in X is -(X^2+Y^2)^{-1/2}, in Y then -asinh(Y/|X|)
    P, M = pot(1), pot(-1); res = {}
    for which, name in ((0, 'w'), (1, 'w_-'), (2, 'w_+')):
        wt = weight(TX, TY, d, which)*Q; wc = wt.reshape(nx, 3, ny, 3).sum((1, 3)).ravel(); s = 0
        for A in (P+M, P-M):   # even and odd functions
            B = np.sqrt(wt)[:, None]*A/np.sqrt(wc)[None]; v = np.random.default_rng(0).normal(size=B.shape[1])
            for _ in range(60): v = B.T@(B@v); n = np.linalg.norm(v); v /= n
            s = max(s, n)
        res[name] = s
    # average of w and of 1/w over the square of side 10 with centre (0,2), by a fine graded quadrature
    g = np.concatenate([np.linspace(0, d, 40)[:-1], np.geomspace(d, 5, 300)]); gm, gh = (g[1:]+g[:-1])/2, np.diff(g); yy = np.linspace(-3, 7, 2001); ym = (yy[1:]+yy[:-1])/2; X, Y = np.meshgrid(gm, ym, indexing='ij'); W = weight(X, Y, d)
    a1, a2 = 2*np.sum(W*gh[:, None])*(yy[1]-yy[0])/100, 2*np.sum(gh[:, None]/W)*(yy[1]-yy[0])/100; A2 = a1*a2; N2 = res['w']
    print(f'delta={d:.4f} cells={2*nx*ny}: N^2={N2:9.1f}  N^2*delta={N2*d:6.2f}  N^2*delta/log(1/delta)={N2*d/np.log(1/d):6.2f} | w_-: {res["w_-"]*d:6.2f} w_+: {res["w_+"]*d:6.2f} (N^2*delta) | <w><1/w> on the square={A2:10.1f}  *delta^2={A2*d*d:6.3f} | [w]/N^2 >= {A2/N2:7.3f}  [w]/N^4*1e4 >= {A2/N2**2*1e4:7.3f}', flush=True)
if __name__ == '__main__':
    for d in (.1, .05, .025, .0125, .00625, .003125, .0015625): run(d)
