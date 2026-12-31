# Curated by Paata Ivanisvili
# Theorem Q: exponent of sup |F_v(x)| (F in PW_{t Sigma}, int_{R\S}|F|^2<=1), v = indicator of a symmetric set J of components; S interval
import numpy as np
from flint import arb, arb_mat, ctx
from expo2 import gl,nodes
def blocks(S,Sig,Jsets,t,xs):
    """log p_x(v)^2 for each J in Jsets (lists of indices, symmetric unions) and each x"""
    hull=max(b for a,b in Sig)-min(a for a,b in Sig); mass=sum(b-a for a,b in Sig); tot0=sum(b-a for a,b in S); E=2*np.pi*t*min(mass*tot0,hull*max(b-a for a,b in S)*1.2)*.62+45; prec=int(3.2*E/np.log(2)+120); ctx.prec=prec; pi=arb.pi()
    pts=[];w=[]
    for a,b in S:
        n=nodes(hull,t,b-a,E); X,W=gl(n,prec); a=arb(a);b=arb(b)
        for x,ww in zip(X,W): pts.append(((a+b)/2+(b-a)/2*x).mid()); w.append((ww*(b-a)/2).sqrt().mid())
    m=len(pts); T=[(arb(al)*t,arb(be)*t) for al,be in Sig]
    tr=lambda x:[((2*pi*al*x).cos(),(2*pi*al*x).sin(),(2*pi*be*x).cos(),(2*pi*be*x).sin()) for al,be in T]
    TR=[tr(x) for x in pts]
    def K(i,x,tx,J):
        s=arb(0)
        for j in J:
            c1,s1,c2,s2=TR[i][j]; C1,S1,C2,S2=tx[j]; s+=(S2*c2-C2*s2)-(S1*c1-C1*s1)
        return s/(2*pi*(x-pts[i]))
    allJ=list(range(len(Sig))); M=arb_mat(m,m); tt=sum((be-al for al,be in T),arb(0))
    for i in range(m):
        M[i,i]=1-w[i]*w[i]*tt
        for j in range(i): v=-(w[i]*w[j]*K(i,pts[j],TR[j],allJ)).mid(); M[i,j]=v; M[j,i]=v
    q=[(J,x) for J in Jsets for x in xs]; B=arb_mat(m,len(q))
    for c,(J,x) in enumerate(q):
        x=arb(x); tx=tr(x)
        for i in range(m): B[i,c]=(w[i]*K(i,x,tx,J)).mid()
    Y=M.solve(B,algorithm='approx'); out=[]
    for c,(J,x) in enumerate(q):
        s=sum((T[j][1]-T[j][0] for j in J),arb(0))
        for i in range(m): s+=B[i,c].mid()*Y[i,c].mid()
        out.append(float(s.mid().log().mid()))
    return np.array(out).reshape(len(Jsets),len(xs))
def test(nm,Sig,J,ts=(12,16,20,24,28,32)):
    """S=[-1/2,1/2]. checks: (Q) H_J(x) <= |Sig_J| u_S(x)+E_x[H_J^+(X)]; Cor 3: H_J nonincreasing outside"""
    from jplus import arcP
    yo=np.r_[.5+np.geomspace(.002,3.0,26)]; xi=[.0137,.2,.35,.45,.49]; L=np.array([blocks([(-.5,.5)],Sig,[J],float(t),list(xi)+list(yo))[0] for t in ts])
    A=np.array([np.polyfit(2*np.pi*np.array(ts,float),L[:,i],1)[0] for i in range(L.shape[1])]); Hin=A[:len(xi)]; Ho=np.maximum(A[len(xi):],0); mj=sum(Sig[j][1]-Sig[j][0] for j in J)
    ed=np.r_[.5,yo]; r=[]
    for x,h in zip(xi,Hin):
        Eg=sum(max(Ho[k-1] if k>0 else Ho[0],Ho[k])*(arcP((-.5,.5),x,ed[k],ed[k+1])+arcP((-.5,.5),x,-ed[k+1],-ed[k])) for k in range(len(yo)))
        r.append((h,mj*np.sqrt(.25-x*x)+Eg))
    r=np.array(r); print(f"{nm:30s} |Sig_J|={mj:.2f} H_J(in)={np.round(r[:,0],3)} bound={np.round(r[:,1],3)} ratio max={np.max(r[:,0]/r[:,1]):.3f} | outside H_J at {np.round(yo[[0,8,14,19,22]]-.5,2)}: {np.round(Ho[[0,8,14,19,22]],3)} increase max={np.max(np.diff(Ho)):.3f}",flush=True)
if __name__=="__main__":
    test('outer 2 of 3, gap .1',[(-.6,-.35),(-.25,.25),(.35,.6)],[0,2])
    test('middle of 3, gap .1',[(-.6,-.35),(-.25,.25),(.35,.6)],[1])
    test('outer 2 of 3, gap .02',[(-.52,-.27),(-.25,.25),(.27,.52)],[0,2])
    test('outer 2 of 3, gap .6',[(-1.1,-.85),(-.25,.25),(.85,1.1)],[0,2])
    test('inner 2 of 4, gaps .1',[(-.65,-.4),(-.3,-.05),(.05,.3),(.4,.65)],[1,2])
    test('outer 2 of 4, gaps .1',[(-.65,-.4),(-.3,-.05),(.05,.3),(.4,.65)],[0,3])
    test('all 3, gap .1',[(-.6,-.35),(-.25,.25),(.35,.6)],[0,1,2])
