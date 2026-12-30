# Curated by Paata Ivanisvili
# I_1 of (2.2) as a polynomial in the 10 data variables with coefficients in an arbitrary ring (float, Fraction, arb).
# Variables: 0 T, 1..3 p, 4..9 D11,D12,D13,D22,D23,D33. S is replaced by |p|^2/2 (the lower bound).
from fractions import Fraction as Fr
NV=10
IDX={(0,0):4,(0,1):5,(0,2):6,(1,1):7,(1,2):8,(2,2):9}
class Pol:
    __slots__=('d',)
    def __init__(s,d=None): s.d=d if d is not None else {}
    @staticmethod
    def var(i,one): return Pol({(i,):one})
    @staticmethod
    def const(a): return Pol({():a})
    def __add__(s,o):
        if not isinstance(o,Pol): o=Pol({():o})
        r=dict(s.d)
        for k,v in o.d.items(): r[k]=r[k]+v if k in r else v
        return Pol(r)
    __radd__=__add__
    def __neg__(s): return Pol({k:-v for k,v in s.d.items()})
    def __sub__(s,o): return s+(-o if isinstance(o,Pol) else Pol({():-o}))
    def __rsub__(s,o): return (-s)+o
    def __mul__(s,o):
        if not isinstance(o,Pol): return Pol({k:v*o for k,v in s.d.items()})
        r={}
        for k,v in s.d.items():
            for l,w in o.d.items():
                m=tuple(sorted(k+l)); x=v*w; r[m]=r[m]+x if m in r else x
        return Pol(r)
    __rmul__=__mul__
TAB=dict(
phi=['20','0.7345','5.0026','3.8373','-9.8883','5.1535','-0.5301'],
psi=['-4.2324','4.3121','-18.2513','20','3.2495','-20','10.2618'],
eta1=['9.8686','19.9998','-18.2408','-19.9999','6.6363','19.9999','-10.3983'],
eta2=['0.7054','1.4286','-1.3029','-1.4286','0.4741','1.4285','-0.7427'],
a=['-2.8533','-2.0824','1.9278','2.7868','-2.7205','-1.3177','1.9179'],
b=['2.9783','0.2054','1.3515','-0.2358','-13.0774','19.9999','-12.012'],
g=['-4.5321','-0.0449','2.9044','-3.0556','-2.9312','1.3063','2.8528'])
TABQ={k:[Fr(x) for x in v] for k,v in TAB.items()}
def horner(co,c,conv):
    r=conv(Fr(0))
    for a in reversed(co): r=r*c+conv(a)
    return r
def der(co): return [k*a for k,a in enumerate(co)][1:] or [Fr(0)]
def jet(co,d,c,s,conv,second=False):
    x0=horner(co,c,conv); x1=horner(der(co),c,conv); D=conv(d)
    fP=D*c*x0+s*s*x1; k=D*x0-c*x1; fr=s*k
    if not second: return x0,fP,fr
    x2=horner(der(der(co)),c,conv); one=conv(Fr(1))
    A1=D*x0+D*c*x1-2*c*x1+s*s*x2
    fPP=(D-one)*c*fP+s*s*A1; fPr=(D-one)*s*fP-c*s*A1
    B1=D*x1-x1-c*x2
    frr=k+s*((D-2*one)*s*k-c*s*B1)
    return x0,fP,fr,fPP,fPr,frr,k
