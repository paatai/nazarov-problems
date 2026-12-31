# Curated by Paata Ivanisvili
# N = 2: levels W_i = log K_ii/(2 pi t), Lam = log det K/(2 pi t) of the 2x2 Gram matrix of F -> (F_1(x),F_2(x)), norm L^2(R minus S).
# vb = (W_1+W_2)/2, ab = Lam - vb.  Test: int_{ab>s}|D|ab <= |T||{ab>s}| for all levels s; also the same for a = log K_S(x,x)/(2 pi t); and max ab <= |S||T|/2.
import sys, math, time, numpy as np
from flint import arb, acb, acb_mat, ctx
from flux import gla
def gram(S,T,t,xg,A0=.5):
    Xm=max(abs(xg[0]-(S[0][0]+S[-1][1])/2),1e-9); dig=int(2*math.pi*t*A0/2.3*1.3+26); ctx.prec=int(dig*3.4)
    S=[(arb(str(a)),arb(str(b))) for a,b in S]; T=[(arb(str(a)),arb(str(b))) for a,b in T]; t_=arb(str(t)); X=[];W=[];C=[]
    for q,(l,r) in enumerate(T):
        m=int(3.3*Xm*float(r-l)*t+14+1.0*dig); x,w=gla(m,ctx.prec); X+=[(l+r)/2+(r-l)/2*u for u in x]; W+=[(r-l)/2*u for u in w]; C+=[q]*m
    N=len(X); pi=arb.pi(); sq=[w.sqrt() for w in W]; ends=[(b,1) for a,b in S]+[(a,-1) for a,b in S]; EE=[[ (acb(0,2)*pi*t_*e*x).exp() for x in X] for e,s in ends]
    meas=sum((b-a for a,b in S),arb(0)); I2=1/(acb(0,2)*pi); M=[[None]*N for _ in range(N)]
    for i in range(N):
        for j in range(i,N):
            if i==j: M[i][i]=acb(1-t_*meas*W[i]); continue
            z=acb(0)
            for (e,s),E in zip(ends,EE): z+= s*E[j]*E[i].conjugate()
            z=z*I2/(X[j]-X[i])*sq[i]*sq[j]; M[i][j]=-z; M[j][i]=-z.conjugate()
    MI=acb_mat(M).solve(acb_mat(N,N,[acb(1) if i==j else acb(0) for i in range(N) for j in range(N)]),algorithm='approx'); n1=C.count(0); Ls=[float(b-a) for a,b in T]; out=[]
    Bv=[[(acb(0,-2)*pi*t_*X[i]*arb(float(x))).exp()*sq[i] for i in range(N)] for x in xg]
    B1=acb_mat(N,len(xg),[Bv[k][i] if i<n1 else acb(0) for i in range(N) for k in range(len(xg))]); B2=acb_mat(N,len(xg),[Bv[k][i] if i>=n1 else acb(0) for i in range(N) for k in range(len(xg))]); Y1=MI*B1; Y2=MI*B2
    for k in range(len(xg)):
        k11=sum((Bv[k][i].conjugate()*Y1[i,k] for i in range(n1)),acb(0)).real.mid(); k22=sum((Bv[k][i].conjugate()*Y2[i,k] for i in range(n1,N)),acb(0)).real.mid(); k12=sum((Bv[k][i].conjugate()*Y2[i,k] for i in range(n1)),acb(0)).mid()
        det=k11*k22-abs(k12)**2; tot=(k11+k22+2*k12.real); out.append((float((k11/T_(Ls[0])).log()),float((k22/T_(Ls[1])).log()),float((det/T_(Ls[0]*Ls[1])).log()),float((tot/T_(sum(Ls))).log())))
    return np.array(out)/(2*math.pi*t),N
T_=lambda v: arb(v)
def ratio(f,xg,tm,h,mm=.05,smin=.03):
    xm=xg[:-1]+h/2; Hf=np.array([np.sum(f/(x-xg)) for x in xm])*h/math.pi; fm=(f[1:]+f[:-1])/2; best=(-9,0,0)
    for s in np.linspace(smin,.99,50)*f.max():
        if s<.02: continue
        ins=fm>s; d=np.diff(np.concatenate([[0],ins.astype(int),[0]])); st=np.where(d==1)[0]; en=np.where(d==-1)[0]-1; ln=sum(xm[e]-xm[b] for b,e in zip(st,en)); fl=sum(Hf[e]-Hf[b] for b,e in zip(st,en))
        if ln>mm and fl/(tm*ln)>best[0]: best=(fl/(tm*ln),s,ln)
    return best
if __name__=="__main__":
    rng=np.random.default_rng(int(sys.argv[1])); T0=time.time(); t=float(sys.argv[3]); out=[]
    while time.time()-T0<float(sys.argv[2]):
        M=rng.integers(1,4); L=rng.exponential(size=M)+.1; L/=L.sum(); G=rng.exponential(size=M)*.25+.02; x=0; S=[]
        for i in range(M): S.append((round(x,3),round(x+L[i],3))); x+=L[i]+G[i]
        l1=rng.uniform(.5,.95); g=rng.exponential()*.3+.03; T=[(0,round(l1,3)),(round(l1+g,3),round(1+g,3))]
        if S[-1][1]>2.2: continue
        h=.012; c=(S[0][0]+S[-1][1])/2; X=(S[-1][1]-S[0][0])*1.2; xg=c+np.arange(-X,X+h/2,h)+h/7; o,N=gram(S,T,t,xg); W1,W2,La,a=o.T; vb=(W1+W2)/2; ab=La-vb; ra=ratio(a,xg,1.,h); rb=ratio(ab,xg,1.,h); out.append((rb[0],ra[0],ab.max(),a.max(),np.max(np.minimum(a,La/2)-ab),S,T))
    out.sort(key=lambda z:-z[0]); print("t=%g, %d pairs. largest flux ratio of ab %.4f, of a %.4f; largest max ab %.4f; largest max a %.4f; sup(min(a,Lam/2)-ab) %.4f"%(t,len(out),out[0][0],max(z[1] for z in out),max(z[2] for z in out),max(z[3] for z in out),max(z[4] for z in out)))
    for z in out[:4]: print("  ab: %.4f a: %.4f  max ab %.3f max a %.3f"%z[:4],z[5],z[6])
