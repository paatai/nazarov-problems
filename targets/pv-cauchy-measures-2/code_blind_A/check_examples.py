# Curated by Paata Ivanisvili
# Theorem 5 on examples: E = union of arcs of a graph, b(z) = sum log((z-a_j)/(z-b_j)), density (2/pi) cosh(b_pv/2) dw. Quadrature: Gauss-Chebyshev in every arc.
import numpy as np
def run(gam,dgam,ints,n=4000):
    w=lambda t:t+1j*gam(t); ends=[(w(a),w(b)) for a,b in ints]
    lg=lambda z,a,b: np.log((z-a)/(z-b))
    T,Dw=[],[]
    for a,b in ints:
        th=(np.arange(n)+.5)*np.pi/n; T.append((a+b)/2-(b-a)/2*np.cos(th)); Dw.append((b-a)/2*np.sin(th)*np.pi/n)
    dens=[]
    for (a,b),t in zip(ints,T):
        z=w(t); val=0
        for (A,B),(a1,b1) in zip(ends,ints): val=val+(np.log((z-A)/(B-z)) if a1==a else lg(z,A,B))     # principal value on the arc itself
        dens.append(2/np.pi*np.cosh(val/2)*(1+1j*dgam(t)))
    t=np.concatenate(T); g=np.concatenate([d*q for d,q in zip(dens,Dw)]); W=w(t)
    b=lambda z: sum(lg(z,A,B) for A,B in ends)
    test=np.array([.3+1j,-2+.5j,.1-.7j,3-.2j,-.4+.4j]); err=max(abs(np.sum(g/(z-W))-2*np.sinh(b(z)/2)) for z in test)
    # principal value at the midpoints between the nodes (the trapezoidal rule in theta is exact for the singular part up to exponentially small terms)
    pv=[]
    for (a,bb) in ints:
        for th0 in (np.arange(n)[n//10:n:n//10])*np.pi/n: z=w((a+bb)/2-(bb-a)/2*np.cos(th0)); pv.append(abs(np.sum(g/(z-W))))
    return abs(np.sum(g)-sum(B-A for A,B in ends)),err,max(pv),np.sum(abs(g))
print('E in R, three intervals: |mass-|E||, max|Cnu-2sinh(b/2)|, max|p.v.|, total variation:',['%.2e'%v for v in run(lambda t:0*t,lambda t:0*t,[(-1,-.2),(0,.5),(.7,1.3)])])
for ka in (.05,.2,.6):
    print('graph with slope up to %.2f, two arcs:'%ka,['%.2e'%v for v in run(lambda t:ka*np.sin(2*t)/2,lambda t:ka*np.cos(2*t),[(-1,.1),(.4,1.2)])])
