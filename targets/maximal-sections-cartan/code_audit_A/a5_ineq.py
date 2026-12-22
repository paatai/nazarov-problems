# Curated by Paata Ivanisvili
# Fifth report: the chain of inequalities (5.4), (6.1), (6.2), Lemma 30, Section 7, in exact rational arithmetic; own organisation:
# an inequality sum c_j M_j <= 0 for all moments with 0 <= M_{j+1} <= q_j M_j holds iff it holds on the five extreme rays (1,0,0,0,0), (1,q0,0,0,0), ..., (1,q0,q0q1,q0q1q2,q0q1q2q3).
import sympy as sp, pickle, os, tempfile      # run a5_exact.py first
from sympy import Rational as Q
z,h,tau,r,v=sp.symbols('z h tau r v'); D=pickle.load(open(os.path.join(tempfile.gettempdir(),'a5_exact.pkl'),'rb'))
loc={'z':z,'h':h,'tau':tau,'v':v}; psi=[sp.sympify(p,locals=loc) for p in D['psi']]; L=[sp.sympify(p) for p in D['L']]; H=sp.sympify(D['H'],locals=loc)
FAILS=[]
def ok(n,c):
    print(('ok    ' if c else 'FAIL  ')+n,flush=True)
    if not c: FAILS.append(n)
S={0:Q(421),1:Q(11286,5),2:Q(3168),3:Q(0),4:Q(0)}
q=[Q(17,231),Q(2,15),Q(13,63),Q(25,84)]; ok('Lemma 31(a) constants',q==[Q(2,7)*(Q(2*i+1,11-i)+Q(1,6)) for i in range(4)] and Q(2,7)*(Q(1,10)+Q(1,6))==Q(8,105))
rays=[]; cur=[Q(1),0,0,0,0]; rays.append(cur[:]); 
for i in range(4): cur=cur[:]; cur[i+1]=cur[i]*q[i]; rays.append(cur)
def sup(c,K=None):          # max over the rays of (sum c_j M_j)/(S(M)); c = dict or list of coefficients of M_0..M_4
    return max(sum(c[j]*m[j] for j in range(5))/sum(S[j]*m[j] for j in range(5)) for m in rays)
# --- reduction of odd moments: int z^k h^(i+1) = 1/4 int z^k h^i Lambda + i/(8(k+1)) int z^(k+1) h^(i-1); weights 11-k = (degree in h -1)/2
def red(e):
    P={m:c for m,c in sp.Poly(sp.expand(e),z,h).terms()}; out=[Q(0)]*4
    for deg in (7,5,3,1):
        for (k,i1) in [m for m in P if m[1]==deg]:
            c=P.pop((k,i1)); i=i1-1; assert k==11-i//2; out[i//2]+=c/4
            if i: P[(k+1,i-1)]=P.get((k+1,i-1),0)+c*Q(i,8*(k+1))
    assert not P; return out
