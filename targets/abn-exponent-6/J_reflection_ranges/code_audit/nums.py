# Curated by Paata Ivanisvili : numbers of Section 3 of the J* text (schemes of Corollary 1 and of J++ at x_1 = +-1/6, +-.16; table)
from jbound import *
def J1(x1,F,s0,A,A1): fr,fl=(F,[]) if x1>=0 else ([],F); return scheme(abs(x1),s0,A,A1,fr,fl)[1]
for ln in (.04,.01,.001):
    F=[(1-ln,1.,1.)]; x=1/6
    print('length %.3f: Cor 1 scheme at 1/6: %.4f at -1/6: %.4f ; J++ at 1/6: %.4f, at -1/6: %.4f'%(ln,J1(x,F,2*x,.5+x,.5-x),J1(-x,F,2*x,.5+x,.5-x),J1(x,F,0,.5-x,.5-x),J1(-x,F,0,.5-x,.5-x)))
F=[(1.46,1.5,1.)]
for x in (0,.04,.08,.12,.16): print('q=1.5 x1=%.2f: Cor 1 scheme %.4f, J++ %.4f %.4f'%(x,J1(x,F,2*x,.5+x,.5-x),J1(x,F,0,.5-x,.5-x),J1(-x,F,0,.5-x,.5-x)))
for name,F in (('q=1',[(.96,1.,1.)]),('[.6,1.06]',[(.6,1.06,1.)]),('[.6,.8]',[(.6,.8,1.)]),('[.7,1.3]',[(.7,1.3,1.)]),('q=1.5',[(1.46,1.5,1.)]),('q=2',[(1.96,2.,1.)])):
    print(name,'J++ at .16: %.3f, at -.16: %.3f ; Cor 1 scheme, max over 0..16: %.3f'%(J1(.16,F,0,.34,.34),J1(-.16,F,0,.34,.34),max(J1(x,F,2*x,.5+x,.5-x) for x in np.linspace(0,.16,17))))
