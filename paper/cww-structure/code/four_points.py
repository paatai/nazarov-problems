# Curated by Paata Ivanisvili
"""Certificate (C1), Lemma 3.3:  -d^2Theta_R/(da dc) >= 0.16 T h,  -d^2Theta_P/(da dc) >= 0.17 T h,  h=(c-a)/2,
for a=sqrt3-T, c=sqrt3-Ty, b=a+th(c-a), (T,y,th) in [0,0.7321]x[0,1]x[0,1].  All quotients by T and h are carried out by hand.
R_a=-h^2 n/(2d^2V), P_b=-h^2 n/(2d^2U), n=mu(3-mu^2+3h^2);  R_b=h^2N/(2d^2V), P_a=h^2N*/(2d^2U),
N=a(3-a^2)-5(a^2-1)h-4ah^2-(2a^2-4)h^3-4ah^4,  N*=b(3-b^2)+5(b^2-1)h-4bh^2+(2b^2-4)h^3-4bh^4;  V=1-ah, U=1+bh, d=1+h^2."""
from scaled import *
import scaled
def mixed(C, H, T, sg):
    """sg=1: -R_ab/(hT);  sg=-1: P_ab/(hT);   half length h=TH, mu=sqrt3-TC"""
    mu = S3-T*C; h = T*H; h2 = h*h; d = 1+h2; W = d-sg*mu*h; D = 2*d*d*W; q = mu*(C*(S3+mu)+3*T*H*H)/D
    nm = 3-3*mu*mu+3*h2; nh = 6*mu*h; Dm = -2*sg*d*d*h; Dh = 8*d*h*W+2*d*d*(2*h-sg*mu)            # derivatives in mu and h
    return q+H*sg*((nm-T*q*Dm)+sg*(nh-T*q*Dh))/(2*D)
def second(C, H, T, sg):
    """sg=1: R_bb/(hT), R_b/(h^2T);  sg=-1: P_aa/(hT), P_a/(h^2T);  x = the point (a resp. b) that is kept fixed"""
    Y = C+sg*H; x = S3-T*Y; h = T*H; h2 = h*h; d = 1+h2; W = 1-sg*x*h; D = d*d*W
    q = (x*(S3+x)*Y-sg*5*(x*x-1)*H-4*x*T*H*H-sg*(2*x*x-4)*h2*H-4*x*h2*h*H)/D                       # N/(T d^2 V)
    Nh = -sg*5*(x*x-1)-8*x*h-sg*3*(2*x*x-4)*h2-16*x*h2*h; Dh = 4*h*d*W-sg*x*d*d
    return sg*q/2+sg*H*(Nh-T*q*Dh)/(4*D), q/2
def mean(C, H, T):
    mu = S3-T*C; h = T*H; d = 1+h*h; r = d.sqrt(); z = mu*h/d
    return mu*T/(r*(1+r)), (1+z)/(2*r), (1-z)/(2*r), mu*(1-2*h*h)/(4*d*d*r)                         # (sqrt3-M)/T = C + e H^2;  M_a, M_b, M_ab
def AB(T, y, t):
    w = 1-y; Hac = w/2; Hab = t*w/2; Hbc = (1-t)*w/2; Cac = (1+y)/2; Cab = 1-Hab; Cbc = 1-(1+t)*w/2
    eac, Aac, Bac, Mac = mean(Cac, Hac, T); eab, Aab, Bab, _ = mean(Cab, Hab, T); ebc, Abc, Bbc, _ = mean(Cbc, Hbc, T)
    Yab = Cab+eab*Hab*Hab; Yac = Cac+eac*Hac*Hac; Ybc = Cbc+ebc*Hbc*Hbc; u = 1-t
    r1 = (1+t)/2-w*u*u*ebc/4; r2 = u/2+w*(eab*t*t-eac)/4; H2 = w*r2/2                               # h(a,M_bc)/h, h(M_ab,M_ac)/h
    bb, b1 = second((Yab+Yac)/2, H2, T, 1); om = mixed((Yab+Yac)/2, H2, T, 1)
    A = mixed(Cac, Hac, T, 1)-r1*mixed((1+Ybc)/2, w*r1/2, T, 1)*Bbc+r2*Bac*(om*Aab-bb*Aac)-r2*T*H2*b1*Mac
    s1 = 1-t/2+w*t*t*eab/4; s2 = t/2+w*(eac-u*u*ebc)/4; H3 = w*s2/2                                # h(M_ab,c)/h, h(M_ac,M_bc)/h
    aa, a1 = second((Yac+Ybc)/2, H3, T, -1); pm = mixed((Yac+Ybc)/2, H3, T, -1)
    B = mixed(Cac, Hac, T, -1)-s1*mixed((Yab+y)/2, w*s1/2, T, -1)*Aab+s2*Aac*(aa*Bac+pm*Bbc)+s2*T*H3*a1*Mac
    return A, B
def main():
    scaled.ctx.prec = 64; st = [(T, y, t) for T in cells(0, "0.7321", 10) for y in cells(0, 1, 10) for t in cells(0, 1, 10)]; n = 0; k = 0
    while st:
        q = st.pop(); n += 1; assert n < 10**6; A, B = AB(*q)
        if A > arb("0.16") and B > arb("0.17"): k += 1; continue
        i = max(range(3), key=lambda j: float(q[j].rad())); c = arb(q[i].mid())
        for v in (hull(lo(q[i]), c), hull(c, up(q[i]))): p = list(q); p[i] = v; st.append(tuple(p))
    print("A >= 0.16 and B >= 0.17 on %d closed boxes that cover [0,0.7321]x[0,1]^2 (%d evaluations)\n(C1) CERTIFIED" % (k, n))
if __name__ == "__main__": main()
