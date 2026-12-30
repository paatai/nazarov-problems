# Curated by Paata Ivanisvili
# The numerical inequalities of constructor_6_v2.md [C6] and constructor_7_v2.md [C7], computed again (50 digits).  "slack" must be >= 0.
# Conventions: logarithms of the quantities divided by M; powers of M and constants (C_M) are not included, they are harmless for M >= M_0(sigma).
from mpmath import mp,mpf,log,exp,pi,e,factorial,ceil
mp.dps=50
def show(n,s): print('%-66s slack %s'%(n,mp.nstr(s,6))); assert s>=0,n
for sigma in (mpf(1),mpf(3)):
    print('sigma =',sigma)
    for delta in (mpf(10)**-3,mpf(10)**-60):            # [C6]: delta is an absolute constant of the third text, its size does not matter
        dp=delta/20; Lam=120*pi*e**91*sigma; C3=14*Lam*sigma/dp; R1=3*sigma/dp
        cs=lambda s:min(1/(440*14*120*pi*e**91*s*s/dp),1/(20800*s*s))
        c=cs(sigma)
        show('[C6] Y_3 <= C_3 D: 14 Lam sigma/dp-(12 Lam sigma/dp+5/dp)',(2*Lam*sigma-5)/dp*dp)
        show('[C6] Prop. 5: 1/20-21 C_3 c_*',mpf(1)/20-21*C3*c)
        show('[C6] Prop. 7: 1/(8V) >= c_* D/M: 1/(20800 s^2)-c_*',1/(20800*sigma**2)-c)
        show('[C6] Prop. 7: 1/20-44/1300',mpf(1)/20-mpf(44)/1300)
        show('[C6] lags of the nodes: 1/2-0.35 (in units of S_1/D)',mpf(1)/2-mpf('1.05')*sigma/(R1*dp))
        show('[C6] S, Step 2: 2c(sigma)/0.58 >= c(sigma), 1.16>1 (cells)',mpf('1.16')-1)
        show('[C6] S: |E_0\\E| <= 1: 1-8 c_* dp',1-8*c*dp)
    show('[C6] tail of the cut-off: 2 log(pi)-2',2*log(pi)-2)
    show('[C6] Prop. 4: 2-1.8-2 log(11)/30',mpf(2)-mpf('1.8')-2*log(11)/30)
    show('[C6] Prop. 5: 1.62-0.1-1.5',mpf('1.62')-mpf('0.1')-mpf('1.5'))
    show('[C6] Prop. 7: 0.9*1.45-0.1-1.2',mpf('0.9')*mpf('1.45')-mpf('0.1')-mpf('1.2'))
    show('[C6] level: 0.58^2-1/3',mpf('0.58')**2-mpf(1)/3)
    show('[C6] level: 1/18-1/20',mpf(1)/18-mpf(1)/20)
    dp=exp(-130); Ap=exp(120); Lam=120*pi*e**91*sigma; C3=14*Lam*sigma/dp; c=1/(2*mpf(10)**6*C3)
    show('[C7] Prop. 8: 1/30-54000 (C_3+10) c',mpf(1)/30-54000*(C3+10)*c)
    show('[C7] Lemma 6: 1/30-2.1 pi sigma e^91/Lam',mpf(1)/30-mpf('2.1')*pi*sigma*e**91/Lam)
    show('[C7] (5.1): 0.001-2 pi dp A\'',mpf('0.001')-2*pi*dp*Ap)
    show('[C7] (5.2): log(A\'/10)/100-0.001-1.1',log(Ap/10)/100-mpf('0.001')-mpf('1.1'))
    show('[C7] Prop. 7: 1-log(11)/30-0.9',1-log(11)/30-mpf('0.9'))
    show('[C7] Prop. 8: 0.9*9/20-1/25-0.3',mpf('0.405')-mpf(1)/25-mpf('0.3'))
    show('[C7] Prop. 9: 0.3-2 log(11)/100-0.24',mpf('0.3')-2*log(11)/100-mpf('0.24'))
    show('[C7] Prop. 9: number of steps: 0.24-1/300-0.2',mpf('0.24')-mpf(1)/300-mpf('0.2'))
    show('[C7] Prop. 10: 0.2-log(66)/100-0.15',mpf('0.2')-log(66)/100-mpf('0.15'))
    show('[C7] Prop. 12: 0.04-1/390-0.03',mpf('0.04')-mpf(1)/390-mpf('0.03'))
    show('[C7] level: 0.03-1/40',mpf('0.03')-mpf(1)/40)
for k in (10,100,1000): # (4.04k)^(k-1)/(k-1)! <= 11^k and (24k)^(k-1)/(k-1)! <= 66^k
    show('Lagrange sums, k = %d: k log 11-log(..)'%k,k*log(11)-((k-1)*log(mpf('4.04')*k)-log(factorial(k-1))))
    show('Lagrange sums, k = %d: k log 66-log(..)'%k,k*log(66)-((k-1)*log(mpf(24)*k)-log(factorial(k-1))))
# Theorem W: exponents of M.  r_0 = exp(M^t), pieces, K, 1/lambda <= M^a, product <= M^th; J about M^t
def W(t,a,th): return dict(SC=t-4*a,T1=1-t-th,blind=1-2*t-th)
for t in (mpf(1)/2,mpf(1)/4): print('W with r_0 = exp(M^%s): exponents left:'%mp.nstr(t,3),{k:mp.nstr(v,4) for k,v in W(t,mpf(1)/20,mpf(1)/4).items()},'(SC, Theorem 1 as stated, its blind range)')
# Appendix: audit, Section 7: 7.2 and 7.3
show('7.2: 0.29-2 log(11)/100-0.23',mpf('0.29')-2*log(11)/100-mpf('0.23')); show('7.2: 0.23-log(66)/100-0.18',mpf('0.23')-log(66)/100-mpf('0.18')); show('7.3: 60-47-12',mpf(1)); show('7.3: 47-2 pi e^2',47-2*pi*e**2)
print('all inequalities hold')
