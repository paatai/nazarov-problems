# Curated by Paata Ivanisvili
# One-dimensional constants for del=1/10 (ball arithmetic). Notation of Lemma 9 with r=del: cos g=1/(1+2 del), G=pi/2-g, p=sin(psi)sin(psi+g)/cos(g), chi(psi)=K cot(psi+g) tan(psi/2), K=(1+X)/(1-XZ).
#  (1) chi <= .2 for 0<psi<G;   (2) chi <= 2.08 p for 0<p<=.0625;
#  (3) (1-e1)a(x)-e2(x) >= (1-e1)a(x-1/50) for 1/50<=x<=3, P=.0596, e1=P^2/(8 del^2), e2(x)=P^2/(8 x^{3/2}(x+1-P)^{1/2});   (4) 1-2.6d-20d^2 <= (1-2.08*1.25 d)(1-(1.25d)^2/(8 del^2)) for 0<=d<=1/21.
from cert3p import iv,arb,pi
def X_Z(g,psi):
    G=pi/2-g; be=g/2; th=psi+g
    X=2*(pi/4+psi/2).sin()*((G-psi)/2).sin()**2/(be.sin()*(psi+be).cos()*th.sin()).sqrt()
    return X,2*(be+psi/2).cos()*(psi/2).sin()**2/(be.sin()*(psi+be).sin()*psi.cos()).sqrt()
de=arb(1)/10; g=(1/(1+2*de)).acos(); G=float((pi/2-g).mid())
def chi(psi):
    X,Z=X_Z(g,psi)
    if not 1-X*Z>0: return arb(9)
    return (1+X)/(1-X*Z)*(psi+g).cos()/(psi+g).sin()*(psi/2).tan()
def bis(f,st,name):
    n=0
    while st:
        a,b=st.pop(); n+=1
        if f(a,b): continue
        assert b-a>1e-9,(name,a,b); m=(a+b)/2; st+=[(a,m),(m,b)]
    print(name,'verified on',n,'intervals')
bis(lambda a,b: chi(iv(a,b))<.2,[(G*i/50,G*(i+1)/50) for i in range(50)],'(1) chi<=.2, hence c_del>=.8')
# (2): chi/p = K cos(th) cos(g)/(sin(th)^2 * 2cos(psi/2)^2), because tan(psi/2)=sin(psi)/(2cos^2(psi/2))
def ratio(a,b):
    psi=iv(a,b); X,Z=X_Z(g,psi); th=psi+g; assert 1-X*Z>0; return (1+X)/(1-X*Z)*th.cos()*g.cos()/(th.sin()**2*2*(psi/2).cos()**2)
psim=.1                                                   # p(.1) > .0625, p increasing
assert arb(psim).sin()*(arb(psim)+g).sin()/g.cos()>.0625
bis(lambda a,b: ratio(a,b)<2.08,[(psim*i/20,psim*(i+1)/20) for i in range(20)],'(2) chi<=2.08p for p<=.0625')
P=arb('0.0596'); e1=P*P/(8*de*de)
a=lambda D: 2*(D*(1+D)).sqrt()/(1+2*D)
def f3(x1,x2):   # a increasing, e2 decreasing; a(x)-a(x-1/50) decreasing in x (a concave): lower bound at x2, e2 at x1
    A,B=arb(x1),arb(x2); assert x2>.0200001; inc=a(B)-a(B-arb(1)/50); return (1-e1)*inc>=P*P/(8*A*A.sqrt()*(A+1-P).sqrt())
assert (1-e1)*a(arb(1)/50)>P*P/(8*(arb(1)/50)*(arb(1)/50).sqrt()*(arb(1)/50+1-P).sqrt())
bis(f3,[(.02+2.98*i/200,.02+2.98*(i+1)/200) for i in range(200)],'(3) shift by 1/50')
def f4(d1,d2): d=iv(d1,d2); return (1-arb('2.6')*d)*(1-arb('19.53125')*d*d)-(1-arb('2.6')*d-20*d*d)>=0 if d1>0 else True
print('(4): (1-2.6d)(1-19.53125d^2) = 1-2.6d-19.53125d^2+50.78d^3 >= 1-2.6d-20d^2: clear; value at d=1/21: %.4f'%(1-2.6/21-20/441))
