# independent check (floating point): L0, L1, L2 computed directly from (3.1), (3.2) with symbolic differentiation, for the certificate and the worst A of the box; compare with the
# lower bounds of verify_point (mode "test": cell reduced to a point).   Also: random admissible-looking A must give L0/X >= c0, L1(e,e)/X >= q, L2/X >= d.
import sympy as sp, numpy as np, subprocess
from gen_tables import readcert
C=readcert('certificate.txt'); q=lambda v: sp.Rational(int(round(v*2**22)),2**22)
rho,X,a,b,x,psi,y=sp.symbols('rho X a b x psi y',positive=True); T=rho-1; Qtt,Qnt,Qnn,Q11,Q12,Q22=sp.symbols('Qtt Qnt Qnn Q11 Q12 Q22'); dQ=Q11*Q22-Q12**2
pol=lambda c: sum(q(v)*T**k for k,v in enumerate(c)); dy=lambda f: rho*sp.diff(f,rho); s=sp.sqrt(1+a**2)
td=lambda G: dy(G)*a+sp.diff(G,a)*(1+a**2-Qtt)+sp.diff(G,b)*(a*b-Qnt)
E=rho*(b**2*(2+3*a**2)/s+(1+b**2)/s**3*Qtt-2*a*b*(1/s+1/s**3)*Qnt-dQ/s**3); F=pol(C['F']); F1=dy(F); F2=dy(F1); trQ=Q11+Q22; Qvv=X*Q11
G=q(C['c2'][0])*(rho*s-1)-E-td(rho*a)+td(pol(C['h1'])*a*(1/s-1))+td(pol(C['h3'])*a*(1/s**3-1))+sum(td(pol(C[f'h{m}{j}'])*a*s**(-m)*b**(2*j)) for m in (0,1,3) for j in (1,2))
G+=(F2+3*F1)*a**2*b**2-F1*a**2-2*F-4*F1*a*b*Qnt+F1*a**2*Qnn+2*F*((1+X)*trQ-Qvv)-2*F*dQ
P=[X/(1+X),(X/(1+X))**2,1-1/sp.sqrt(1+X)]; dd,dq=pol(C['dd']),pol(C['dq']); w0=(rho*T-2*F*T-dd*T**2)/2; u0=2*F*T+w0-dq*T**2/2
Phi=u0+sum(pol(C[f'P{j}'])*P[j-1] for j in (1,2,3)); Th=w0+sum(pol(C[f'T{j}'])*P[j-1] for j in (1,2,3))
loc=-F*((2*rho-1)*X-rho*(X*trQ-Qvv))+dy(Phi)*X+2*sp.diff(Phi,X)*(X+X**2-Qvv)+Phi*(2+X-trQ)+(2*Th+dy(Th)+2*(1+X)*sp.diff(Th,X))*(X*trQ-Qvv)+Th*trQ-2*(Th+X*sp.diff(Th,X))*dQ
c,S=sp.cos(psi),sp.sin(psi); sub={Qtt:Q11*c**2+2*Q12*c*S+Q22*S**2,Qnt:-Q11*S*c+Q12*(c**2-S**2)+Q22*S*c,Qnn:Q11*S**2-2*Q12*S*c+Q22*c**2}
Gn=sp.lambdify((rho,x,psi,Q11,Q12,Q22),G.subs(sub).subs({a:x*c,b:-x*S}).subs(X,x**2),'numpy'); Ln=sp.lambdify((rho,x,Q11,Q12,Q22),loc.subs(X,x**2),'numpy')
N=96; ps=np.arange(N)*np.pi/N; fr=np.abs(np.fft.fftfreq(N,1/N))*2; absD=lambda f: np.real(np.fft.ifft(np.fft.fft(f)*fr))
bins=[]; f=open('delta_table.txt'); nb,nk,da=f.readline().split(); nb,nk,da=int(nb),int(nk),float(da)
for i in range(nb): r=list(map(float,f.readline().split())); bins.append((r,np.array(list(map(float,f.readline().split())))))
def delta(r,xx):
    for h,LD in bins:
        if h[0]<=r<=h[1]: am=np.abs(xx*np.cos(ps)); return np.maximum(h[5]*np.pi-2*r*np.interp(am,np.arange(nk)*da,LD)-h[3]-h[4]*(r-h[2]),0)
def full(r,xx,Qs): return Gn(r,xx,ps,*Qs)*np.ones(N),float(Ln(r,xx,*Qs))
rng=np.random.default_rng(11); worst=[9,9,9]; big=[0,0,0]; viol=0
for t in range(120):
    r=rng.uniform(.6,1.205); xm=[h for h,_ in bins if h[0]<=r<=h[1]][0][6]; xx=rng.uniform(.03,1)*xm; X_=xx*xx; d=delta(r,xx)
    out=np.array(list(map(float,subprocess.run(['./verify_point','certificate.txt','delta_table.txt','nodes.txt','test',repr(r),repr(xx)],capture_output=True,text=True).stdout.split())))
    g0,l0=full(r,xx,(0,0,0)); val=lambda g,l,A: (r-1)*g.mean()+l+np.sum(absD(g)*A)*(np.pi/N)/(2*np.pi)
    K=absD(g0); m0=val(g0,l0,np.where(K<0,d,0)); oms=np.linspace(0,np.pi,49)[:-1]; mq=9
    for o in oms:
        e=np.array([np.cos(o)**2,np.cos(o)*np.sin(o),np.sin(o)**2]); g,l=full(r,xx,e); g=g-g0; l=l-l0; K=absD(g); mq=min(mq,val(g,l,np.where(K<0,d,0)))
        A=d*rng.random(N); 
        if val(g,l,A)/X_<out[1]-1e-9: viol+=1
    g1,l1=full(r,xx,(1,0,1)); ga,la=full(r,xx,(1,0,0)); gb,lb=full(r,xx,(0,0,1)); g=g1-ga-gb+g0; l=l1-la-lb+l0; K=absD(g); md=val(g,l,np.where(K<0,d,0))
    if val(g0,l0,d*rng.random(N))/X_<out[0]-1e-9: viol+=1
    dif=np.array([m0,mq,md])/X_-out; worst=np.minimum(worst,dif); big=np.maximum(big,dif)
print('direct minimum minus certified lower bound (L0, L1, L2, divided by X): smallest',worst,' largest',big,' violations with random A:',viol)
