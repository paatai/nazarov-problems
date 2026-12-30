# Curated by Paata Ivanisvili
import math as M
print('== Section 2'); e=2.0**-25
print('rho_* = 2^50 eta^10:',M.log2(2**50*e**10),' eta^-2 rho_*^(1/4) =',e**-2*(2**50*e**10)**.25)
d=[2.0**(-i-2) for i in range(5)]; p=1
for x in d: p*=1-x
print('prod(1-delta_i) = %.4f >= 1/2; 6/ln(3/2) = %.4f < 15; t_0 factor 2e^(6eta^2) 2^(15eta^2) = %.4f <= 5; 80*sqrt2 = %.2f <= 120'%(p,6/M.log(1.5),2*M.exp(6*e*e)*2**(15*e*e),80*2**.5))
bad=0
for l in range(0,4000):                                        # least I with (3/2)^I >= 1+ln(2m), ln m = l/40.. up to huge values
    lm=M.exp(l/40)-1; x=1+M.log(2)+lm; I=max(0,M.ceil(M.log(x)/M.log(1.5)-1e-12)); bad+=not(x<=2*(1+lm)+1e-9 and I<=1+M.log(2*(1+lm))/M.log(1.5)+1e-9)
print('bound for I violated:',bad)
print('== Section 3 (parameters, eta <= 1/2)')
for eta in (.5,.2,.01):
    lam=eta**2/30; c4=eta**4/9000
    print('eta',eta,'| 30c4/lam/eta^2 = %.4f | 2*1.01*12lam/eta^2 = %.4f | 4(1+lam)^2 = %.4f <= 5 | (2/32+9lam/16) = %.4f <= 1/8 | (1/2)sqrt(lam c4) = %.1e <= 1/6 | log2(1+lam)/eta^2 = 1/%.3f (needs 1/21)'%(30*c4/lam/eta**2,2*1.01*12*lam/eta**2,4*(1+lam)**2,2/32+9*lam/16,.5*(lam*c4)**.5,1/(M.log2(1+lam)/eta**2)))
print('== Section 4: 1.1*12/ln(3/2) = %.3f < 33; smallest eta conditions: (a) kappa=36 eta^(1/2): eta < %.2e, (b) 24*48^6 eta^4 <= 1: eta < %.2e'%(13.2/M.log(1.5),min((2**(-16/24)/36)**2,36**(-24/11.5)),(24*48**6)**-.25))
print('== Section 5: recursion and number of vectors')
def lstar(lnm_tower):                                           # m = exp^(r)(1) handled symbolically: log* = r
    return lnm_tower
for kap in (1,1e-3,1e-12,1e-60):
    s=20+12*M.log(2)+4*M.log(1/kap); S=[s]; ok=True
    for i in range(2,7):
        ok&=S[-1]>=20 and S[-1]>=4*(i+1)*M.log(2)+4*M.log(1/kap)
        if S[-1]>1400: S.append(M.inf); break
        n=S[-1]-1+kap*2.0**-i*M.exp(S[-1]/2); ok&=n>=M.exp(S[-1]/4); S.append(n)
    T=[1.0]                                                     # exp^(r)(1)
    while T[-1]<700: T.append(M.exp(T[-1]))
    cnt=all(4*T[r]>M.log(2*T[r]) and S[min(r,len(S)-1)]>=4*T[r] for r in range(len(T)) if r<len(S))
    print('kappa',kap,'s_i =',['%.3g'%x for x in S],'(5.2)',ok,' s_(r+1) >= 4 exp^(r)(1):',cnt)
print('(1/4-e^-2)e^5 = %.2f > 2'%((.25-M.exp(-2))*M.exp(5)))
