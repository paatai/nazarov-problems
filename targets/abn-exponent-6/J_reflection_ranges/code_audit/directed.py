# Curated by Paata Ivanisvili : directed example for the term max{s,s_0}+1 in r: x_1=.1, s_0=.2, A=.6, A'=.4, F = one left component -1/2-[1.1,1.3], beta=1. Units 1/60.
U=60; s0=12; A=36; A1=24; FL=[(66,78,1)]
b=lambda s,e:max([w for p,q,w in FL if p<=e and q>=s],default=0); B=lambda s:max([w for p,q,w in FL if q>=s],default=0)
r =lambda s:max(b(s+A1,max(s,s0)+U),B(s+A+2*A1)); r1=lambda s:max(b(s+A1,s+U),B(s+A+2*A1))
for name,f in (('r of the theorem',r),('with s+1 instead of max{s,s_0}+1',r1)): print(name,': pairs 0<t<s<s_0 with t+s<=s_0 and r(t)<r(s):',[(t,s) for s in range(1,s0) for t in range(1,s) if t+s<=s0 and f(t)<f(s)][:6])
