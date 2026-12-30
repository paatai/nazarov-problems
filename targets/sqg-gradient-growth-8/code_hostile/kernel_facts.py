# Curated by Paata Ivanisvili
# Facts (F1)-(F3) of Section 3b, the deciding inequality int D W[D].e <= (1/2) int D U_R.e + 0.015 int D (no smallness of D), and the constant of step 7 of Theorem E'.
import numpy as np
rng = np.random.default_rng(165)
def Ks(x, y, a, b):      # (d_x+d_x'+d_y+d_y')G
    rx2 = (x+a)**2+(y-b)**2; ry2 = (x-a)**2+(y+b)**2; rxy2 = (x+a)**2+(y+b)**2
    return ((x+a)*(rx2**-1.5-rxy2**-1.5)+(y+b)*(ry2**-1.5-rxy2**-1.5))/np.pi
def G(x, y, a, b): return (((x-a)**2+(y-b)**2)**-.5-((x+a)**2+(y-b)**2)**-.5-((x-a)**2+(y+b)**2)**-.5+((x+a)**2+(y+b)**2)**-.5)/(2*np.pi)
def Ue(x, y): return 2/np.pi*(np.arcsinh(x/y)+np.arcsinh(y/x))
# (F1) against a difference quotient of G along (1,1,1,1), and the sign
z = rng.random((4, 200000))*3+1e-3; h = 1e-5; dq = (G(*(z+h))-G(*(z-h)))/(2*h); k = Ks(*z); far = np.hypot(z[0]-z[2], z[1]-z[3]) > .05
print('F1: max |K_s - difference quotient| / (1+K_s) = %.1e, min K_s = %.1e' % (np.max(np.abs(k-dq)[far]/(1+k[far])), k.min()))
# int_{Q_R} K_s(z,z')dz' = U_R.e + (F3), polar grid in z' with refinement near the axes
R = 1.; m = 1500; r = (np.arange(m)+.5)/m*R; ph = np.linspace(0, 1, m+1); ph = np.pi/2*(3*ph**2-2*ph**3); pm = (ph[1:]+ph[:-1])/2; dp = np.diff(ph); A, B = np.outer(r, np.cos(pm)), np.outer(r, np.sin(pm)); w = np.outer(r, dp)*R/m
for (x, y) in ((.05, .05), (.1, .03), (.02, .11), (.088, .088)):
    print('z = (%.3f,%.3f): int K_s = %.4f, U_infinity.e = %.4f, (lower bound 0.72 for U_R.e)' % (x, y, (Ks(x, y, A, B)*w).sum(), Ue(x, y)))
# random D (sets and functions) in |z| <= R/8
n = 40; g = (np.arange(n)+.5)/n*R/8/np.sqrt(2); X, Y = np.meshgrid(g, g, indexing='ij'); X, Y = X.ravel(), Y.ravel(); da = (g[1]-g[0])**2; K = Ks(X[:, None], Y[:, None], X[None], Y[None]); FR = np.array([(Ks(x, y, A[::5, ::5], B[::5, ::5])*w[::5, ::5]*25).sum() for x, y in zip(X, Y)])
worst = 0
for _ in range(400):
    t = rng.integers(0, 4); D = [lambda: (rng.random(n*n) < rng.random()).astype(float), lambda: (np.hypot(X-rng.random()*g[-1], Y-rng.random()*g[-1]) < rng.random()*g[-1]).astype(float), lambda: rng.random(n*n), lambda: ((Y < rng.random()*g[-1]) | (X < rng.random()*g[-1]*.3)).astype(float)][t]()
    if D.sum(): worst = max(worst, .5*D@K@D*da*da/(D@(.5*FR)*da))
print('random D: largest quotient (1/2)DDK_s : (1/2) int D int_{Q_R}K_s = %.3f (must be <= 1); D = 1 on the whole square: %.3f' % (worst, (.5*K.sum()*da*da)/((.5*FR).sum()*da)))
t = np.linspace(0, 2*np.pi, 2000); q = np.linspace(0, .25, 200); a, b = 1+np.outer(q, np.cos(t)), .5+np.outer(q, np.sin(t)); v = b/np.pi*(((a-1)**2+b*b)**-1.5-((a+1)**2+b*b)**-1.5); print('step 7: min over B of rho^2 V_1 = %.3f (text: 0.17), |B|/rho^2 = %.4f (text: 0.19)' % (v.min(), np.pi/16))
# shear: front (2b/pi)arctan(x/h): N = 2b/(pi h), d_x u_2 = -Lambda Theta = -(2b/pi)x/(x^2+h^2), largest rate -e.d_e u = |d_x u_2|/2
x = np.linspace(-10, 10, 200001); print('shear of an arctan front: max over z, e of -e.d_e u divided by the largest gradient = %.4f' % (np.max(np.abs(x/(x*x+1)))/2))
