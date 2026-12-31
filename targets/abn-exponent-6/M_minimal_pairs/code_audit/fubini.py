# Curated by Paata Ivanisvili
# Lemma F: u = u_S (Lambda u = 1 on S, u = 0 off S, u <= |S|/2), h-clusters K, g_K = (1/pi) int_{S\K} u(y) dist(y,K)^-2 dy.
# Claims: sum_K g_K <= |S|/h ; sup_K u <= (1/2)|S n K| (1+g_K)
import numpy as np
def solve(S,nper):
    """S list of intervals; Chebyshev (second kind) collocation on each interval: u = sum c_k sqrt(1-s^2) U_k(s) on each piece"""
    N=len(S); m=nper; X=[];pc=[]
    s=np.cos(np.pi*np.arange(1,m+1)/(m+1)); th=np.pi*np.arange(1,m+1)/(m+1)
    c=np.array([(a+b)/2 for a,b in S]); r=np.array([(b-a)/2 for a,b in S])
    A=np.zeros((N*m,N*m))
    U=np.array([np.sin((k+1)*th)/np.sin(th) for k in range(m)]).T
    for i in range(N):
        x=c[i]+r[i]*s
        for j in range(N):
            if i==j: A[i*m:(i+1)*m,j*m:(j+1)*m]=U*np.arange(1,m+1)/r[i]
            else:
                # Lambda of sqrt(1-s^2)U_k off the interval: -(1/pi) int u(y)/(x-y)^2 dy = -(k+1) * z^{k+1}.../...
                t=(x-c[j])/r[j]; sg=np.sign(t); t=np.abs(t); q=t-np.sqrt(t*t-1); dq=1-t/np.sqrt(t*t-1)
                # Hilbert transform: (1/pi) int sqrt(1-y^2)U_k(y)/(t-y) dy = q^{k+1}; derivative in t gives -(1/pi) int u/(t-y)^2 = (k+1) q^k dq
                for k in range(m): A[i*m:(i+1)*m,j*m+k]=(k+1)*q**k*dq*(sg**k)/r[j]
    C=np.linalg.solve(A,np.ones(N*m)).reshape(N,m)
    return c,r,C
def uval(c,r,C,i,s):
    th=np.arccos(s); return sum(C[i,k]*np.sin((k+1)*th) for k in range(C.shape[1]))
def check(S,h,nper=14):
    S=sorted(S); c,r,C=solve(S,nper); cl=[[0]]
    for i in range(1,len(S)):
        if S[i][0]-S[i-1][1]>=h: cl.append([i])
        else: cl[-1].append(i)
    gx,gw=np.polynomial.legendre.leggauss(40); hull=[(S[k[0]][0],S[k[-1]][1]) for k in cl]
    Y=[];W=[];Uv=[];own=[]
    for q,k in enumerate(cl):
        for i in k:
            t=np.sin(np.pi/2*gx); y=c[i]+r[i]*t; w=gw*np.pi/2*np.cos(np.pi/2*gx)*r[i]; Y+=list(y);W+=list(w);Uv+=list(uval(c,r,C,i,t));own+=[q]*len(y)
    Y=np.array(Y);W=np.array(W);Uv=np.array(Uv);own=np.array(own); g=[];sup=[];mea=[]
    for q,(a,b) in enumerate(hull):
        d=np.where(Y<a,a-Y,np.where(Y>b,Y-b,np.inf)); d[own==q]=np.inf; g.append((W*Uv/d**2).sum()/np.pi); sup.append(Uv[own==q].max()); mea.append(sum(S[i][1]-S[i][0] for i in cl[q]))
    g=np.array(g);sup=np.array(sup);mea=np.array(mea); tot=sum(b-a for a,b in S)
    return tot/h,g.sum(),(sup/(.5*mea*(1+g))).max(),(sup/(.5*mea)).max(),np.median(sup/(.5*mea)),len(cl)
if __name__=="__main__":
    rng=np.random.default_rng(3); worst=0;w2=0
    for tr in range(60):
        n=rng.integers(4,40); L=10**rng.uniform(-2.5,1,size=n); G=10**rng.uniform(-2.5,.5,size=n); x=0;S=[]
        for l,gp in zip(L,G): S.append((x,x+l)); x+=l+gp
        h=10**rng.uniform(-2,.3); a=check(S,h); worst=max(worst,a[1]/a[0]); w2=max(w2,a[2])
    print('random sets: max of (sum g_K)/(|S|/h) =',round(worst,3),' max of sup_K u/(|SnK|(1+g_K)/2) =',round(w2,3))
    # one very long cluster, middle clusters, and short clusters h=.01 between them (the case of the caution)
    S=[(0,1.)];x=1.
    for j in range(8):
        for k in range(6): S.append((x+.01,x+.02)); x+=.02
        S.append((x+.01,x+.01+.12)); x+=.13
    a=check(S,.009); print('long 1, 8 middle .12, 48 short .01, gaps .01: |S|/h=%.1f sum g=%.2f; max u/(|K|/2)=%.2f median %.2f; clusters %d'%(a[0],a[1],a[3],a[4],a[5]))
    S1=solve([(-1,1)],8); print('test: u of (-1,1) at 0 =',float(uval(*S1,0,np.array([0.]))[0]))
