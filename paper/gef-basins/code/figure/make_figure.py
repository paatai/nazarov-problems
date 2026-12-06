"""Figure 1 of the paper (floating point; illustration only, not part of any proof).
Draws the certified walls, boxes and disks of Propositions D and B together with numerically traced separatrices
of g_D(z) = (z^2 - 41/20) exp(z^4/5) and g_B(z) = z exp(z), and writes TikZ code to fig_tikz.tex.
Usage: python3 make_figure.py"""
import numpy as np

C, B = 41 / 20, 1 / 5


def grad_D(z):
    L = 2 * z / (z * z - C) + 4 * B * z ** 3
    return np.conj(L) - z


def grad_B(z):
    return np.conj(1 / z + 1) - z


def trace(grad, z0, sign, stop, ds=1e-3, nmax=200000):
    """RK4 for dz/ds = sign * grad U / |grad U| from z0 until stop(z)."""
    def v(q):
        g = sign * grad(q)
        return g / abs(g)
    z, pts = z0, [z0]
    for _ in range(nmax):
        k1 = v(z); k2 = v(z + ds / 2 * k1); k3 = v(z + ds / 2 * k2); k4 = v(z + ds * k3)
        z = z + ds / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
        pts.append(z)
        if stop(z):
            break
    return np.array(pts)


def load(name):
    A = np.loadtxt("../walls/" + name)
    return A[:, 0] + 1j * A[:, 1]


def coords(P, step):
    idx = list(range(0, len(P), step))
    if idx[-1] != len(P) - 1:
        idx.append(len(P) - 1)
    return " ".join("(%.3f,%.3f)" % (P[k].real, P[k].imag) for k in idx)


def rect(x0, x1, y0, y1):
    return "(%.3f,%.3f) rectangle (%.3f,%.3f)" % (x0, y0, x1, y1)


out = []
# ---------------- panel (a): double edge of g_D ----------------
ys, z0, rz = 0.26777, 1.43178, 0.15
a = np.sqrt(C)
W = load("wall_D.txt")
sepR = trace(grad_D, 1j * 0.2677668 + 1e-6, -1, lambda q: abs(q - a) < 0.01)
sepR = np.append(sepR, a)
sepL = -np.conj(sepR)
out.append(r"\begin{tikzpicture}[x=2.15cm,y=2.15cm]")
out.append(r"\draw[black!25,thin] (-1.68,0)--(1.68,0); \draw[black!25,thin] (0,-0.45)--(0,0.45);")
for P in (W, np.conj(W)):
    out.append(r"\draw[black!55,thin] plot coordinates {%s};" % coords(P, 8))
out.append(r"\draw[black!55,thin] (0.01,-0.288)--(0.01,0.288);")
for c in (z0, -z0):
    out.append(r"\draw[black!55,thin] (%.5f,0) circle (%.3f);" % (c, rz))
for s in (1, -1):
    out.append(r"\draw[black!55,thin] %s;" % rect(-0.01, 0.01, s * ys - 0.02, s * ys + 0.02))
for P in (sepR, sepL, np.conj(sepR), np.conj(sepL)):
    out.append(r"\draw[thick] plot coordinates {%s};" % coords(P, 25))
out.append(r"\fill (%.4f,0) circle (0.022) (%.4f,0) circle (0.022);" % (a, -a))
out.append(r"\draw (0,0) circle (0.022);")
for s in (1, -1):
    out.append(r"\draw (-0.03,%.4f)--(0.03,%.4f) (0,%.4f)--(0,%.4f);" % (s * 0.26777, s * 0.26777, s * 0.26777 - 0.03, s * 0.26777 + 0.03))
out.append(r"\node[below] at (%.3f,-0.03) {\small $a_+$}; \node[below] at (%.3f,-0.03) {\small $a_-$};" % (a, -a))
out.append(r"\node[above right] at (0.0,0.27) {\small $s_+$}; \node[below right] at (0.0,-0.27) {\small $s_-$};")
out.append(r"\node[above] at (0.75,0.36) {\small $W_+$}; \node[below] at (0.75,-0.36) {\small $W_-$};")
out.append(r"\end{tikzpicture}")
out.append(r"\par\medskip")
# ---------------- panel (b): bridge of g_B ----------------
s0, m0, rm = -0.61803, 1.61803, 0.4
sst = (1 - np.sqrt(5)) / 2
mst = (1 + np.sqrt(5)) / 2
W1, W2 = load("wall_B1.txt"), load("wall_B2.txt")
up = trace(grad_B, sst + 1e-6j, +1, lambda q: abs(q - mst) < 0.005)
up = np.append(up, mst)
out.append(r"\begin{tikzpicture}[x=1.95cm,y=1.95cm]")
out.append(r"\draw[black!25,thin] (-1.45,0)--(2.2,0); \draw[black!25,thin] (0,-1.15)--(0,1.15);")
for P in (W1, W2):
    out.append(r"\draw[black!55,thin] plot coordinates {%s};" % coords(P, 8))
out.append(r"\draw[black!55,thin] (%.5f,0) circle (%.3f);" % (m0, rm))
out.append(r"\draw[black!55,thin] %s;" % rect(s0 - 0.05, s0 + 0.05, -0.05, 0.05))
for P in (up, np.conj(up)):
    out.append(r"\draw[thick] plot coordinates {%s};" % coords(P, 25))
out.append(r"\draw[thick,dashed] (-1.45,0)--(%.4f,0)--(0,0);" % sst)
out.append(r"\fill (0,0) circle (0.022);")
out.append(r"\draw (%.4f,0) circle (0.022);" % mst)
out.append(r"\draw (%.4f,-0.03)--(%.4f,0.03) (%.4f,0)--(%.4f,0);" % (sst, sst, sst - 0.03, sst + 0.03))
out.append(r"\node[below right] at (0,0) {\small $0$}; \node[below left] at (%.3f,0) {\small $s$};" % sst)
out.append(r"\node[below right] at (%.3f,0) {\small $m$};" % mst)
out.append(r"\node[above left] at (0.25,1.0) {\small $W_1$}; \node[below] at (0.45,0.72) {\small $W_2$};")
out.append(r"\end{tikzpicture}")
open("fig_tikz.tex", "w").write("\n".join(out) + "\n")
print("separatrix of g_D: %d points, ends at %s; ascending separatrix of g_B: %d points, ends at %s" % (
    len(sepR), np.round(sepR[-1], 4), len(up), np.round(up[-1], 4)))
print("max Im of the g_B loop: %.4f; min Re: %.4f" % (up.imag.max(), up.real.min()))
