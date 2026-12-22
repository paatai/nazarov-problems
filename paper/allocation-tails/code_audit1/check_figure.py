# Curated by Paata Ivanisvili
# Paper audit 1. Figure 2(b): sum of the three main terms of Lemma 5.4 with lambda = 0, g_j = 1.2 (coordinate s): positions of the zero and of the saddle,
# and the ascending curves that start at s = -2.2 + i h for the four heights of the figure (h = .07, .25, .55, .95).
import numpy as np
from scipy.optimize import brentq
from scipy.integrate import solve_ivp
g = 1.2; r = 2**-.1
P = lambda s: np.exp(g*s)+np.exp((4-1j*r)*g*s-s*s)+np.exp((4+1j*r)*g*s-s*s)
dP = lambda s: g*np.exp(g*s)+((4-1j*r)*g-2*s)*np.exp((4-1j*r)*g*s-s*s)+((4+1j*r)*g-2*s)*np.exp((4+1j*r)*g*s-s*s)
print("zero on the axis: %.3f (figure 1.42), saddle: %.3f (figure 1.06)" % (brentq(lambda x: P(x).real, 1.2, 1.7), brentq(lambda x: (dP(x)/P(x)).real, .5, 1.35)))
f = lambda t, z: (lambda q: [q.real, -q.imag-2*z[1]])(dP(z[0]+1j*z[1])/P(z[0]+1j*z[1]))
ev = lambda t, z: z[1]-2.5
ev.terminal = True
fig = {.07: (1.41, .64), .25: (1.41, .64), .55: (1.42, .65), .95: (1.42, .65)}
for h, (a, b) in fig.items():
    S = solve_ivp(f, (0, 60), [-2.2, h], events=ev, rtol=1e-10, atol=1e-12, max_step=.01); i = np.argmin(abs(S.y[0]-a)+abs(S.y[1]-b)); print("h = %.2f: end (%.2f, %.2f) (figure (2.37, 2.50)); distance of the curve from the plotted point (%.2f, %.2f): %.3f" % (h, S.y[0, -1], S.y[1, -1], a, b, np.hypot(S.y[0, i]-a, S.y[1, i]-b)))
