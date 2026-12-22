"""Rigorous tables (ball arithmetic, python-flint) for verify_point:
 nodes.txt        cos, sin of k pi/64, bound errN for the discretization, cos, sin of the directions omega
 certificate.txt  multipliers, rounded to multiples of 2^-22   (only written if a file .npy from search/ is given)
 delta_table.txt  bins of rho; for every bin the lower planar bound (from lower_table.txt) and log D(mu,a_k) from below"""
import sys, math, numpy as np
from flint import arb, ctx
from fractions import Fraction
ctx.prec=100
def dn(a):
    x=math.nextafter(float(a.mid())-2*float(a.rad()),-math.inf)
    while not (arb(x)<=a): x=math.nextafter(x,-math.inf)
    return x
def up(a):
    x=math.nextafter(float(a.mid())+2*float(a.rad()),math.inf)
    while not (arb(x)>=a): x=math.nextafter(x,math.inf)
    return x
ERRN=2.0**-14
pi=arb.pi(); M0=(pi*pi/4-1).sqrt(); H0=arb(577)/1000
def m_low(d):
    """lower bound for the radius of a symmetric convex body of perimeter 2 pi inside a disc of radius h=sqrt(pi^2/4-d^2): m=h sin(alpha), alpha+cos(alpha)=pi/(2h)"""
    h=(pi*pi/4-d*d).sqrt(); q=pi/(2*h); lo,hi=0.0,math.pi/2; qf=float(q.mid())
    for _ in range(45):
        m=(lo+hi)/2
        if m+math.cos(m)<qf-1e-13: lo=m
        else: hi=m
    al=arb(lo); 
    if not (al+al.cos()<=q): return arb(0)
    return h*al.sin()
def xmax_up(r0,r1):
    """upper bound for x=|grad log rho| if r0<=rho<=r1"""
    H=H0
    if r0>1.0:
        m=m_low(arb(r0)); D=1/(1/arb(r0)**2+1/m**2).sqrt()
        if D>H0: H=D
    v=arb(r1)**2/H**2-1
    return up(v.sqrt()) if v>0 else 1e-3
def nodes():
    with open('nodes.txt','w') as f:
        for k in range(129):
            c=(pi*k/64).cos(); s=(pi*k/64).sin()
            f.write('%r %r %r %r\n'%(dn(c),up(c),dn(s),up(s)))
        for k in range(256):
            c=(pi*k/128).cos(); s=(pi*k/128).sin(); f.write('%r %r %r %r\n'%(dn(c),up(c),dn(s),up(s)))
        f.write('%r\n'%ERRN)
def majorant(cert):
    """M with |g(psi)|<=M on the strip |Im psi|<=eta, cosh(2 eta)=1.34, for all rho in [H0,M0], X<=2.94; then the bound for ||(g-p_N)'||_2"""
    X=arb('2.94'); ch=arb('1.34'); sg=1-(X/2)*(ch-1); assert sg>0.49
    K=(1+ch)/2; i=1/sg.sqrt(); s=(1+X*K).sqrt(); s2=1+X*K; T=arb('0.4231'); rho=arb('1.2115'); a2=X*K
    P=lambda a: sum((abs(arb(c))*T**k for k,c in enumerate(a)),arb(0)); dP=lambda a: P([k*c for k,c in enumerate(a)][1:] or [0]); ddP=lambda a: P([k*(k-1)*c for k,c in enumerate(a)][2:] or [0])
    k1=K*i; k3=K*(1+s+s2)*i**3; g0=rho*(K*(2+3*a2)*i+2*K)+abs(arb(cert['c2'][0]))*rho*K; al=rho*(k3+K*i**3); be=2*rho*K*(i+i**3); ga=arb(0); gd=rho*k3
    for m,key in ((1,'h1'),(3,'h3')):
        h=P(cert[key]); hy=rho*dP(cert[key]); km=k1 if m==1 else k3; g0+=hy*a2*km+h*(s2*km+m*K*i**m); al+=h*(km+m*K*i**(m+2))
    for m in (0,1,3):
        for j in (1,2):
            key=f'h{m}{j}'
            if key not in cert: continue
            h=P(cert[key]); hy=rho*dP(cert[key]); B=X**(j-1)*K**j; im=i**m; s2m=s2 if m==0 else (s if m==1 else i)
            g0+=B*(hy*a2*im+h*(s2m+3*2*a2*im)); al+=h*B*im*(1+m*a2*i*i); be+=2*j*h*K*(X*K)**(j-1)*im
    F1=rho*dP(cert['F']); F2=rho*(dP(cert['F'])+rho*ddP(cert['F'])); g0+=(F2+3*F1)*X*K*K+F1*K; be+=4*F1*K; ga+=F1*K
    M=g0+gd+K*(al+be+ga)*3
    q=(-(ch+(ch*ch-1).sqrt()).log()).exp()       # e^{-2 eta}
    N=64; e=4*M*q**32*(32/(1-q)+q/(1-q)**2)+8*M*32*q**33/(1-q)/(1-q**64); e=e*pi.sqrt()+2*M*q**64/(1-q**64)
    return M,q,e
