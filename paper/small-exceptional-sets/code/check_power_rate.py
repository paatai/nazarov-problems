# Curated by Paata Ivanisvili
# Test of all inequalities "for large Z" in Section 9 of paper/small-exceptional-sets, version 2 (power rate).
# All quantities are compared through logarithms, so that Q = exp(theta) does not overflow.
# The paper does not depend on this program.
from mpmath import mp, mpf, log, sqrt, e, pi, ceil
mp.dps = 60
def run(A, CZ, logZ, betas, verbose=False):
    """A = constant of Nazarov's theorem, CZ = constants of the two quoted inequalities, returns list of failures"""
    Z = mpf(10)**logZ; fails = []
    for b in betas:
        C0=log(2*A); C1=log(32*A); C2=C1+2; Cs=2*sqrt(2*log(2*A)+4)
        r=b**2/(8*Cs**2); sig=b/(32*C2); kap=sig/8; H=mpf(2)**18/kap**2
        Gam=max(4*C0,2*log(2/kap)); N=16*C2*Gam/b; D=288*C1*(1+Gam)/b; eps=1/(8*(N+2)); lA=log(A/eps)
        l=log(e/b); th=Z*b**-4*l**3; lQ=th; Ms=Z**2*b**-5*l**3; Ss=Gam*Ms/sig; ls=Z/b; Mp=Z**3*b**-7*l**5
        eta1=Z**-3*b**14*l**-9; rho=eta1/Z; eta2=1/(Z*Mp); x1=Z**-9*b**21*l**-14
        n=Z**4*b**-8                       # n_1(beta) with C(Z)=Z^4
        C11=max(mpf(32),4*(C1+1),C1+4); m0=150*C0*D/sig+3
        z1=sig/(100*(2*C11+1)*D)            # zeta in Lemma 9.6; 2*C11 is the growth constant at regular points
        def ck(name,ok):
            if not ok: fails.append((name,float(log(1/b,10))))
        ck("Q>=128/kappa", lQ>=log(128/kap)); ck("K", 2*lQ>=log(H*(C1+2+log(32/kap))**2/(2*r)))
        ck("4r+2rho", 4*r+2*rho<=0.5); ck("x1<=rho", x1<=rho)
        ck("lengths<=r/8", log(C2)-mpf(9)/8*lQ<=log(r/8)); ck("Q powers of 2", lQ*mpf(5)/32>=log(2) and lQ*mpf(17)/32>=log(C2)/4)
        ck("margins", log((N+1))-lQ<=log(r/2)); ck("half lengths<=1/Q", log(C2)-mpf(15)/8*lQ<=-lQ)
        for M in [Ms,Ms*10**6,Ms*mpf(10)**40]:
            # Lemma 9.5: the degree is at most 8/theta*(4*C11*2^l*D*M+M+1)+1; check degree*log(A/eps)<=2^l*D*M/2
            for ll in (2,10):
                X=mpf(2)**ll*D*M; N1=8/th*(4*C11*X+M+1)+1
                ck("L9.5 degree", N1*lA<=X/2)
            for y in [sig*M/2, D*M]:
                # Lemma 9.6
                N1=((8*C11+2)*D*M+1)/(th/8-log(2))+1; ck("L9.6 degree<=DM", N1<=D*M); m=12*D*M
                lRd=log(y/(50*M))-mpf(11)/4*lQ                     # log(R/delta_2)
                ck("L9.6 tail", log(6)+lRd<=log(z1/2)); ck("L9.6 BR<=delta2", log(4/z1)+lRd<=0)
                eta=4*eta1/z1**2; ck("L9.6 eta<=1/2", eta<=0.5); ck("h", lRd-log(3)<=log(mpf(1)/32))
                Lam=log(12)-lRd; ck("Lam<=3theta", Lam<=3*th)
                ck("L9.6 final", log(2)+CZ*(log(e*m)+Lam+4*m*eta*Lam**2)<=mpf('0.03')*y)
                ck("L9.6 sum", log(2)<=mpf('0.02')*y)
                # Lemma 9.7
                ck("L9.7 kernel", lQ/8>=log(sqrt(H)*(2*C11*D+D+1))); ck("L9.7 sum", log(15*D*M)<=mpf('0.18')*y)
                # Lemma 9.8
                ck("L9.8 peak", lQ/16>=log(sqrt(H)*(2*C11*D+2))); ck("L9.8 growth", 2*log(2*C11*D)+log(H)/2-log(4)-mpf(3)/16*lQ<=0)
                N2=(8*(4*(2*C11+2)*D*M+M+2*D*M+1))/th+1
                ck("L9.8 terms", m0*N2*lA<=kap*M/4); ck("L9.8 error", log(m0)-2*D*M<=-2*kap*M and 2*kap*M<=y/2*(1+mpf(10)**-40)); ck("L9.8 kappa M", kap*M>=40)
        # early stage
        ck("Sigma_a<=2Sigma_*", Ms<=Ss); ck("M_+ large", 2*Ss<=Mp and 2*C0*Ss+log(2*Ss)<=D*Mp/2)
        ck("n: j_*>=3", n>8*D*Ss); ck("n: theta+log(en)", th+log(e*n)<=b*n/Z); ck("n: M_+<=C_2 n", Mp<=C2*n); ck("n: b exists", b*n/2>=Gam*Ms and ls<=b*n/8)
        N1=((8*C11+2)*D*Mp+1)/(th/8-log(2))+1
        ck("L9.9 terms", 2*Ss+6*D*Ss/C0+N1<=Mp); ck("eta2<=1/100", eta2<=0.01)
        ck("L9.9 local theorem", log(2)+CZ*(1+1/Z)*log(e*Mp)**14+log(16)<=ls); ck("L9.9 error", -D*Mp<=-ls and D*Mp>=log(16))
        ck("L9.9 kernel", mpf(3)/8*lQ>=log(sqrt(5*H*Mp)*(2*C11*D+2)))
        # path
        ck("ls<=Gam Ms/8", ls<=Gam*Ms/8); ck("ls<=sig Ms/2", ls<=sig*Ms/2); ck("ls<=D Ms/2", ls<=D*Ms/2)
        ck("end", eta2*rho/8>x1)
        # coarsest scale
        z2=3*b/(16*C1); eta=16*rho/z2**2; ck("L9.11 eta", eta<=0.5); ck("L9.11 outside", log(10*(C1+1)/r*b/8)-3*lQ<=log(b/16))
        Lam=log(24/b)+3*lQ; ck("L9.11 Lam", Lam<=4*th); ck("L9.11 final", CZ*(log(e*n)+Lam+n*eta*Lam**2/(r/2))<=b*n/2)
        ck("L9.11 h", log(b/24)-3*lQ<=log(r/2*mpf('0.5')/32))
        ck("end of proof", log(6*Cs)+mpf(5)/2*log(n)<=b*n)
    return fails
betas=[mpf(1)/2,mpf('0.3'),mpf('0.1'),mpf('0.01')]+[mpf(10)**-k for k in (3,5,8,13,20,35,60,100,200,400,1000)]
for A in (mpf(2),mpf(316)):
    for CZ in (mpf(10),mpf(10)**4,mpf(10)**8):
        for logZ in range(5,90):
            f=run(A,CZ,logZ,betas)
            if not f: break
            last=f
        print("A=%s quoted constants=%s: all inequalities hold for Z=10^%d (and for the larger ones tested: %s); last failing before that: %s"%(mp.nstr(A,4),mp.nstr(CZ,3),logZ,all(not run(A,CZ,logZ+k,betas) for k in (1,5,20)),sorted(set(x[0] for x in last))))
