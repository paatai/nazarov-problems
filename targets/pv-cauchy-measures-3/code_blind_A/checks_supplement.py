"""Curated by Paata Ivanisvili.
Sanity checks for the supplement (evidence only, no proof uses them).
Arcs s_i = chords (centre x_i, half length r_i, direction d_i).  A measure on s_i is sum_k c_ik T_k(t)/(pi sqrt(1-t^2)) dt, z=x_i+r_i d_i t;
its Cauchy transform is sum_k c_ik w^k/(r_i d_i sqrt(xi^2-1)), w=xi-sqrt(xi^2-1); on s_i the principal value is -sum_k c_ik U_{k-1}(t)/(r_i d_i).
A. Lemma 3: the norm of (lambda_i e_i) -> (lambda_i f_i) in sup norm, for constant data e_i, random lambda_i, random missing cells, a curved arc.
B. Theorem 6: cells of a complex elementary solution on two curved arcs, exact masses, distance of the new elementary solution.
C. Theorem 5: positive solution on two curved arcs (critical trajectories); phase of the density of the discretised solution on all arcs."""
import numpy as np
rng=np.random.default_rng(5)
sq=lambda x:np.sqrt(x-1)*np.sqrt(x+1)
def system(x,r,d,K):
    """matrix of the principal values at K Chebyshev nodes of every arc, for the coefficients k=0..K"""
    n=len(x); t=np.cos(np.pi*np.arange(1,K+1)/(K+1)); z=(x[:,None]+(r*d)[:,None]*t).ravel()
    A=np.zeros((n*K,n,K+1),complex)
    for j in range(n):
        xi=(z-x[j])/(r[j]*d[j]); own=np.zeros(n*K,bool); own[j*K:(j+1)*K]=True
        xi=np.where(own,2.0,xi); s=sq(xi); w=xi-s
        for k in range(K+1): A[:,j,k]=w**k/s/(r[j]*d[j])
        ph=np.arccos(t); A[own,j,0]=0
        for k in range(1,K+1): A[own,j,k]=-np.sin(k*ph)/np.sin(ph)/(r[j]*d[j])
    return z,A
def field(z,x,r,d,c,skip=None):
    out=np.zeros(z.shape,complex)
    for j in range(len(x)):
        if j==skip: continue
        xi=(z-x[j])/(r[j]*d[j]); s=sq(xi); w=xi-s; out+=np.polyval(c[j][::-1],w)/s/(r[j]*d[j])
    return out
# ---------- A
print("A. sup-norm bound of the solution operator for constant data (theta=0.1)")
theta=.1; K=5
for n in (40,80,160,320):
    s=np.linspace(0,1,n+1); mid=(s[1:]+s[:-1])/2; h=1/n
    curve=lambda u:u+.3j*np.sin(3*u); keep=rng.random(n)>.15; mid=mid[keep]
    lam=np.where(rng.random(len(mid))<.6,1-theta,10**rng.uniform(-2,0,len(mid))*(1-theta))
    L=np.abs(curve(s[1:])-curve(s[:-1])).mean(); a,b=curve(mid-lam*h/2),curve(mid+lam*h/2); x=(a+b)/2; r=np.abs(b-a)/2; d=(b-a)/np.abs(b-a)
    z,A=system(x,r,d,K); m=len(x); M=A[:,:,1:].reshape(m*K,m*K)
    rhs=-np.repeat(np.eye(m)/lam,K,axis=0).astype(complex); C=np.linalg.solve(M,rhs).reshape(m,K,m)   # C(tau)=-e_i, e_i = 1/lam_i on arc i
    own=np.zeros((m*K,m),complex)
    for j in range(m): own[j*K:(j+1)*K]=A[j*K:(j+1)*K,j,1:]@C[j]
    f=-own                                                                                    # f_i = - (own field of tau_i)
    row=(np.abs(f).sum(axis=1).reshape(m,K).max(axis=1)*lam).max()
    print("   %3d arcs (smallest lambda %.3f): norm %.3f"%(m,lam.min(),row))
