# Curated by Paata Ivanisvili
# step (2) of 9.10: loss U - u_Sigma >= .56 q^(1/2)/Lambda on [q/4,q), Lambda = log(16.01 tau), tau = q/k >= 1e6; exact u_Sigma for two intervals (multiple precision)
# Sigma_2 = (0,q): x = q sin^2 t, dx/(x(q-x))^(1/2) = 2 dt;  Sigma_1 = (e,B): x = e + L sin^2 t. u' = |P(x)|/(|x(x-q)(x-e)(x-B)|)^(1/2), P monic quadratic, integral 0 over both components
from mpmath import mp,mpf,quad,sqrt,log,matrix,lu_solve,sin,cos,asin,pi
mp.dps=30
def usig(q,k):
    B=1+k; e=q+k; L=1-q
    f1=lambda t,j: 2*(q*sin(t)**2)**j/sqrt((k+q*cos(t)**2)*(B-q*sin(t)**2)); f2=lambda t,j: 2*(e+L*sin(t)**2)**j/sqrt((e+L*sin(t)**2)*(k+L*sin(t)**2))
    P1=[mpf(0)]+[pi/2-mpf(10)**(-i)*pi/2 for i in range(0,8)][1:]+[pi/2]; P2=[mpf(0)]+[mpf(10)**(-i)*pi/2 for i in range(7,-1,-1)]
    A=matrix(2,2); r=matrix(2,1)
    for j in range(2): A[0,j]=quad(lambda t: f1(t,j),P1); A[1,j]=quad(lambda t: f2(t,j),P2)
    r[0]=-quad(lambda t: f1(t,2),P1); r[1]=-quad(lambda t: f2(t,2),P2); c=lu_solve(A,r)
    def u(y):
        t1=asin(sqrt(y/q)); pts=[p for p in P1 if p<t1]+[t1]; return abs(quad(lambda t: f1(t,2)+c[1]*f1(t,1)+c[0]*f1(t,0),pts))
    return u
u=usig(mpf('.5'),mpf('.1')); print('check: q=.5, k=.1, height of Sigma_2:',float(max(u(mpf(i)/400) for i in range(80,200,2))),'(.2843436 from heights.py)')
mn=9
for q in ('1e-4','1e-2','.1','.3','.5'):
    for tau in ('1e6','1e8','1e12'):
        q_=mpf(q); k=q_/mpf(tau); u=usig(q_,k); B=1+k; Lam=log(mpf('16.01')*mpf(tau)); v=[]
        for s in ('.25','.3','.4','.6','.8','.9','.99','.9999'):
            y=q_*mpf(s); v.append(float((sqrt(y*(B-y))-u(y))*Lam/sqrt(q_)))
        mn=min(mn,min(v))
        if tau=='1e6': print('q %s tau %s: (U-u) Lambda/q^(1/2) at y/q=.25,.3,.4,.6,.8,.9,.99,.9999:'%(q,tau),['%.3f'%x for x in v],flush=True)
print('minimum over all: %.3f (claimed >= .56)'%mn)
