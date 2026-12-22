"""Numerical checks for the paper audit (evidence only).
(1) Lemma 3.2(a): S(x,y,z) >= 0 for the truncated kernel with delta = 1/100, Phi = max(delta dist(.,F), sup_F(l(y)-delta|.-y|)) as in (6.2), and for free values of Phi at the three
points subject only to |Phi(p)-Phi(q)| <= delta|p-q| (this is all that the proof uses), in particular near the critical configurations a ~ 2 Phi.
(2) Lemma 3.2(b) for random point masses.
(3) Theorem 4(b): E = two arcs of the graph of gamma(t) = 0.12 sin(3t)+0.05t^2: C nu_E = 2 sinh(b/2) off the graph and vanishing principal value on E.
(4) Remark 10.2, the example: mass at 0, total mass, principal values on the intervals, and the principal value -e/(abx) of the second part.
(5) The two integrals over the line in the proof of Lemma 6.2."""
import numpy as np
rng=np.random.default_rng(4)
def chi(t):                                              # smooth, nondecreasing, 0 on [0,1], 1 on [2,oo)
    s=np.clip(t-1,0,1); f=lambda u: np.where(u>0,np.exp(-1/np.maximum(u,1e-12)),0); return f(s)/(f(s)+f(1-s))
def S(p,Ph):                                             # p: (n,3) complex, Ph: (n,3)
    k=lambda i,j: chi(np.abs(p[:,i]-p[:,j])/((Ph[:,i]+Ph[:,j])/2))/(p[:,i]-p[:,j])
    return (k(0,1)*np.conj(k(0,2))+k(1,0)*np.conj(k(1,2))+k(2,0)*np.conj(k(2,1))).real
d=.01; n=2_000_000; worst=[]
F=rng.uniform(-1,1,60)+1j*rng.uniform(-1,1,60); l=10**rng.uniform(-3,-.5,60)
Phi=lambda x: np.maximum(d*np.min(np.abs(x[...,None]-F),-1),np.max(l-d*np.abs(x[...,None]-F),-1))
for r in range(3):
    m=300_000; x=rng.uniform(-1,1,m)+1j*rng.uniform(-1,1,m); s=Phi(x)*10**rng.uniform(-.3,.8,m); p=np.stack([x,x+s*np.exp(2j*np.pi*rng.random(m)),x+s*rng.random(m)*2*np.exp(2j*np.pi*rng.random(m))],1); q=S(p,Phi(p)); worst.append((q*Phi(x)**2).min())
print("(1) min S*Phi^2, Phi from (6.2): %.2e"%min(worst)); worst=[]
for r in range(5):
    a=rng.uniform(.9,2.2,n); y=np.zeros(n)+0j; z=a+0j; x=a*(rng.random(n)+1j*rng.random(n)*.5); p=np.stack([x,y,z],1); P0=np.ones(n); u=rng.uniform(-1,1,(n,2)); Ph=np.stack([P0,P0+u[:,0]*d*np.abs(x-y),P0+u[:,1]*d*np.abs(x-z)],1)
    Ph[:,2]=np.clip(Ph[:,2],Ph[:,1]-d*a,Ph[:,1]+d*a); worst.append(S(p,Ph).min())
print("    min S, free values of Phi close to 1, long side in [0.9,2.2]: %.2e"%min(worst))
N=40; w=rng.random(N); x=rng.normal(size=N)+1j*rng.normal(size=N); Ph=Phi(x); K=np.zeros((N,N),complex)
for i in range(N):
    for j in range(N):
        if i!=j: K[i,j]=chi(abs(x[i]-x[j])/((Ph[i]+Ph[j])/2))/(x[i]-x[j])
