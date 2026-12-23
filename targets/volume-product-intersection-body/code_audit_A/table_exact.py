# The 13 rows of Lemma 6 in exact rational arithmetic (integers only; square roots bounded with math.isqrt).  No floating point is used for the verdict.
from fractions import Fraction as F
from math import isqrt
N=10**40
def lo(x): return F(isqrt(x.numerator*N*N//x.denominator),N)            # <= sqrt(x)
def hi(x): return F(isqrt(-(-x.numerator*N*N//x.denominator))+1,N)      # >= sqrt(x)
P=lambda x:1+x+x**2+x**3+x**4
rows=[(77,90),(90,100),(100,110),(110,120),(120,130),(130,140),(140,145),(145,150),(150,155),(155,160),(160,165),(165,168),(168,171)]
T=[('.6702','.5382','1.3716','3.565','3.274','.291'),('.6606','.4901','1.3176','3.906','3.468','.438'),('.6515','.4434','1.2668','4.197','3.677','.520'),('.6429','.3888','1.1826','4.520','3.868','.652'),('.6348','.3249','1.0598','4.855','4.043','.812'),('.6270','.2504','.8929','5.170','4.210','.960'),('.6233','.1674','.6258','5.475','4.210','1.265'),('.6244','.1237','.4965','5.636','4.305','1.331'),('.6272','.0780','.3522','5.792','4.411','1.381'),('.6300','.0288','.1920','5.903','4.532','1.371'),('.6326','.0873','.2795','5.880','4.701','1.179'),('.6364','.1224','.3851','5.875','4.820','1.055'),('.6378','.1615','.5175','5.782','4.957','.825')]
good=True; hand=[]
for (a,c),t in zip(rows,T):
    a,c=F(a,100),F(c,100); s,m,q,d,k,df=map(F,t); w=max(F(3,5),F(3,10)*a*a); rl=lo(w)                 # r0^2=w
    # (A) with the 40-digit lower bound sx of S(c,r0) instead of the printed s: all printed entries are correct
    sx=2/(hi(1+c/rl)+hi(1+1/rl)); mx=max(abs(sx-P(a)/24),abs(sx-P(c)/24)); qx=max(abs(c+1-P(a)/6),abs(a+1-P(c)/6))
    D=F(78,100)*(20*sx*sx-F(36,100)-14*mx*mx); K=lambda q:F(2,3)*(c+F(1,2))+F(328,100)*(F(9,64)*(c+1)**2+F(7,64)*q*q)
    ok=[sx>=s,mx<=m,qx<=q,D>=d,K(qx)<=k,D-K(qx)>=df,df>=F(29,100),k<=F(496,100)]; good&=all(ok)
    # (B) starting from the printed s only (hand check): m and q are recomputed from s
    mh=max(abs(s-P(a)/24),abs(s-P(c)/24)); h=F(78,100)*(20*s*s-F(36,100)-14*max(m,mh)**2)-K(q); hand.append(h)
    print(f'[{float(a):.2f},{float(c):.2f}] printed entries correct: {all(ok)}; difference obtained from the printed (rounded) s, m, qhat alone: {float(h):.4f} (printed: {t[5]}); printed m follows from printed s: {mh<=m}')
print('smallest difference from the rounded entries alone:',float(min(hand)),' >= 0.28:',min(hand)>=F(28,100))
ends=[lo(F(3,5))>=F(77,100), 2*F(14571,10000)<=F(171,100)**2, all(rows[i][1]==rows[i+1][0] for i in range(12))]
chi=F(2,5)*F(3,5)*lo(F(3,5)); inv=F(3,5)+F(7,5)*chi/(2*hi(F(2))+chi); print('1/lambda >=',float(inv),'; lambda <= 1.4571:',1/inv<=F(14571,10000)); print('table covers the range of rho:',all(ends)); print('ALL PRINTED ENTRIES VERIFIED IN EXACT ARITHMETIC:',good and all(ends) and 1/inv<=F(14571,10000))
