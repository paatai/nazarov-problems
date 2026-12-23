# Curated by Paata Ivanisvili
"""Paper audit 2 (evidence only): side lengths, areas and inequalities of Sections 5, 6, 8 and 9 on random convex polygons with the given angles."""
import numpy as np
rng = np.random.default_rng(5); r2, r3 = np.sqrt(2), np.sqrt(3); S = lambda d: np.sin(np.radians(d)); C = lambda d: np.cos(np.radians(d))
def sample(al, n=4000):
    k = len(al); assert sum(al) == 180*(k-2); th = np.cumsum([0]+[180-a for a in al[1:]]); U = np.array([C(th), S(th)]); out = []
    while len(out) < n:                                              # free sides at random (many scales), the first two sides from the closing equations
        free = np.exp(rng.uniform(-6, 6, (20000, k-2))); two = np.linalg.solve(U[:, :2], -(free@U[:, 2:].T).T).T; s = np.hstack([two, free]); out += list(s[(two > 0).all(1)])
    s = np.array(out[:n]); s /= s.sum(1, keepdims=True); A = sum(s[:, i]*s[:, j]*S(th[j]-th[i]) for i in range(k) for j in range(i+1, k))*2/r3
    return s.T, A
eq = lambda a, b: (np.abs(a-b) <= 1e-9*(np.abs(a)+np.abs(b)+1e-3)).all()
def rep(name, *tests): assert all(bool(np.all(t)) for t in tests), (name, [bool(np.all(t)) for t in tests]); print("  ok:", name)
for y in (125, 140, 150, 163):
    (ab, bb, by, yz, za), _ = sample((120, 60, 60, y, 300-y)); rep("P1 y=%d" % y, bb > ab, bb > za, bb > yz, bb > by)
(s1, s2, s3, s4, s5), _ = sample((60, 90, 120, 150, 120)); rep("P2", eq(s1, s4+(r3*s3+s5)/2), eq(s2, (r3*s5-s3)/2), s1 > s4, 1.5*s5+r3/2*s3 > s2, 1.5*s5+r3/2*s3 > r3*s3)   # the last two with s4 = s5
(s1, s2, s3, s4, s5), _ = sample((60, 90, 150, 120, 120)); rep("P3", eq(s1, s4+(s3+s5)/2), eq(s2, r3/2*(s5-s3)), s5 > s3, s1 > s3, s1 > s4)
ang = dict(a=30, b=90, c=120, d=135, e=165)
def pent(order): s, _ = sample(tuple(ang[x] for x in order)); L = {}; [L.update({order[i]+order[(i+1) % 5]: s[i], order[(i+1) % 5]+order[i]: s[i]}) for i in range(5)]; return L
L = pent("abdec"); rep("P4 abdec", eq(L["ca"], 2*L["bd"]+r2*L["de"]+L["ec"]), eq(L["ab"], r2/2*L["de"]+r3/2*(L["ec"]+L["ca"])), L["ca"] > L["ce"], L["ab"] > L["ce"])
L = pent("abedc"); rep("P4 abedc", eq(L["ca"], 2*L["be"]+2*C(15)*L["de"]+L["dc"]), eq(L["ab"], S(15)*L["de"]+r3/2*(L["dc"]+L["ca"])), L["ca"] > L["cd"], L["ab"] > L["cd"])
L = pent("abecd"); rep("P4 abecd", eq(L["ab"], S(15)*L["ec"]+C(15)*L["cd"]+r3/2*L["da"]), eq(L["da"], 2*L["be"]+2*C(15)*L["ec"]+2*S(15)*L["cd"]), L["da"] > L["ec"], L["ab"] > L["ec"], L["ab"] > L["cd"])
L = pent("abdce"); rep("P4 abdce", eq(L["ab"], r2/2*L["dc"]+C(15)*L["ce"]+r3/2*L["ea"]), eq(L["bd"], S(15)*L["ce"]+L["ea"]/2-r2/2*L["dc"]), ~((L["ab"] <= L["cd"]) & (L["ce"] < L["ea"])))
L = pent("abcde"); rep("P4 abcde", eq(L["ab"], r3/2*L["cd"]+C(15)*L["de"]+r3/2*L["ea"]), ~((L["ea"] >= L["de"]) & (L["ab"] <= L["de"])))
L = pent("abced"); rep("P4 abced", eq(L["ab"], r3/2*L["ce"]+C(15)*L["ed"]+r3/2*L["da"]), eq(L["da"], 2*L["bc"]+L["ce"]+2*S(15)*L["ed"]), L["ab"] > L["ed"])
s, _ = sample((60, 60, 90, 150)); rep("(60,60,90,150)", eq(s[0], 2*s[1]-s[3]), eq(s[2], r3*(s[1]-s[3])), s[1] > s[3], s[0] > s[3])
s, _ = sample((60, 40, 160, 100)); rep("(60,40,160,100)", eq(s[3]*S(60), s[1]*S(40)+s[2]*S(20)), s[0] > 1.1*(s[1]+s[2]))
for t in (7, 30, 50, 60, 80, 90, 111, 150):
    (a, b, c, d), A = sample((60, t, 120, 180-t)); T, q = a+d, b-c; X, Y = T+q, T-q; al = (1+1/(r3*np.tan(np.radians(t/2))))/2; be = (1-np.tan(np.radians(t/2))/r3)/2
    rep("(60,%d,120,%d)" % (t, 180-t), eq(A, a*d+b*c), eq(3*A, X*Y), eq(a+c, al*Y), eq(b-d, (al-1)*Y), eq(a-c, be*X), eq(b+d, (1-be)*X))
s, A = sample((60, 90, 90, 120)); u = s[3]/2; x = s[2]/u; rep("(60,90,90,120)", eq(s[0]/u, x+1), eq(s[1]/u, 0*x+r3), eq(A/u**2, 4*x+2))
s, A = sample((60, 30, 150, 120)); u = s[3]; x = s[2]/u; rep("(60,30,150,120)", eq(s[0]/u, x+2), eq(s[1]/u, 0*x+r3), eq(A/u**2/(x+1), 0*x+2))
s, A = sample((30, 90, 120, 120)); x = s[1]; z = s[0]/r3; rep("(30,90,120,120)", eq(s[2], z-x), eq(s[3], z+x), eq(A, z*z+2*x*z-x*x))
