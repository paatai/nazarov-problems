# Curated by Paata Ivanisvili
"""Audit: own enclosure of the contact chain (Prop. 3.1), V_i^*, c_*.  Uses ownlib.py only."""
import ownlib as L
from ownlib import *
N=26; ONE=arb(1)
def rz(F,z): return F.RPg(ONE,1-2*z)[0]
def gz(F,z): return F.RPg(ONE,1-2*z)[2]
def tz(F,z): return F.TM(ONE,1-2*z)
def rbz(F,z): return F.D(ONE,1-2*z)[1]
def approx():
    z=[arb('0.79948')]*(N+1); z[0]=arb('1.12'); z[1]=arb('0.91'); z[2]=arb('0.829'); z[3]=arb('0.806'); z[4]=arb('0.801')
    for sweep in range(60):
        T=[(S3-1).mid()]
        for j in range(N): T.append((T[j]*tz(Fn(T[j]),z[j])).mid())
        mx=0.
        for j in range(N-1,-1,-1):
            F=Fn(T[j]); tg=(gz(Fn(T[j+1]),z[j+1])*(T[j+1]/T[j])**4).mid(); y=z[j]
            for _ in range(12):
                dz=((rz(F,y)-tg)/(2*rbz(F,y))).mid(); y=(y-dz).mid()
                if abs(float(dz))<1e-90: break
            mx=max(mx,abs(float((y-z[j]).mid()))); z[j]=y
        if mx<1e-85: break
    return z,sweep
def run(verbose=True):
    L.ctx.prec=1200
    z,sw=approx()
    dl=[arb('5e-5')*arb(30)**(-(N-1-j)) for j in range(N)]; dl[2]=dl[3]/6; dl[1]=dl[2]/3; dl[0]=dl[1]/12
    ZT=hull('0.799','0.8001'); Z=[hull(z[j]-dl[j],z[j]+dl[j]) for j in range(N)]
    T=[S3-1]; ok=True; Fs=[]
    for j in range(N):
        F=Fn(T[j]); Fs.append(F); T.append(T[j]*tz(F,Z[j]))
    for j in range(N):
        F=Fs[j]; FN=Fn(T[j+1]) ; zn=Z[j+1] if j+1<N else ZT
        gn=gz(FN,zn)*tz(F,Z[j])**4
        g1=rz(F,z[j]-dl[j])-gn; g2=rz(F,z[j]+dl[j])-gn
        good=bool(g1>0) and bool(g2<0) and bool(rbz(F,Z[j])<0); ok=ok and good
        if not good: print('chain step fails',j,g1.str(5),g2.str(5))
    # tail j>=N, T in [0,T_N], z_j in ZT : self map
    FT=Fn(T[N],True); gt=gz(FT,ZT)*tz(FT,ZT)**4; t=tz(FT,ZT)
    tail=bool(rz(FT,arb('0.799'))>gt) and bool(rz(FT,arb('0.8001'))<gt) and bool(rbz(FT,ZT)<0) and bool(t<arb('0.2011')) and bool(t>arb('0.1998'))
    ok=ok and tail
    # Vhat_j = 2 psih_j + 2 Vhat_{j+1} rat^5 ; for j>=N bounded solution lies in the ball VT (contraction factor < 1e-3)
    VT=hull('0.0815','0.0825'); vt=True
    for zz in cells('0.799','0.8001',40):
        v=2*FT.psi(ONE,1-2*zz)+2*VT*tz(FT,zz)**5; vt=vt and bool(v>arb('0.0815')) and bool(v<arb('0.0825'))
    ok=ok and vt; V=[None]*N+[VT]
    for j in range(N-1,-1,-1): V[j]=2*Fs[j].psi(ONE,1-2*Z[j])+2*V[j+1]*tz(Fs[j],Z[j])**5
    # refined enclosures valid for all j>=J0 : z in Zf, V in Vf, ratio in Rf
    J0=10; Zf=hull('0.7994812','0.7994815'); Vf=hull('0.08197','0.081975'); lo,hi=arb('0.200517'),arb('0.200520'); J1=20
    for j in range(J0,J1): ok=ok and bool(Zf.contains(Z[j])) and bool(Vf.contains(V[j])) and bool(tz(Fs[j],Z[j])>lo) and bool(tz(Fs[j],Z[j])<hi)
    # j>=J1 at once: exclude roots of R(T,z)-g(T',z') rat^4 in ZT minus Zf (two sweeps), all with T in [0,T_J1]
    F1=Fn(T[J1],True); zl,zh=arb('0.799'),arb('0.8001')
    for a,b in (('0.7993','0.7996'),('0.79947','0.79950'),('0.799480','0.799483'),('0.7994812','0.7994815')):
        a=arb(a); b=arb(b); g_=gz(F1,hull(zl,zh))
        for c in cells(zl,a,12): ok=ok and bool(rz(F1,c)-g_*tz(F1,c)**4>0)
        for c in cells(b,zh,12): ok=ok and bool(rz(F1,c)-g_*tz(F1,c)**4<0)
        zl,zh=a,b
    v=2*F1.psi(ONE,1-2*Zf)+2*VT*tz(F1,Zf)**5; r=tz(F1,Zf)
    ok=ok and bool(v>arb('0.08197')) and bool(v<arb('0.081975')) and bool(r>lo) and bool(r<hi)
    c=1/(2*(SP2*(1/RT2).erfc()-V[0]*PH3*T[0]**5))
    if verbose:
        print('approximation sweeps',sw,' tail',tail,vt,' c_* =',c.str(40)); print('OWN CHAIN CERTIFIED:',ok)
        for j in range(12): print(j,'T',T[j].str(25),'z',Z[j].str(25),'V',V[j].str(18),'Lam',gz(Fs[j],Z[j]).str(18),'rat',tz(Fs[j],Z[j]).str(12))
    return dict(ok=ok,T=T,Z=Z,V=V,c=c,F=Fs)
if __name__=="__main__": run()
