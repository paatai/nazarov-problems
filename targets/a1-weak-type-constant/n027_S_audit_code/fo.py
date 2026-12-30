# Curated by Paata Ivanisvili
# first-order problem of Section 3.2(b): numbers u*, second derivative; least solution Phi on a lattice
import numpy as np, math
T=lambda u:-(u-.5)*math.log(2*u-1)
lo,hi=.51,.9
f=lambda u:T(u)-(1-u)**2
# all roots in (1/2,1)
g=np.linspace(.5005,.9995,2000); v=[f(x) for x in g]
for i in range(len(g)-1):
    if v[i]*v[i+1]<0:
        a,b=g[i],g[i+1]
        for _ in range(80):
            m=(a+b)/2
            if f(a)*f(m)<=0:b=m
            else:a=m
        u=a; Tp=-math.log(2*u-1)-1
        print("root u=%.6f T'=%.5f  -1+(T'+2(1-u))^2/(4(1-u))=%.5f"%(u,Tp,-1+(Tp+2*(1-u))**2/(4*(1-u))))
u=.6035; Tp=-math.log(2*u-1)-1
print("at u=0.6035: T=%.5f (1-u)^2=%.5f  second derivative formula %.5f"%(T(u),(1-u)**2,-1+(Tp+2*(1-u))**2/(4*(1-u))))
def hull(y):
    n=len(y); st=[]
    for i in range(n):
        while len(st)>=2 and (y[st[-1]]-y[st[-2]])*(i-st[-2])<=(y[i]-y[st[-2]])*(st[-1]-st[-2]): st.pop()
        st.append(i)
    return np.interp(np.arange(n),st,y[st])
def solve(N,its=3000):
    t=np.linspace(0,1,N+1); U,Vv=np.meshgrid(t,t,indexing='ij'); P=np.zeros((N+1,N+1))
    for it in range(its):
        O=P.copy()
        J=.5*P[:,0:N+1:2]+(U*Vv*(1-U))[:,:N//2+1]
        P[:,:N//2+1]=np.maximum(P[:,:N//2+1],J); P[0]=P[-1]=0;P[:,0]=P[:,-1]=0
        P=np.maximum(P,P.T)
        for i in range(1,N): P[i]=hull(P[i])
        P=np.maximum(P,P.T)
        if np.abs(P-O).max()<1e-12:break
    return P,it
for N in (40,80):
    P,it=solve(N); h=1/N
    d=[(P[i-1,N//2]-2*P[i,N//2]+P[i+1,N//2])/h**2 for i in range(1,N)]
    ex=max(abs(P[i,j]-(.5*i*h*(1-i*h)-(j*h-.5)*(T(i*h) if i<N else 0))) for i in range(int(.62*N),N+1) for j in range(N//2,i+1))
    print("N=%d it=%d Phi(.45,.425)=%.6f  max|Phi-formula| for u>=.62: %.2e"%(N,it,P[round(.45*N),round(.425*N)],ex))
print("--- where does the true Phi(u,1/2) leave u(1-u)/2 ?")
for N in (80,160,240):
    P,it=solve(N); h=1/N; m=N//2
    c=[P[i,m]-.5*i*h*(1-i*h) for i in range(N+1)]
    last=max(i for i in range(N) if c[i]>1e-7)
    D=P[m,m]; # tangent point of a line through (1/2,D) to u(1-u)/2 : D=1/4-u/2+u^2/2
    disc=1-8*(.25-D); u1=(1+math.sqrt(max(disc,0)))/2
    dep=[(j*h) for j in range(m,N) ]
    print("N=%d last u with Phi(u,1/2)>u(1-u)/2: %.4f  Phi(1/2,1/2)=%.7f  tangent point u1=%.5f"%(N,last*h,D,u1))
    # value of the march formula just below: diagonal value D(u)=u(1-u)/2-(u-1/2)T(u) for u>=u*
    for i in range(int(.56*N),int(.64*N),max(1,N//80)):
        u=i*h; print("   u=%.4f Phi(u,.5)-u(1-u)/2=%.2e  D(u)-formula=%.2e"%(u,c[i],P[i,i]-(.5*u*(1-u)-(u-.5)*T(u))))
    if N==80: continue
    break
