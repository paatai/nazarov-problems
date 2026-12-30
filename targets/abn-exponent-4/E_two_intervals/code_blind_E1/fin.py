# Curated by Paata Ivanisvili
# heights of two intervals (tanh-sinh quadrature) and first test of the final inequalities
import numpy as np
h=1/16.; s=np.arange(-64,65)*h
TS=np.pi/2*np.sinh(s); X1=1/(1+np.exp(-2*TS)); X1c=1/(1+np.exp(2*TS)); W1=h*np.pi/2*np.cosh(s)*2*X1*X1c   # nodes on (0,1): x=X1, 1-x=X1c
def heights(q,k):
    """Sigma_1=[-(1-q),0], gap (0,k), Sigma_2=[k,k+q]; returns n1,n2,p,(c1,c2)"""
    A=1-q
    # Sigma_1: x=-A*sin^2(th), th in (0,pi/2)
    th=np.pi/2*X1; w=np.pi/2*W1; s2=np.sin(th)**2
    x=-A*s2; f1=2/np.sqrt((k-x)*(k+q-x))            # dx/sqrt(|x|(x+A)) = 2 dth
    y=q*s2;  f2=2/np.sqrt((k+y)*(k+y+A))            # x=k+y on Sigma_2
    M=np.array([[np.sum(w*f1),np.sum(w*f1*x)],[np.sum(w*f2),np.sum(w*f2*(k+y))]])
    r=-np.array([np.sum(w*f1*x*x),np.sum(w*f2*(k+y)**2)])
    c=np.linalg.solve(M,r); disc=np.sqrt(c[1]**2-4*c[0]); c2=(-c[1]+disc)/2; c1=(-c[1]-disc)/2
    # n2: integral over y in (0,y2), y2=c2-k ; P=(x-c1)(x-c2)
    def part(L,xf,g):  # integrate over th in (0,th0)
        return None
    y2=c2-k; t0=np.arcsin(np.sqrt(min(max(y2/q,0),1))); th=t0*X1; w=t0*W1; y=q*np.sin(th)**2
    n2=np.sum(w*2/np.sqrt((k+y)*(k+y+A))*np.abs((k+y-c1)*(y-y2)))
    x2=-c1; t0=np.arcsin(np.sqrt(min(max(x2/A,0),1))); th=t0*X1; w=t0*W1; z=A*np.sin(th)**2
    n1=np.sum(w*2/np.sqrt((k+z)*(k+q+z))*np.abs((z-x2)*(-z-c2)))
    th=np.pi/2*X1; w=np.pi/2*W1; x=k*np.sin(th)**2
    p=np.sum(w*2/np.sqrt((x+A)*(k+q-x))*np.abs((x-c1)*(x-c2)))
    return n1,n2,p,(c1,c2)
PH=np.concatenate([np.geomspace(1e-6,.05,300),np.linspace(.05,np.pi/2,1500)])
def HN(q,k):
    a0=(1-q)/2; rho=np.sqrt((q+k)/(1+k)); om=2/np.pi*np.arctan(rho/np.tan(PH/2)); return ((.5-a0*np.sin(PH))/om).min()
def a(D): D=np.maximum(D,0); return 2*np.sqrt(D*(1+D))/(1+2*D)
if __name__=="__main__":
    from expo import martin
    print(heights(.3,.2)[:3], martin([(0,.7),(.9,1.2)])[0]); print(heights(.01,1e-6)[:3])
    print("columns: q, z=HN/n-1, target k/(1+k), ratio LB/target for a(D), a(D-.1), slit p>=D")
    for k in (.29,.25,.2,.15,.1,.05,.02,.01,1e-3,1e-4,1e-6):
        row=[]
        for q in (.5,.3,.2,.1,.05,.02,.01,1e-3,1e-4,1e-6):
            n1,n2,p,_=heights(q,k); z=HN(q,k)/n2-1; D=np.linspace(0,max(z,0),4001); tg=k/(1+k); c=2*n2/(1+k)
            v=[c*((z-D)*f).max()/tg for f in (a(D),a(D-.1),2*D/np.sqrt(1+4*D*D))]
            row.append(f"{q:g}: z={z:.2f} [{v[0]:.2f} {v[1]:.2f} {v[2]:.2f}]")
        print(f"k={k:g} | "+" | ".join(row),flush=True)
