# Curated by Paata Ivanisvili
"""N034 paper audit 1: own rigorous check of (C5) (Proposition 6.3) for the zones i=0..11, one by one, in ball arithmetic (python-flint).
Input: enclosures of T_i, Lambda_i, G_i from (C2) (chain.py of the paper), slopes K_i of the windows N_i from own_tree.py.
T_i is replaced by the midpoint of its enclosure (radius below 1e-20 T_i; the scaled functions have T-derivatives below 100, so the effect is far below the margins).
All functions are evaluated from their definitions with 400 bits at corner points; boxes are treated by monotonicity only (Lemma 2.2: R^ and |P^| increase in Y1 and
decrease in Y2, psi^ too; for b>sqrt3 the signs of R_a, P_b are those of -n<0).   Usage: python3 own_ends.py <folder of chain.py>"""
import sys
sys.path.insert(0,sys.argv[1] if len(sys.argv)>1 else "."); import chain, flint
from flint import arb
Q=chain.run(verbose=False); flint.ctx.prec=1200
S3=arb(3).sqrt(); HALF=arb(1)/2
lo=lambda x: x.lower(); up=lambda x: x.upper(); mx=lambda a,b: a if a>=b else b; mn=lambda a,b: a if a<=b else b
def Phi(x): return (arb.pi()/2).sqrt()*(x/arb(2).sqrt()).erfc()
def phi(x): return (-x*x/2).exp()
PH3=phi(S3); F3=Phi(S3)
class Zone:
    def __init__(s,i,T,rho,Lam,G,K,dm,dp,dnx,zc,zE,n=500):
        s.i,s.T,s.Lam,s.G,s.K=i,T,Lam,G,K; s.T4=T**4; s.T5=T**5; s.N=(arb(1),arb(1)) if i==0 else (1-arb(dm),1+arb(dp)); s.rho=rho; s.ye=lo(rho*(1-arb(dnx)))
        s.g=[]
        for j in range(n+1):
            z=arb(zc)+(arb(zE)-arb(zc))*j/n; z=z.mid(); s.g.append(s.graph(z))
        assert s.g[-1][2]<s.ye and all(s.g[j][0]>s.g[j+1][1]-arb("0.02") for j in range(n))
    def f(s,Y1,Y2):
        """R^, |P^|, coordinate of M, psi^ for exact points Y1>=Y2"""
        T=s.T; a=S3-T*Y1; b=S3-T*Y2; h=(b-a)/2; d=1+h*h; m=(a+b)/2/d.sqrt(); L=d.log()*3/2; q=m*m/2
        return ((1-a*h).log()-L+b*b/2-q)/s.T4,-((1+b*h).log()-L+a*a/2-q)/s.T4,(S3-m)/T,((Phi(a)+Phi(b))/2-Phi(m))/(PH3*s.T5)
    def t(s,Y): return (Phi(S3-s.T*Y)-F3)/(PH3*s.T)
    def graph(s,z):
        """for b=b(z): bounds (lam_low, lam_up, Y_low, Y_up, G_low, G_up) of lambda_{i+1}, coordinate and defect at x(b)"""
        Y2=1-2*z; o=arb(1)
        if s.i==0: R,P,y,ps=s.f(o,Y2); g=s.G/2-ps; return lo(R),up(R),lo(y),up(y),lo(g),up(g)
        R,P,y,ps=s.f(o,Y2); D=s.K-4; dl=(s.Lam-R-P)/D                                             # zero of lambda_i-g^ lies between 1 and 1-dl
        e=lo(mx(lo(1-dl),s.N[0])) if dl>0 else up(mn(up(1-dl),s.N[1])); A=(e,o) if dl>0 else (o,e); u=s.f(A[0],Y2); v=s.f(A[1],Y2)
        gg=[(1-(-(w[0]+w[1])*s.T4).exp())/s.T4 for w in (u,v)]+[(1-(-s.Lam*s.T4).exp())/s.T4]; w0=phi(S3-s.T*mx(o,e))/PH3   # weight phi/phi(sqrt3) in [1,w0]
        gl=lo(mn(mn(lo(gg[0]),lo(gg[1])),lo(gg[2]))); gu=up(mx(mx(up(gg[0]),up(gg[1])),up(gg[2]))*w0)
        G=(s.G-(1-e)*gu,s.G) if dl>0 else (s.G,s.G+(e-1)*gu)
        return lo(u[0]),up(v[0]),lo(u[2]),up(v[2]),lo(G[0]/2-v[3]),up(G[1]/2-u[3])
    def X1(s,x,side):
        """lower (side 0) / upper (side 1) bound of the coordinate of X_1(x), index of the graph point"""
        assert side==0 or (x>arb("0.02") and arb("0.02")>arb("0.09")*s.rho**4)     # then X_1(x) lies to the left of e_{i+1}; added at the merge (issue 5 of audit 2).  Side 0: ye is a valid lower bound
        n=len(s.g)-1
        if side==0:                                                      # smallest j with lam_up(j)<=x
            a,b=0,n
            if s.g[0][1]<=x: return s.g[0][2],0
            if not s.g[n][1]<=x: return s.ye,n
            while b-a>1: c=(a+b)//2; (a,b)=(a,c) if s.g[c][1]<=x else (c,b)
            return mx(s.g[b][2],s.ye),b
        a,b=0,n                                                          # largest j with lam_low(j)>=x
        if not s.g[0][0]>=x: return s.g[0][3],0
        while b-a>1: c=(a+b)//2; (a,b)=(c,b) if s.g[c][0]>=x else (a,c)
        return s.g[a][3],a
    def al(s,x): return arb(1) if s.i==0 else mx(lo(1-(s.Lam-x)/s.K),s.N[0])
    def left(s,n,x,side=2):
        """enclosure ([al,1],[bl,bu]) of the solution (a,b) for the label 2^-n at x; the bounds bl and bu do not depend on each other; side=0: only bl, side=1: only bu"""
        al=s.al(x); bl,bu=s.ye,arb(1)
        for _ in range(5):
            if side!=1: R1=up(s.f(arb(1),bl)[0]); bl=s.X1(lo(x-R1),0)[0] if n==1 else s.Lb(n-1,lo(x-R1),0)
            if side!=0: R0=lo(s.f(al,bu)[0]) if al>bu else arb(0); bu=s.X1(up(x-R0),1)[0] if n==1 else s.Lb(n-1,up(x-R0),1)
        return al,arb(1),bl,bu
    def right(s,n,x):
        """the same for the label 1-2^-n"""
        al,au,bl,bu=(s.al(x) if n==1 else s.ye),arb(1),s.ye,arb(1)
        for _ in range(5):
            w=s.f(au,bl); R1=up(w[0]); P1=up(w[1]); w=s.f(al,bu) if al>bu else None; R0=lo(w[0]) if w else arb(0); P0=lo(w[1]) if w else arb(0)
            bl,bu=s.X1(lo(x-R1),0)[0],s.X1(up(x-R0),1)[0]
            if n>1: al,au=s.Lb(-(n-1),lo(x+P0),0),s.Lb(-(n-1),up(x+P1),1)
        return al,au,bl,bu
    def Lb(s,n,x,side):
        """bound of the coordinate of X_s(x), s=2^-n (n>0) or 1-2^|n| (n<0); x is rounded to a grid of width 2^-15 to the safe side, values are stored"""
        k=int((x*32768).floor().unique_fmpz()) if side==0 else int((x*32768).ceil().unique_fmpz()); key=(n,k,side)
        if key not in s.mem: q=arb(k)/32768; al,au,bl,bu=s.left(n,q,side) if n>0 else s.right(-n,q); s.mem[key]=lo(s.f(al,bl)[2]) if side==0 else up(s.f(au,bu)[2])
        return s.mem[key]
    def Psi(s,x,j,side): c=(1-(-x*s.T4).exp())/s.T4; g=s.g[j]; return up(c*s.t(g[3])-g[4]) if side else lo(c*s.t(g[2])-g[5])
    def check(s,Lp,Lm):
        s.mem={}; one=arb(1); i=s.i; w=phi(S3-s.T*s.N[1])/PH3; y=s.f(s.N[1],s.ye)
        assert (i==0 or arb(Lp)+y[1]<s.Lam) and y[0]+arb("0.09")*s.rho**4<arb(Lm)                                     # (d)
        x=arb(s.g[0][0]).union(s.g[0][1]); c=(1-(-x*s.T4).exp())/s.T4; best=max(float(lo(c*s.t(lo(s.f(one,g[2])[2]))-(s.G+g[5])/2+s.f(one,g[3])[3])) for g in s.g[::10]); ma=best-float(up(c*s.t(s.g[0][3])-s.g[0][4]))
        r=[]
        for x,side in ((arb(Lp),0),(arb(Lm),1)):
            e=(-x*s.T4).exp(); c=(1-e)/s.T4; al,au,bl,bu=s.left(1,x); R0=lo(s.f(al,bu)[0]) if al>bu else arb(0); j=s.X1(up(x-R0),1)[1]; assert s.g[j][1]<=x
            q=s.Lam-x-lo(s.f(one,bu)[1]); cor=arb(0) if i==0 else phi(S3-s.T)/PH3*q*q/(2*(s.K-2)); D0=c*s.t(one)-s.G; tot=s.Psi(x,j,1)+2*e*s.f(one,bl)[3]+cor
            D1=max((s.Psi(x,k,0) for k in range(0,len(s.g),5)),key=float); tot=tot-D0 if side==0 else tot+D0-2*D1; ser=arb(0)
            for n in range(2,9): al,au,bl,bu=s.left(n,x) if side==0 else s.right(n,x); ser+=2**n*s.f(au,bl)[3]
            ser+=2**8*arb("0.08")*w*(au-bl)**4*arb("0.35"); r.append(float(up(tot+e*ser)))
        print("zone %2d: (a) D_1/2-D_1 at x_c >= %.5f   (b) at %s: %.5f   (c) at %s: %.5f"%(i,ma,Lp,r[0],Lm,r[1]),flush=True); assert ma>0 and max(r)<0