def build(c,s,conv):
    """c=P/|F|, s=|V|/|F| in the ring, conv: Fraction -> ring. Returns I_1 (S=|p|^2/2) as Pol, and the coefficient functions (y-eta), etc."""
    one=conv(Fr(1)); q=Fr(1,2)
    v=[Pol.var(i,one) for i in range(NV)]
    # data scaled by c as in the definition, the result divided by c: work with homogeneous parts directly
    T=v[0]; p=[v[1],v[2],v[3]]; D=[[v[IDX[min(i,j),max(i,j)]] for j in range(3)] for i in range(3)]
    dv=D[0][0]+D[1][1]+D[2][2]; Q=-T-dv
    Dp=[sum((D[i][j]*p[j] for j in range(3)),Pol()) for i in range(3)]
    D2=[[sum((D[i][k]*D[k][j] for k in range(3)),Pol()) for j in range(3)] for i in range(3)]
    nD=D2[0][0]+D2[1][1]+D2[2][2]; pp=p[0]*p[0]+p[1]*p[1]+p[2]*p[2]
    S=pp*conv(Fr(1,2))
    e1=[1,0,0]
    _,FP,Fr_,FPP,FPr,Frr,Fk=jet(TABQ['phi'],q,c,s,conv,True)
    Ps,PsP,Psr=jet(TABQ['psi'],q-2,c,s,conv)
    H,HP,Hr=jet([Fr(0)]+TABQ['eta1'],q-1,c,s,conv); H2,H2P,H2r=jet(TABQ['eta2'],q-2,c,s,conv)
    a0,aP,ar=jet(TABQ['a'],q-2,c,s,conv); b0,bP,br=jet(TABQ['b'],q-4,c,s,conv); g0,gP,gr=jet(TABQ['g'],q-3,c,s,conv)
    # order bookkeeping: Pt=c T etc.; I_1=(1/c)*(...) : a term with j data factors has the factor c^(j-1); S counts as one factor c
    lin=(FP-H)*Q                                                      # j=1
    quad=FPP*(pp-T*dv)+Fk*pp+(Frr-Fk)*(p[0]*p[0])-T*(Fk*dv+(Frr-Fk)*D[0][0])+FPr*(Dp[0]-dv*p[0])
    # grad Psi . (V dv - D V), grad_k f = f_P p_k + f_r D_k1 ; V=s e1
    def grad(fP,fr): return [fP*p[k]+fr*D[k][0] for k in range(3)]
    gPs=grad(PsP,Psr); W=[(dv*one if k==0 else Pol())*s-D[k][0]*s for k in range(3)]
    quad=quad-Ps*(dv*dv-nD)-sum((gPs[k]*W[k] for k in range(3)),Pol())
    linS=H*S                                                          # S: one factor c -> c^0
    dt=lambda fP,fr: fP*T+fr*p[0]
    quad=quad-Q*dt(HP,Hr)+2*H2*(Q*Q)-2*H2*(Q*S)
    cub=Q*Q*dt(H2P,H2r)
    N=[[dv*D[i][j]-D2[i][j] for j in range(3)] for i in range(3)]; L=[Dp[i]-dv*p[i] for i in range(3)]
    V=[s,None,None]
    tr=N[0][0]+N[1][1]+N[2][2]
    quad=quad+2*(a0*tr+(b0*s*s)*N[0][0]+(g0*s)*L[0])
    ga=grad(aP,ar); gb=grad(bP,br); gg=grad(gP,gr)
    dta=dt(aP,ar); dtb=dt(bP,br); dtg=dt(gP,gr)
    def Vv(i): return s if i==0 else None
    # dt alpha : N
    t3=dta*tr+dtb*(s*s)*N[0][0]+(2*b0*s)*sum((p[i]*N[i][0] for i in range(3)),Pol())
    # dk alpha_ij = ga_k d_ij + gb_k V_i V_j + b0 (D_ki V_j + V_i D_kj)
    def dal(k,i,j):
        r=Pol()
        if i==j: r=r+ga[k]
        if i==0 and j==0: r=r+gb[k]*(s*s)
        if j==0: r=r+D[k][i]*(b0*s)
        if i==0: r=r+D[k][j]*(b0*s)
        return r
    U=[dv*p[j]-Dp[j] for j in range(3)]
    for i in range(3):
        for j in range(3):
            for k in range(3): t3=t3-dal(k,i,j)*(p[k]*D[i][j]-D[i][k]*p[j])
            t3=t3-dal(i,i,j)*U[j]
    # beta_i = g V_i
    for i in range(3):
        dtb_i=p[i]*g0+(dtg*s if i==0 else Pol()); t3=t3+dtb_i*L[i]
        for k in range(3):
            dkb=D[k][i]*g0+(gg[k]*s if i==0 else Pol())
            t3=t3-dkb*(D[i][k]*T-p[k]*p[i])
        dib=D[i][i]*g0+(gg[i]*s if i==0 else Pol()); t3=t3-dib*(pp-dv*T)
    cub=cub+t3
    return dict(lin=lin,linS=linS,quad=quad,cub=cub,yeta=FP-H,H=H,H2=H2,Q=Q)
def total(b,c): return b['lin']+b['linS']+b['quad']*c+b['cub']*(c*c)
def evalp(P,x):
    r=0
    for k,w in P.d.items():
        t=w
        for i in k: t=t*x[i]
        r=r+t
    return r
