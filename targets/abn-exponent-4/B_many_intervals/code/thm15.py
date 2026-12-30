# Curated by Paata Ivanisvili
import mpmath as mp
from thm13b import maxu, Dlow
mp.mp.dps=40
for h in (mp.mpf('1e-6'),mp.mpf('2e-4')):
    s=1-2*maxu(.25,.75,h); print('sigma_*(%s)='%mp.nstr(h,3),mp.nstr(s,10))
# row 1: q=3,4: gap/L' in [2e-4,.00413], e<=.00827, sigma>=.1088-.0042
def best(s,e): return max((Dlow(mp.mpf(i)/2000,mp.mpf(s),mp.mpf(e)),i/2000) for i in range(4,200))
print('row1',best(.104,.0083),'need',.0083/1.0083)
print('row2',best(.066,.0018),'need',.0018/1.0018)
Th=lambda t:(2/mp.pi)*(1+t)*mp.log(mp.cot(mp.pi*t/(4*(1+t))))
ts={q:mp.findroot(lambda t:Th(t)-q,(mp.mpf(4)/mp.pi*mp.exp(-mp.pi*q/2),mp.mpf(4)/mp.pi*mp.exp(-mp.pi*q/2)*1.01)) for q in range(2,12)}
for q,t in ts.items(): print(q,'t_q',mp.nstr(t,6),' h_max=t_q/q',mp.nstr(t/q,5),' e=(q-1)h',mp.nstr((q-1)*t/q,5))
