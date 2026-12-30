# Curated by Paata Ivanisvili
# N203 paper audit 2: all numbers of Sections 3-6 computed again (50 digits), the exponent from the recursion, and the best value of the method in Lemma 3.2
from mpmath import mp, mpf, atan, exp, log, pi, sqrt, quad, findroot, ceil, floor
mp.dps=50
kap=lambda r: 1-4/pi*atan(exp(-pi/r)); Mass=lambda r,th: (atan(r-th)+atan(r+th))/pi
th=mpf('2.0023'); r=mpf('2.12'); c=mpf('2.895')
print("2 int m_r at r=2.12:",mp.nstr(kap(r),10)," tail:",mp.nstr((1/(250-th)+1/(250+th))/pi,8)," exact tail:",mp.nstr((atan(1/(250-th))+atan(1/(250+th)))/pi,8))
print("0.7155-0.0052 =",mpf('0.7155')-mpf('0.0052')," 2.004/0.71 =",mp.nstr(mpf('2.004')/mpf('0.71'),8)," M =",mp.nstr(Mass(r,th),8))
Q=lambda R: mpf('0.355')*R+2*(c-R)*(mpf('0.46')-mpf('0.355')*R/c); Rs=mpf('1.275')*c/(2*mpf('0.71'))
print("quadratic: coefficients",mp.nstr(Q(0),8),mp.nstr((Q(1)-Q(-1))/2,8),mp.nstr((Q(1)+Q(-1))/2-Q(0),12)," 0.71/2.895 =",mp.nstr(mpf('0.71')/c,12)," min at R=",mp.nstr(Rs,7)," value",mp.nstr(Q(Rs),9))
print("check (Lemma 2.1): log 32 =",mp.nstr(log(32),6))
rho=1/mpf('2.002'); d0=1-4*rho**2; c1=d0/2; C4=3+(4+rho)**2*(1+8*rho**2/d0); K=sqrt(30*1024/c1); be=min(mpf(1)/4,sqrt(mpf('0.002')/C4)/K); eta0=min(mpf(1)/2,be*K/50000)
print("delta_0 =",mp.nstr(d0,8)," C_4 =",mp.nstr(C4,8)," K >=",mp.nstr(K,8)," beta <=",mp.nstr(be,6)," eta_0 <=",mp.nstr(eta0,6)," beta K/eta_0 =",mp.nstr(be*K/eta0,8))
print("Lemma 5.2: exponents/E:",mp.nstr(mpf(10)**-8*50000**2/8,6),mp.nstr(mpf(10)**-4*50000**2/2,6),"  Lemma 5.4(a): c_1K^2/1024 =",mp.nstr(c1*K**2/1024,6))
print("5.79 = 2*2.895:",2*c==mpf('5.79'),"; margin for the contradiction in Step 4: 0.009*10^4 - log 32 =",mp.nstr(90-log(32),6))
for x in ('5.714','5.79','5.8','5.84','7.98','6'): print("log_2",x,"=",mp.nstr(log(mpf(x),2),8),end=" ; ")
print()
# best value of the scheme of Lemma 3.2 with theta=2, int(g+h)<=1, no truncation: c(r)=1/[2M-(2M+k/2)^2/(4k)], cost 2c
# (the minimum over R lies in [0,c] only if 2M<1.5k; otherwise it is at R=c and the value is c*k/2)
f=lambda r,t: 2/(2*Mass(r,t)-(2*Mass(r,t)+kap(r)/2)**2/(4*kap(r))) if 2*Mass(r,t)<mpf('1.5')*kap(r) else 4/kap(r)
best=min((f(mpf(j)/1000,mpf(2)),mpf(j)/1000) for j in range(1500,3500,5)); print("smallest possible number in place of 5.79 with one R for all lambda: %.4f at |lambda|<=%.3f ; exponent log_2 = %.4f"%(best[0],best[1],log(best[0],2)))
# recursion of Section 6 in logarithms (natural logs, exact integers for 2^j)
al=mpf('0.001'); eta=min(eta0,mpf(1)/4,exp(-1),mpf(4)**(-mpf(3005)/3000)); print("eta =",mp.nstr(eta,6))
bad=0; worstS=mpf('inf'); wr=0
for Ln in ('0.6931471805599453094172321214581765680755','1.0986122886681','3','10','100','1e4','1e8','1e16','1e40'):
    Ln=mpf(Ln)
    for lq in ('1e-12','1e-3','0.5','1','3','0.9Ln','Ln','1.5Ln','1e3','1e9'):
        lq=mpf(lq[:-2])*Ln if lq.endswith('Ln') and lq!='Ln' else (Ln if lq=='Ln' else mpf(lq))          # log(1/q)
        lqs=min(lq,Ln); ell=1+lqs; Y=1+Ln/ell; X=1+Ln/(1+lq); N=int(ceil(log(Y,2)))+3003; LD=N*log(4); A0=ell+log(Y); lth=-(log(eta)-lqs-al*log(Y))
        Lj=-log(mpf(4)); m1=None
        for j in range(1,N+1):
            new=lth+Lj+max(mpf(0),Lj-LD); assert new>=0 and new-Lj>=-log(eta0) ; assert new<=2**j*(lth)+mpf(10)**-20*new; Lj=new
        if Lj<Ln: bad+=1
        worstS=min(worstS,Lj/Ln); assert X<=Y*(1+mpf(10)**-40)*1.0000001 and Y<=2*X and ell*Y<=4*Ln*(1+mpf(10)**-30)
        fin=A0*Y**(al+log(mpf('5.84'),2))/(Ln*X**mpf('1.55')); wr=max(wr,fin)
print("schedule: S_N>1/n in",bad,"cases; min log(1/S_N)/log n =",mp.nstr(worstS,4),"; max of A_0 Y^{alpha+log2 5.84}/((log n) X^{1.55}) =",mp.nstr(wr,6))
g=lambda Y: Y**mpf('-0.003')*(1+log(Y)); Y0=exp(1/mpf('0.003')-1); print("sup_Y Y^{-0.003}(1+log Y) = %s at log Y = %s"%(mp.nstr(g(Y0),6),mp.nstr(log(Y0),6)))
