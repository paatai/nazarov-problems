# Curated by Paata Ivanisvili
# Numerical constants of the paper turan-constant-four-lists (all inequalities of the text that involve decimal numbers).
from math import *
ok=lambda name,cond,*v: print(('ok   ' if cond else 'FAIL ')+name,*['%.5g'%x for x in v])
# Lemma doubling: C_1 = 102
Th=26/3*8/3; ok('gradient 23.2',Th<=23.2,Th)
ok('sum 26.9',2.5/log(2)+23.2<=26.9,2.5/log(2)+23.2); ok('log 44 <= 3.79',log(44)<=3.79,log(44)); ok('C1=102',26.9*3.79<=102,26.9*3.79)
# Theorem few frequencies: c, C_2=16
c=.0019; ok('c condition',c*(3.58+log(1/c))<=2/102,c*(3.58+log(1/c)),2/102); ok('1+7/e<=3.58',1+7/e<=3.58,1+7/e); ok('C2=16',(e**2/c)**(1/3)<=16,(e**2/c)**(1/3)); ok('4log2<=2.78<=3',4*log(2)<=2.78)
# Lemma room
ok('0.136',2*(1+log(2))*40/1000<=.136,2*(1+log(2))*40/1000); ok('0.65',e**.5/4+.236<=.65,e**.5/4+.236)
# replacement lemma
ok('A0=12+2s0',1+log(64)+log(400)<=12,1+log(64)+log(400))
# Prop. nodes on the circle
s=sum((e/(8*m))**m for m in range(1,60)); ok('0.371',s<.371,s); ok('1.81',e**(1/8)/.629<1.81,e**(1/8)/.629)
# Theorem blocks
ok('5/2-2pi/3>0.4',2.5-2*pi/3>.4,2.5-2*pi/3); ok('64 pi log 9 >= 400',64*pi*log(9)>=400,64*pi*log(9))
ok('64.4',32/(.999*.498)<=64.4,32/(.999*.498)); ok('0.905<1',1.81/2<1)
ok('case1 log',log(9)+2/e+1/e<=3.31,log(9)+3/e); ok('case1 166.5',16*pi*3.31<=166.5,16*pi*3.31)
ok('case1 total',128.8*2/27+128.8*166.5<=50625,128.8*2/27+128.8*166.5)
ok('case2 log',log(64)+2/e<=4.90 and 1+20*pi<=64,log(64)+2/e); ok('case2 308',8*pi*4.9/.4<=308,8*pi*4.9/.4); k2=64.4*4*pi/.4
ok('case2 total',k2*.4/16+k2*308/16<=50625,k2,k2*.4/16+k2*308/16)
# Theorem exceptional frequencies
ok('2.43',4/e**.5<=2.43,4/e**.5); ok('886',2.43*51**1.5<=886,2.43*51**1.5); ok('887<=5.5^4',887<=5.5**4,5.5**4); ok('16e+e^2<=15^4',16*e+e*e<=15**4,16*e+e*e)
# any spread
ok('Z>=1632: 2e log Z<=Z',2*e*log(1632)<=1632)
