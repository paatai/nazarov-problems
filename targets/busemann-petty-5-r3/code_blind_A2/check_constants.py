# Curated by Paata Ivanisvili
# Constants in the proof of Proposition F' (interval arithmetic), and in the position lemma for Theorem F.
from mpmath import iv, mp, mpf
import sympy as sp
iv.dps=30
# sup norms on H_k: second derivative at 0 of c(a)=P_k(cos a) is -nu/2, fourth is (3 nu^2-2 nu)/8 (checked symbolically)
a=sp.symbols('a')
for k in (4,6):
    c=sp.legendre(k,sp.cos(a)); nu=k*(k+1)
    print('k',k,'c\'\'(0)=-nu/2:',sp.simplify(sp.diff(c,a,2).subs(a,0)+sp.Rational(nu,2))==0,' c\'\'\'\'(0)=(3nu^2-2nu)/8:',sp.simplify(sp.diff(c,a,4).subs(a,0)-sp.Rational(3*nu**2-2*nu,8))==0,' lambda_k =',sp.legendre(k,0))
lam={k:sp.legendre(k,0) for k in (4,6,8,10,12)}
L=lambda q: iv.mpf(int(q.p))/int(q.q)
def run(kappa,beta,gam,mu,verbose=False):
    kap=iv.mpf(kappa); be=iv.mpf(beta); g=iv.mpf(gam); m=iv.mpf(mu); q=iv.exp(2*kap); s=(iv.exp(kap)-iv.exp(-kap))/2
    s1=iv.sqrt((60*L(lam[4]))**2+iv.mpf(13)*(42*L(lam[6]))**2)*s                       # sup(20 X_4 + 42 X_6)
    s2=iv.sqrt(iv.mpf(8505)*L(lam[4])**2+iv.mpf(54327)*L(lam[6])**2)*s                  # sup || (Delta Z) I + Hess Z ||
    P=q*q*(3+(q-1)+2*be*q*s1); C1=4*be-2*be*be*q*q; Ec=q*q*(4*be*(q-1/q)/2+2*be*be*q*q*s2)
    lo=P+g*Ec/2; hi=lo-C1+Ec/(2*g)
    ok=[]
    for k,co in ((4,hi),(6,hi),(8,lo),(10,lo)):
        l=L(lam[k]); marg=iv.mpf(1)/4+m*l-l*l*co; ok.append(marg.a)
    if verbose: print('kappa',kappa,'P',P,'C1',C1,'Ec',Ec); print('  margins for k=4,6,8,10:',[mp.nstr(mpf(x),6) for x in ok])
    return min(ok)
print('0.00295:',run('0.00295','0.75','0.6','0.1',True)>0)
best=0
for kk in range(295,520,5):
    good=False
    for b in range(50,96,3):
        for gg in (4,5,6,7,8,10):
            for mm in range(0,30,2):
                if run(str(kk/1e5),str(b/100),str(gg/10),str(mm/100))>0: good=True; arg=(b,gg,mm); break
            if good: break
        if good: break
    if good: best=kk/1e5; par=arg
    else: break
print('largest kappa on the grid for which this proof works:',best,'(beta, gamma, mu) =',(par[0]/100,par[1]/10,par[2]/100))
# position lemma: (pi/10)(1-exp(-2 d))exp(-2 d) > ((1+eps)^2-1)/2 with eps=0.001, d=0.0018, and log(1.001)+0.0018 < 0.00295
d=iv.mpf('0.0018'); e=iv.mpf('0.001'); print('position:',(iv.pi/10*(1-iv.exp(-2*d))*iv.exp(-2*d)).a>(((1+e)**2-1)/2).b,(iv.log(1+e)+d).b<iv.mpf('0.00295').a)
for ee in ('0.0011','0.0012','0.0013','0.0014','0.0015'):
    e=iv.mpf(ee); 
    print(ee,[dd for dd in ('0.0018','0.0020','0.0022','0.0024','0.0026','0.0028') if (iv.pi/10*(1-iv.exp(-2*iv.mpf(dd)))*iv.exp(-2*iv.mpf(dd))).a>(((1+e)**2-1)/2).b][:1])
