# Curated by Paata Ivanisvili
# Test of the limit formula (12.4)-(12.5) on f(z)=(z.a)^N, N odd: exact value of int_{C_u}(d_u f)^2 against
# -2 N^{2-alpha} f(z_n)^2 * int_{R^m} [d_s F]^2(g_p(s0+|y|^2/2,y)) dy, with F(s,y)=exp(-s tanh(rho) - e^{-rho} y.y/(2cosh rho))
import mpmath as mp
mp.mp.dps=60
def run(d,rho,pn,s0,N):
    m=d-2; al=mp.mpf(m)/2
    dl=mp.mpf(1)/N; tn=rho-dl
    tau=1j*tn-1j*dl*s0-mp.pi/2
    ph=mp.sqrt(dl)*pn
    # v=k^{-1}a = cos(ph) a - sin(ph) e_p ; R_tau a = cos tau a + sin tau b
    xi=mp.cos(ph)*mp.cos(tau)
    k=2*N-2
    mu=mp.gamma((k+1)/mp.mpf(2))*mp.gamma((d-1)/mp.mpf(2))/(mp.gamma(mp.mpf(1)/2)*mp.gamma((k+d-1)/mp.mpf(2)))
    C=2*mp.pi**(mp.mpf(d-1)/2)/mp.gamma(mp.mpf(d-1)/2)
    exact=N**2*xi**2*C*mu*(1-xi**2)**(N-1)
    th=mp.tanh(rho); er=mp.exp(-rho)
    I=mp.pi**al*th**2*mp.exp(-2*th*s0+er**2*(1+th)**2*pn**2-er*mp.cosh(rho)*(1+th)*pn**2)
    pred=-2*mp.mpf(N)**(2-al)*mp.cosh(tn)**(2*N)*I
    return exact/pred
for d in (3,4,5,8):
    for (rho,pn,s0) in ((mp.mpf('0.7'),mp.mpf('0.9'),mp.mpc('0.3','0.4')),(mp.mpf('0.2'),mp.mpf('1.7'),mp.mpc('-0.2','1.1')),(mp.mpf('2'),mp.mpf('0.5'),mp.mpc('1','-0.5'))):
        print(d,mp.nstr(rho,3),mp.nstr(pn,3),[mp.nstr(run(d,rho,pn,s0,N),8) for N in (101,1001,10001,100001)])
