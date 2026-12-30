# Curated by Paata Ivanisvili
# Pointwise check of the wedge identities (weight 1 and weight 2) with an arbitrary entire function gamma and random values.
import cmath, random
random.seed(3)
def rc(a=1.): return complex(random.gauss(0, a), random.gauss(0, a))
gc = [rc(), rc(.5), rc(.2), rc(.05)]
g = lambda t: sum(c*t**(k+1) for k, c in enumerate(gc))
kap = lambda s, t: t*g(t)-s*g(s)-(t-s)*g(s+t)
mx = [0, 0]
for _ in range(200):
    z, zb, u, C = rc(), rc(), rc(), rc(.3); Lam = {}
    E = lambda t: cmath.exp(t*C)
    def L(t):
        k = (round(t.real, 12), round(t.imag, 12))
        if k not in Lam: Lam[k] = rc()
        return Lam[k]
    LL = lambda s, t: E(s+t)*(s*g(s)-t*g(t)-(s-t)*u)            # {Lam_s,Lam_t}
    zL = lambda t: E(t); zbL = lambda t: -t*(g(t)-u)*E(t)       # {z,Lam_t}, {zb,Lam_t}
    s, s1, r = rc(), rc(), rc(); t = s+s1; T = t+r; s2 = s1+r
    mx[0] = max(mx[0], abs(LL(s, s1)+(s-s1)/t*zbL(t)+kap(s, s1)*zL(t)))
    RL = L(s)*LL(s1, r)+(s-s1)/t*zb*LL(t, r)+kap(s, s1)*z*LL(t, r)   # {R_{s,s1},Lam_r}
    B2 = zb*zL(T)+z*zbL(T); B3 = zb*zbL(T)                        # {z zb,Lam_T}, {zb^2/2,Lam_T}
    B4 = L(s)*zL(s2)+z*LL(s, s2); B5 = L(s)*zbL(s2)+zb*LL(s, s2)  # {z Lam_s,Lam_s2}, {zb Lam_s,Lam_s2}
    I1, I1b = z*E(T), zb*E(T)
    c1 = -(kap(s1, r)*kap(s, s2)+kap(s, s1)*kap(t, r))
    c2 = kap(s1, r)*(s-s2)/T-(s1-r)/s2*kap(s, s2)-(s-s1)/t*kap(t, r)+(t-r)/T*kap(s, s1)
    J = B4+kap(s, s2)*I1+(s-s2)/T*(B2-I1b)
    bd = -kap(s1, r)*(B4+(s-s2)/T*B2)-(s1-r)/s2*(B5+(s-s2)/T*B3)-(s-s1)/t*(t-r)/T*B3-kap(s, s1)*(t-r)/T*B2
    mx[1] = max(mx[1], abs(J-L(s)*E(s2)), abs(RL-(c1*I1+c2*I1b+bd)))
print("weight 1 identity (4):", mx[0], "  weight 2 identity:", mx[1])