lhs=(w*np.abs(K@w)**2).sum(); I=np.indices((N,N,N)).reshape(3,-1); T=(K[I[0],I[1]]*np.conj(K[I[0],I[2]])+K[I[1],I[0]]*np.conj(K[I[1],I[2]])+K[I[2],I[0]]*np.conj(K[I[2],I[1]])).real; print("(2) relative difference: %.1e"%abs(1-(T*w[I[0]]*w[I[1]]*w[I[2]]).sum()/3/lhs))
g=lambda t:.12*np.sin(3*t)+.05*t*t; ga=lambda t:.36*np.cos(3*t)+.1*t; Z=lambda t:t+1j*g(t); J=[(0.,.35),(.6,1.)]
def b(z,exc=None):                                       # int_E dw/(z-w); branch: continuous argument along the arc, by summation over short pieces
    s=0
    for i,(p,q) in enumerate(J):
        t=Z(np.linspace(p,q,4001)); r=(z-t[1:])/(z-t[:-1]); s=s-np.log(r).sum()
    return s
def bpv(t0):                                             # mean of the limits from both sides
    e=1e-6; return (b(Z(t0)+1j*e)+b(Z(t0)-1j*e))/2
th=(np.arange(600)+.5)*np.pi/600; G=[]
for p,q in J:
    t=(p+q)/2-(q-p)/2*np.cos(th); dt=(q-p)/2*np.sin(th)*np.pi/600; G.append((t,2/np.pi*np.array([np.cosh(bpv(s)/2) for s in t])*(1+1j*ga(t))*dt))
tt=np.concatenate([a for a,_ in G]); m=np.concatenate([a for _,a in G]); err=max(abs((m/(z-Z(tt))).sum()-2*np.sinh(b(z)/2)) for z in (.5+.3j,-.4-.2j,.2-.35j,1.3+.1j,.475+Z(.475).imag*1j+.05j))
# principal value at the node t_i of the quadrature: symmetric deletion in theta plus the correction for the smooth density
pv=[]
for (t,mm) in G:
    for i in (150,300,437):
        w0=Z(t[i]); r=np.arange(len(tt)); o=[k for k in r if tt[k]!=t[i]]; s=(m[o]/(w0-Z(tt[o]))).sum()
        D=mm; h=lambda k: D[k]/(w0-Z(t[k])); s+=-(h(i+1)+h(i-1)) + (4*(h(i+1)+h(i-1))-(h(i+2)+h(i-2)))/3 + (h(i+1)+h(i-1)); s-= (h(i+1)+h(i-1))*0
        near=(4*(h(i+1)+h(i-1))-(h(i+2)+h(i-2)))/3/2; pv.append(abs((m[o]/(w0-Z(tt[o]))).sum()+near))
print("(3) |C nu_E - 2 sinh(b/2)| <= %.1e at five points; principal values on E <= %.1e"%(err,max(pv)))
a,bb,e=1.,2.,.4; f=lambda x:(x*x-e)/(np.pi*np.abs(x)*np.sqrt((x*x-a*a)*(bb*bb-x*x))); M=4000; th=(np.arange(M)+.5)*np.pi/M; t=(a+bb)/2-(bb-a)/2*np.cos(th); ds=(bb-a)/2*np.sin(th)*np.pi/M; mass=2*(f(t)*ds).sum(); 
def pv2(x0):                                             # subtract the known transform of dx/(pi sqrt((x-a)(b-x))), which vanishes on (a,b)
    w=1/(np.pi*np.sqrt((t-a)*(bb-t))); c=f(x0)*np.pi*np.sqrt((x0-a)*(bb-x0)); return (((f(t)-c*w)/(x0-t))*ds).sum()+((f(t)*ds)/(x0+t)).sum()
print("(4) mass of the density %.6f, mass at 0 %.6f, sum %.6f;"%(mass,e/(a*bb),mass+e/(a*bb))," pv + e/(abx):",["%.1e"%abs(pv2(x0)+e/(a*bb*x0)) for x0 in (1.234,1.5,1.81)])
s=np.linspace(-1,1,2_000_001); v=np.maximum(.5-np.sqrt(.01+s*s),0).mean()*2; print("(5) int (1/2-|w-w'|)^+ over L at distance 1/10: %.4f (>= 0.15);  annulus integral: %.3f"%(v,(lambda u:np.minimum(1,np.maximum(0,np.minimum(np.hypot(u,.1)-10,20-np.hypot(u,.1)))).mean()*50)(np.linspace(-25,25,2_000_001))))