kap=Q(32768*13028,2066715*421); lin=lambda e,k: sp.expand(e).coeff(tau,k)
p1=red(-lin(psi[1],1)); p2=[a-kap/2*b for a,b in zip(red(-lin(H,1)),p1)]; p3=red(lin(psi[2],1)); p4=red(lin(psi[3],1))
print('p1',p1,'\np2',[float(c) for c in p2],'\np3',p3,'\np4',p4); ok('p1,p3,p4 as in the text',p1==[107,462,528,0] and p3==[Q(227,2),3311,3784,0] and p4==[Q(651,8),-Q(14553,4),-122430,0])
ok('p2 as in the text',[int(100*c) for c in p2]==[4438,58254,219146,263702])
# --- the three lower bounds behind H(tau0) <= -tau0 L - kappa S tau0^2
y=sp.symbols('y',real=True)
E2=sp.expand(-(H-sp.Poly(H,tau).coeff_monomial(tau)*tau)); z11,z10,z9,z8=[sp.expand(E2).coeff(z,k) for k in (11,10,9,8)]
ok('coefficient of tau^2 z^11 is 421 kappa',sp.expand(z11-421*kap*tau**2)==0)
g2=sp.Poly(sp.expand(sp.cancel((z10-kap*Q(11286,5)*h**2*tau**2)/tau**2)).subs({tau:y,h:1}),y); g3=sp.Poly(sp.expand(sp.cancel((z9-kap*3168*h**4*tau**2)/tau**2)).subs({tau:y,h:1}),y)
g4=sp.Poly(sp.expand(sp.cancel((z8+0)/tau**2)).subs({tau:y,h:1}),y)
ok('z^10, z^9 and z^8 parts are positive for all real tau/eta (Sturm)',all(g.count_roots()==0 and g.eval(0)>0 for g in (g2,g3,g4)))
# --- Lemma 30: B >= 28/(1+r)
ph=(34171+16836*v**2-3558*v**4+1044*v**6-189*v**8)/Q(528); w=sp.symbols('w'); B=sp.cancel((ph.subs(v,w)-ph-sp.diff(ph,v)*(w-v))/(w-v)**2)
print('B(v,w)(1+r) on a grid, minimum:',min(float(B.subs({v:Q(i,40)*Q(577,1000),w:Q(j,40)*Q(577,1000)})*(1-2*(Q(i,40)*Q(577,1000))**2)/(1-3*(Q(i,40)*Q(577,1000))**2)) for i in range(0,41) for j in range(-40,41)),'(claimed >= 28)')
f=(Q(1403,44)-Q(1779,264)*(Q(1,3)+2*v*Q(57736,100000)+3*v**2))*(1-2*v**2)-28*(1-3*v**2); ok('lower bound of B minus 28(1-3v^2)/(1-2v^2) positive on [0,1/sqrt3]',Q(57736,100000)**2>Q(1,3) and sp.Poly(f,v).count_roots(0,Q(57736,100000))==0 and f.subs(v,0)>0)
hp=sp.expand(sp.diff(ph,v,2)/2); ok('phi\'\'/2 = (1403-1779v^2+1305v^4-441v^6)/44',sp.expand(44*hp-(1403-1779*v**2+1305*v**4-441*v**6))==0)
# --- (6.1): sharp-ish values: norms by majorants h_j with nonnegative coefficients of (1+3r)^3 sum h_j r^j - p^2(1+r)
def poly(p): return sum(c*r**i for i,c in enumerate(p))
def maj(hj,num): return all(c>=0 for c in sp.Poly(sp.expand((1+3*r)**3*poly(hj)-num*(1+r)),r).all_coeffs())
P2=[Q(4439,100),Q(5826,10),Q(21915,10),Q(26371,10)]; ok('0<p2<=rounded',all(0<a<=b for a,b in zip(p2,P2)))
m1=[Q(272,10)*S[j] for j in range(5)]; m12=[5813,25390,150810,217500,257600]; m3=[12883,1299500,530400,0,0]; m4=[6622,0,0,Q(17645,10)*10**6,0]
ok('majorants',maj(m1,poly(p1)**2) and maj(m12,Q(2,5)*poly(p1)**2+Q(5,8)*poly(P2)**2) and maj(m3,poly(p3)**2) and maj(m4,poly(p4)**2))
s12,s3,s4=sup(m12),sup(m3),sup(m4); print('suprema over the moment cone: 0.4|p1|^2+0.625|p2|^2 <=',float(s12),'S; |p3|^2 <=',float(s3),'S; |p4|^2 <=',float(s4),'S'); ok('(6.1)',s12<=16 and s3<=185 and s4<=5900)
# --- Lemma 31(c)
ok('Lemma 31(c)',sup([0,421,Q(11286,5),3168,0])<=Q(1,10))
# --- (6.2)
def up(e):
    s=sp.sqrt(e); f=Q(sp.floor(s*10**8)+1,10**8); assert f*f>=e; return f
Z10=Q(23,21)/40; Z9=Q(8,105)*Z10; e1=up(Z10*q[0]); e2=up(Z9*q[0]*q[1]); e3=up(Q(23,19)*Q(8,105)*Q(23,21)/40**3); e4=Q(23,19)/1600
bound={(10,1,1):e1,(9,3,1):e2,(10,0,2):Z10,(9,2,2):Z9,(9,1,3):e3,(9,0,4):e4}       # |tau0|^k int z^n |eta|^j <= bound*M_0
def split(e,k0):                       # e = coefficient function (already divided); returns [coefficients of M_0,M_1,M_2] of the tau-free part and the bound of the rest
    M=[Q(0)]*5; rest=Q(0)
    for (n,j,k),c in sp.Poly(sp.expand(e),z,h,tau).terms():
        if k==0: assert j==2*(11-n); M[11-n]+=c
        else: rest+=abs(c)*bound[(n,j,k)]
    return M,rest
d2=sp.diff(psi[2],tau); d3=sp.diff(psi[3],tau); G2=sp.cancel(sp.expand(d2-d2.subs(tau,0))/tau); G3=sp.cancel(sp.expand(d3-d3.subs(tau,0))/tau); dd2=sp.diff(psi[2],tau,2)
res={}
for nm,e in (('G2',G2),("psi2''",dd2),('G3',G3)):
    M,rest=split(e,0); up1=sup([M[0]+rest]+M[1:]); dn=sup([-M[0]+rest]+[-c for c in M[1:]]); res[nm]=max(up1,dn); print(nm,'main',M[:3],'rest <= %.1f M_0'%float(rest),'=> |.| <= %.4f S'%float(res[nm]))
ok('(6.2)',res['G2']<=6 and res["psi2''"]<=10 and res['G3']<=44)
# --- Section 7 with the numbers of the text and with the values found here
T0=up(Q(272,10))/2; T1=up(Q(185))/2+3*T0; tot=8+L[3]*T1**2-L[4]*((up(Q(5900))+44*T0)*T1+5*T1**2); print('text: T0 %.4f T1 %.4f total %.4f, quotient %.4f'%tuple(float(c) for c in (T0,T1,tot,tot/14))); ok('total/14 < 0.94',tot/14<Q(94,100))
t0=up(sup(m1))/2; t1=up(s3)/2+res['G2']/2*t0; tt=s12/2+L[3]*t1**2-L[4]*((up(s4)+res['G3']*t0)*t1+res["psi2''"]/2*t1**2); print('own values: total %.4f, quotient %.4f'%(float(tt),float(tt/14)))
print('FAILS:',FAILS)
