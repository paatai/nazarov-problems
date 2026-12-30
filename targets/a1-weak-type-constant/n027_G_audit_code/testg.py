# Curated by Paata Ivanisvili
# G3(b): g=N for large b on my grid (Q=2, 1.5); G4 with a flat part (counterexample) and without; G1 sanity
import numpy as np
for fn,Q in (("g1.5.bin",1.5),("g2.bin",2.)):
    f=open('/tmp/e/'+fn,'rb'); n=int(np.fromfile(f,np.int32,1)[0]); x=np.fromfile(f,float,n); g=np.fromfile(f,float,n*n).reshape(n,n)
    out=[]
    for j in range(n):
        if x[j]>4: a=x[1:j]; out.append((round(x[j],2),float('%.1e'%np.max(g[1:j,j]-(1-a/x[j])*(Q-x[j]/2)))))
    print(fn,"max_a (g-N)(.,b):",out[::3])
# G4: F for piecewise linear phi, X_p[F] by hulls on a grid
def F_of(t,ph,sg,q,c,Q):
    def F(a,b):
        if a>b:a,b=b,a
        if a<=0: return Q-(b-a)/2
        if b>=c:
            r=[ph[i]/(b-t[i]) for i in range(len(t))]; k=max(range(len(t)),key=lambda i:(round(r[i],14),i)); 
            if a>=t[k]: return -(sg[k]-ph[k]**2/(b-t[k]))*(b-a)
        if a>=c: return 0. if a==b else -1e9
        k=max(i for i in range(len(t)) if t[i]<=a+1e-12); p=ph[k]-q[k]*(a-t[k]); s=sg[k]-q[k]**2*(a-t[k]); return p*p-(b-a)*s
    return F
def test(name,t1,a0,u_list,Q):
    # phi flat on [0,t1], then slope q2 with sigma=phi q
    q=[0.,.5/np.sqrt(Q)] if t1>0 else [.5/np.sqrt(Q)]; t=[0.,t1] if t1>0 else [0.]; ph=[np.sqrt(Q)]*len(t); sg=[.5]*len(t); c=t[-1]+ph[-1]**2/sg[-1]
    F=F_of(t,ph,sg,q,c,Q); G=np.linspace(0,12,481); n=len(G); M=np.array([[F(a,b) for b in G] for a in G]); i0=np.argmin(abs(G-a0)); p=M[i0,i0]/Q; X=M.copy()
    for i in range(n):
        if G[i]>=2: X[i,i]=max(X[i,i],p*(Q-1))
    def hull(Y):
        st=[]
        for k in range(n):
            while len(st)>=2 and (Y[st[-1]]-Y[st[-2]])*(k-st[-2])<=(Y[k]-Y[st[-2]])*(st[-1]-st[-2]): st.pop()
            st.append(k)
        return np.maximum(Y,np.interp(np.arange(n),st,Y[st]))
    for r in range(12):
        for i in range(n): X[i]=hull(X[i])
        for j in range(n): X[:,j]=hull(X[:,j])
    for u in u_list:
        jm=np.argmin(abs(G-(a0+u))); jz=(i0+jm)//2; jm=2*jz-i0; print("  %s a=%.1f b-=%.2f: rhs-F(z) = %+.4f"%(name,a0,G[jm],0.5*M[i0,i0]+0.5*X[i0,jm]-M[i0,jz]))
test("linear phi (c=2Q)",0,2.0,[0.6,1.0,1.4,1.8],2.); test("phi flat on [0,4]",4.,2.5,[0.6,1.0,2.0,4.0],2.); test("phi flat on [0,4]",4.,5.0,[0.9,1.4,2.0,2.6],2.)
