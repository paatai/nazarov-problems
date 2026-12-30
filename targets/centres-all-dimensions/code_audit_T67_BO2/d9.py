# Curated by Paata Ivanisvili
# T67, Remark 6.5: the linear programming bound for d = 9 (floating point, own program)
import gen_T6 as G
d=9; n=8; th=G.theta(d); print('d=9: theta=%.6f, 1/(1-theta)=%.5f'%(th,1/(1-th)))
for t in (0,.05,.1,.2,.3,.4,.5,.52,.54,.6,.8,.9):
    z=1+(1-t)/(d-2); f,C,v=G.lp(n,(d-2)/n*z,t); print('t=%.2f, zeta=%.4f: bound/zeta %.4f, slack %.5f'%(t,z,(v+t/(2*n))/z,v+t/(2*n)-z/(1-th)))
print('finer nodes:')
import numpy as np
def fine(fa):
    G.AN=G.u(np.concatenate([np.linspace(0,.7,34*fa),np.linspace(.7,1.4,45*fa),1.4*(20/1.4)**(np.arange(1,36*fa+1)/(36*fa))])); G.BN=G.u(np.concatenate([np.linspace(0,1.5,72*fa),1.5*(20/1.5)**(np.arange(1,44*fa+1)/(44*fa))]))
    G.AL,G.BE=G.AN/1024,G.BN/1024; G.NA,G.NB=len(G.AN),len(G.BN); G.KV=G.NA+G.NB-1; G.ALLN=np.concatenate([-G.BE[:0:-1],G.AL]); G.IDX=np.concatenate([np.arange(G.NA+G.NB-2,G.NA-1,-1),np.arange(G.NA)]); G.D_,G.A_,G.B_=G.Jmat()
fine(2)
for t in (.5,.52,.53,.8,.84,.85,.86,.88,.9):
    z=1+(1-t)/(d-2); f,C,v=G.lp(n,(d-2)/n*z,t,ntau=129); print('t=%.2f, zeta=%.4f: slack %.5f'%(t,z,v+t/(2*n)-z/(1-th)),flush=True)
