# Curated by Paata Ivanisvili
# Own tests for Section 6: Lemma 6.1 (H_* >= H_low), Lemma 6.2 (n <= n_1, n_2 and the pointwise bound), (5.7) with the true n and H_*, Prop. 6.5 (l <= 1/2, b <= 1/2).
import mpmath as mp, random, math
mp.mp.dps=20; random.seed(3)
ac=lambda z: mp.acosh(max(mp.mpf(1),z))
def a(D): return 2*mp.sqrt(D*(1+D))/(1+2*D)
class Two:
    def __init__(s,q,k):
        s.q,s.k=q,k; A=-(1-q)-k/2; B=-k/2; Cc=k/2; Dd=q+k/2; s.e=(A,B,Cc,Dd); s.I={}
        def mom(j,lo,hi,others):   # int x^j / sqrt|R| over [lo,hi], x=m+r cos(phi), graded near the small gap
            m=(lo+hi)/2; r=(hi-lo)/2; f=lambda ph:(lambda x:x**j/mp.sqrt(abs((x-others[0])*(x-others[1]))))(m+r*mp.cos(ph))
            c=mp.sqrt(k/(hi-lo)); pts=[0,c,4*c,16*c,64*c,mp.pi] if hi<0 else [0,mp.pi-64*c,mp.pi-16*c,mp.pi-4*c,mp.pi-c,mp.pi]; pts=sorted(set([p for p in pts if 0<=p<=mp.pi]))
            return mp.quad(f,pts)
        M=[[mom(j,A,B,(Cc,Dd)) for j in range(3)],[mom(j,Cc,Dd,(A,B)) for j in range(3)]]
        # x^2 + c1 x + c0
        S=mp.matrix([[M[0][1],M[0][0]],[M[1][1],M[1][0]]]); c=mp.lu_solve(S,mp.matrix([-M[0][2],-M[1][2]])); d=mp.sqrt(c[0]**2-4*c[1]); s.x1=(-c[0]-d)/2; s.x2=(-c[0]+d)/2
    def u(s,x):   # on Sigma_2, integral from the right end
        A,B,Cc,Dd=s.e; m=(Cc+Dd)/2; r=(Dd-Cc)/2; P=mp.acos(max(-1,min(1,(x-m)/r))); f=lambda ph:(lambda y:(y-s.x1)*(y-s.x2)/mp.sqrt((y-A)*(y-B)))(m+r*mp.cos(ph)); c=mp.sqrt(s.k/(Dd-Cc))
        pts=sorted(set([0,P]+[p for p in (mp.pi-64*c,mp.pi-16*c,mp.pi-4*c,mp.pi-c) if 0<p<P])); return mp.quad(f,pts)
wH=9;w1=9;w2=9;wp=9;wF=9;wb=9;wl=9
for it in range(60):
    q=mp.mpf(random.uniform(.01,.5)); tau=mp.mpf(10)**random.uniform(-1,5.5); k=q/tau
    if k>=.5: continue
    T=Two(q,k); n=T.u(T.x2); R=q+k/2; Us=mp.sqrt(q*(1-q+k)); L=2*mp.asinh(mp.sqrt(2*tau+1)); U=lambda x:mp.sqrt(max(mp.mpf(0),(1-q+k/2+x)*(R-x))); rho=mp.sqrt((q+k)/(1+k)); be=1-q if q<=.1 else 1-q/2
    H=min((mp.mpf(1)/2-(1-q)*y/(1+y*y))/(2/mp.pi*mp.atan(rho*y)) for y in [mp.mpf(10)**(j/60.) for j in range(-120,240)]); Hl=mp.pi/4*be*q/mp.atan(rho); wH=min(wH,(H-Hl)/H)
    w1=min(w1,(q/(2*a(k))-n)/n); n2=max(U(s*R)-Us/L*ac(1/s) for s in [1/(2*tau+1)+(1-1/(2*tau+1))*mp.mpf(j)/400 for j in range(401)]); w2=min(w2,(n2-n)/n)
    for j in range(6):
        x=k/2+(R-k/2)*mp.mpf(random.random())**2; wp=min(wp,(U(x)-Us/L*ac(R/x)-T.u(x))/Us)
    if tau<=1000:
        D=mp.mpf('.36') if tau<=.5 else mp.mpf('.2') if tau<=1 else mp.mpf('.12') if tau<=3 else mp.mpf('.1') if tau<=30 else mp.mpf('.03'); m=9
        for j in range(41):
            d=k/(1+k)*j/40; Z=max(H,q+(1-q)*d); m=min(m,(Z-(1+2*D)*n)/Z,(a(D)*min(2*Z,4*(Z-(1+2*D)*n))-(1+k)*d)/(Z))
        wF=min(wF,m)
    else:
        c=min(mp.mpf('.09'),mp.mpf('1.3')/L); D=c/10; e0=k/(2*a(D)); wl=min(wl,.5-((1+2*D)*n+e0))
        # b(xi)=U-int (U-l) dw, density (1/pi) sqrt(dl(S-dl))/((s+dl) sqrt(s(s+S)))
        S=1-q; uh=lambda x: n if x<=T.x2 else T.u(x)
        for fr in (mp.mpf('.5'),mp.mpf('.45'),mp.mpf('.3'),mp.mpf('.05')):
            dl=fr*S; xi=-k/2-dl; g=lambda t:(lambda s_:(U(-k/2+s_)-(1+2*D)*uh(-k/2+s_)-e0)*2*mp.sqrt(dl*(S-dl))/((s_+dl)*mp.sqrt(s_+S))/mp.pi)(t*t); mp.mp.dps=12
            z=mp.quad(g,mp.linspace(0,mp.sqrt(R+k/2),9),maxdegree=3); mp.mp.dps=20; wb=min(wb,.5-(U(xi)-z))
print('Lemma 6.1: min (H_*-H_low)/H_* =',mp.nstr(wH,5)); print('Lemma 6.2: min (n_1-n)/n =',mp.nstr(w1,5),' min (n_2-n)/n =',mp.nstr(w2,5),' pointwise slack/U_* >=',mp.nstr(wp,5))
print('(5.7) with the true n, H_*: smallest relative margin',mp.nstr(wF,5)); print('Prop. 6.5: 1/2-l >=',mp.nstr(wl,5),' 1/2-b >=',mp.nstr(wb,5))
