# Curated by Paata Ivanisvili
# Theorem 5: nu_E = (2/pi) cosh(b/2) dw on E has vanishing principal value on E.
# E = image of finitely many intervals under t -> t+i*gamma(t).
import numpy as np
def nodes(a,b,n):                       # arcsine nodes: the density has -1/2 singularities at the end points
    th=(np.arange(n)+0.5)*np.pi/n
    return 0.5*(a+b)-0.5*(b-a)*np.cos(th),0.5*(b-a)*np.sin(th)*np.pi/n
def run(I,gam,dgam,n=1500):
    z=lambda t:t+1j*gam(t)
    T=[];W=[]
    for a,b in I:
        t,w=nodes(a,b,n);T.append(t);W.append(w)
    t=np.concatenate(T);w=np.concatenate(W);zeta=z(t);dz=1+1j*dgam(t)
    logprod=lambda x:sum(np.log((x-z(a))/(z(b)-x)) for a,b in I)   # p.v. int_E dw/(x-w), up to the branch
    # principal value by exact logarithms: int_{arc} dw/(x-w)=log((x-A)/(x-B)); on the arc the mean of the two sides
    def bpv(x,own):
        s=0
        for m,(a,b) in enumerate(I):
            A,B=z(a),z(b)
            if m!=own:
                tt,ww=nodes(a,b,4000); s+=np.sum((1+1j*dgam(tt))*ww/(x-z(tt)))
            else: s+=np.log(np.abs((x-A)/(x-B)))+1j*(np.angle((x-A)/(B-x)))
        return s
    own=np.repeat(np.arange(len(I)),n)
    b=np.array([bpv(zeta[i],own[i]) for i in range(len(t))])
    dens=(2/np.pi)*np.cosh(b/2)*dz
    mass=np.sum(dens*w)
    # p.v. on E at midpoints between nodes (in the angle variable the rule is spectrally accurate)
    err=[]
    for m,(a,c) in enumerate(I):
        th=np.arange(1,n)*np.pi/n; tm=0.5*(a+c)-0.5*(c-a)*np.cos(th)
        for q in tm[n//10:-n//10:97]:
            x=z(q); err.append(abs(np.sum(dens*w/(x-zeta))))
    # off E: Cnu = 2 sinh(b/2)
    zz=np.array([0.3+0.8j,-1.7+0.2j,2.5-1.1j])
    o=[abs(np.sum(dens*w/(q-zeta))-2*np.sinh(0.5*np.sum(dz*w/(q-zeta)))) for q in zz]
    return mass,max(err),max(o),dens
I=[(-1,-0.35),(-0.3,0.2),(0.5,0.6),(0.61,1.3)]
m,e,o,d=run(I,lambda t:0*t,lambda t:0*t)
print("line : mass=%.6f (|E|=%.6f), max |p.v.| on E=%.1e, |Cnu-2sinh| off E=%.1e, min density=%.3f (2/pi=%.3f)"%(m.real,sum(b-a for a,b in I),e,o,d.real.min(),2/np.pi))
g=lambda t:0.3*np.sin(2*t); dg=lambda t:0.6*np.cos(2*t)
m,e,o,d=run(I,g,dg)
print("curve: max |p.v.| on E=%.1e, |Cnu-2sinh| off E=%.1e, |mass|=%.4f"%(e,o,abs(m)))
