# Curated by Paata Ivanisvili
from core import *
W=Weight([0]); print('A=x^2: nu',[M.nstr(x,6) for x in W.nu[:3]],'b',[M.nstr(x,3) for x in W.b],'int log A dnu',M.nstr(W.logA,12), M.nstr(quad(lambda t: log(4*M.cos(t)**2)*4*M.cos(t)**2*2/M.pi*M.sin(t)**2,[0,M.pi/2,M.pi]),12))
for p in ('1.05','1.1'):
    st=solve(W,[mpf(0),mpf(p)]); print(p,'Psi',M.nstr(st.psi,12),'expected (0,1/p)=',M.nstr(1/mpf(p),12),'V',M.nstr(st.V,10),'lam',M.nstr(st.lams[0],8))
st=solve(W,[mpf('1e-9'),mpf('0.95')]); print('0.95 (q=1e-9)',M.nstr(st.psi,12),'expected',M.nstr(sqrt(2-mpf('0.95')**2),12))
print('T for A=1 check with formula: ',end=''); W0=Weight([]); print(M.nstr(T(W0,[mpf('0.3'),mpf('1.2')]),12), M.nstr(mpf('0.3')**2/2+mpf('1.2')**2-1-log(mpf('1.2')**2),12))
