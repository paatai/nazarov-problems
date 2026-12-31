# Curated by Paata Ivanisvili
# OWN rigorous program (Arb balls): strict copositivity of the matrices of Proposition B for ALL s of the interval (limit values). Own unsymmetrized formula for K0; Taylor in s with enclosed half second derivative.
# Tail at 0: rings k < 60 exactly, the rest estimated (rem). Tail at x: closed form for K0 (checked by hand), interval for k and |zeta|^dl.
import sys,time
from flint import arb,arb_mat
import tight
from tight import C3,A,pw,cexp,rd,Mod,parts
def mats(pre,s):
    M=[Mod(pre+'_'+n+'.txt',s) for n in '0abi']; o=M[1]; N=o.N; n=len(N); K=[[[A(0)]*n for _ in range(n)] for _ in range(3)]; H=[[[A(0)]*n for _ in range(n)] for _ in range(3)]
    n2=o.n0*o.iq*A('0.5'); nf=[(n2*N[i][5]) for i in range(n)]; nT=[N[i][6] for i in range(n)]
    for i in range(n):
        ci,ui,bi,z1,T1,f1,t1=N[i][:7]; ni=nf[i]
        for j in range(i+1):
            cj,uj,bj,z2,T2,f2,t2=N[j][:7]; d=(ci-cj)+(ui-uj); D=d*d+bi+bj; L=D.log(); Dq=pw(L,-o.q); DQ=pw(L,-o.Q); iD=1/D
            v=(f1*((z1*d+bi)*iD)+f2*((bj-z2*d)*iD))*Dq+(ni+nf[j])*Dq-ni*t2-nf[j]*t1       # (zeta-x).(zeta-zeta') = z1 d+h^2, (zeta'-x).(zeta'-zeta) = -z2 d+h'^2
            for q,x,y in ((0,v.a,DQ.a),(1,v.b,DQ.b),(2,v.c,DQ.c)): K[q][i][j]=K[q][j][i]=x/2; H[q][i][j]=H[q][j][i]=y/2
    K=[arb_mat(k) for k in K]; H=[arb_mat(k) for k in H]
    def col(m,ix):
        L=[(m.N[k][ix] if k<len(m.N) else C3(0)) for k in range(n)]; return L
    def mk(ix): Z=[col(m,ix) for m in M]; return [arb_mat([[getattr(Z[j][k],q) for j in range(4)] for k in range(n)]) for q in 'abc']
    W,D_,E=mk(7),mk(8),mk(9)                               # w, w|z|^dl, w|z|^dl k(z)
    def tri(X,Kn,Y):                                       # X^T K Y up to order 2
        R=[None]*3
        for q in range(3):
            S=arb_mat(4,4)
            for a in range(q+1):
                for b in range(q+1-a): S+=X[a].transpose()*(Kn[b]*Y[q-a-b])
            R[q]=S
        return R
    P=tri(W,K,W); G=tri(E,H,D_); R=[[C3(P[0][i,j]+G[0][i,j]+G[0][j,i],P[1][i,j]+G[1][i,j]+G[1][j,i],P[2][i,j]+G[2][i,j]+G[2][j,i]) for j in range(4)] for i in range(4)]
    # tail at x: potential int_0^T A(zeta,(1,sqrt tau))dtau of the unit tail
    T=o.v[6]; LT=T.log(); om=1-o.q; oQ=1-o.Q; ioQ=oQ.inv(); Tq=pw(LT,-o.q); Tq1=pw(LT,o.q-1); hiT=A(0,1)*T/2+T/2; kk=o.kT(hiT); ff=pw((1+hiT).log()/2,o.dl); Lx=[C3(0) for _ in M]
    for k in range(n):
        T1=N[k][4]; LX=(T1+T).log(); e=pw(LX,-o.q); I0=(Tq1*(N[k][6]-e)-(N[k][5]*(Tq-e))*T)*o.iq*A('0.5'); L1=N[k][10]
        JQ=pw((T1+hiT).log(),-o.Q)*T if T1>1000*T else (pw(LX,oQ)-pw(L1,oQ))*ioQ
        for i,m in enumerate(M):
            if k<len(m.N): Lx[i]=Lx[i]+m.N[k][7]*I0+(m.N[k][9]+m.N[k][8]*kk)*ff*JQ*A('0.5')
    l2=A(2).log(); e0=(3-pw(l2,2-o.q))*o.iq*A('0.5')*om.inv(); eQ=ff*ff*kk*pw(LT,2-o.Q)*(pw(l2,2-o.Q)-2)*ioQ*(2-o.Q).inv(); wT=[m.v[7] for m in M]
    return M,[[R[i][j]+Lx[j]*wT[i]+Lx[i]*wT[j]+(e0+eQ)*(wT[i]*wT[j]) for j in range(4)] for i in range(4)]
def rem(M):                                                # crude bound for everything with rings k>=60 of the tails at 0 (h<=5e-17): |K0(z,z')|<=3 D^-q+3 D^-q-type terms etc.
    o=M[1]; s=1.38; h=float((o.v[8]*o.v[9]**60).upper()); a2=1.29; a3=.89; wa=2.0; W1=wa*h**a2/(1-.6**a2)*1.01; W3=wa*h**a3/(1-.6**a3)*1.01; t=0.
    for m in M:
        for n in m.N: w=abs(n[7].a).upper(); wd=abs(n[8].a).upper(); r2=float(((n[0]+n[1])**2+n[2]).lower())/4; T=float(n[4].lower()); f=T**-1.21; t=max(t,0)+float(w)*W1*(4*(1+f)*max(r2,1e-40)**-.83+4*f+4)+float(wd)*W3*2*max(r2,1e-40)**-.64
    return 4*t+40*wa*wa*h**.6
if __name__=="__main__":
    pre=sys.argv[1]; ns=int(sys.argv[2]); sm,hw=(('1.3812','0.01') if pre=='B2' else ('1.3962','0.005')); allok=True; mn=[1e9]*3
    for i,(s0,eta) in enumerate(parts(sm,hw,ns)):
        t0=time.time(); eta=float(eta)*(1+1e-12); M,P=mats(pre,s0); M2,B=mats(pre,s0+A(0,eta)); r=rem(M); dv=A(0,eta); m=[]
        g=[(x.v[2],x.v[3]) for x in M]; kp=[(x.v[4],x.v[5]) for x in M]; dot=lambda x,y:x[0]*y[0]+x[1]*y[1]
        for a in range(3):
            b=a+1; q=[]
            for x,y in ((a,a),(a,b),(b,b)): E=P[x][y]; F=B[x][y]; val=(dot(kp[x],g[y])+dot(kp[y],g[x]))/2-(E.a+E.b*dv+F.c*(dv*dv)); q.append(val+A(0,r))
            l0,l1,l2=[A(z.lower()) for z in q]; ok=bool(l0>0) and bool(l2>0) and (bool(l1>=0) or bool(l0*l2-l1*l1>0)); allok&=ok; m.append('(%.6f %.6f %.6f)%s'%(float(l0),float(l1),float(l2),'' if ok else ' FAIL')); mn[a]=min(mn[a],float(l0),float(l2))
        print('%s part %d s0=%.6f: lower bounds of (M11 M12 M22): %s; remainder %.1e; %.0f s'%(pre,i,float(s0.mid()),' '.join(m),r,time.time()-t0),flush=True)
    print(pre,'STRICTLY COPOSITIVE for all s:',allok,' smallest diagonal entries',mn)
