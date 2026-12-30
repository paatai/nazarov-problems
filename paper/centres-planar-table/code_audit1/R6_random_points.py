# Curated by Paata Ivanisvili
# paper audit 1, N121: (R6) at random points; W from the printed formula of Lemma 6.6, own search for tau, gamma_r, gamma_l
import numpy as np
from scipy.optimize import minimize
rng=np.random.default_rng(3); Gs,ts,gs=.42665687144034,.12385920269795,-.04999619110195; m=.263490200131/np.pi; G0=.42788
x,w=np.polynomial.legendre.leggauss(40); x=(x+1)/2; w=w/2
def I(f,a,b): return (b-a)*np.sum(w*f(a+(b-a)*x)) if b>a else 0.
def side(s,G,t,g0,Y):
    x0=np.sqrt(1-s*s); a=G-s; best=(9,0)
    def tot(E,g0,y1,e):
        ga=lambda y:g0-((y-G)**2-rho**2)/2
        v=E+g0*x0-I(lambda y:np.sqrt(np.maximum(t*t-ga(y)**2,0)),y1,e)-(y1-s)*np.sqrt(t*t-g0*g0)+I(lambda y:(y-G-2*t)*np.sqrt(1-y*y),e,Y); return v,ga
    if s>=G+t: return I(lambda y:(y-G-2*t)*np.sqrt(1-y*y),s,Y)-t*s*x0,-t*Y
    if not -t<g0<=0: return best
    rho,y1,E=(a/2,G+a/2,-3/8*a*a*x0) if s<G else (s-G,s,0.)
    d=(G+t)**2-G*G+rho**2+2*g0
    if d>=0 and y1<=(y2:=G+t+np.sqrt(d))<=Y: return tot(E,g0,y1,y2)[0],-t*Y
    v,ga=tot(E,g0,y1,Y); return (v,ga(Y)) if ga(Y)>=-t else best
def W(p,S,G,Y):
    t,a,b=p
    if not 0<t<.4: return 9.
    r,l=side(-S,G,t,a*t,Y),side(S,G,t,b*t,Y); return r[0]+l[0]+abs(r[1]-l[1])*np.sqrt(1-Y*Y)+2/3*S*S*np.sqrt(1-S*S)-2*t+t*G/m
st=[(.12,-.4,-.4),(.05,-.3,-.4),(.2,-.4,-.5),(.05,-.7,-.4),(.12,-.8,-.5),(.3,-.6,-.6),(.03,-.5,-.4)]; res=[]
while len(res)<250:
    S=.93*rng.random(); G=4*m+(G0-4*m)*rng.random()**.5; lo=(3*G+S)/2
    if lo>1: continue
    Y=lo+(1-lo)*rng.random(); t=ts-.3*(G-Gs)
    if S<=.05 and Y<1.83*G-.84*S or S<=.3 and Y>=G+t+np.sqrt(2*G*t+t*t+(G+S)**2/4+2*(gs+.02*S)): continue
    v=min(minimize(W,p,args=(S,G,Y),method='Nelder-Mead',options=dict(maxiter=150)).fun for p in st); res.append((v,S,G,Y))
print(len(res),"points, largest min W:",max(res))
