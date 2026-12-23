import numpy as np, math
c3=0.597082517059
def A(x): return (1+x*x)*(math.pi/2+x)+x
def moments(x,t0,n=400):
    R=math.sqrt(1+x*x); t=np.linspace(-t0,t0,n+1)
    s=np.concatenate(([-1.0],R*np.sin(t),[1.0])); r=np.concatenate(([0.0],x+R*np.cos(t),[0.0]))
    s2=np.roll(s,-1); r2=np.roll(r,-1); cr=np.abs(s*r2-s2*r)/2
    cr_signed=(s2*r-s*r2)/2
    return (cr_signed*(r+r2)/3).sum(), (cr_signed*(r*r+r2*r2+r*r2)/6).sum()   # int r, int r^2
def supJ(x,a):
    R=math.sqrt(1+x*x); tm=math.pi-math.acos(max(-1,min(1,x/R)))   # end points (+-1,0) of the arc
    best=-9
    for t0 in np.linspace(0.02,tm,60):
        m1,m2=moments(x,t0); best=max(best,a*m2-c3*m1)
    return best
print("half disc check:",moments(0,math.pi/2),"expected",(2/3,math.pi/8))
for r in (0.2,0.15):
    l=1/math.sqrt(1+r*r); h=r*l; b=c3*l; N=1200; ex=bd=0
    for i in range(N):
        f=math.pi/2+math.pi/2*(i+0.5)/N; a=math.sin(f); k=-math.cos(f); x=r*k; w=math.pi/2/N
        D=0.75*h*k-b*(1-a)
        if D>0: bd+=D*(2/3+x*A(x))*w
        if a>0.8: ex+=max(0,supJ(x,a))*l**4*w
    loss=min((h*l/3)*y*(b-y/4) for y in np.linspace(b,1,1001))
    print(f"h/l={r}: true gain={ex:.5f}, rigorous bound of the gain={bd:.5f}, loss={loss:.5f}")
