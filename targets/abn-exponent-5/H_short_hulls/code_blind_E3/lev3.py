# Curated by Paata Ivanisvili
# lev3(r,b,h,y): level (2 max u) of the block B in the union [A | r | B | h | Y] with lengths A (default 1), b, y; the left block is eliminated by its exact Poisson kernel.
import numpy as np
def tab(n):
    th = (np.arange(n)+.5)*np.pi/n; J = np.arange(n); m = 2*n+10; tq = np.arange(1, m+1)*np.pi/(m+1); tf = (np.arange(120)+.5)*np.pi/120
    return np.cos(th), J, np.sin((J[None]+1)*th[:, None])/np.sin(th)[:, None], np.cos(tq), np.sin((J[None]+1)*tq[:, None])/np.sin(tq)[:, None], np.pi/(m+1)*np.sin(tq)**2, np.sin((J[None]+1)*tf[:, None])
TAB = {n: tab(n) for n in (16, 24, 40, 64)}
def Mker(A, x, xp):
    H = lambda z: -A*A/4/(z+A/2+np.sqrt(z*(z+A)))*-1; dH = lambda z: -(A*A/4)/(np.sqrt(z*(z+A))*(z+A/2+np.sqrt(z*(z+A))))      # H = z+A/2-sqrt(z(z+A))
    d = xp-x; near = np.abs(d) < 1e-3*x; dd = np.where(near, x, d); c = x+d/2
    ex = -dH(x)/dd-(H(x)-H(x+dd))/dd**2; ap = A*A/4/(c*(c+A))**1.5/2
    return np.where(near, ap, ex)/np.sqrt(xp*(xp+A))/np.pi
def lev3(r, b, h=None, y=None, A=1., n=24, both=False):
    sg, J, Uc, sq, Uq, wq, Sf = TAB[n]; bl = [(r, r+b)] if not y else [(r, r+b), (r+b+h, r+b+h+y)]; N = len(bl)
    c = np.array([(p+q)/2 for p, q in bl]); hh = np.array([(q-p)/2 for p, q in bl]); X = c[:, None]+hh[:, None]*sg[None]; Q = c[:, None]+hh[:, None]*sq[None]
    M = np.zeros((N, n, N, n))
    for k in range(N):
        for i in range(N):
            K = -Mker(A, X[i][:, None], Q[k][None, :])
            if i == k: M[i, :, k, :] = (J+1)*Uc/hh[i]
            else: K = K-1/np.pi/(X[i][:, None]-Q[k][None, :])**2
            M[i, :, k, :] += (K*(wq*hh[k])[None, :]) @ Uq
    x = X.ravel(); rhs = (x+A/2)/np.sqrt(x*(x+A)); co = np.linalg.solve(M.reshape(N*n, N*n), rhs).reshape(N, n)
    v = [2*(Sf @ co[i]).max() for i in range(N)]; return v if both else v[0]
if __name__ == '__main__':
    from multi import ulev
    for p in [(.03, .035, .016, .01), (.002, .0035, .0016, .0415), (.01, .015, .0047, .03), (.0005, .004, .0003, .04)]:
        iv = [(-1, 0), (p[0], p[0]+p[1]), (p[0]+p[1]+p[2], sum(p))]; print(p, [round(lev3(*p, n=n), 6) for n in (16, 24, 40, 64)], ' direct', round(ulev(iv, 60)[1], 6))
