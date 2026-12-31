# Curated by Paata Ivanisvili
# Lemma 10.2(b) by Loewner: a_2=-2 int e^-t k dt, a_3=a_2^2-2 int e^-2t k^2 dt, |k|=1. mu=5/6, cos arg k = min(1,e^{t-t0}), t0=mu/(1-mu)=5
import mpmath as mp
mp.mp.dps=30
mu=mp.mpf(5)/6; t0=mu/(1-mu)
c=lambda t: mp.mpf(1) if t>=t0 else mp.e**(t-t0)
# sign of the imaginary part alternates so fast that int e^-t sin = 0 (limit), only the real part counts
I1=mp.quad(lambda t:mp.e**-t*c(t),[0,1,2,3,4,5,8,20,80]); I2=mp.quad(lambda t:mp.e**(-2*t)*(2*c(t)**2-1),[0,1,2,3,4,5,8,20,80])
val=4*(1-mu)*I1**2-2*I2
print('Re(a3-mu a2^2)=',mp.nstr(val,20),' 1+2e^-10=',mp.nstr(1+2*mp.e**-10,20))
