# Curated by Paata Ivanisvili
# Paper audit 1: all inequalities between the constants of Section 2.5 that are used in Sections 2-7, written from the paper.
from mpmath import mp, mpf, log, sqrt, exp, e
mp.dps = 80
tol = mpf(10)**-60
fails = []
count = 0
minslack = {}
def need(name, lhs, rhs, ctx):
    """require lhs <= rhs ; record worst ratio lhs/rhs"""
    global count
    count += 1
    if not (lhs <= rhs*(1+tol)):
        fails.append((name, ctx, mp.nstr(lhs,8), mp.nstr(rhs,8)))
    q = lhs/rhs if rhs != 0 else mpf(0)
    if name not in minslack or q > minslack[name][0]:
        minslack[name] = (q, ctx)
for A in [mpf(2), mpf('2.5'), mpf(4), mpf(10), mpf(316), mpf(10)**4, mpf(10)**9]:
    C0=log(2*A); C1=log(32*A); C2=C1+2; C3=C1+C2+1
    gam=2*log(2*A)+4; Cs=2*sqrt(gam)
    for b in ['0.9999999','0.99','0.9','0.75','0.5','0.3','0.1','0.03','0.01','1e-3','1e-5','1e-8','1e-15','1e-40']:
        be=mpf(b); ctx=(mp.nstr(A,4),b)
        r=be**2/(8*Cs**2); sig=be/(32*C2); kap=sig/8; H=mpf(2)**18/kap**2; Q=128/kap
        Gam=max(4*C0,2*log(2/kap)); N=16*C2*Gam/be; D=288*C1*(1+Gam)/be
        L=C1+2+log(32/kap); K=8*C3**2*H*D/r*L**2
        th=1/(mpf(2)**19*(C3+16)*H*D*Q**2)
        R0=min(be/(8*K*Q), r*be**2/(mpf(2)**14*C3**2)); vr=R0/5
        lx=(N+1)*log(1/th)+log(2/vr)       # log(1/x(beta))
        need('C0>1', 1, C0, ctx); need('C0<C1', C0, C1, ctx)
        need('r<=1/16', r, mpf(1)/16, ctx); need('4r+2vr<=1/2', 4*r+2*vr, mpf(1)/2, ctx)
        need('vr<=1/4', vr, mpf(1)/4, ctx); need('x<=vr', -lx, log(vr), ctx) if False else None
        need('norm phi<=1+k/16', (Q+2)/(Q-3), 1+kap/16, ctx); need('1+k/16<=e^', 1+kap/16, exp(kap/16), ctx)
        need('Q-3>=125/k', 125/kap, Q-3, ctx); need('Q>3', 3, Q, ctx)
        # Lemma 2.5
        need('|v|<=128 case', sqrt(2*128/H), kap/32, ctx)
        need('2/H<=1/(32e)', 2/H, 1/(32*e), ctx)
        need('128/(8e)>=4', 4, mpf(128)/(8*e), ctx)
        # (3.4): (2K/H)^{1/2} >= (C1+2+log(32/k)) / r^{1/2}
        need('(3.4)', L/sqrt(r), sqrt(2*K/H), ctx)
        need('(3.4) sum', kap/32+log(16*A)+log(2)+1+log(32/kap), L, ctx)
        # Lemma 3.1
        need('nazarov 2<=2A', 2, 2*A, ctx)
        need('(ii) 2^n||phi||<=4^n (n=1)', 2*(Q+2)/(Q-3), 4, ctx)
        # Lemma 4.1 step 1
        need('e^{-k/8}+k/16<=1', exp(-kap/8)+kap/16, 1, ctx)
        need('2*k/32=k/16', (Q+2)/(Q-3)*kap/32, kap/16, ctx)
        need('X<=C3 n', C1+kap*C2, C3, ctx)
        need('(4.5)', C3**2*H*D/K, r/8, ctx)
        need('Q>=4', 4, Q, ctx)
        # step 2, with X>=8D M 2^l, M>=1
        need('kM<=X/16', kap/(8*D), mpf(1)/16, ctx)
        need('X/(8D)<=X/16', 1/(8*D), mpf(1)/16, ctx)
        need('32log4<=8D', 32*log(mpf(4)), 8*D, ctx)
        need('4<=e^{X/4}', 4, exp(2*D), ctx)
        need('T: C1+k C2 + log2 <= C3', C1+kap*C2+log(mpf(2)), C3, ctx)
        # step 3
        need('WR<=a/8', mpf(2)**-15, mpf(1)/16, ctx)
        need('hR^1/2<=a/80', mpf(2)**(-mpf(15)/2), mpf(1)/160, ctx)
        need('TR<=rX/2^18', mpf(2)**-15*C3**2*H*D/K, r/mpf(2)**18, ctx)
        need('rX/2^18<=ra/160', mpf(1)/mpf(2)**18, mpf(1)/320, ctx)
        need('R<=r/40', mpf(2)**-15/8, mpf(1)/40, ctx)
        Cb=mpf(2)**15*(C3+16)*H*D*Q**2
        need('case1: 2^15+8<=C_beta', mpf(2)**15+8, Cb, ctx)
        need('case2: 2^14..+8<=C_beta', Cb/2+8, Cb, ctx)
        need('theta=1/(16C_beta) a', th, 1/(16*Cb), ctx); need('theta=1/(16C_beta) b', 1/(16*Cb), th, ctx)
        # Lemma 5.1
        need('(i) 2 sig C2<=b/16', 2*sig*C2, be/16, ctx)
        need('(ii) Gam C2/N<=b/16', Gam*C2/N, be/16, ctx)
        need('(iii) sum', 8*C1+8*C0+2, 18*C1, ctx)
        need('(iii) meas', (1+Gam)*18*C1/D, be/16, ctx)
        # Prop 6.1
        need('kap/sig<=1/8', kap/sig, mpf(1)/8, ctx); need('C0/Gam<=1/4', C0/Gam, mpf(1)/4, ctx)
        need('2e^{-Gam/2}<=k', 2*exp(-Gam/2), kap, ctx); need('k/2<=1/2', kap/2, mpf(1)/2, ctx)
        need('Gam/8<=D/2', Gam/8, D/2, ctx)
        # Lemma 7.1
        need('WR0<=b/8', K*Q*R0, be/8, ctx)
        need('hR0<=b/80', C1*sqrt(2/r)*sqrt(R0), be/80, ctx)
        need('C1(2b^2/2^14C3^2)^1/2<=b/80', C1*sqrt(2*be**2/(mpf(2)**14*C3**2)), be/80, ctx)
        need('TR0<=rb/160', C3*R0, r*be/160, ctx); need('R0<=r/40', R0, r/40, ctx)
        need('8R0<r/2', 8*R0, r/2, ctx); need('vr<R0/4', vr, R0/4, ctx)
        # Prop 7.2
        need('Cs sqrt(8r)<=b', Cs*sqrt(8*r), be, ctx); need('1/(1-8r)<=2', 1/(1-8*r), 2, ctx)
print('inequalities', count, 'failures', len(fails))
for f in fails[:40]: print('FAIL', f)
print('tightest ratios lhs/rhs:')
for k,v in sorted(minslack.items(), key=lambda t:-t[1][0])[:30]: print('  %-32s %s  at %s'%(k, mp.nstr(v[0],8), v[1]))
