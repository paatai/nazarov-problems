# gamma(q) = sup h(x,y)/h(y,x) of Theorem B4 (one-dimensional maximization)
import numpy as np
def h(x,y,q): return np.abs(x)**q/q+(1-1/q)*np.abs(y)**q-np.abs(y)**(q-2)*y*x
u=np.concatenate([np.linspace(-1,-1e-6,400001),np.linspace(1e-6,.999,400001)])
for q in (1.2,1.5,1.8,1.9,2.0,2.1,2.2,2.5,3,4,6,10):
    r1=h(u,1.0,q)/h(1.0,u,q); r=np.maximum(r1,1/r1)
    print('q=%.1f  gamma=%.4f  (attained near x/y or y/x = %.3f)'%(q,r.max(),u[r.argmax()]))
