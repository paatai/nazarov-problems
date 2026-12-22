# Curated by Paata Ivanisvili
# Paper audit 1 of paper/zygmund-dust-sets: every numerical inequality of Sections 4-6 of main.tex, in exact rational arithmetic
# (own code, written from the text of the paper). Prints each check; stops at the first failure.
from fractions import Fraction as F
T={'a':dict(Q=2,M=2**10,m0=10,g=F(5,2),lam=F(25,24),om=F(1,1000),eta=F(1,1000),al=F(13,3),rho=F(1,10**7)),
   'b':dict(Q=8,M=8,m0=1,g=F(5,2),lam=F(25,24),om=F(19,16),eta=F(5,16),al=F(13,12),rho=F(1,64)),
   'c':dict(Q=256,M=256,m0=1,g=F(4),lam=F(21,10),om=F(7),eta=F(1,30),al=F(13,384),rho=F(1,2))}
th=F(1,10**7); small=F(1,10**6); n=0
def ck(s,v,b):
    global n; n+=1; assert v<=b,(s,float(v),float(b)); print('%-62s %.6g <= %.6g'%(s,float(v),float(b)))
for c,p in T.items():
    Q,M,m0,g,lam,om,eta,al,rho=p['Q'],p['M'],p['m0'],p['g'],p['lam'],p['om'],p['eta'],p['al'],p['rho']
    print('--- case',c)
    ck('Q^m0 = M',abs(Q**m0-M),0); ck('alpha = 26/(3Q)',abs(al-F(26,3*Q)),0); ck('Q/(Q-1) <= 2',F(Q,Q-1),2)
    ck('(P3) hole/r_b <= 1/1000 (case a; light blocks)',(rho if c=='a' else F(1,10**8))*6*M,F(1,1000))
    sig=small if c=='a' else rho
    ck('(P4) 8/3 alpha sigma <= 1/20 (heavy)',F(8,3)*al*sig,F(1,20)); ck('(P4) light',F(8,3)*al*F(1,10**8),F(1,20))
    ck('(4.4) 1+2gamma/Q <= 7/2',1+2*g/Q,F(7,2))
    # Lemma 4.1 (ii), h=0
    ck('L4.1 h=0: 1/(1-sigma) <= lambda',1/(1-sig),lam); ck('L4.1 h=0: 2/(1-sigma) <= gamma',2/(1-sig),g)
    # h>=1
    loss=(1+2*g/Q)*sig; ck('L4.1 h>=1: 1/(1-loss) <= lambda (heavy)',1/(1-loss),lam)
    ck('L4.1 h>=1 light: 1/(1-(7/2)1e-8) <= 25/24',1/(1-F(7,2)*F(1,10**8)),F(25,24))
    hv=(1+2*m0)*g/M+(1 if c!='a' else 2); ck('L4.1 N(i)e_b/mu_h, heavy',hv,F(21,20) if c=='c' else F(21,10))
    lt=max(F(1+2*m,1)*g/(Q*max(M*M,Q**(m-1))) for m in range(1,200)); ck('L4.1 light first term <= 1/10',lt,F(1,10))
    ck('L4.1 N(i)e_b <= gamma mu_i (heavy)',(F(21,20) if c=='c' else F(21,10))*lam,g); ck('L4.1 light',F(21,10)*F(25,24),g)
    # clusters
    if c!='a': ck('clusters: e/2+2r < e (r=e/6)',F(1,2)+F(2,6),F(1)-F(1,10**9)); ck('omega = 12 rho + 1',abs(om-(12*rho+1)),0)
    # Lemma 4.2
    ck('L4.2(i) (1+omega)/(M-1) <= eta',(1+om)/(M-1),eta)
    ck('L4.2(ii) 4/6+8 = 26/3',abs(F(4,6)+8-F(26,3)),0)
    if c=='a': ck('L4.2(ii) heavy (a): (1+8m0)+4/3 <= 5M/8',1+8*m0+F(4,3),F(5,8)*M)
    ck('L4.2(ii) light: 8r_b <= e_{b+1}/12',F(4,3)/(Q*M),F(1,12))
    lw=max(F(1+8*m,1)/(Q*max(M*M,Q**(m-1))) for m in range(1,200)); ck('L4.2(ii) light: (1+8m)/(Q max(M^2,Q^{m-1})) <= 1/2',lw,F(1,2))
    ck('L4.2(ii) light: 1/12+1/2 <= 5/8',F(1,12)+F(1,2),F(5,8))
    if c!='a': ck('L4.2(ii) heavy (b,c): 8/Q <= alpha',F(8,Q),al); ck('5/M <= 5/8',F(5,M),F(5,8))
    d=(1+om)*F(M,M-1)/6; ck('L4.2(iii) delta_{B+1}/d_1',d,F(5,12) if c!='c' else F(27,20))
    if c=='c': ck('L4.2(iii) light B',(1+om)*F(M,M-1)/(6*M),F(5,12)); ck('L4.2(iii) |I|<=2d_1: 1/4-2/180 >= 1/5',F(1,5),F(1,4)-F(2,180))
    # Lemma 5.1
    ck('L5.1(i) gamma/20 <= 1/5',g/20,F(1,5)); ck('L5.1(ii) 3/5+eta < 1',F(3,5)+eta,F(1)-F(1,10**9))
    pp=2*eta+F(1,10**4)
    ck('L5.1(iii) h_b=0: lambda/6 (2eta+1e-4) <= 1/9',lam/6*pp,F(1,9)); ck('L5.1(iii) h_b>=1: gamma lambda/(6Q)(..) <= 1/9',g*lam/(6*Q)*pp,F(1,9))
    ck('L5.1(iii) heavy: gamma/6 (2eta+1e-4) <= 4/15',g/6*pp,F(4,15)); ck('L5.1(iii) light: (7/2)(25/24) <= 5, gamma <= 5',max(F(7,2)*F(25,24),g),5)
    ck('L5.1(iii) 1/9+4/15 < 2/5',F(1,9)+F(4,15),F(2,5)-F(1,10**9)); ck('L5.1(iii) 1/9+5 theta0 < 2/5',F(1,9)+5*th,F(2,5))
    # Lemma 5.2
    ck('L5.2 omega+6/5 <= 10',om+F(6,5),10); ck('L5.2 0.7 D_b < 1',F(7,10),1); ck('L5.2 two holes: (omega+6/5)/12 < 1',(om+F(6,5))/12,F(1)-F(1,10**9))
    ck('L5.2 delta_b+1e-4 r_b < 3/5 r_b',eta+F(1,10**4),F(3,5)); ck('L5.2 r/2+1e-4 r <= 3r/5',F(1,2)+F(1,10**4),F(3,5))
    if c=='a': ck('L5.2 (a): 21(3/1000+1e-4) <= 1/10',21*(F(3,1000)+F(1,10**4)),F(1,10)); ck('L5.2 (a): 1/10+delta <= 1/2',F(1,10)+eta,F(1,2))
    else: ck('L5.2 (b,c): eta <= 1/2',eta,F(1,2))
    ck('5.3: (7/2) lambda <= 8',F(7,2)*lam,8)
    if c!='a':
        ck('Cor 3 j=1: 2 <= gamma(1-rho)',F(2),g*(1-rho)); a1=1-rho*(1+2*g/Q); ck('Cor 3: mu_j/mu_{j-1} >=',F(24,25) if c=='b' else F(31,64),a1)
        ck('Cor 3: 1+3gamma/Q <=',1+3*g/Q,2 if c=='b' else F(21,20)); ck('Cor 3: N(j)d_j <= gamma mu_j',(2 if c=='b' else F(21,20))/a1,g)
        ck('Cor 3: 1-2gamma/Q >= 1/4',F(1,4),1-2*g/Q)
print(n,'inequalities, all hold')
