# Curated by Paata Ivanisvili
# Prop 6.5: every printed constant with ball arithmetic, and a direct floating-point test of the two final claims with the true u_Sigma.
from flint import arb,ctx
import numpy as np
from truth import Two,U,a,Hstar
ctx.prec=100
A=lambda s:arb(s); pi=arb.pi()
def ok(name,c,val=None): print('OK  ' if c else 'BAD ',name,'' if val is None else val.str(8))
def Lam(t): return 2*(2*arb(t)+1).sqrt().asinh()
L=Lam(1000); ok('Lambda(1000)<9',L<9,L); ok('Lambda(1000)>3/2',L>1.5)
ok('1.3/Lambda(1000)>0.09, so c=0.09',A('1.3')/L>A('0.09'),A('1.3')/L)
ok('arcosh 2>=1.3',arb(2).acosh()>A('1.3'),arb(2).acosh())
v=1000*(A('0.09')**3).sqrt(); print('     1000*0.09^1.5 =',v.str(15),'(must be 27)')
v=1000*((A('1.3')/L)**3).sqrt(); ok('second branch tau(1.3/Lambda)^1.5 at 1000 >27',v>27,v)
v=(arb(3)/16)/((arb(15)/16).sqrt()+(arb(3)/4).sqrt()); ok('3/16/(sqrt(15/16)+sqrt(3/4))>=0.1',v>A('0.1'),v)
D=A('0.009'); v=2*(1+D).sqrt()/(1+2*D); ok('a(D)/sqrt D at 0.009 >=1.97',v>A('1.97'),v)
v=arb(10).sqrt()/(2*A('1.97')); ok('sqrt10/(2*1.97)<=0.81',v<A('0.81'),v)
ok('0.2002+0.03<=0.24',A('0.2002')+A('0.03')<A('0.24')); ok('sqrt(1.001)<=1.001',A('1.001').sqrt()<A('1.001'))
v=((arb(1)/2000)*(1+arb(1)/4000)).sqrt(); ok('sqrt(k/2+k^2/4)<=0.0224 sqrt q',v<A('0.0224'),v)
v=A('0.0224')**2/2; ok('max(0.0224 sqrt q-q/2)<=0.0003',v<A('0.0003'),v)
v=((arb(1)/4-A('0.0003'))/(arb(1)/4+A('0.0003'))).sqrt(); ok('y>=0.998',v>A('0.998'),v)
v=2/pi*(A('0.998')*arb(1/2).sqrt()).atan()/arb(1/2).sqrt(); ok('(2/pi)atan(0.998 sqrt q)>=0.55 sqrt q at q=1/2',v>A('0.55'),v)
v=A('0.26')*A('0.55')*A('0.7'); ok('0.26*0.55*0.7>=0.1',v>A('0.1'),v)
v=27/A('0.3'); ok('tau c>=27/sqrt(0.09)=90>=5',v>5,v); ok('1/(2 tau)<=0.76c',arb(1)/(2*90)<A('0.76'))
v=(arb(1)/10).sqrt().atan()/(arb(1)/10).sqrt(); ok('atan(sqrt q)>=0.968 sqrt q at q=1/10',v>A('0.968'),v)
v=pi/2/A('0.968'); ok('pi/2/0.968<=1.63',v<A('1.63'),v); v=A('1.63')*(arb(1)/10).sqrt(); ok('1.63 sqrt(.1)<=0.52',v<A('0.52'),v)
# direct test: hat u, l, b with the true u_Sigma
print('\n q, tau : max b on Sigma_1 -1/2 , l(k/2)-1/2 , min over x of (U-l)/(c U_*)-(1_{x<=R/4}-0.24), step2 min (U-hatu)/(cU_*)-1 on [k/2,R/4], max U/U_*')
worst=[-9,-9,9,9,0]
for t in (1000.,1500.,3000.,1e4,1e5,1e6):
    for q in (1e-6,1e-4,1e-3,1e-2,.05,.1,.2,.3,.4,.45,.49,.4999,.5):
        k=q/t; T=Two(q,k); R=T.R; Us=np.sqrt(q*(1-q+k)); Lm=2*np.arcsinh(np.sqrt(2*t+1)); c=min(.09,1.3/Lm); D=c/10; e0=k/(2*a(D))
        x=T.x2; hu=np.maximum.accumulate(T.u2)      # theta increasing -> x decreasing from R: running max = max over [x,R]
        l=(1+2*D)*hu+e0; Ux=U(q,k,x); n=hu[-1]; lk=(1+2*D)*n+e0
        s3=((Ux-l)/(c*Us)-((x<=R/4)*1.-.24)).min(); s2=((Ux-hu)[x<=R/4]/(c*Us)).min()-1
        # b on Sigma_1: b=u_{Sigma_1}+int l d omega, substitution s=distance from Sigma_1 = r sin^2(phi/2)... use s=v^2
        L1=1-q; xi=np.concatenate([-k/2-L1*(np.sin(np.linspace(0.001,np.pi/2-.001,400)))**2, [q-.5-(q+k)/2, q-.5]])
        xi=xi[(xi<-k/2)&(xi>-k/2-L1)]; de=-k/2-xi
        vv=np.concatenate([[0],np.geomspace(1e-9,1,20001)])*np.sqrt(q+k); vm=(vv[1:]+vv[:-1])/2; dv=np.diff(vv); ss=vm**2; X=ss-k/2
        lx=np.where(X<=k/2,lk,(1+2*D)*np.interp(X,x[::-1],hu[::-1])+e0)
        dens=2/np.pi*np.sqrt(de*(L1-de))[:,None]/((ss[None,:]+de[:,None])*np.sqrt(ss[None,:]+L1))
        b=np.sqrt(np.maximum(de*(L1-de),0))+(dens*(lx*dv)[None,:]).sum(1)
        om=(dens*dv[None,:]).sum(1); ex=2/np.pi*np.arctan(np.sqrt((q+k)/(1+k))*np.sqrt((L1-de)/de)); err=abs(om-ex)[de>1e-3*L1].max()
        r=(b.max()-.5,lk-.5,s3,s2,Ux.max()/Us); worst=[max(worst[0],r[0]),max(worst[1],r[1]),min(worst[2],s3),min(worst[3],s2),max(worst[4],r[4])]
        if q in (1e-4,.1,.4,.5) : print('%.4g %.4g : %.3e %.3e %.3f %.3f %.6f | quad err %.1e'%(q,t,*r,err))
print('worst:',worst)
