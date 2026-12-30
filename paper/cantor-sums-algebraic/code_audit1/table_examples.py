# Curated by Paata Ivanisvili
# audit 1: recomputation of the table of Remark 1.4, of Remark 11.2 and of the range 5<=q<=25
from mpmath import mp, mpf, log, sqrt, findroot, floor
mp.dps=30
L=lambda x: log(2)/log(x)
tau=findroot(lambda x: x**4-2*x**3-2*x**2-2*x+1, 2.89)
rows={'(5/2,5)':(mpf(5)/2,5),'(7/3,9)':(mpf(7)/3,9),'((5+s3)/2,3)':((5+sqrt(3))/2,3),'(3+s2,3)':(3+sqrt(2),3),'(s10,3)':(sqrt(10),3),
 '(2+s3,3)':(2+sqrt(3),3),'(1+s2,5)':(1+sqrt(2),5),'(1+s2,25)':(1+sqrt(2),25),'(1+s2,26)':(1+sqrt(2),26),'(1+s2,4)':(1+sqrt(2),4),'(tau,4)':(tau,4),'(3,4)':(3,4),'(3,5)':(3,5),'(3,6)':(3,6),'(3,7)':(3,7),'(4,5)':(4,5)}
for k,(x,y) in rows.items():
    s=L(x)+L(y); print(k,'sum',mp.nstr(s,8),'gap product',mp.nstr((x-2)*(y-2),6),'sup t',(mp.nstr(1+1/(2-2**(1-1/s)),6) if s>1 else '-'))
print('2x^2-10x+11 at (5+s3)/2:',mp.nstr(2*((5+sqrt(3))/2)**2-10*(5+sqrt(3))/2+11,5),' tau',mp.nstr(tau,8), 'tau+1/tau-1-sqrt5',mp.nstr(tau+1/tau-1-sqrt(5),5))
