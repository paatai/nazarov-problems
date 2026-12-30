# Curated by Paata Ivanisvili
# Third test of single certificates (n odd), written from the text only: PROOF_n14_n40.md 3.5, 3.7, 4, 5, 7.1-7.8, 8.1, 8.2, 9.2, 9.3; LEMMA_29_30.md; CLOSING_PLAN.md 2.2, 2.3.  All tests in exact rational/integer arithmetic.
# usage: python3 own_check.py file.jsonl[.xz] line [line ...]
import sys, json, lzma, time
from constants import *
from math import lcm
class Bad(Exception): pass
def need(c,m):
    if not c: raise Bad(m)
q_=lambda s: Q(str(s))
def psd(A,strict=False):
    """exact LDL^T"""
    A=[list(r) for r in A]; k=len(A)
    for i in range(k):
        p=A[i][i]
        if p<0 or (p==0 and (strict or any(A[i][j]!=0 for j in range(i+1,k)))): return False
        if p==0: continue
        for a in range(i+1,k):
            w=A[a][i]/p
            if w!=0:
                for b in range(i,k): A[a][b]-=w*A[i][b]
    return True
def rj(n,J):
    r={0:Q(1)}
    for j in range(0,J,2): r[j+2]=-Q(j+1,j+n-1)*r[j]
    return r
def zon(n,xi,J):
    p=[Q(1),xi]
    for j in range(1,J): p.append(((2*j+n-2)*xi*p[j]-j*p[j-1])/(j+n-2))
    return p
def ptail(n,xi,N):
    s=Q(0); mo=Q(1)
    for i in range(N+1): s+=comb(N,i)*xi**(2*(N-i))*(1-xi*xi)**i*mo; mo*=Q(1+2*i,n-1+2*i)
    return s
