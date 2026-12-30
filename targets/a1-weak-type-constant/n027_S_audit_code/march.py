# Curated by Paata Ivanisvili
# first-order problem (Q -> 1): the "march" against the least solution, Section 3.2(b)
import numpy as np, math
def hull(y):
    n=len(y); st=[]
    for i in range(n):
        while len(st)>=2 and (y[st[-1]]-y[st[-2]])*(i-st[-2])<=(y[i]-y[st[-2]])*(st[-1]-st[-2]): st.pop()
        st.append(i)
    return np.interp(np.arange(n),st,y[st])
def true(N,its=5000):
    t=np.linspace(0,1,N+1); U,V=np.meshgrid(t,t,indexing='ij'); P=np.zeros((N+1,N+1))
    for it in range(its):
        O=P.copy(); J=.5*P[:,0:N+1:2]+(U*V*(1-U))[:,:N//2+1]
        P[:,:N//2+1]=np.maximum(P[:,:N//2+1],J); P[0]=P[-1]=0;P[:,0]=P[:,-1]=0
        P=np.maximum(P,P.T)
        for i in range(1,N): P[i]=hull(P[i])
        P=np.maximum(P,P.T)
        if np.abs(P-O).max()<1e-13:break
    return P
def march(N):
    t=np.linspace(0,1,N+1); P=np.zeros((N+1,N+1))
    for i in range(N-1,0,-1):
        u=t[i]; y=np.zeros(N+1); y[i+1:]=P[i+1:,i]
        for it in range(400):
            o=y.copy(); jm=.5*y[0:N+1:2]+u*t[:N//2+1]*(1-u)
            z=y.copy(); m=min(i,N//2); z[:m+1]=np.maximum(z[:m+1],jm[:m+1]); z[0]=z[-1]=0
            z=hull(z); y[:i+1]=z[:i+1]
            if np.abs(y-o).max()<1e-14:break
        P[i,:i+1]=y[:i+1]; P[:i+1,i]=y[:i+1]
    return P
for N in (80,160,320):
    A=true(N);B=march(N);D=A-B; h=1/N
    k=np.unravel_index(D.argmax(),D.shape)
    print("N=%d max(true-march)=%.3e at (%.4f,%.4f) value %.5f ; min %.1e; at (.456,.425): %.2e"%(N,D.max(),k[0]*h,k[1]*h,A[k],D.min(),D[round(.456*N),round(.425*N)]))
    c=B[:,N//2]; s=[(c[i-1]-2*c[i]+c[i+1])/h/h for i in range(1,N)]
    j=[i for i in range(1,N) if s[i-1]>1e-6]
    print("   march, second difference in u at v=1/2 positive for u in [%.4f,%.4f], max %.3f"%(j[0]*h,j[-1]*h,max(s)) if j else "   none")
# curvature just below u*
import math
us=0.599332
for N in (640,960):
    B=march(N); h=1/N; c=B[:,N//2]
    out=[]
    for u in (.55,.56,.57,.575,.58,.585,.59):
        i=round(u*N); x=i*h; gap=c[i]-.5*x*(1-x); out.append((round(x,4),round(2*gap/(us-x)**2-1,3)))
    print("N=%d  2*gap/(u*-u)^2-1:"%N,out)