class Limit(Zone):
    """all zones i>=10 at once: 0<T<=T_10<3.06e-7.  The scaled functions differ from the polynomials (4.2) as follows: R^ = int_0^H k^2 Nr/(d^2 V) dk with
    |Nr-(6 Y1-10 k)|<=26 T, |1/(d^2 V)-1|<=1.6 T, so |R^-H^3(4C-H)/2|<=14 T H^3; the same for |P^|; |psi^-C H^4/2|<=2 T H^4 (density of Proposition 2.4), y^ and t^: 1 T.
    All this is below the radius E (T^4<1e-26 is included)."""
    E=arb(0,1e-5)
    def f(s,Y1,Y2): H=(Y1-Y2)/2; C=(Y1+Y2)/2; return H**3*(4*C-H+s.E)/2,H**3*(4*C+H+s.E)/2,C+s.E,H**4*(C+s.E)/2
    def t(s,Y): return Y+s.E
if __name__=="__main__":
    ZC=["1.037","0.80","0.706","0.677","0.671","0.669"]; KK=[None,674,137,137,148,151]+[149]*10; LP=["0.1686","0.1468","0.1341","0.13"]; LM=["0.1525","0.119","0.0985","0.0922","0.0906","0.0902"]
    for i in ([] if len(sys.argv)>2 else range(12)):
        p=lambda v: v[min(i,len(v)-1)]; T=Q["T"][i]; assert float(T.rad())<1e-20*float(T.mid()); T=T.mid(); z=Q["z"][i]; a=S3-T; b=a+2*T*z; h=T*z; Lam=((b*b-a*a)/2-((1+b*h)/(1-a*h)).log())/T**4
        Zone(i,T,(Q["T"][i+1]/T),Lam,Q["G"][i],KK[i],"0.0025","0.0006",[".0005",".00242",".00241",".00223",".00217",".0025"][min(i,5)],p(ZC),z.mid()+arb([".005",".006",".004",".0025",".0022"][min(i,4)])).check(p(LP),p(LM))
    h=lambda a,b: arb(a).union(arb(b)); Limit(10,arb("1e-9"),h("0.200517","0.200520"),h("0.4098639","0.4098641"),h("0.08197","0.081975"),149,"0.0025","0.0006","0.0025","0.669",arb("0.79948135")+arb("0.0022")).check("0.13","0.0902")
    print("(the last line is for all zones i>=10 at once)")
