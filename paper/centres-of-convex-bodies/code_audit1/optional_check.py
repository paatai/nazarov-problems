# Curated by Paata Ivanisvili
"""Two optional remarks of the report: sharpness of h_+ - <b,u> > w/(2d) for flat cones, and |s-i|/R > 1 in dimension 3 for flat bodies with a prescribed incentre. Evidence only."""
import sys, os, math, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.argv = ['x', '3', '0', '5']
exec(open(HERE+'/random_bodies.py').read().split("if __name__ == '__main__':")[0])
print("flat cones, height 1, base radius r: (h_+ - <b,u>)/w * 2d -> 1")
for dd in (2, 3, 4, 7):
    print("  d=%d:"%dd, ["%.5f"%(2*dd*(1-(dd+(dd-1)*math.sqrt(1+1/r**2))/(dd*(1+math.sqrt(1+1/r**2))))) for r in (1, 10, 100)])
def st(P):
    n = len(P); s = 0
    for k in range(n):
        a, c, e = P[k-1], P[k], P[(k+1) % n]; u, w = c-a, e-c; s = s+c*math.atan2(u[0]*w[1]-u[1]*w[0], u@w)/(2*math.pi)
    return s
best = max(((np.linalg.norm(st(np.vstack([[1, 0], [[math.cos(t), math.sin(t)] for t in np.linspace(a, 2*math.pi-a, 400)]]))-np.array([1, 0])), a) for a in np.linspace(1.6, 3.1, 151)))
print("plane: point (1,0) and the arc a <= theta <= 2 pi - a: largest |s-(1,0)| = %.5f at a = %.3f"%best); a = best[1]
F = np.vstack([[1, 0], [[math.cos(t), math.sin(t)] for t in np.linspace(a, 2*math.pi-a, 40)]])
for e in (.1, .03, .01):
    c, D, mw, R, rad, gauge, V, vol, S, E = data(np.vstack([np.hstack([F, np.zeros((len(F), 1))]), np.array([1-2*e, 0, 0])+e*(lambda i: np.stack([np.cos(2.4*i)*np.sqrt(1-((2*i+1)/60-1)**2), np.sin(2.4*i)*np.sqrt(1-((2*i+1)/60-1)**2), (2*i+1)/60-1], 1))(np.arange(60))]))
    i = max((c['inc'](np.array(w)) for w in ([1., 0, 0], [-1., 0, 0])), key=lambda q: np.linalg.norm(q-c['s'])); print("  dimension 3, thickness %.2f: inradius %.4f, incentre %s, |s-i|/R = %.4f"%(e, rad, np.round(i, 3), np.linalg.norm(c['s']-i)/R))
