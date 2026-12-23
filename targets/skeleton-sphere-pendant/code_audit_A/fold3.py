# N = 3, dedicated scan next to the fold set: after rotations and a reflection every configuration with a maximum at 0 is
#   p(z) = 1 + alpha z^2 + beta z^3,  0 <= alpha < 3/2,  0 <= arg beta <= pi/2 ;  fold set: alpha = 3/2.
# Map (3) occurs iff a vertex of degree 2 occurs.  Grid in beta, alpha = 3/2 - eta.
import numpy as np, subprocess, collections
R = np.geomspace(.05, 100, 34); T = np.pi/2*(1-np.concatenate([[1e-3, 3e-3, .01, .03, .06], np.linspace(.1, .999, 15)]))
L = []; par = []
for eta in (1e-2, 1e-3, 1e-4):
    for r in R:
        for t in T:
            b = r*np.exp(1j*t); a = 1/np.roots([1, 0, 1.5-eta, b]); L.append(" ".join("%.17g %.17g" % (z.real, z.imag) for z in a)); par.append((eta, r, t))
o = subprocess.run(["/tmp/aud069/skel2", "3", str(len(L)), "1", "-2"], input="\n".join(L), capture_output=True, text=True).stdout.split("\n")
r = [list(map(int, l.split()[1::2])) for l in o if l.startswith("M ")]
print(len(r), "configurations; (eta, M, degree at 0): count"); print(dict(sorted(collections.Counter((par[i][0], x[0], x[1]) for i, x in enumerate(r)).items())))
print("not resolved:", sum(x[0] == 0 for x in r), " minimal degree of a vertex:", min(x[2] for x in r if x[0]), " pairs of saddles with the same two ends:", sum(x[3] for x in r))
for i, x in enumerate(r):
    if x[0] == 0 or x[2] < 3: print("   ", par[i], x)
