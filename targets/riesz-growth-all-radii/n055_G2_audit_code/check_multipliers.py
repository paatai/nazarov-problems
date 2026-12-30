# Curated by Paata Ivanisvili
# (a) multipliers beta_l(xi) of [Ref, Theorem 4] in R^D, D = k+1, s = k, kappa in (0,1): sign and lower bound (3.6),
#     uniformly for kappa -> 0 (used in 14.2 of constructor_G2.md);
# (b) multipliers of [S2, Step 5] (two equal orders sigma = 2-h) in R^d, d = 4..12, l = 0..40 (used in (Q6)).
import cmath, math
G=[0.99999999999980993,676.5203681218851,-1259.1392167224028,771.32342877765313,-176.61502916214059,12.507343278686905,-0.13857109526572012,9.9843695780195716e-6,1.5056327351493116e-7]
def lg(z):
    z=complex(z); s=0
    while z.real<8: s-=cmath.log(z); z+=1
    z-=1; x=G[0]+sum(G[i]/(z+i) for i in range(1,9)); t=z+7.5
    return s+0.5*math.log(2*math.pi)+(z+0.5)*cmath.log(t)-t+cmath.log(x)
def kl(n1,n2,d1,d2): return cmath.exp(lg(n1)+lg(n2)-lg(d1)-lg(d2))
def beta(D,s,ka,l,xi):
    sp=s+ka; sg=s+ka/2
    c=math.pi**(D/2-1)*math.gamma((D+1-sp)/2)/(2*(sp-1)*math.gamma((sp-1)/2))
    k=kl(complex(l+sg,xi)/2,complex(l-1+ka/2,-xi)/2,complex(l+D-sg,-xi)/2,complex(l+D+1-ka/2,xi)/2)
    return c*xi*k.imag
xis=[10**(e/6) for e in range(-18,13)]
print('(a) min over xi in [1e-3,1e2] of beta_l/min(xi^2,xi^-D)')
for k in [2,3]:
    for l in [0,1,2,3,6]:
        print('  k=s=%d l=%d:'%(k,l),' '.join('kappa=%g: %.3g'%(ka,min(beta(k+1,k,ka,l,x)/min(x*x,x**(-(k+1))) for x in xis)) for ka in [1e-6,1e-3,0.05,0.5,0.9,0.99]))
bad=0; mn=1e9
for d in range(4,13):
    for h in [0.5,0.1,0.01,1e-4]:
        sg=2-h
        for l in range(0,41):
            for x in xis:
                v=x*kl(complex(l+sg,x)/2,complex(l-1,-x)/2,complex(l+d-sg,-x)/2,complex(l+d+1,x)/2).imag
                if v<=0: bad+=1
                if l==0: mn=min(mn,v/min(x*x,x**(-d)))
print('(b) d=4..12, l<=40, sigma=1.5..1.9999: number of non-positive values =',bad,'; min for l=0 of xi Im k_0/min(xi^2,xi^-d) = %.3g'%mn)
