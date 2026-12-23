# Independent exact check of Section 3 (table of Lemma 3.5, constants, Remark 3.6) with fractions only; own code, no use of the paper's program.
from fractions import Fraction as F
q=lambda t:1+t+t**2+t**3+t**4
psi=lambda t:20-2*t-F(147,10)*(1-q(t)/18)**2-F(45,32)*(1+t)**2-F(35,32)*(1+t-q(t)/6)**2
rows=[((F(1,2),F(7,10)),(1.9375,2.7731,18.6,11.706,4.065,2.075,.754)),((F(7,10),F(9,10)),(2.7731,4.0951,18.2,10.520,5.077,2.262,.341)),((F(9,10),F(11,10)),(4.0951,6.1051,17.8,8.773,6.202,2.198,.627)),((F(11,10),F(27,20)),(6.1051,9.9544,17.3,6.420,7.767,1.942,1.171)),((F(27,20),F(37,20)),(9.9544,24.3176,16.3,2.937,11.423,1.583,.357))]
for (a,b),r in rows:
    g=lambda t:1+t-q(t)/6
    T1=20-2*b; T2=F(147,10)*max((1-q(a)/18)**2,(1-q(b)/18)**2); T3=F(45,32)*(1+b)**2; T4=F(35,32)*max(min(g(a),g(b))**2,(1+b-q(a)/6)**2)
    ok=abs(float(q(a))-r[0])<6e-5 and abs(float(q(b))-r[1])<6e-5 and T1==F(str(r[2])) and all(0<=F(str(x))-y<F(1,1000) for x,y in zip(r[3:6],(T2,T3,T4))) and F(str(r[2]))-F(str(r[3]))-F(str(r[4]))-F(str(r[5]))==F(str(r[6])) and T1-T2-T3-T4>F(1,3)
    lo=min(psi(a+(b-a)*F(i,400)) for i in range(401)); print(float(a),float(b),'row correct',ok,'exact difference %.5f'%float(T1-T2-T3-T4),'min psi on the interval (grid) %.4f'%float(lo))
# psi - 2 > 0 on [0.547,1.826]: subdivision with exact interval bounds (independent of Sturm)
def bound(a,b):
    g=lambda t:1+t-q(t)/6
    return 20-2*b-F(147,10)*max((1-q(a)/18)**2,(1-q(b)/18)**2)-F(45,32)*(1+b)**2-F(35,32)*max(min(g(a),g(b))**2,(1+b-q(a)/6)**2)
a=F(547,1000); n=0
while a<F(1826,1000):
    h=F(1,10)
    while bound(a,min(a+h,F(1826,1000)))<=2: h/=2; assert h>F(1,10000)
    a=min(a+h,F(1826,1000)); n+=1
print('psi > 2 on [0.547, 1.826]: proved with',n,'intervals;  0.547^2 < 3/10 and 1.826^2 > 10/3:',F(547,1000)**2<F(3,10),F(1826,1000)**2>F(10,3))
Q=(10/3)**.5; print('1/(1+Q)=%.5f >= 0.35; (10/27)^.5=%.5f > 2-sqrt2=%.5f; (Q-1)^2/(4Q)=%.5f'%(1/(1+Q),(10/27)**.5,2-2**.5,(Q-1)**2/(4*Q)))
