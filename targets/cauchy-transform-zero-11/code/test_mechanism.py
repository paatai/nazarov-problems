# Curated by Paata Ivanisvili
# (a) f=w-sum lam v: injective? second coefficient at an atom = L*(-y_own+sum y_children)?  (b) cancellation at the atom for radii that cut a hole
import numpy as np, mpmath as mp
rng=np.random.default_rng(1)
v=lambda w,h,r:0.5*(w-h-np.sqrt(w-h-r+0j)*np.sqrt(w-h+r+0j))
H=[(-1.0,0.2),(0.9,0.15),(1.6,0.3),(3.0,0.5)]
worst=9
for trial in range(200):
    lam=rng.uniform(0,2,4)
    f=lambda w:w-sum(l*v(w,h,r) for l,(h,r) in zip(lam,H))
    a=rng.uniform(-3,5,400)+1j*rng.uniform(1e-4,1,400); b=rng.uniform(-3,5,400)+1j*rng.uniform(1e-4,1,400)
    q=np.abs((f(a)-f(b))/(a-b)); worst=min(worst,q.min()); assert (f(a).imag>0).all()
print('min |f(a)-f(b)|/|a-b| over random pairs',worst)
mp.mp.dps=40
def second(own,kids,yo,yk):   # own=(d,rho) left of 0, kids=[(r,rho)] right of 0
    F=lambda w:w-yo*mp.mpf('0.5')*(w+own[0]-mp.sqrt(w+own[0]-own[1])*mp.sqrt(w+own[0]+own[1]))-sum(y*mp.mpf('0.5')*(w-r-mp.sqrt(w-r-h)*mp.sqrt(w-r+h)) for y,(r,h) in zip(yk,kids))
    return mp.diff(F,mp.mpc(0,0),2)/(2*mp.diff(F,mp.mpc(0,0),1))
rho=mp.mpf('1e-3');K=50;d=K*rho;L=rho**2/(4*d**3)
kids=[(r,2*mp.sqrt(L*r**3)) for r in (mp.mpf('1e-6'),mp.mpf('1e-9'))]
for yo,yk in ((1,(0,0)),(0,(1,0)),(1,(0.3,0.7)),(0.5,(0,1.5))):
    print('y own',yo,'children',yk,'B/L =',mp.nstr(mp.re(second((d,rho),kids,yo,yk))/L,8),'expected',-yo+sum(yk))
# (b) hole [r-rho,r+rho] and mirror interval, density (2-cos(al))d(al)*rho/r, x = -rho cos(al); images: factor (1-y/2) on the hole (y = r^(5/4)),
# identity on the mirror interval. Worst radius = the end of the image; there one side has no mass outside, the other one has the rest.
mp.mp.dps=3000
for e in (4,8,16,32,64,300,1000):
    r=mp.mpf(10)**-e; rh=2*r**1.5; y=r**1.25; a=mp.acos(1-y/2)      # al in [pi-a,pi]
    unc=(rh/r)*(2*a+mp.sin(a))/r
    print('r = 1e-%d'%e,'one side alone',mp.nstr((rh/r)*2*mp.pi/r,4),'worst uncancelled',mp.nstr(unc,4),'6 r^(1/8) =',mp.nstr(6*r**mp.mpf(0.125),4))
