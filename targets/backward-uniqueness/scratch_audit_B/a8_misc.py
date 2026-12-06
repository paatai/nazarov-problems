"""Misc numerical claims of constructor_B (evidence only):
(1) Lemma 3.4 remark: min_c rho(c)/min(c^2,1) = 5/4 at c = 1 (closed form of rho).
(2) Sec. 6 remark: 'delta ~ 0.105 already gives Lip <= 1/4' for the T1 curve (exact one-parameter formula, Lemma 3.3)."""
import numpy as np
from scipy.integrate import quad

def rho(b):
    b = abs(b)
    if b >= 2: return 1.5
    R = 0.25*((2-b)*(1+0.5*np.cos(np.pi*b)) + 1.5/np.pi*np.sin(np.pi*b))
    return 2*(0.75-R)
cs = np.linspace(1e-4, 3, 300001)
q = np.array([rho(c) for c in cs]) / np.minimum(cs**2, 1)
print(f"(1) min rho/min(c^2,1) = {q.min():.6f} at c = {cs[q.argmin()]:.4f}")

psi = lambda w: np.cos(np.pi*w/2)**2 if abs(w) <= 1 else 0.0
dpsi = lambda w: -(np.pi/2)*np.sin(np.pi*w) if abs(w) <= 1 else 0.0
def Gt(w, d):
    if abs(w) > 1: return 0.0
    e = np.exp(d*w); return ((1-e)/d)*psi(w) + e*dpsi(w)
def RG(b, d):
    return 0.0 if b >= 2 else quad(lambda w: Gt(w, d)*Gt(w-b, d), b-1, 1, limit=400)[0]
def lip(d):
    G0 = RG(0.0, d); best = d*np.sqrt(G0/0.75)
    for h in np.logspace(-4, 3, 700):
        a = np.exp(-h); b = d*h
        num = (1-a)**2*G0 + a*2*(G0-RG(b, d)); den = (1-a)**2*0.75 + a*rho(b)
        best = max(best, d*np.sqrt(num/den))
    return best
for d in [0.0625, 0.09, 0.1, 0.105, 0.11]:
    print(f"(2) delta={d}: exact sup Lipschitz ratio of T1 curve ~ {lip(d):.4f}")
