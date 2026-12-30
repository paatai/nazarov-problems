# Curated by Paata Ivanisvili
# certified check (interval arithmetic, python-flint) of the elementary inequality (6.7):  E = w0*h + q h^2 (1-w0)^2/(2(1-q)) < 1/2,  q h < 1/2  for 0<k<=1/4, 0<q<=2k,
# w0=(2/pi)arctan sqrt((q+k)/(1+k)), h=(1+k)/pi*(sqrt((1-q)/k)+arctan sqrt(k/(1-q))).  Variables: rho=q/k in [0,2], v=sqrt(k) in [0,1/2]; w0*h=(w0/v)(v h), q h^2=rho (v h)^2.
from flint import arb, ctx
ctx.prec=80; pi=arb.pi()
def iv(a,b): return arb((a+b)/2,(b-a)/2*(1+1e-12)+1e-18)
def hi(x): return float((x.mid()+x.rad()).str(20,radius=False)) if False else float(x.upper())
def upper(r1,r2,v1,v2):
    r=iv(r1,r2); v=iv(v1,v2); k=v*v; c=((1+r)/(1+k)).sqrt()
    lo=(2/pi)*((arb(v1)*((1+arb(r1))/(1+arb(v1)**2)).sqrt()).atan())      # w0 is increasing in rho and v
    w_over_v=(2/pi)*c if v1==0 else (2/pi)*((v*c).atan())/v
    s=(1-r*k).sqrt(); vh=(1+k)/pi*(s+v*(v/s).atan()); E=w_over_v*vh+r*vh*vh*(1-arb(float(lo.lower())))**2/(2*(1-r*k)); return float(E.upper()),float((r*v*vh).upper())
import itertools
stack=[(i/8,(i+1)/8,j/32,(j+1)/32) for i in range(16) for j in range(16)]; n=0; mx=0; mq=0
while stack:
    b=stack.pop(); e,qh=upper(*b); n+=1
    if e<.4999 and qh<.4999: mx=max(mx,e); mq=max(mq,qh); continue
    r1,r2,v1,v2=b; assert r2-r1>1e-6, (b,e,qh)
    if (r2-r1)/2>(v2-v1)*2: m=(r1+r2)/2; stack+=[(r1,m,v1,v2),(m,r2,v1,v2)]
    else: m=(v1+v2)/2; stack+=[(r1,r2,v1,m),(r1,r2,m,v2)]
print('verified on',n,'boxes; largest upper bound of E %.4f, of q h %.4f'%(mx,mq))
import math
E=lambda q,k:(lambda w,h: w*h+q*h*h*(1-w)**2/(2*(1-q)))((2/math.pi)*math.atan(math.sqrt((q+k)/(1+k))),(1+k)/math.pi*(math.sqrt((1-q)/k)+math.atan(math.sqrt(k/(1-q)))))
print('true maximum about %.4f'%max(E(r*k,k) for r in [i/100 for i in range(1,201)] for k in [(j/400)**2 for j in range(1,201)]))
