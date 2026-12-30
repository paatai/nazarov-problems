# Curated by Paata Ivanisvili
# Lemma 3 / main term: sum_{n>=1} n^{-s} e(-nu), s = sigma + i b, equals Li_s(e(-u)); compare with |Gamma(1-s)| (2 pi u)^{sigma-1} e^{-pi b/2} <= g(b)(2 pi u)^{sigma-1}
from mpmath import mp, polylog, gamma, exp, pi, sqrt, mpf, mpc
mp.dps=30
for (sig,b) in [(0.2,0.5),(0.2,1.5),(0.5,3.0),(0.05,2.0)]:
    for u in [1e-1,1e-3,1e-6,1e-9]:
        s=mpc(sig,b); z=exp(-2j*pi*mpf(u))
        L=abs(polylog(s,z)); G=abs(gamma(1-s))*(2*pi*u)**(sig-1)*exp(-pi*b/2); g=sqrt(pi*(1+2*pi*b))*exp(-pi*b)*(2*pi*u)**(sig-1)
        Lw=abs(polylog(s,1/z))
        print(f"sigma={sig} b={b} u={u:g}: |Li|={float(L):.6g}  exact main={float(G):.6g}  bound g={float(g):.6g}   (wrong side |Li(conj)|={float(Lw):.4g})")
