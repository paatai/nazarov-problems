# compare arb G with numpy multiplier
import numpy as np
from flint import arb, fmpq
from verify import Setup
from mult import b0, mult, Qk23
d=12; k=2.5; eps=1/80
st=Setup(d,arb(fmpq(5,2)),arb(fmpq(1,80)))
for (l,s,tau) in [(0,6.0,0.4),(3,6.0,0.7),(1,5.0,0.0),(1,5.0,2.0),(7,8.0,13.0),(0,3.5,30.0)]:
    g=st.G(l,arb(s),arb(tau))
    ref=b0(l,np.array([max(tau,1e-9)]),s,d)[0]+eps*mult(l,np.array([max(tau,1e-9)]),k,Qk23(k),s,d)[0]
    print(l,s,tau,'arb 2ReG=',2*float(g.real.mid()),' numpy=',ref)
for (l,s) in [(0,6.0),(2,5.0),(3,7.0)]:
    c=st.G2(l,arb(s),arb(0.0),3)
    print('series at 0, l',l,'s',s,[ (float(x.real.mid()),float(x.imag.mid())) for x in c])
