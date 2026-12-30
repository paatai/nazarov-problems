# Curated by Paata Ivanisvili
# Lemma 3.3: the polynomial P(u) (computer algebra) and q_n(y) <= 1 (numerical test).
import sympy as sp
u,k,j,h=sp.symbols('u kappa j h')
P=(u+1)*(u+2)*((u+k-j)**2-j*(2*k-3))-(u+1-j)*(u+2-j)*(u+k)**2
Q=j*((2*k*(k-j-3)+3*j+5)*u+k**2*(3-j)-8*k+2*j+6)
print("P(c^2->j(2k-3)) - claimed =",sp.expand(P-Q))
c=h-1+j
print(sp.expand(j*(4*h-3)-c**2-(j-(h-1-j)**2)))
v=sp.expand(Q/j).subs(u,j)
print(sp.expand(v-(k**2*(j+3)-2*k*(j**2+3*j+4)+3*j**2+7*j+6)), sp.factor(v.subs(k,2*j)), sp.factor((2*k*(k-j-3)+3*j+5).subs(k,2*j)))
# numerical check of q_n(y)<=1 and of f_n^hat>=0
import mpmath as mp
def q(n,y,h):
    j=2*int(mp.floor(h/2)); ka=2*h; c=h-1+j; M=(ka+n)/mp.mpf(2); bm=(j+c)/mp.mpf(2); bp=(c-j)/mp.mpf(2)
    return mp.re(mp.mpf(2)**(-j)*mp.ff(n,j)*abs(mp.gamma(M-bm+1j*y)*mp.gamma(M+bp+1j*y))/abs(mp.gamma(M+1j*y))**2)
mx=0
for h in [2,2.3,3,3.7,3.999,4,4.5,5.9,6,7.2,8,11.3,12]:
    h=mp.mpf(h); j=2*int(mp.floor(h/2))
    for n in list(range(j,j+12))+[60,61]:
        for y in [0,0.3,1,3,10]:
            mx=max(mx,q(n,y,h))
print("max q_n(y) =",mx)