def lam(n,k,j):
    z=Q(1)
    for p in range(j//2): z*=Q(2*k-2*p,n+2*k+2*p) if p<k else 0
    return z
# quadratic forms in (1,d,t,Y,kap) with Laurent polynomials in x: {(a,b),a<=b: {e:c}}
class QF(dict):
    def add(s,o,w=1):
        for k,P_ in o.items():
            R=s.setdefault(k,{})
            for e,c in P_.items(): R[e]=R.get(e,0)+w*c
        return s
def mul(A,B):
    R=QF()
    for (a,b),P_ in A.items():
        for (c,d),S_ in B.items():
            v=sorted(z for z in (a,b,c,d) if z); need(len(v)<=2,'degree'); k=tuple([0]*(2-len(v))+v); T=R.setdefault(k,{})
            for e,x in P_.items():
                for f,y in S_.items(): T[e+f]=T.get(e+f,0)+x*y
    return R
def con(P_): return QF({(0,0):dict(P_)})
def var(i): return QF({(0,i):{0:Q(1)}})
def sm(*z):
    R=QF()
    for A,w in z: R.add(A,w)
    return R
rho=lambda k: con({-k:Q(1)})
ONE_=con({0:Q(1)}); XX=con({1:Q(1)})
def pointwise(E,x0,x1,n1,kY,deg,maxdep=6):
    """E>0 on [x0,x1] (all real d,t,Y,kap): congruence, x=(x0+x1 z)/(1+z), all coefficient matrices positive definite, exact; bisection"""
    var_=sorted({z for k in E for z in k}); sh={0:n1,1:0,2:0,3:kY,4:0}; N=len(var_); ent={}
    den=1
    for (a,b),P_ in E.items():
        c=[Q(0)]*(deg+1)
        for e,w in P_.items():
            if w!=0: need(0<=e+sh[a]+sh[b]<=deg,'exponent'); c[e+sh[a]+sh[b]]+=w*(2 if a==b else 1)
        ent[a,b]=c; den=lcm(den,*[z.denominator for z in c])
    ent={k:[int(z*den) for z in c] for k,c in ent.items()}; st=[(x0,x1,0)]; cnt=0
    while st:
        a,b,dp=st.pop(); D=lcm(a.denominator,b.denominator); p0,p1=int(a*D),int(b*D); B=[[1]]
        for k in range(1,deg+1): B.append([D*z for z in [1]+[comb(k,i)*D**(k-1) for i in range(1,k+1)]] if False else [comb(k,i)*D**k for i in range(k+1)])
        res={}
        for key,c in ent.items():
            R=[c[deg]]
            for e in range(deg-1,-1,-1):                                    # R <- R (p0+p1 z)+c_e D^(deg-e)(1+z)^(deg-e)
                T=[p0*z for z in R]+[0]
                for i,z in enumerate(R): T[i+1]+=p1*z
                if c[e]:
                    Bk=B[deg-e]
                    for i in range(len(T)): T[i]+=c[e]*Bk[i]
                R=T
            res[key]=R
        good=True
        for k in range(deg+1):
            Mx=[[0]*N for _ in range(N)]
            for (i,j),R in res.items(): u,v=var_.index(i),var_.index(j); Mx[u][v]=Mx[v][u]=R[k]
            order=[z for z in range(1,N)]+[0]; Mx=[[Mx[u][v] for v in order] for u in order]; pr=1      # fraction-free elimination: all leading minors > 0
            for i in range(N):
                if Mx[i][i]<=0: good=False; break
                for u in range(i+1,N):
                    for v in range(u,N): Mx[u][v]=Mx[v][u]=(Mx[u][v]*Mx[i][i]-Mx[u][i]*Mx[i][v])//pr
                pr=Mx[i][i]
            if not good: break
        if good: cnt+=1; continue
        need(dp<maxdep,'pointwise on [%.5f,%.5f]'%(a,b)); m=(a+b)/2; st+=[(a,m,dp+1),(m,b,dp+1)]
    return cnt
LET='abcdhijlmnopq'
SUB=1                                                          # every segment is divided into SUB parts, with own majorants on each part
def check(c,rR=None,only=None,tweak=None):
    """(a,q): a+q*functional<=0 on the box (functional: <(y-iota)^2> for vm, <f log f-f+1> for gm)"""
    n=c['n']; m=n-1; L,H,u,v=map(q_,c['box']); ce=q_(c.get('ce',8)); need(ce in (8,Q(5568,1000)),'ce'); K=box(n,L,H,u,v,[q_(z) for z in c['iota']] if 'iota' in c else None,ce)
    if tweak: tweak(K)
    r,R,il,ih,ln_=K['r'],K['R'],K['il'],K['ih'],K['lam']
    if rR: r,R=rR
    p={k:([q_(z) for z in w] if isinstance(w,list) else q_(w)) for k,w in c['p'].items()}; i0,a,q=q_(c['i0']),q_(c['a']),q_(c['q']); kn=[q_(z) for z in c['kn']]; N=len(kn)-1; vm,gm=bool(c.get('vm')),bool(c.get('gm')); v2=v*v; hg=v2/L
    need(kn[0]*R<=1 and kn[-1]*r>=1 and all(x<y for x,y in zip(kn,kn[1:])),'grid')
    need(all(p[k]>=0 for k in ('tau','taug','tauD','W1','W2','W3','W4','bb')) and all(z>=0 for k in ('eta','H','la','ga','be','y1','N') for z in p[k]) and len(p['eta'])==len(p['H'])==N and len(p['la'])==len(p['ga'])==len(p['be'])==2*N and len(p['y1'])==len(p['psi'])==len(p['N'])==N+1,'signs')
    need(psd([[p['p11'],p['p12']],[p['p12'],p['p22']]]) and all(p[k]==0 for k in ('Bff','Bfg','Bgg','BfD','BgD','BDD')) and not c.get('Bk'),'p block / old kernels')
    for i in range(N):                                                      # (G) of 3.5 at the four vertices
        h=kn[i+1]-kn[i]; A=p['bb']+(p['y1'][i+1]-p['y1'][i])/h+p['H'][i]; ci=p['eta'][i]+p['bb']-(p['psi'][i+1]-p['psi'][i])/h; dN=(p['N'][i+1]-p['N'][i])/h; need(A>=0 and all(4*A*p['N'][k]>=(ci-dN*d)**2 for k in (i,i+1) for d in (1/R-i0,kn[k]-i0)),'(G) segment %d'%i)
    XF=c.get('xf',[]); Mx=len(XF); XM=[{k:q_(w) for k,w in z.items()} for z in c.get('xm',[])]; d3=3+Mx; BE={int(k):[[q_(z) for z in rw] for rw in w] for k,w in c.get('BE',{}).items()}; KA={k:q_(w) for k,w in c['kap'].items()}
    need(all(len(w)==d3 and w==[list(z) for z in zip(*w)] and psd(w) and k>=2 for k,w in BE.items()) and 'phi' not in c and 'mu' not in c and all(k in ('ee','e1','eX','eG','eD','ed','et','eY','ek') or k[0]=='x' for z in XM for k in z),'BE')
    pe=q_(c.get('pe',0)); vV,vG,vY,vD=(q_(c.get(k,0)) for k in ('vV','vG','vY','vD')); need(min(pe,vV,vG,vY,vD)>=0,'sign'); ks=[q_(z) for z in c['ks']] if 'ks' in c else [Q(0)]*(2*N); need(len(ks)==2*N and min(ks)>=0,'ks'); need(not any(k in c for k in ('l-','l+','g-','g+')) and not c.get('zl') and not c.get('pb'),'fields not implemented here')
    AP=apriori(n,L,v,il,ih); V1=q_(c['V1']) if 'V1' in c else None
    if V1 is not None: need(AP[0]<=V1,'V1: own bound %s'%float(AP[0]))
    need(vV==0 or V1 is not None,'vV')
    # families (coefficients in f,g,D,E..; constant)
    z0=[Q(0)]*Mx
    def fam(nm):
        T={'f':(1,0,0),'g':(0,1,0),'D':(0,0,1),'gr':(-r**3,1,0),'fR':(1,-1/R**3,0),'Dr':(0,-r*r/v2,1),'gR':(0,1,-v2/R**2)}
        if nm in T: return [Q(z) for z in T[nm]]+z0,Q(0)
        if nm[0]=='T': h=q_(nm[1:]); need(h>0,'T'); return [-Q(n+2,m)*h**3,Q(1),Q(0)]+z0,Q(3,m)*h**(n+2)
        i=int(nm[1:]); e=list(z0); e[i]=Q(1)
        if nm[0]=='e': return [Q(0)]*3+e,Q(0)
        need(nm[0]=='r' and XF[i][0]=='s','family'); return [Q(1),Q(0),Q(0)]+[-z for z in e],Q(0)
    lat=[(fam(x),fam(y),q_(xi),q_(w)) for x,y,xi,w in c['lat']]; wu=[(fam(x),q_(w)) for x,w in c['wu']]; need(all(w>=0 and 0<xi<1 for *_,xi,w in lat) and all(w>=0 and W[0][2]==0 for W,w in wu),'lat/wu')
    # ---- (C2)
    def S(j,rr,tt,Pj):
        A=[[Q(0)]*d3 for _ in range(d3)]
        def ad(x,y,w): A[x][y]+=w; A[y][x]+=w if x!=y else 0
        ad(0,0,p['a1']+p['a2']*rr+(p['a3']-p['tau'])*tt-p['a4']*rr**2+p['a5']*rr*tt-p['a6']*tt**2); ad(0,1,p['U0']+p['Ud']*rr+(p['Ut']-p['taug']/2)*tt); ad(0,2,p['DX']+p['Dd']*rr+(p['Dt']-p['tauD']/2)*tt); ad(1,1,p['Bg']); ad(1,2,p['Dg']); ad(2,2,p['DD'])
        if j==2: ad(0,0,-p['G']+2*(p['P']+p['Qd']*rr+p['Qt']*tt)-4*ln_*v**4/L*p['p22']+vY); ad(0,2,p['DY'])
        if j==4: ad(2,2,vD)
        for i,z in enumerate(XM):
            ad(3+i,3+i,z['ee']); ad(0,3+i,z['eX']+z['ed']*rr+z['et']*tt+(z['eY'] if j==2 else 0)); ad(1,3+i,z['eG']); ad(2,3+i,z['eD'])
            for b in range(i): ad(3+b,3+i,z.get('x%d'%b,Q(0)))
        if j is not None:
            ad(0,0,vV*rr**2-vG*tt*rr)
            for k,B in BE.items():
                l=lam(n,k,j)
                if l:
                    for x in range(d3):
                        for y in range(d3): A[x][y]+=l*B[x][y]
            l=lam(n,2,j)
            for (W,_),w in wu:
                for x in range(d3):
                    if W[x]*l: A[x][2]+=l*w*W[x]/2; A[2][x]+=l*w*W[x]/2
            for (W1,_),(W2,_),xi,w in lat:
                z=w*Pj(xi)/2
                for x in range(d3):
                    for y in range(d3): A[x][y]-=z*(W1[x]*W2[y]+W1[y]*W2[x])
        return A
    if only is None or 'C2' in only:
        J0=60
        for J0 in (60,100,160):
            rs=rj(n,J0+2); ts={j:-j*(j+n-2)*rs[j] for j in rs}; Pt={xi:zon(n,xi,J0+2) for *_,xi,w in lat}; rb,tb=abs(rs[J0+2]),abs(ts[J0+2]); A=S(None,Q(0),Q(0),None)
            if not (vm or gm): A[0][0]-=q
            D=[[Q(0)]*d3 for _ in range(d3)]; ab=abs
            D[0][0]+=ab(p['a2'])*rb+ab(p['a3']-p['tau'])*tb+ab(p['a4'])*rb**2+ab(p['a5'])*rb*tb+ab(p['a6'])*tb**2+(q*rb**2 if vm else 0); D[0][1]+=ab(p['Ud'])*rb+ab(p['Ut']-p['taug']/2)*tb; D[0][2]+=ab(p['Dd'])*rb+ab(p['Dt']-p['tauD']/2)*tb
            for i,z in enumerate(XM): D[0][3+i]+=ab(z['ed'])*rb+ab(z['et'])*tb
            for (W1,_),(W2,_),xi,w in lat:
                b=ptail(n,xi,(J0+2)//2)
                for x in range(d3):
                    for y in range(x,d3): D[x][y]+=w*b*ab(W1[x]*W2[y]+W1[y]*W2[x])/2
            for x in range(d3): A[x][x]-=D[x][x]+sum(D[min(x,y)][max(x,y)] for y in range(d3) if y!=x)
            if psd(A): break
        else: raise Bad('tail')
        for j in range(2,J0+1,2):
            A=S(j,rs[j],ts[j],lambda xi: Pt[xi][j]); A[0][0]-=0 if gm else q*rs[j]**2 if vm else q
            if j==2: A=[[A[x][y] for y in range(d3) if y!=1] for x in range(d3) if x!=1]
            need(psd(A),'(C2) j=%d'%j)
    # ---- (C3): forms in (1,kap,g,D,E..)
    kmax=max([2]+list(BE)+[z[1] for z in XF if z[0]=='D']); F=lambda k,x: Fk(n,k,H,v,x,kmax); d4=4+Mx; un=lambda i: [Q(int(i==j)) for j in range(d4)]; e1,ek,eg,eD=map(un,range(4)); eE=[un(4+i) for i in range(Mx)]; ei=[i0*x+y for x,y in zip(e1,ek)]; Om=[[Q(0)]*d4 for _ in range(d4)]
    def ad(w,X,Y):
        if w:
            for x in range(d4):
                for y in range(d4): Om[x][y]+=w*(X[x]*Y[y]+X[y]*Y[x])/2
    if only is None or 'C3' in only:
        ad(p['k0']-a-(vV*V1 if vV else 0)-vG*AP[1]-vY*AP[2]-(vD*QD(n,L,v) if vD else 0),e1,e1); ad(p['h1']+p['k']+KA['k1'],e1,ek); ad(p['a1']+p['a2']-p['a4']+KA['kk']+2*KA['kX']+2*KA['kd'],ek,ek); ad(2*(p['U0']+p['Ud']+KA['kG']),eg,ek); ad(p['Bg'],eg,eg); ad(p['bg'],e1,eg); ad(2*(p['DX']+p['Dd']+KA['kD']),eD,ek); ad(p['DD'],eD,eD); ad(2*p['Dg'],eD,eg); ad(p['bD'],e1,eD)
        mv=[ei,eg,eD]+eE; cm=lambda W: [sum(W[0][i]*mv[i][x] for i in range(d3))+W[1]*e1[x] for x in range(d4)]
        for B in BE.values():
            for x in range(d3):
                for y in range(d3): ad(B[x][y],mv[x],mv[y])
        for i,z in enumerate(XM):
            ad(z['ee'],eE[i],eE[i]); ad(z['e1'],e1,eE[i]); ad(2*(z['eX']+z['ed']+z['ek']),ek,eE[i]); ad(2*z['eG'],eg,eE[i]); ad(2*z['eD'],eD,eE[i])
            for b in range(i): ad(2*z.get('x%d'%b,Q(0)),eE[b],eE[i])
        for W,w in wu: ad(w,cm(W),eD)
        for W1,W2,xi,w in lat: ad(-w,cm(W1),cm(W2))
        cb=lambda t,X: [t*x+y for x,y in zip(e1,X)]; ng=lambda X: [-x for x in X]
        lin={'1':e1,'k-':cb(i0-il,ek),'k+':cb(ih-i0,ng(ek)),'g-':cb(-K['lg'],eg),'g+':cb(K['hg'],ng(eg)),'D-':cb(-K['Dlo'],eD),'D+':cb(K['Dhi'],ng(eD))}
        Om0=[list(z) for z in Om]
        for fac in (Q(1),Q(101,100),Q(102,100),Q(103,100),Q(104,100),Q(105,100),Q(107,100),Q(110,100)):      # any number above max U_k may serve as upper end of <D_k>
            for i,z in enumerate(XF):
                lin[LET[i]+'-'],lin[LET[i]+'+']=(eE[i],[x-y for x,y in zip(ei,eE[i])]) if z[0]=='s' else (cb(-u**(2*z[1])/(H*v**(2*z[1]-2)),eE[i]),cb(hg*F(z[1],kn[-1])*fac,ng(eE[i])))
            Om=[list(z) for z in Om0]
            for x,y,w in c['sg']: w=q_(w); need(w>=0,'sg'); ad(-w,lin[x],lin[y])
            if psd(Om): break
        else: raise Bad('(C3)')
    # ---- (C4)
    cnt=0
    if only is None or 'C4' in only:
        d,t,Y,ka=var(1),var(2),var(3),var(4); y=sm((d,1),(ONE_,i0)); X=sm((rho(m),1),(ONE_,-i0)); f,g,qn,r4=rho(m),rho(n+2),rho(n),rho(n+4); D=sm((r4,1/v2)); xy=sm((XX,1),(y,-1)); Lm=lambda cc: ln_*(n+cc)/(n+2); s4=sm((g,u*u+v2),(qn,-u*u*v2)); k1,k2_=il-i0,ih-i0
        Q0=QF(); ap=lambda w,*z: Q0.add(mul(z[0],z[1]) if len(z)==2 else z[0],w)
        ap(p['k0'],ONE_); ap(p['h1'],X); ap(p['k'],d); ap(p['l'],t); ap(p['a1'],X,X); ap(p['a2'],X,d); ap(p['a3'],X,t); ap(-p['a4'],d,d); ap(p['a5'],d,t); ap(-p['a6'],t,t); ap(-p['G'],Y,Y)
        ap(2*p['P0'],Y); ap(2*p['J'],Y,g); ap(2*p['P'],Y,X); ap(2*p['Qd'],Y,d); ap(2*p['Qt'],Y,t); ap(2*p['DY'],Y,D); ap(2*p['U0'],g,X); ap(2*p['Ud'],g,d); ap(2*p['Ut'],g,t); ap(p['Bg'],g,g); ap(p['bg'],g); ap(2*p['DX'],D,X); ap(2*p['Dd'],D,d); ap(2*p['Dt'],D,t); ap(p['DD'],D,D); ap(2*p['Dg'],D,g); ap(p['bD'],D)
        ap(p['W1'],sm((qn,1),(ONE_,-1/H))); ap(p['W2'],sm((ONE_,1/L),(qn,-1))); ap(p['W3'],sm((g,1),(qn,-u*u))); ap(p['W4'],sm((qn,v2),(g,-1)))
        ap(p['p11'],sm((s4,Lm(8)),(r4,-1))); ap(-2*p['p12'],r4,Y); ap(-p['p22'],mul(r4,Y),Y); ap(pe,sm((s4,Lm(ce)),(r4,-1)))
        ap(KA['k1'],ka); ap(KA['kk'],ka,ka)
        for nm,z in (('kX',X),('kG',g),('kD',D),('kd',d),('kt',t),('kY',Y)): ap(2*KA[nm],ka,z)
        tr=[(q_(y0) if '/' not in y0 else Q(y0),q_(w)) for y0,w in c.get('tr',[])]; t2=[(int(k),q_(ys),q_(w)) for k,ys,w in c.get('t2',[])]; cp=[(int(k),q_(b),q_(w)) for k,b,w in c.get('cap',[])]; need(all(w>=0 and y0>0 for y0,w in tr) and all(w>=0 and 1<=k<=N-1 and ys>kn[k] for k,ys,w in t2) and all(w>=0 and 1<=k<=N for k,b,w in cp),'signs tr/t2/cap'); be=K.get('beta') or beta(n,u,H); TR=[]
        for y0,w in tr: kT=max(Q(3),2*R*y0+(R*y0)**2); z=sm((y,1/y0),(ONE_,-1)); Q0.add(sm((ONE_,2-2*be*y0),(z,-2),(mul(z,z),kT)),w); TR.append((y0,w,kT))
        for k,ys,w in t2: z=sm((y,1),(ONE_,-ys)); Q0.add(sm((qn,1-2*be*kn[k]),(mul(z,z),k2(kn[k],1/R,ys)/L)),w)
        CP=[(k,w,kcap(n,1/kn[k],il,ih,V1,b)) for k,b,w in cp]; z=sm((y,1),(ONE_,-i0))
        for k,w,kc in CP: Q0.add(mul(z,z),w)
        ks2=max(z[1] for z in XF if z[0]=='D') if any(z[0]=='D' for z in XF) else 2; n1=n+2*ks2; deg=2*n1+3; kY=(n+5)//2; hU={}
        for i,sp in ((i,j) for i in range(N) for j in range(SUB)):
            X0,X1=kn[i],kn[i+1]; h=X1-X0; ln2=lambda A,B: con({0:(A*X1-B*X0)/h,1:(B-A)/h}); E=QF(); x0,x1=X0+h*sp/SUB,X0+h*(sp+1)/SUB
            y1=ln2(p['y1'][i],p['y1'][i+1]); E.add(mul(y,xy),p['eta'][i]); E.add(mul(ln2(p['psi'][i],p['psi'][i+1]),t)); E.add(mul(mul(ln2(p['N'][i],p['N'][i+1]),d),t)); E.add(sm((ONE_,1/r**2),(mul(XX,XX),-1)),-p['H'][i]); E.add(mul(XX,sm((y1,1),(xy,p['bb']))),-m)
            la,ga,bb_,kk=(ln2(w[2*i],w[2*i+1]) for w in (p['la'],p['ga'],p['be'],ks)); E.add(mul(la,xy),-1); E.add(mul(mul(ga,xy),sm((y,1),(ONE_,-1/R))),-1); E.add(mul(bb_,sm((mul(con({0:Q(n-3),2:2*R*R}),y),1),(t,-1))),-1); E.add(mul(kk,mul(sm((ka,1),(ONE_,-k1)),sm((ONE_,k2_),(ka,-1)))),-1)
            E.add(Q0,-1)
            for y0,w,kT in TR:                                                # -L rho^n L_*(x_i/y0)
                w1=x0/y0; al=min(w1-1,1/kT) if w1>1 else None
                if al is not None: E.add(qn,w*L*max(Q(0),1-1/(w1*w1*(1-2*al+kT*al*al))))
            for k,ys,w in t2: E.add(qn if i<k else sm((g,kn[k]**2)),-w)        # min(rho^2/t^2,1), t=1/kn_k
            for k,w,kc in CP:
                if i<k: E.add(ONE_,w*kc)
            th=[]
            for z in XF:
                if z[0]=='D': th.append(sm((rho(n+2*z[1]),1/v2**(z[1]-1)))); continue
                A,B=z[1],z[2]; th.append(f if i<A else QF() if i>=B else mul(con({0:kn[B]/(kn[B]-kn[A]),1:-1/(kn[B]-kn[A])}),f))
            V=[f,g,D]+th; U={}
            for k in set(BE)|{2}: c0,c1=Flin(n,k,H,v,x0,x1,kmax) if c.get('ul') else (F(k,x1),Q(0)); U[k]=con({0:hg*c0,1:hg*c1})
            for k,B in BE.items():
                Z=QF()
                for x in range(d3):
                    for yy in range(x,d3):
                        if B[x][yy]!=0: Z.add(mul(V[x],V[yy]),B[x][yy]*(1 if x==yy else 2))
                E.add(mul(mul(U[k],con({n+2*k:v2**(k-1)})),Z),-1)
            for (W,cst),w in wu: E.add(mul(U[2],sm(*[(V[x],W[x]) for x in range(d3)],(ONE_,cst))),-w)
            for a_,z in enumerate(XM):
                Z=sm((V[3+a_],z['e1']/2),(mul(V[3+a_],V[3+a_]),z['ee']/2))
                for nm,G in (('eX',X),('eG',g),('eD',D),('ed',d),('et',t),('eY',Y),('ek',ka)): Z.add(mul(V[3+a_],G),z[nm])
                for b in range(a_): Z.add(mul(V[3+a_],V[3+b]),z.get('x%d'%b,Q(0)))
                E.add(Z,-2)
            if gm:                                                             # 8.2: E-q G
                if x0**m*2>=1: Z=sm((f,1),(ONE_,-1)); E.add(mul(Z,Z),-q)
                else: need(x1<=1,'G-mode knot'); Z=sm((ONE_,1),(XX,-1)); E.add(mul(qn,mul(Z,Z)),-q*m*m/2)
            cnt+=pointwise(E,x0,x1,n1,kY,deg)
    return a,q,cnt
def lines(f): return [json.loads(z) for z in (lzma.open(f,'rt') if f.endswith('.xz') else open(f))]
if __name__=='__main__':
    Ls=lines(sys.argv[1])
    for k in map(int,sys.argv[2:]):
        c=Ls[k]; t0=time.time()
        try: a,q,s=check(c); print('line',k,'box',c['box'],'t2',len(c.get('t2',[])),'tr',len(c.get('tr',[])),'ACCEPTED a=%s q=%.4g, %d pieces, %.0f s'%(a,q,s,time.time()-t0),flush=True)
        except Bad as e: print('line',k,'box',c['box'],'REFUSED:',e,'%.0f s'%(time.time()-t0),flush=True)