# ---------- B, C: two arcs
def arcs_solution(E,p1):              # E=(e1,e2,e3,e4), P=z-c with period p1 on [e1,e2], total mass 1; returns c
    th=(np.arange(2000)+.5)*np.pi/2000
    def per(P,i):
        a,b=E[2*i],E[2*i+1]; u=np.cos(th); z=(a+b)/2+(b-a)/2*u; o=[E[k] for k in range(4) if k//2!=i]
        q=(z-(o[0]+o[1])/2)/((o[1]-o[0])/2); return np.mean(P(z)/(sq(q)*(o[1]-o[0])/2))
    m0,m1=per(lambda z:z,0),per(lambda z:1+0*z,0); return (m0-p1)/m1
def density_on(E,c,i,z,dz):           # (i/pi) P/rho_+ dz along a curve z from E[2i] to E[2i+1], as density in the parameter
    a,b=E[2*i],E[2*i+1]; o=[E[k] for k in range(4) if k//2!=i]; q=(z-(o[0]+o[1])/2)/((o[1]-o[0])/2)
    r=1j*np.sqrt((z-a)/(b-a))*np.sqrt((b-z)/(b-a))*(b-a); return 1j/np.pi*(z-c)/(r*sq(q)*(o[1]-o[0])/2)*dz
def cells(curves,E,c,n,theta,K=7,sub=400):
    x=[];r=[];d=[];p=[];ref=[]
    for i,cv in enumerate(curves):
        u=np.linspace(0,1,20001); z=cv(u); s=np.concatenate([[0],np.cumsum(np.abs(np.diff(z)))]); S=s[-1]; ni=max(2,int(round(n*S)))
        for k in range(ni):
            lo,hi=S*k/ni,S*(k+1)/ni; smid=(lo+hi)/2
            # mass of the cell by the substitution s = lo+(hi-lo)*sin^2 (end point singularities)
            ph=(np.arange(sub)+.5)/sub*np.pi/2; ss=lo+(hi-lo)*np.sin(ph)**2; uu=np.interp(ss,s,u); zz=cv(uu); eps=1e-6; dzds=(cv(np.clip(uu+eps,0,1))-cv(np.clip(uu-eps,0,1))); dzds/=np.abs(dzds)
            g=density_on(E,c,i,zz,dzds); wt=(hi-lo)*2*np.sin(ph)*np.cos(ph)*(np.pi/2/sub); p.append(np.sum(g*wt))
            A,B=cv(np.interp(smid-(1-theta)*(hi-lo)/2,s,u)),cv(np.interp(smid+(1-theta)*(hi-lo)/2,s,u)); x.append((A+B)/2); r.append(abs(B-A)/2); d.append((B-A)/abs(B-A)); ref.append((ss,g,wt,smid,(1-theta)*(hi-lo)/2))
    return map(np.array,(x,r,d,p)),ref
def run(curves,E,c,n,theta,K=7):
    (x,r,d,p),ref=cells(curves,E,c,n,theta,K); m=len(x); z,A=system(x,r,d,K); M=A[:,:,1:].reshape(m*K,m*K); C=np.linalg.solve(M,-A[:,:,0]@p).reshape(m,K)
    c_all=np.column_stack([p,C]); dist=0; phase=0
    for j in range(m):
        ss,g,wt,smid,h=ref[j]; t=(ss-smid)/h; ins=np.abs(t)<1; ph=np.arccos(t[ins]); val=sum(c_all[j,k]*np.cos(k*ph) for k in range(K+1))
        new=np.zeros(len(ss),complex); new[ins]=val/(np.pi*np.sin(ph)*h)
        # integrate |new-g| : compare on a fine grid; the singular part of `new` near the ends is integrated in the variable ph
        php=(np.arange(2000)+.5)*np.pi/2000; tt=np.cos(php); gg=np.interp(smid+h*tt,ss,g.real)+1j*np.interp(smid+h*tt,ss,g.imag); vv=sum(c_all[j,k]*np.cos(k*php) for k in range(K+1))
        dist+=np.mean(np.abs(vv-gg*np.pi*np.sin(php)*h))+np.sum(np.abs(g)*wt*(~ins)); phase=max(phase,np.max(np.abs(np.angle(vv/p[j]))))
    return m,dist,phase
E=np.array([-1.2+0j,-.2+.3j,.5+.1j,1.5-.4j]); c=arcs_solution(E,.35+.25j)
bend=lambda a,b,k:(lambda u:a+(b-a)*(u+1j*k*np.sin(np.pi*u)))
print("B. complex elementary solution on two curved arcs, total mass 1")
for theta in (.2,.1,.05,.02):
    print("   theta=%.2f:"%theta,"  ".join("%d arcs: |nu'-nu|=%.4f"%run([bend(E[0],E[1],.2),bend(E[2],E[3],-.15)],E,c,n,theta)[:2] for n in (15,40,100)))
E=np.array([-1.+0j,-.1+.5j,.3-.4j,1.3+.2j]); c=arcs_solution(E,.45)
def trajectory(i,n=4000):             # critical trajectory from E[2i] to E[2i+1]: W real, integrate dz/dW with the substitution W=p(1-cos)/2
    a,b=E[2*i],E[2*i+1]; o=[E[k] for k in range(4) if k//2!=i]; p=.45 if i==0 else .55
    # z = (a+b)/2-(b-a)/2 cos(theta), theta complex, d theta/dF = pi p / ((z-c)/(sq(q)(o1-o0)/2))
    q=lambda z:(z-c)/(sq((z-(o[0]+o[1])/2)/((o[1]-o[0])/2))*(o[1]-o[0])/2); th=0j; out=[0j]; h=1/n
    f=lambda th:np.pi*p/q((a+b)/2-(b-a)/2*np.cos(th))
    for _ in range(n):
        k1=f(th);k2=f(th+h*k1/2);k3=f(th+h*k2/2);k4=f(th+h*k3); th+=h*(k1+2*k2+2*k3+k4)/6; out.append(th)
    z=(a+b)/2-(b-a)/2*np.cos(np.array(out)); return z,abs(z[-1]-b)
Z=[trajectory(0),trajectory(1)]
print("C. positive solution on two critical trajectories (errors at the end points %.1e, %.1e; largest distance from the chords %.3f)"%(Z[0][1],Z[1][1],max(np.max(np.abs(((z-z[0])/(z[-1]-z[0])).imag))*abs(z[-1]-z[0]) for z,_ in Z)))
def curve_from(z):
    F=np.linspace(0,1,len(z)); v=(1-np.cos(np.pi*np.linspace(0,1,len(z))))/2; ph=np.linspace(0,np.pi,len(z))
    return lambda u:(lambda f:np.interp(f,F,z.real)+1j*np.interp(f,F,z.imag))(np.arccos(1-2*np.clip(u,0,1))/np.pi)
for theta in (.2,.1):
    print("   theta=%.2f:"%theta,"  ".join("%d arcs: dist %.4f, max phase %.4f"%run([curve_from(Z[0][0]),curve_from(Z[1][0])],E,c,n,theta) for n in (15,40,100)))
print("D. N intervals of length (1-theta)/N, masses +1/N on the left half, -1/N on the right half: total variation of the elementary solution")
for theta in (.3,.1,.03,.01,.003,.001):
    line=[]
    for n in (4,8,16,32):
        K=int(min(90,max(8,4/np.sqrt(theta)))); x=(np.arange(n)+.5)/n+0j; r=np.full(n,(1-theta)/(2*n)); d=np.ones(n)+0j; p=np.where(np.arange(n)<n//2,1.,-1.)/n
        z,A=system(x,r,d,K); C=np.linalg.solve(A[:,:,1:].reshape(n*K,n*K),-A[:,:,0]@p).reshape(n,K); ca=np.column_stack([p,C]).real
        ph=(np.arange(4000)+.5)*np.pi/4000; line.append(np.abs(ca@np.cos(np.outer(np.arange(K+1),ph))).mean(axis=1).sum())
    print("   theta=%.3f: "%theta+"  ".join("N=%d: %.2f"%(n,v) for n,v in zip((4,8,16,32),line)))
