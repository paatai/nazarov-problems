# Curated by Paata Ivanisvili
# Audit of constructor_C5, 3.2 (c): the density (1/pi)(tau^2-X^2)^{-1/2}[Q+sum m_y k(x,y)] on I=[-tau,tau], k = 1+r(y)/(x-y): total mass Q, no force at inner points,
# and |k| <= 3 tau/|y|.  Also T = {o}: real charges on K_T exist although T has no infinite branch (Remark (4)).
import random
from mpmath import mp, mpf, sqrt, quad, pi, cos, sin, nstr, linspace, sign
mp.dps=30; random.seed(1); tau=mpf(1); Q=mpf('0.7')
ys=[mpf(random.choice([-1,1]))*mpf(random.uniform(2,9)) for _ in range(5)]; ms=[mpf(random.uniform(0,.2)) for _ in ys]
r=lambda y:sign(y)*sqrt(y*y-tau*tau); br=lambda x:Q+sum(m*(1+r(y)/(x-y)) for m,y in zip(ms,ys))
print('mass - Q =',nstr(quad(lambda t:br(tau*cos(t))/pi,[0,pi/2,pi])-Q,3))
for x0 in (mpf('0.3'),mpf('-0.77'),mpf('0.95')):          # p.v. int dens(x)/(x0-x)dx: subtract br(x0) (the arcsine density alone has p.v. 0)
    pv=quad(lambda t:(br(tau*cos(t))-br(x0))/(x0-tau*cos(t))/pi,linspace(0,pi,9)); out=sum(m/(x0-y) for m,y in zip(ms,ys)); print('x=%s: force of the segment + force of the outer charges = %s (size %s)'%(nstr(x0,3),nstr(pv+out,3),nstr(abs(out),3)))
print('max |k||y|/tau for |y|>=2 tau:',nstr(max(abs(1+r(y)/(x-y))*abs(y) for y in [mpf(2),mpf(-2),mpf(3),mpf(10)] for x in [mpf(-1),mpf(0),mpf(1)]),4),'(bound 3)')
d,de=mpf(1),mpf('1e-3'); print('T={o}, segment charge 1 (as a point): nu(z)=%s, nu(a)=%s: different signs'%(nstr(-2*de/(d+de),4),nstr(2*de/(d-de),4)))
