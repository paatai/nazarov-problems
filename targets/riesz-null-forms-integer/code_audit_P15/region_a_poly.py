# Curated by Paata Ivanisvili
# 2h r^{-13} Phi(r e^{i phi}) = sum_e eps^e P_e(h) + error, eps=r^{-1/2}, h=cos(phi/2); P_e rational for even e, rational*pi^{-1/2} for odd e.
# Own derivation. g(w)=w^{1/2} G, G = sum_{j<J} rho_j w^{-j} + E, log G = Lam = -(1/2) int_0^oo tanh(t/4)/t e^{-wt}dt = sum_j lam_j w^{-2j-1} + ...
from phi import *
from math import factorial
J,N=24,12                                        # J <= 2N+1
def tanh4(m):                                    # c_j: tanh(t/4)/t = sum c_j t^{2j}
    # tanh x = sum_{j} a_j x^{2j+1}, a' relation: y'=1-y^2
    a=[Fr(1)]
    for j in range(1,m): a.append(-sum(a[i]*a[j-1-i] for i in range(j))/(2*j+1))
    return [a[j]/Fr(4)**(2*j+1) for j in range(m)]
cj=tanh4(N+1); lam=[-cj[j]*factorial(2*j)/2 for j in range(N+1)]
def expseries(m):                                # coefficients of exp(sum_{j<N} lam_j z^{2j+1}) up to z^{m-1}
    L=[Fr(0)]*m
    for j in range(N):
        if 2*j+1<m: L[2*j+1]=lam[j]
    h=[Fr(1)]+[Fr(0)]*(m-1)
    for k in range(1,m): h[k]=sum(i*L[i]*h[k-i] for i in range(1,k+1))/k
    return h
rho=expseries(J)
def pmul(a,b):
    r=[Fr(0)]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        if x:
            for j,y in enumerate(b): r[i+j]+=x*y
    return r
def padd(a,b): n=max(len(a),len(b)); return [(a[i] if i<len(a) else 0)+(b[i] if i<len(b) else 0) for i in range(n)]
def cheb(kind,m):                                # T_m or U_m as polynomials in h
    a,b=[Fr(1)],([Fr(0),Fr(1)] if kind=='T' else [Fr(0),Fr(2)])
    if m==0: return a
    for _ in range(m-1): a,b=b,padd([Fr(0)]+[2*x for x in b],[-x for x in a])
    return b
CO=[Fr(-1),Fr(0),Fr(2)]; S2=[Fr(0),Fr(0),Fr(4),Fr(0),Fr(-4)]      # cos phi, sin^2 phi
def powers(p,m):
    out=[[Fr(1)]]
    for _ in range(m): out.append(pmul(out[-1],p))
    return out
def P_table(F):
    pc,ps=powers(CO,14),powers(S2,8); Pt=defaultdict(lambda:[Fr(0)])
    def hom(G):                                  # homogeneous parts: G = sum_m r^m G_m(h)
        d=defaultdict(lambda:[Fr(0)])
        for (i,j),x in G.items(): d[i+2*j]=padd(d[i+2*j],[x*y for y in pmul(pc[i],ps[j])])
        return d
    two_h=[Fr(0),Fr(2)]; mod2=[[Fr(0)] for _ in range(2*J-1)]
    for a in range(J):
        for b in range(J): mod2[a+b]=padd(mod2[a+b],[rho[a]*rho[b]*x for x in cheb('T',2*abs(a-b))])
    for m,p in hom(F['A']).items(): Pt[2*(13-m)]=padd(Pt[2*(13-m)],pmul(two_h,p))
    for m,p in hom(F['C']).items():
        q=pmul(two_h,p)
        for k in range(2*J-1): Pt[2*(12-m)+2*k]=padd(Pt[2*(12-m)+2*k],pmul(q,mod2[k]))
    for m,p in hom(F['B1']).items():
        for j in range(J):
            u=[Fr(1)] if j==0 else [-x for x in cheb('U',2*j-2)]
            Pt[2*(13-m)+1+2*j]=padd(Pt[2*(13-m)+1+2*j],[rho[j]*x for x in pmul(p,u)])
    for m,p in hom(F['B2']).items():
        q=pmul(two_h,p)
        for j in range(J): Pt[2*(12-m)+1+2*j]=padd(Pt[2*(12-m)+1+2*j],[rho[j]*x for x in pmul(q,cheb('T',abs(2*j-1)))])
    return Pt
