# Curated by Paata Ivanisvili
# test (not part of a proof): (1) velocity of the arcsine front is constant for |x|<h; (2) full SQG velocity of a y-periodic arcsine front against v = c + (2A/pi) log(2/h(y))
import numpy as np
A=1.0
# (1)
def v1(x,h,n=200000):
    s=(np.arange(n)+.5)*np.pi/n; xp=h*np.cos(s)          # dx'/sqrt(h^2-x'^2)=ds
    return -(1/np.pi)*(2*A/np.pi)*np.mean(np.log(np.abs(x-xp)))*np.pi
for h in (0.3,0.01):
    print("h=",h,[round(v1(x*h,h),4) for x in (0.0123,0.3,0.7,0.95)],"formula",round(2*A/np.pi*np.log(2/h),4))
# (2) periodic front h(y)=h0(1+a cos y), u2(x,y)=int dTheta/dx'(x',y')/(2pi|z-z'|); subtract the flat front
def u2(x,y,h0,a,ny=4001,ns=400,Y=np.pi*40):
    # y' grid refined near y
    t=np.linspace(-1,1,ny); yp=np.sinh(t*np.arcsinh(Y/1e-5))*1e-5; w=np.gradient(yp)
    s=(np.arange(ns)+.5)*np.pi/ns
    H=h0*(1+a*np.cos(y+yp))
    X=H[:,None]*np.cos(s)[None,:]; X0=h0*np.cos(s)[None,:]*np.ones_like(H)[:,None]
    f=(1/np.sqrt((x-X)**2+yp[:,None]**2)-1/np.sqrt((0.31*h0-X0)**2+yp[:,None]**2)).mean(1)*2*A/(2*np.pi)
    return (f*w).sum()
for h0 in (0.1,0.03,0.01):
    a=0.5
    e=[]
    for y in (0.,1.,2.,3.):
        h=h0*(1+a*np.cos(y))
        e.append(u2(0.31*h,y,h0,a)-2*A/np.pi*np.log(h0/h))
    print("h0=",h0,"difference full - reduced:",np.round(e,5),"  (h0)^2 log(1/h0)=",round(h0**2*np.log(1/h0),5))
