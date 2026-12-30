# Curated by Paata Ivanisvili
# constants of the hand proof of step N3 (DO3)
import numpy as np
from math import *
from n2 import kap
print('kappa',{D:round(float(kap(D)),4) for D in (.236,.2365,.32,.36,.42,.5,.62,.65,.8,.815,1.0)}, 'decreasing', bool(np.all(np.diff([kap(x) for x in np.linspace(0,1,101)])<0)))
w=.3
for _ in range(60): w=sqrt(.00582/kap(sqrt(.026**2+w*w)))
print('w for |h|<=.026:',w); w=.3
for _ in range(60): w=sqrt(.00582/kap(.62)) 
print('w at D=.62',w,'h>=',sqrt(.62**2-w*w)); print('w at D=1',sqrt(.00582/kap(1.)))
# up-outlier: min of <tau,v>
m=9
for a0 in np.linspace(-.1021,.1021,5):
  b0=sqrt(1-a0*a0)
  for D in np.linspace(.62,1,39):
    wm=sqrt(.00582/kap(D))
    for w2 in np.linspace(0,wm,7):
      h2=sqrt(D*D-w2*w2); s2=-sqrt(max(1-D*D,0))
      for h3 in np.linspace(-.025,.0263,4):
        for w3 in np.linspace(-.2365,.2365,9):
          s3=-sqrt(1-h3*h3-w3*w3); d=np.array([s2-s3,h2-h3,w2-w3]); m=min(m,(a0*d[0]+b0*d[1])/np.linalg.norm(d))
print('up-outlier: min <tau,v> =',m)
# width bound for D_p<=.62
M=0
for D in np.linspace(.2,.62,60):
    w2=min(sqrt(.00582/kap(D)),D); h2=sqrt(max(D*D-w2*w2,0)); M=max(M,cos(atan(.246))*(w2+.2365)+sin(atan(.246))*(.9948*(1-sqrt(1-D*D))+.1021*(h2+.025)), w2+.2365)
print('width',M)
# final comparison table
for lo,hi in ((0,.32),(.32,.36),(.36,.42),(.42,.5),(.5,.65),(.65,.815)):
    co=hi/1.86+.01; t2=1-co*co; dt=(.0597+.165*min(hi,.75)*co)/.986; tw2=t2-1.79*dt; lhs=tw2*kap(hi); s=min(.62/sqrt(tw2),.815); rat=1 if lo==0 else min(1,(s-lo)/lo); print((lo,hi),'tw2 %.4f lhs %.4f rhs %.4f'%(tw2,lhs,.0619*rat))
# A2 constant
e=max((((.032+.13*a)*eps-.07*a*a)/((sqrt(1-a*a)*.68964-.62*a)*eps),a,eps) for a in np.linspace(0,.165,34) for eps in np.linspace(.0005,.09,60)); print('E[L]/eps <=',e,' -> ',2*e[0]*1.0265**2/.9996/1.907)
print('final table with eps range')
def eb(em): return max(((.032+.13*a)*em-.07*a*a)/((sqrt(1-a*a)*.68964-.62*a)*em) for a in np.linspace(0,.165,166))
for lo,hi in ((0,.32),(.32,.36),(.36,.42),(.42,.5),(.5,.65),(.65,.815)):
    co=hi/1.86+.01; t2=1-co*co; dt=(.0597+.165*min(hi,.75)*co)/.986; tw2=t2-1.79*dt; lhs=tw2*kap(hi); s=min(.62/sqrt(tw2),.815); dm=min(hi,s-lo); rat=1 if lo==0 else min(1,dm/lo); em=hi*dm/1.907
    print((lo,hi),'t_w^2>=%.4f'%tw2,'d_min<=%.3f'%dm,'eps<=%.4f'%em,'left %.4f'%lhs,'right %.4f'%(2*eb(em)*1.0265**2/.9996/1.907*rat))
