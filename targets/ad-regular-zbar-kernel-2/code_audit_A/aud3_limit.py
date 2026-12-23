# Curated by Paata Ivanisvili
"""Hostile audit A, part 3: the link between the discrete quantity h_Q of Section 5 and the density h of Theorem B.
The limit in Lemma 5.7 gives h_* = -(pi^2/3) h_0.  Tests:
(i)  a segment of density D and direction alpha, cut into cells of random length (ratio up to 3), atom at a random point of the cell:
     h_Q for Q in the middle must tend to -(pi^2/3) D^2 e^{-4 i alpha}, independently of the choice of cells and points;
(ii) the rings of Theorem A (reflectionless, h not constant): for an arc Q of the unit circle h_Q must tend to
     -(pi^2/3) (e^{-4 i alpha})_Q, and U_Q to 0;
(iii) a triple of equal lines at 60 degrees (reflectionless, h not constant): the same on each line;
(iv) two parallel lines (not reflectionless): U_Q takes two values, -+ i pi D e^{-3 i alpha}."""
import numpy as np
rng = np.random.default_rng(3)
def sums(z, m, idx, block=400):
    u = np.zeros(len(idx), complex); v = u.copy(); k = u.copy()
    for a in range(0, len(idx), block):
        I = idx[a:a+block]; d = z[I, None]-z[None, :]; r = np.arange(len(I)); d[r, I] = 1; c = 1/d; K = np.conj(d)*c*c; c[r, I] = 0; K[r, I] = 0
        u[a:a+block] = K@m; v[a:a+block] = c@m; k[a:a+block] = (K*c)@(m*m)
    return u, v, k
def hq(z, m, idx):
    u, v, k = sums(z, m, idx); w = m[idx]; w = w/w.sum(); U, V, G = np.sum(w*u), np.sum(w*v), np.sum(w*(u*v-k)); return U, V, G-U*V
def cells(L, n):
    """random partition of [-L/2, L/2] into about n cells of comparable length, atom at a random point of the middle half"""
    l = rng.random(n)*2+1; l *= L/l.sum(); e = np.concatenate([[0], np.cumsum(l)])-L/2; return e[:-1]+l*(.25+.5*rng.random(n)), l
print("(i) segment, D = 1.3, alpha = 0.4: h_Q against", np.round(-np.pi**2/3*1.69*np.exp(-1.6j), 5))
for n in (1000, 4000, 16000, 64000):
    x, l = cells(40.0, n); idx = np.where(abs(x) < 1)[0]; U, V, h = hq(np.exp(.4j)*x, 1.3*l, idx); print("   atoms %6d in Q %5d  h_Q = %s   error %.4f" % (n, len(idx), np.round(h, 5), abs(h+np.pi**2/3*1.69*np.exp(-1.6j))))
print("(ii) rings: h_Q and U_Q on the arc 0.3 < arg z < 0.3+s of the unit circle")
q = (3-5**.5)/2
for M in (2000, 8000, 32000):
    zs, ms = [], []
    for i in range(9):
        r = q**i; n = max(int(M*r), 24); x, l = cells(2*np.pi, n); zs.append(r*np.exp(1j*(x+np.pi))); ms.append(r*l)
    z, m = np.concatenate(zs), np.concatenate(ms); t = np.angle(z[:M]) % (2*np.pi)
    for s in (.25, 1.0):
        idx = np.where((t > .3) & (t < .3+s))[0]; U, V, h = hq(z, m, idx); a = np.linspace(.3, .3+s, 20001)+np.pi/2; ex = -np.pi**2/3*np.mean(np.exp(-4j*a)); print("   atoms %6d, s = %.2f: |U_Q| = %.4f, h_Q = %s, expected %s, error %.4f" % (len(z), s, abs(U), np.round(h, 4), np.round(ex, 4), abs(h-ex)))
print("(iii) three lines at 60 degrees, Q on one of them, 1 < distance to the centre < 1.5")
for n in (4000, 16000):
    zs, ms = [], []
    for j in range(3):
        x, l = cells(60.0, n); zs.append(x*np.exp(1j*np.pi*j/3)); ms.append(l)
    z, m = np.concatenate(zs), np.concatenate(ms)
    for j in range(3):
        w = z*np.exp(-1j*np.pi*j/3); idx = np.where((abs(w.imag) < 1e-9) & (w.real > 1) & (w.real < 1.5))[0]; U, V, h = hq(z, m, idx); ex = -np.pi**2/3*np.exp(-4j*np.pi*j/3); print("   line %d: |U_Q| = %.4f, h_Q = %s, expected %s, error %.4f" % (j, abs(U), np.round(h, 4), np.round(ex, 4), abs(h-ex)))
print("(iv) two parallel lines at distance 0.2, D = 1/2: U_Q on the two lines, expected -+ i pi/2 =", np.round(np.pi/2, 4))
x1, l1 = cells(80.0, 32000); x2, l2 = cells(80.0, 32000); z = np.concatenate([x1, x2+.2j]); m = np.concatenate([l1, l2])/2
for nm, I in (("lower", np.arange(32000)), ("upper", np.arange(32000, 64000))):
    idx = I[abs(z[I].real) < 1]; print("   %s: U_Q = %s, h_Q = %s" % (nm, np.round(hq(z, m, idx)[0], 4), np.round(hq(z, m, idx)[2], 4)))
