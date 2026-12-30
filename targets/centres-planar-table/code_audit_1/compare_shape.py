# Curated by Paata Ivanisvili
# N121, audit 1: distance between the polygons found by the optimisers and the bodies K_{k4}, K_{k3}, K_6 of the text.
import numpy as np, math
from random_test_partI_lib import eta
def Kk(k, N=4000):
    e = eta(k, 0.); c = e*(k-e); y = np.linspace(0, e, N); x = math.sqrt(1-e*e)+c*(np.arccosh((k-y)/c)-math.acosh((k-e)/c)); a = np.linspace(math.asin(e), math.pi-math.asin(e), 2*N)
    R = np.stack([x, y], 1); return np.r_[R, np.stack([np.cos(a), np.sin(a)], 1), (R*[-1, 1])[::-1]]
def K6(N=4000):
    from scipy.optimize import brentq
    p = brentq(lambda p: p+2*math.sin(p)+math.cos(p)*math.log((1+math.sin(p))/math.cos(p))-math.pi, .5, 1.2); t = np.linspace(-p, p, N); B = math.cos(p); tm = (t[1:]+t[:-1])/2; dt = t[1]-t[0]
    r = (1+B/np.cos(tm)**2)*dt; return np.r_[[[0, 0]], np.cumsum(np.stack([np.cos(tm), -np.sin(tm)], 1)*r[:, None], 0)]
def dist(P, C):            # largest distance of the vertices of P to the closed curve C, and of C to the polygon P
    def seg(p, A, B): d = B-A; t = np.clip(((p-A)*d).sum(1)/np.maximum((d*d).sum(1), 1e-30), 0, 1); return np.min(np.hypot(*(p-A-t[:, None]*d).T))
    return max(seg(p, C, np.roll(C, -1, 0)) for p in P), max(seg(p, P, np.roll(P, -1, 0)) for p in C[::40])
for case, C in ((4, Kk(0.38900467694)), (2, Kk(0.38900467694)), (3, Kk(0.77724677513))):
    P = np.load(f'/tmp/polish_{case}_2.npy'); print(f'case ({case}): vertices to K_k {dist(P, C)[0]:.4f}, K_k to polygon {dist(P, C)[1]:.4f}; lowest vertices', np.round(P[np.argsort(P[:, 1])[:4]], 4).tolist())
P = np.load('/tmp/polish_6_2.npy'); C = K6(); W = np.roll(P, -1, 0); l = np.hypot(*(W-P).T); i = l.argmax(); mid = (P[i]+W[i])/2; P2 = P-mid; C2 = C-(C[0]+C[-1])/2
print(f'case (6): longest edge {l[i]:.4f} (a6 = {np.hypot(*(C[-1]-C[0])):.4f}), direction {math.degrees(math.atan2(*(W[i]-P[i])[::-1])):.3f} deg, vertices to K_6 {dist(P2, C2)[0]:.4f}, K_6 to polygon {dist(P2, C2)[1]:.4f}')