def readcert(fn):
    C={}
    for l in open(fn):
        a,v=l.split()
        if a in ('c2','t0'): C[a]=[float(v)]; continue
        k,j=a.split('_'); C.setdefault(k,{})[int(j)]=float(v)
    return {k:(v if isinstance(v,list) else [v.get(i,0.) for i in range(max(v)+1)]) for k,v in C.items()}
def certificate(z,names,t0,fn='certificate.txt'):
    with open(fn,'w') as f:
        f.write('t0 %r\n'%t0)
        for s,v in zip(names,z[1:]): f.write('%s %r\n'%(s,round(float(v)*2**22)/2**22))
def J1low(mu,terms=40):
    """lower bound of int_{-pi/2}^{pi/2} exp(mu cos t) cos t dt : partial sum of the power series (positive terms)"""
    W=[pi,arb(2)]; 
    for m in range(2,terms+2): W.append(W[m-2]*(m-1)/m)
    s=arb(0); c=arb(1)
    for k in range(terms): s+=c*W[k+1]; c=c*mu/(k+1)
    return s
def Dtable(mu,da,K):
    """lower bounds of log D(mu,a_k), D(mu,a)=mu J1(mu)+2 int_0^a sinh(mu z/sqrt(1+z^2))dz ; left Riemann sums (increasing integrand)"""
    mu=arb(mu); D=mu*J1low(mu); out=[dn(D.log())]
    for k in range(1,K):
        z=arb(da)*(k-1); D+=2*arb(da)*(mu*z/(1+z*z).sqrt()).sinh(); out.append(dn(D.log()))
    return out
if __name__=='__main__':
    nodes()
    if len(sys.argv)>1 and sys.argv[1]!='-':
        import certf
        certificate(np.load(sys.argv[1]),certf.names,float(sys.argv[2]))
    C=readcert('certificate.txt'); M,q,e=majorant(C); print('majorant',float(M.mid()),'q',float(q.mid()),'errN bound',float(e.mid())); assert e<ERRN
    # lower planar bound: file lower_table.txt with lines r0 r1 c ell s
    rows=[tuple(map(float,l.split()[:5])) for l in open('lower_table.txt')]
    assert arb(rows[0][0])<=H0 and arb(rows[-1][1])>=M0 and all(rows[i][1]==rows[i+1][0] for i in range(len(rows)-1))
    import os
    MU=[float(l) for l in open('mu_table.txt')] if os.path.exists('mu_table.txt') else []; used=[]
    from scipy.special import iv, modstruve
    da=2.0**-9; K=int(1.73/da)+1; mus=np.linspace(.3,4.5,421); J1=np.pi*(iv(1,mus)+modstruve(-1,mus))
    with open('delta_table.txt','w') as f:
        f.write('%d %d %r\n'%(len(rows),K,da))
        for r0,r1,c,ell,s in rows:
            xm=xmax_up(r0,r1)
            if MU: mu=MU[len(used)]                       # stored choices (any mu>0 gives a valid bound)
            else:
                am=.45*xm; zz=np.linspace(0,am,60); add=2*np.trapezoid(np.sinh(mus[:,None]*zz/np.sqrt(1+zz**2)),zz,axis=1)
                mu=float(mus[np.argmin(mus*np.pi-2*c*np.log(mus*J1+add))])
            mu=round(mu*1024)/1024; used.append(mu)
            LD=Dtable(mu,da,K); f.write('%r %r %r %r %r %r %r\n'%(r0,r1,c,ell,s,mu,xm)+' '.join('%r'%v for v in LD)+'\n')
    print('bins',len(rows),'xmax',max(xmax_up(r[0],r[1]) for r in rows))
    if not MU: open('mu_table.txt','w').write(''.join('%r\n'%m for m in used))
