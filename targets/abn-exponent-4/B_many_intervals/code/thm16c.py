# Curated by Paata Ivanisvili
# Theorem 16: the two rows for tiny gaps (del<=1e-4)
import mpmath as mp
from thm16b import sigma, best, down, r, G, M, tau
from thm13b import Dlow
L=1+M('2e-4'); h=M('1e-6')/L; s0=sigma([(-M('.2497'),0),(h,h+M('.7503'))]); s=down(s0-M('2e-4'),3); e=M('3e-4'); D,v=best(s,e)
print('del in (1e-6,1e-4], g1<=gam<=del: sigma_2=',mp.nstr(s0,8),'s=',s,'v=',mp.nstr(v,4),'D=',mp.nstr(D,5),'need',mp.nstr(e/(1+e),5),'ratio',mp.nstr(D/(e/(1+e)),4))
sg=lambda d: mp.atan(1/mp.log(M('1.025')/d))/(4*mp.pi)
for d in ('1e-6','1e-8','1e-12','1e-20'):
    d=M(d); s=sg(d)-2*d; D=Dlow(s/4,s,3*d); print('del=',mp.nstr(d,3),' s=sigma_0-2del=',mp.nstr(s,6),' D(s/4,s,3del)=',mp.nstr(D,5),' 0.48 s^1.5=',mp.nstr(M('.48')*s**M('1.5'),5),' need 3 del=',mp.nstr(3*d,4))
print('G(tau+.0002),G(tau+.002),G(tau+.01),G(tau+.038)=',[mp.nstr(G(tau+M(x)),6) for x in ('.0002','.002','.01','.038')])
