# Curated by Paata Ivanisvili
# Test of (R'): min over end points e of  |Sigma| r_e  (e in dSigma)  and  |S| r_a  (a in dS)  <= 1 ?
#   r_e = (omega_e/2)^2 / D_e,  omega_e = d a_0/de = |<f_0,k_e>|^2/delta,  D_e = d(-log det(1-A))/de = <(1-A)^{-1}k_e,k_e>,  A=P_S P_Sigma P_S on L^2(S).
# Also reported: a_0/(pi T), 8D/a_0^2 (inequality (2)), D/D_interval (inequality (1)).
import numpy as np, sys
from flint import acb_mat, acb, arb, ctx
from ss_scale import gl
ctx.prec=400
def mid(z): return acb(z.real.mid(),z.imag.mid())
def data(S,Sg,extra=16):
    S=[(arb(a),arb(b)) for a,b in S]; Sg=[(arb(a),arb(b)) for a,b in Sg]
    R=float((Sg[-1][1]-Sg[0][0]).mid())/2; cen=(Sg[-1][1]+Sg[0][0])/2; Sg=[(a-cen,b-cen) for a,b in Sg]
    x=[];w=[]
    for a,b in S:
        n=int(5*float((b-a).mid())*R+extra); X,Y=gl(n); x+=[a+(b-a)*(t+1)/2 for t in X]; w+=[(b-a)*t/2 for t in Y]
    n=len(x); s=[t.sqrt() for t in w]; W=sum((b-a for a,b in Sg),arb(0)); L=sum((b-a for a,b in S),arb(0)); tp=2*arb.pi()
    def k(d):
        v=acb(0)
        for a,b in Sg:
            u=tp*d*b; z=tp*d*a; v+=acb(u.cos()-z.cos(),u.sin()-z.sin())
        return v/acb(0,tp*d)
    M=[[None]*n for _ in range(n)]
    for i in range(n):
        for j in range(i): v=-k(x[i]-x[j])*s[i]*s[j]; M[i][j]=v; M[j][i]=v.conjugate()
        M[i][i]=acb(1-W*w[i])
    M=acb_mat(M); lu=M.det(); D=-float(abs(lu).log().mid()); Mi=M.inv()
    v=acb_mat([[acb(1+.07*i,.03*i)] for i in range(n)]); nn=None
    for _ in range(40):
        v=Mi*v; q=arb(0)
        for i in range(n): q+=abs(v[i,0])**2
        nn=q.sqrt().mid(); v=acb_mat([[mid(v[i,0]/nn)] for i in range(n)])
    a0=float(arb(nn).log().mid()); inv_delta=arb(nn)
    out=[]
    ends=[('Sg',e) for ab in Sg for e in ab]+[('S',a) for ab in S for a in ab]
    for typ,e in ends:
        c=[]
        for i in range(n):
            if typ=='Sg': u=tp*x[i]*e; c.append([acb(u.cos(),u.sin())*s[i]])
            else: d=x[i]-e; c.append([k(d)*s[i]])
        c=acb_mat(c); y=Mi*c; De=arb(0); ip=acb(0)
        for i in range(n): De+=(y[i,0]*c[i,0].conjugate()).real; ip+=c[i,0]*v[i,0].conjugate()
        if typ=='S': De+=W
        om=abs(ip)**2*inv_delta; r=om*om/(4*De); out.append((typ,float(om.mid()),float(De.mid()),float((r*(W if typ=='Sg' else L)).mid())))
    T=float((L*W).mid()); return dict(T=T,a0=a0,D=D,out=out)
def rnd(rng,Tmin,Tmax,qmax=3):
    T=rng.uniform(Tmin,Tmax); q=int(rng.integers(2,qmax+1)); p=int(rng.integers(2,qmax+1))
    def mk(n,L):
        w=rng.dirichlet(np.ones(n)*1.5)*L; g=np.exp(rng.uniform(np.log(.003),np.log(1.),n))*L; x=0.;o=[]
        for i in range(n): o.append((x,x+w[i])); x+=w[i]+g[i]
        return o
    return mk(q,1.),mk(p,T)
if __name__=="__main__":
    I=data([(0.,1.)],[(0.,8.)]); print('intervals T=8: a0/(pi T)=%.3f D/(pi^2T^2/8)=%.3f'%(I['a0']/np.pi/8,I['D']/(np.pi**2*8)),[(o[0],round(o[3],3)) for o in I['out']],flush=True)
    rng=np.random.default_rng(int(sys.argv[1])); worst=[]
    for t in range(int(sys.argv[2])):
        S,Sg=rnd(rng,float(sys.argv[3]),float(sys.argv[4])); d=data(S,Sg); m=min(o[3] for o in d['out']); D0=np.pi**2*d['T']**2/8
        print('T=%.1f q=%d N=%d a0/piT=%.3f D/D_J=%.3f 8D/a0^2=%.3f  min|.|r=%.3f'%(d['T'],len(S),len(Sg),d['a0']/np.pi/d['T'],d['D']/D0,8*d['D']/d['a0']**2,m),flush=True)
        worst.append((m,t,S,Sg))
    worst.sort(key=lambda z:-z[0]); print('largest min:',[(round(z[0],3),z[1]) for z in worst[:6]]); print(worst[0])
