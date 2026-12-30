# Curated by Paata Ivanisvili
# Third test of the ball record with the field triv, from the text only: CLOSING_PLAN 2.3, PROOF 8.2, 9.1-9.3 (entropy form).   usage: python3 own_ball.py file line
import sys, time
from own_check import *
def Mi(n,i):
    z=iv(1); m=n-1
    for l in range(i): z=z*Q(m+2*l,n+2*l)
    return z
def eps(n,k,Hf):
    need(isinstance(k,int) and k>=1,'moment order'); Mk=Mi(n,k); Vk=Mi(n,2*k)/(Mk*Mk)-1; s=sqrt(I(max(0,(Vk*Hf*2).a),(Vk*Hf*2).b)); return (s+iv(Hf)*Q(1,3)).hi,(s+(1/Mk-1)*Hf*Q(1,3)).hi
def axes(n,Hf,B,Lr,kB,kL):
    need(B>0 and 0<Lr<1,'range of B, L_r'); em,_=eps(n,kB,Hf); need(em<1 and (1-em)**2*Q(2*kB-1,n+2*kB-2)>B*B,'long axis'); _,ep=eps(n,kL,Hf); y=Q(2*kL+1,n+2*kL); need(y>B*B*Lr*Lr,'short axis')
    g=sqrt(y)*Lr+sqrt((1/B**2-Lr**2)*(1-y)); need(g.hi*(1+ep)<1,'short axis')
def ball(c):
    n=c['n']; m=n-1; L,H,u,v=map(q_,c['box']); il=1/(H*v); K=box(n,L,H,u,v); r,R=K['r'],K['R']; Hf=None
    if c.get('triv'): Hf=(m*ln((il**-n).__class__(1))).hi if False else ((ln(1/il)*Q(n,m)-ln(L))*m).hi; print('  triv: <f_o log f_o> <= %.3e'%float(Hf))
    for p in c['passes']:
        need(p['n']==n and p['box']==c['box'] and p.get('gm') and not p.get('vm') and 'iota' not in p,'pass'); rR=None
        if p.get('rR'):
            need(Hf is not None,'no bound'); B,Lr,kB,kL=q_(p['ax'][0]),q_(p['ax'][1]),p['ax'][2],p['ax'][3]; axes(n,Hf,B,Lr,kB,kL); R=min(R,1/(il*B)); r=max(r,Lr); r0,R0=q_(p['rR'][0]),q_(p['rR'][1]); need(max(r0,K['r'])<=r and min(R0,K['R'])>=R,'radii'); rR=(max(r0,K['r']),min(R0,K['R'])); print('  radii: rho in [%.4f,%.4f], used [%.4f,%.4f]'%(r,R,*rR))
        a,q,s=check(p,rR=rR); need(q>0,'q'); Hf=-a/(q*il); print('  certificate accepted (C1)-(C4), %d pieces: H_f <= %.3e'%(s,float(Hf)))
    B,Lr,kB,kL=q_(p['lx'][0]),q_(p['lx'][1]),p['lx'][2],p['lx'][3]; axes(n,Hf,B,Lr,kB,kL)
    Ho=up(pw(1/il,Q(n,m))*(1/B),10**6); F=Ho**m; V0=(Hf*(F-1)**2/(F*ln(F)-F+1)).hi; Dm=lambda z: 1/sum(z**i for i in range(1,m+1)); need(0<Lr<1<Ho,'0<L<1<H'); A0=Dm(Ho); J=((1/Lr-1)-(1-Lr**(m-1))/(m-1))/(1-Lr**m); l=(Dm(Lr)-A0)/J
    rs=rj(n,6); d2=9*m*V0/(2*(n+2)); T2=(4*(n+2)*rs[4])**2+Q(2*n,m)**2*d2; G=abs(rs[6])+(abs(rs[2])-abs(rs[6]))*d2; ra=(G+Ho**2*J*T2/(4*l))/A0; need(ra<1,'contraction'); print('  V0 <= %.3e, local ratio %.4f < 1: only the ball'%(float(V0),float(ra)))
c=lines(sys.argv[1])[int(sys.argv[2])]; t0=time.time()
try: ball(c); print('ACCEPTED, %.0f s'%(time.time()-t0))
except Bad as e: print('REFUSED:',e)