def shift1(p):                                   # p(1-y) as polynomial in y
    q=[Fr(0)]
    for x in reversed(p): q=padd([x],padd(q,[-z for z in [Fr(0)]+q]))
    return q
def table(F):
    T={}
    for e,p in P_table(F).items():
        q=shift1(p)
        for j,x in enumerate(q):
            if x: T[e,j]=x
    return T
def bounds(r0,cosmin):                           # rigorous: |E|<=CE r^{-J}, |Im E|/sin phi <= CI r^{-J} for r>=r0, cos phi>=cosmin
    from flint import arb,fmpq
    q=lambda x:arb(fmpq(Fr(x).numerator,Fr(x).denominator)); r=q(r0); h=((1+q(cosmin))/2).sqrt(); s=(1-q(cosmin)**2).sqrt() if cosmin<0 else arb(1)
    phm=q(cosmin).acos(); ratio=phm/phm.sin() if cosmin<0 else arb.pi()/2
    ro=q(Fr(1,2)); z=1/r; tt=z/ro                           # Cauchy: |h_j|<=M1 ro^{-j}, h_j=coefficients of exp(sum_{j<N}lam_j z^{2j+1})
    M1=sum((abs(q(lam[j]))*ro**(2*j+1) for j in range(N)),arb(0)).exp()
    tail=M1*ro**(-J)/(1-tt); dtail=M1*ro**(-J)*(J-(J-1)*tt)/(1-tt)**2            # times r^{-J}, r^{-J-1}
    RN=abs(q(lam[N]))/(s*h**(2*N+1)); dR=abs(q(lam[N]))*(2*N+1)/(s*h**(2*N+2))    # times r^{-2N-1}, r^{-2N-2}
    ex=sum((abs(q(lam[j]))*z**(2*j+1) for j in range(N)),arb(0)).exp(); dL=sum((abs(q(lam[j]))*(2*j+1)*z**(2*j+2) for j in range(N)),arb(0))
    Rb=RN*z**(2*N+1); eR=Rb.exp(); t=z**(2*N+1-J)
    CE=tail+ex*RN*eR*t; CI=ratio*(dtail+ex*(dL*r*RN*eR+dR*eR)*t)
    return CE.upper(),CI.upper()
if __name__=='__main__':
    from flint import ctx; ctx.prec=200
    beta=load(__import__('os').path.join(__import__('os').path.dirname(__import__('os').path.abspath(__file__)),'..','code_P15','form15.json')); F=assemble(V(L_of(beta,16))); T=table(F)
    print('Curated by Paata Ivanisvili'); print('rho_0..rho_4:',rho[:5]); print('max e:',max(e for e,_ in T),' max degree in h:',max(j for _,j in T))
    for e in range(5): print('P_%d: lowest powers of (1-h) with nonzero coefficient:'%e,sorted(j for (k,j) in T if k==e)[:3])
    print('weight e+2j >= 4 for all nonzero coefficients:',all(e+2*j>=4 for e,j in T))
    print('CE, CI for r>=20, cos phi>=-1/8:',*[x.str(5) for x in bounds(20,Fr(-1,8))])
    # comparison with Phi at high precision, with E
    import mpmath as mp; mp.mp.dps=60
    for r,ph in ((20,1.2),(20,1.69),(50,0.01),(1000,0.3),(35,0.4)):
        w=r*mp.expj(mp.mpf(ph)); eta=w.imag; X=w.real; g=mp.gamma(w+.5)/mp.gamma(w); e=eta**2; hh=mp.cos(mp.mpf(ph)/2)
        Ph=ev(F['A'],X,e)+abs(g)**2*ev(F['C'],X,e)+(ev(F['B1'],X,e)*g.imag/eta+ev(F['B2'],X,e)*g.real)/mp.sqrt(mp.pi)
        ep=1/mp.sqrt(mp.mpf(r)); y=1-hh; S=mp.fsum(mp.mpf(x.numerator)/x.denominator*(1 if k%2==0 else 1/mp.sqrt(mp.pi))*ep**k*y**j for (k,j),x in T.items()); v=2*hh*Ph/mp.mpf(r)**13
        print('r=%g phi=%g: 2h r^-13 Phi = %s, series - value = %s, value/weight = %s'%(r,ph,mp.nstr(v,12),mp.nstr(S-v,3),mp.nstr(v/max(ep**2,y)**2,6)))
