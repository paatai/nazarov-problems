# Curated by Paata Ivanisvili
# Paper audit 1: numerical minimum of the gap in Remark 4.3 (d = 4): (int M dmu + c_* G - (C_*/3) rho r)/rho over rho and concave sigma with maximum 1. Evidence only.
import numpy as np
q=np.sqrt(2*np.pi); kp=q-6/q; cs=2-4/np.pi; C3=(5-4/np.pi-3*np.pi/4)/3; l4=.75*q
N=1500; phi=(np.arange(N)+.5)*np.pi/2/N; dmu=2/np.pi*(4*np.cos(phi)**3*np.sin(phi)+kp*l4*np.cos(phi)**3)*np.pi/2/N; th=np.tan(phi)
print('mass %.6f (%.6f)  first moment %.6f (%.6f)'%(dmu.sum(),cs,(th*dmu).sum(),1.5-3/np.pi))
Tf=lambda a:(a-np.arctan(a)+kp*np.sqrt(np.pi/2)*(np.sqrt(1+a*a)-1))/(2*np.pi)
al=np.concatenate([np.linspace(0,3,3001),np.linspace(3,60,3000)[1:]]); Ta=Tf(al)
def gap(rho,xs,s):
    y=np.unique(np.concatenate([np.linspace(0,1,401),np.minimum(1,rho*np.linspace(0,6,241)),xs])); g=np.interp(y,xs,s); m=(y[1:]+y[:-1])/2; d=np.diff(y); gm=np.interp(m,xs,s)
    I2=(gm**2*d).sum(); r=(gm**3*d).sum()/I2; M=np.maximum(0,(rho*s[None,:]-th[:,None]*xs[None,:]).max(1)); N0=(M*dmu).sum()/rho
    Pi=np.concatenate([[0],np.cumsum(gm**2*d)]); Pi=Pi[-1]-Pi; G=0; A=1e9
    for _ in range(40):
        v=rho*(C3*r-cs*G/rho); a=np.interp(max(v,0),Ta,al); A=np.sqrt(1+a*a); Y=np.concatenate([[0],np.cumsum(gm**2*(A+2*rho*gm/(1-m+1e-12))*d)]); F=np.cbrt(Pi/(Pi+Y+1e-300)); F[-1]=0
        st=[]
        for i in range(0,len(y)):
            while len(st)>1 and (F[st[-1]]-F[st[-2]])*(y[i]-y[st[-2]])<=(F[i]-F[st[-2]])*(y[st[-1]]-y[st[-2]]): st.pop()
            st.append(i)
        L=np.interp(y,y[st],F[st]); Lm=(L[1:]+L[:-1])/2; Gn=max(0,((L[1:]+L[:-1])*(L[1:]**2+L[:-1]**2)/4*d).sum()-.25)
        if abs(Gn-G)<1e-9: break
        G=Gn
    return N0+cs*G/rho-C3*r,C3*r
def conc(x,s):
    st=[]
    for i in range(len(x)):
        while len(st)>1 and (s[st[-1]]-s[st[-2]])*(x[i]-x[st[-2]])<=(s[i]-s[st[-2]])*(x[st[-1]]-x[st[-2]]): st.pop()
        st.append(i)
    s=np.interp(x,x[st],s[st]); return s/s.max()
rng=np.random.default_rng(8); best=(9,)
for rep in range(60):
    k=int(rng.integers(4,9)); rho=10**rng.uniform(-3,-.3); x=np.concatenate([[0],np.sort(np.minimum(.999,rho*rng.uniform(0,4,k-2))),[1]]); x=np.unique(x); s=conc(x,rng.random(len(x))+.02); f=gap(rho,x,s); h=.4
    for it in range(260):
        r2=np.clip(rho*np.exp(h*rng.normal()*(rng.random()<.5)),1e-3,2); x2=x*1.; x2[1:-1]=np.sort(np.clip(x[1:-1]*np.exp(h*rng.normal(size=len(x)-2)*(rng.random(len(x)-2)<.4)),1e-6,.9995)); x2=np.unique(x2); 
        if len(x2)!=len(x): continue
        s2=conc(x2,np.maximum(1e-6,s*np.exp(h*rng.normal(size=len(x))*(rng.random(len(x))<.4)))); g=gap(r2,x2,s2)
        if g[0]<f[0]: rho,x,s,f,h=r2,x2,s2,g,min(.6,h*1.3)
        else: h=max(.004,h*.95)
    if f[0]<best[0]: best=(f[0],f[1],rho,x,s); print('gap %.4f, right side %.4f, rho %.4f, nodes/rho %s, sigma %s'%(f[0],f[1],rho,np.round(x/rho,2),np.round(s,3)),flush=True)
