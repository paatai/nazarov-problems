// Curated by Paata Ivanisvili
// Second program for Statement (C) of HIGHER_1.md (Section 3): an independent check of the list of boxes that cert_N121_d3_sb_iv_log.cpp writes with its fifth argument.
// It uses only the numbers of the boxes and of the parameters, and it checks: (1) the start boxes cover the set D of Section 2.7; (2) the boxes that are not divided further tile every start box;
// (3) every box that was left out contradicts (2.9) or (2.17); (4) for every other box the hypotheses (H1)-(H4) hold and the four numbers H(zeta,mu) of (2.15) are > 0.
// Own arithmetic (rounding mode "upward", the negative lower ends are stored; functions of the C library with a relative margin 1e-15), own table for E+(q) = sup{e(b)+qb: b >= -.2279} with 60001 nodes,
// own cells (36 x 8, if necessary 96 x 16), own bound for the loss term.  It was written by a reader of the text, not by the author of the first program.
// Compile:  g++ -O2 -frounding-math -ffp-contract=off check_N121_d3_sb_boxes.cpp -o check_sb
// Run:      ./cert_sb_iv_log 1 1e-6 1.6 - boxes ; ./check_sb boxes_starts.bin boxes_leaves.bin        (about 3 minutes, up to 2 GB of memory; the log has 0.8 GB)
// Expected last line:  "STATEMENT (C) CONFIRMED".
#include <cfenv>
#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <algorithm>
#include <vector>
#include <set>
#include <map>
using namespace std; typedef double D;
struct I{D n,h;I(D x=0):n(-x),h(x){}I(D l,D u,int):n(-l),h(u){}D lo()const{return -n;}};
static inline I operator+(I a,I b){I r;r.n=a.n+b.n;r.h=a.h+b.h;return r;} static inline I operator-(I a){I r;r.n=a.h;r.h=a.n;return r;} static inline I operator-(I a,I b){return a+(-b);}
static inline I operator*(I a,I b){I r;D al=-a.n,bl=-b.n;r.h=max(max(al*bl,al*b.h),max(a.h*bl,a.h*b.h));r.n=max(max(a.n*bl,a.n*b.h),max((-a.h)*bl,(-a.h)*b.h));return r;}
static inline I inv(I a){if(!(a.lo()>0)){printf("inv\n");exit(1);}I r;r.h=1/a.lo();r.n=(-1.)/a.h;return r;}                       // a>0, rounding upward: r.n=-(1/a.h) rounded up
static inline I operator/(I a,I b){return a*inv(b);}
static inline I Sqrt(I a){D l=max(a.lo(),0.),h=max(a.h,0.);D s=sqrt(l);s=nextafter(nextafter(s,0),0);return I(l>0?s:0,sqrt(h),0);}
static inline I near(D v,D rel){return I(-((-v)+fabs(v)*rel+1e-300),v+fabs(v)*rel+1e-300,0);}
static D call(D(*f)(D),D x){fesetround(FE_TONEAREST);D r=f(x);fesetround(FE_UPWARD);return r;}
static I At(I x){I a=near(call(atan,x.lo()),1e-15),b=near(call(atan,x.h),1e-15);return I(a.lo(),b.h,0);} static I Lg(I x){I a=near(call(log,x.lo()),1e-15),b=near(call(log,x.h),1e-15);return I(a.lo(),b.h,0);}
static const I PI(3.141592653589793,3.1415926535897936,0); static I THIRD,PI6,PI12,E0;
static I e(I b){return b*(I(.5)*inv(Sqrt(I(1)+b*b))-PI12-At(b)*(I(1)/I(6)));} static I e1(I b){I r=I(1)+b*b;return I(.5)*inv(r*Sqrt(r))-PI12-(At(b)+b*inv(r))*(I(1)/I(6));}
static D fe1(D b){return .5/pow(1+b*b,1.5)-M_PI/12-(atan(b)+b/(1+b*b))/6;}
// ---- table: node q_i, up_i >= E+(q_i)+1e-14 (the last summand covers the points between b* = -.22792.. and -.2279, see Lemma 6(c) of the text), be_i a point where E+ is nearly attained
static const int NQ=60000; static const D QA=-3,B0=-.2279; static D HQ,up[NQ+1],be[NQ+1],eb[NQ+1]; static inline D node(int i){return QA+HQ*i;}
static void table(){fesetround(FE_TONEAREST);HQ=(M_PI/6-1e-13-QA)/NQ;fesetround(FE_UPWARD); if(!(e1(I(B0)).lo()>0))exit(2);
  for(int i=0;i<=NQ;i++){D q=node(i);if(i==NQ&&!(q<=PI6.lo())){printf("table end\n");exit(2);} if((e1(I(B0))+I(q)).h<=0){be[i]=B0;up[i]=(e(I(B0))+I(q)*I(B0)).h+1e-14;eb[i]=e(I(B0)).lo();continue;}
    fesetround(FE_TONEAREST);D a=B0,b=1;while(fe1(b)+q>0&&b<1e6)b*=2;for(int k=0;k<100;k++){D c=(a+b)/2;if(fe1(c)+q>0)a=c;else b=c;}D x=(a+b)/2,dl=1e-9*(1+fabs(x))*(1+fabs(x)*x*x*x);D l=max(B0,x-dl),r=x+dl;fesetround(FE_UPWARD);
    I d=e1(I(x))+I(q); D cap=(I(2)/I(3)).h;  // E+ <= 2/3 for q<=pi/6
    bool ok=((e1(I(l))+I(q)).lo()>=0||l==B0)&&(e1(I(r))+I(q)).h<=0; D v=(e(I(x))+I(q)*I(x)).h+max(d.h,d.n)*max(r-x,x-l); up[i]=min(cap,ok?v:cap)+1e-14; be[i]=x;eb[i]=e(I(x)).lo(); if(!ok&&i<NQ-40){printf("table node %d\n",i);exit(2);}}
  for(int i=0;i<NQ;i++)if(!(node(i)<node(i+1))||be[i]<B0)exit(2);}
static inline D U1(D q){if(!(q>=node(0)&&q<=node(NQ)))return 1e9;int i=min(NQ-1,(int)((q-QA)/HQ));while(i>0&&node(i)>q)i--;while(i<NQ-1&&node(i+1)<q)i++;I t=(I(q)-I(node(i)))/(I(node(i+1))-I(node(i)));return (I(up[i])*(I(1)-t)+I(up[i+1])*t).h;}
static inline D U(I q){return max(U1(q.lo()),U1(q.h));}
static inline D Lw(I q){if(!(q.lo()>node(0)&&q.h<node(NQ)))return -1e9;int i=min(NQ-1,(int)((q.lo()-QA)/HQ));return (I(eb[i])+q*I(be[i])).lo();}                                                 // <= E+(q)
// ---- cells
static int NY=24,NW=8; static vector<I> cl,ch; static vector<D> wh;
static void omegas(){cl.assign(NW,I());ch.assign(NW,I());wh.assign(NW,0);auto cs=[&](int j){D x;fesetround(FE_TONEAREST);x=cos(M_PI*j/NW);fesetround(FE_UPWARD);return I(max(-1.,x-2e-15),min(1.,x+2e-15),0);};auto sn=[&](int j){D x;fesetround(FE_TONEAREST);x=sin(M_PI*j/NW);fesetround(FE_UPWARD);return I(x-2e-15,x+2e-15,0);};
  for(int j=0;j<NW;j++){ch[j]=cs(j);cl[j]=cs(j+1);wh[j]=min(1.,(((sn(j+1)-sn(j))/(PI/I(NW))-cl[j])/(ch[j]-cl[j])).h);}}
static D cell(I q1,I q2,I xi,int j,D s,I es){ // q1>=q2 values of the convex non-increasing q at the ends; s = largest s(y,omega) in the cell
  I ql=q2+xi*cl[j]; bool inc=ql.lo()>=E0.n+0.&&ql.lo()>=-(E0.lo()); bool big=s>.2279; if(inc&&big&&(es-ql*I(s)).h>Lw(ql))inc=false;
  if(inc){D A=U(q1+xi*cl[j])+U(ql),B=U(q1+xi*ch[j])+U(q2+xi*ch[j]);return .5*(A+wh[j]*max(0.,B-A));}
  I qh=q1+xi*ch[j];D r=max(U(ql),U(qh));if(big)r=max(r,max((es-ql*I(s)).h,(es-qh*I(s)).h)+1e-14);return r;}
static D Hmin(const D*b,const D*p){ // b = m1 m2 a1 a2 T1 T2 z1 z2 ; p = sg l th0 th1 k00 k01 k10 k11 xi0 xi1.  Lower bound of the four numbers (2.15), -1e9 if a hypothesis fails
  D m1=b[0],m2=b[1],a1=b[2],a2=b[3],T1=b[4],T2=b[5],z1=b[6],z2=b[7]; if(!(0<m1&&m1<=m2&&0<=a1&&a1<=a2&&0<=T1&&T1<T2&&T2<=1&&(T2<1||T1>0)&&0<z1&&z1<=z2&&z2<1))return -1e9;
  if(!(p[1]>0&&p[1]<=1&&(p[1]==1||z2<=THIRD.lo())&&p[0]>0))return -1e9;
  bool B=T2==1;D Th=B?T1:T2;I T(Th),l(p[1]),sg(p[0]),M(m2),Z2(z2),V=I(1)-T,W=I(1)-Z2,root=Sqrt(I(1)-l*l),ep0=I(1)-root;if(p[1]==1){root=I(0);ep0=I(1);}
  I ea(0);if(!((l*I(a2)).h<=root.lo())){ea=Sqrt(I(1)+I(a2)*I(a2))-l-root*I(a2);if(ea.lo()<0)ea.n=0;}            // threshold a2 <= sqrt(1-l^2)/l : eps=0
  I Dl=B?I(0):(I(T2)-I(T1))/(I(1)-I(T1)),mu1=B?I(m1)*I(T1):I(m1)*(I(1)-Dl);
  // int_0^y rho, its integral, int_0^y (z2-x)+ and its integral
  auto lnc=[&](D c){return Lg(I(1)-I(c));};
  auto P1=[&](D y){D c=min(y,z2);return (I(1)-ep0)*I(y)+ep0*(I(c)+I(4)*(I(c)+W*lnc(c)));};
  auto P2=[&](D y){D c=min(y,z2);I C(c),r=(I(1)-ep0)*I(y)*I(y)*I(.5)+ep0*(C*C*I(.5)+I(4)*(C*C*I(.5)-W*((I(1)-C)*lnc(c)+C)));if(y>z2)r=r+ep0*(I(y)-Z2)*(Z2+I(4)*(Z2+W*lnc(z2)));return r;};
  auto N1=[&](D y){D c=min(y,z2);return I(c)*(Z2-I(c)*I(.5));}; auto N2=[&](D y){D c=min(y,z2);I C(c),r=C*C*(Z2*I(.5)-C/I(6));if(y>z2)r=r+(I(y)-Z2)*Z2*Z2*I(.5);return r;};
  // r2,r1,r0 : integrals over [T,1] with u=1-y ; g=(z2-T)+
  I g=Th<z2?Z2-T:I(0),Jw=Th<z2?g*g*(W*I(.5)+g/I(3)):I(0),Q3=Th<z2?(V*V*V-W*W*W)/I(3):I(0),Q2=Th<z2?(V*V-W*W)*I(.5):I(0);
  I s2=((I(1)-ep0)*V*V*V/I(3)+ep0*(Q3+I(4)*Jw))/(V*V),r2=I(.5)*s2,r1=((I(1)-ep0)*V*V*I(.5)+ep0*(Q2+I(2)*g*g))/V+s2,r0=Jw/V;
  D best=1e9; static vector<D> y;y.resize(NY+1);D Y0=min(Th,3*m2);int k1n=Y0<Th?NY*3/5:NY;for(int k=0;k<=NY;k++)y[k]=k<=k1n?Y0*pow(k/(D)k1n,1.3):Y0+(Th-Y0)*pow((k-k1n)/(D)(NY-k1n),2);y[0]=0;y[NY]=Th;for(int k=0;k<NY;k++)if(!(y[k]<=y[k+1]))return -1e9;
  static vector<D> S;static vector<I> ES;S.resize((NY+1)*NW);ES.resize((NY+1)*NW);
  for(int k=1;k<=NY;k++){I t=PI*M/(I(1)-I(y[k]));for(int j=0;j<NW;j++){D s=max(0.,max((t-I(a1)*cl[j]).h,(t-I(a2)*cl[j]).h));S[k*NW+j]=s;ES[k*NW+j]=s>.2279?e(I(-s)):I(0);}}
  for(int q0=0;q0<2;q0++){D zd=q0?z2:z1,xd=p[8+q0],td=p[2+q0],k0d=p[4+q0],kd=p[6+q0];I z(zd),xi(xd);if(!(xd>=0&&k0d>=0&&kd>=0))return -1e9;
    if((I(td)+xi).h>PI6.lo()-2e-12)td=-((-(PI6.lo()-2e-12))+xd);if(!((I(td)+xi).h<=node(NQ)))return -1e9; k0d=max(0.,min(k0d,k0d>.2382-1e-3&&k0d<.2383+1e-3?min(k0d,E0.lo()-2e-12):k0d)); kd=(kd>.2382-1e-3&&kd<.2383+1e-3)?min(kd,E0.lo()-2e-12):kd; I th(td),k0(k0d);  // smaller theta, kappa are admissible
    auto La=[&](D y){return l*I(y)*(I(y)*I(.5)-z)-M*I(.5)*P1(y)-ea*N1(y);}; auto Li=[&](D y){return l*I(y)*I(y)*(I(y)/I(6)-z*I(.5))-M*I(.5)*P2(y)-ea*N2(y);};
    I LT=La(Th),HT=Li(Th); // choice of the point ys where the tangent from the end point touches (any choice is admissible)
    D ys=Th,yl=min(Th,zd+m2/2*root.h/p[1]);auto mid=[](I x){return (x.h+x.lo())/2;};if(yl<Th){D H=mid(HT);auto G=[&](D y){return H-mid(Li(y))-mid(La(y))*(Th-y);};if(G(0)>=0)ys=0;else{D a=0,c=yl;for(int k=0;k<40;k++){D x=(a+c)/2;if(G(x)<0)a=x;else c=x;}ys=c;}}if(Th-ys<1e-4)ys=Th;
    D Ls=La(ys).h;if(ys<Th)Ls=max(Ls,((HT-Li(ys))/(T-I(ys))).h);
    auto qf=[&](D y){I x(Ls);if(y<ys){I a=La(y);x=I(max(a.lo(),Ls),max(a.h,Ls),0);}I r=th+x/sg;return I(max(r.lo(),-kd),max(r.h,-kd),0);};   // convex, non-increasing; sg*int q >= int(sg*th+La)
    I qp=qf(0);D In=0;for(int k=0;k<NY;k++){I qn=qf(y[k+1]);D A=0;for(int j=0;j<NW;j++)A+=cell(qp,qn,xi,j,S[(k+1)*NW+j],ES[(k+1)*NW+j]);In+=((I(y[k+1])-I(y[k]))*I(A)/I(NW)).h;qp=qn;}
    D Jn=0;for(int j=0;j<NW;j++)Jn+=cell(-k0,-k0,xi,j,S[NY*NW+j],ES[NY*NW+j]);Jn=(I(Jn)/I(NW)).h;
    D loss=0;if(!B){const int n=4;D L=(l+M*I(.5)*(I(1)+I(4)*Z2)+ea*Z2).h,m=0;for(int i=0;i<n;i++){D u=i?T1+(T2-T1)*i/n:T1,w=i==n-1?T2:T1+(T2-T1)*(i+1)/n;m=max(m,(sg*(qf(u)-th)-La(w)+I(L)*(I(w)-I(u))).h);}loss=(M*Dl*I(max(m,0.))).h;}
    I L0=l*V*I(.5)*((I(1)+I(2)*T)*THIRD-z);D al=max(0.,(M*I(.5)*r1+ea*r0+sg*(k0+xi)-L0).h);D last=(I(3)*M*I(al)*I(al)/(I(2)*l*V*V)).h;if(B)last=(I(last)/T).h;
    I c0=I(.5)*sg*xi*I(a1)+sg*(z-THIRD)-sg*I(In)-I(loss)-sg*V*I(Jn)-I(last),c1=sg*th+LT+L0-ea*r0+sg*k0;
    for(D mu:{mu1.lo(),m2})best=min(best,(c0+I(mu)*c1-I(mu)*I(mu)*r2).lo());}
  return best;}
// ---- covering
typedef vector<const D*> L; static long nacc=0,nexc=0,nbad=0; static bool tile(const D*b,L&v,int dep){ // b = 8 numbers
  if(v.size()==1){bool same=true;for(int i=0;i<8;i++)same&=v[0][3+i]==b[i];if(same)return true;}
  if(v.empty()||dep>60)return false;
  for(int d=0;d<4;d++){D m=d==0?0:(b[2*d]+b[2*d+1])/2;if(d==0){fesetround(FE_TONEAREST);m=sqrt(b[0]*b[1]);}else{fesetround(FE_TONEAREST);m=(b[2*d]+b[2*d+1])/2;}fesetround(FE_UPWARD);if(!(b[2*d]<m&&m<b[2*d+1]))continue;L x,y;bool ok=true;
    for(auto r:v){if(r[3+2*d+1]<=m)x.push_back(r);else if(r[3+2*d]>=m)y.push_back(r);else{ok=false;break;}}if(!ok||x.empty()||y.empty())continue;D c[8];copy(b,b+8,c);c[2*d+1]=m;D e[8];copy(b,b+8,e);e[2*d]=m;if(tile(c,x,dep+1)&&tile(e,y,dep+1))return true;return false;}
  return false;}
int main(int c,char**v){fesetround(FE_UPWARD);THIRD=I(1)/I(3);PI6=PI/I(6);PI12=PI/I(12);E0=I(.5)-PI12;int step=c>3?atoi(v[3]):1;table();
  FILE*f=fopen(v[1],"rb");vector<D> st;{D r[8];while(fread(r,8,8,f)==8)st.insert(st.end(),r,r+8);}fclose(f);f=fopen(v[2],"rb");vector<D> lf;{D r[21];while(fread(r,8,21,f)==21)lf.insert(lf.end(),r,r+21);}fclose(f);
  size_t ns=st.size()/8,nl=lf.size()/21;printf("start boxes %zu, leaves %zu\n",ns,nl);
  // (1) the start boxes: for every m-interval a full product grid
  {map<pair<D,D>,vector<const D*>> G;for(size_t i=0;i<ns;i++)G[{st[8*i],st[8*i+1]}].push_back(&st[8*i]);bool ok=true;D prev=-1,first=0,lastm=0;for(auto&g:G){if(prev<0){first=g.first.first;}else ok&=g.first.first==prev;prev=lastm=g.first.second;size_t prod=1;set<vector<D>> uniq;
      for(int d=1;d<4;d++){set<pair<D,D>> s;for(auto r:g.second)s.insert({r[2*d],r[2*d+1]});D p=-1;for(auto&q:s){if(p>=0)ok&=q.first==p;else ok&=d==1?q.first==0:d==2?q.first==0:q.first<=(I(1)/I(6)).lo();ok&=q.first<q.second;p=q.second;}ok&=d==1?p>=4.9:d==2?p==1:p>=(THIRD+I(.055841)).h;prod*=s.size();}
      for(auto r:g.second)uniq.insert(vector<D>(r+2,r+8));ok&=uniq.size()==prod&&g.second.size()==prod;}
    ok&=first<=1e-6&&lastm>=1.5916;printf("(1) start boxes cover D (m from %g to %.6f): %s\n",first,lastm,ok?"yes":"NO");if(!ok)nbad++;}
  // (2) tiling
  {vector<L> by(ns);for(size_t i=0;i<nl;i++)by[(size_t)lf[21*i]].push_back(&lf[21*i]);long bad=0;for(size_t i=0;i<ns;i++)if(!tile(&st[8*i],by[i],0)){if(bad++<3)printf("not tiled: start box %zu, %zu leaves\n",i,by[i].size());}printf("(2) leaves tile all start boxes: %s (%ld exceptions)\n",bad?"NO":"yes",bad);nbad+=bad;}
  // (3),(4)
  D worst=1e9;long redo=0;NY=36;NW=8;omegas();for(size_t i=0;i<nl;i+=step){const D*r=&lf[21*i],*b=r+3;if(r[2]!=0){nexc++;D m1=b[0],m2=b[1],a1=b[2],T1=b[4],z1=b[6],z2=b[7];I s=I(1)-I(z1);
      bool ok=m1>=(I(6)*s/PI).h||(I(1)+I(a1)*I(a1)).lo()>=(I(36)*s*s).h||z1>=(THIRD+I(.055841)).h||(m2<=1.1e-3&&((I(a1)*I(a1)).lo()>=203*m2||z2<=(THIRD-I(20)*I(m2)).lo()||z1>=(THIRD+I(3.29)*I(m2)).h||T1>=.5));if(!ok){if(nbad++<5)printf("excluded without reason: %zu\n",i);}}
    else{nacc++;D h=Hmin(b,r+11);if(!(h>0)){redo++;NY=96;NW=16;omegas();h=Hmin(b,r+11);NY=36;NW=8;omegas();}D q=h/(b[1]*b[1]);worst=min(worst,q);if(!(h>0)){if(nbad++<5)printf("NOT CONFIRMED leaf %zu: m [%g,%g] a [%g,%g] T [%g,%g] z [%g,%g]  H/m2^2 %g\n",i,b[0],b[1],b[2],b[3],b[4],b[5],b[6],b[7],q);}}
    if(i%100000==0){fprintf(stderr,"%zu of %zu, redo %ld, bad %ld, worst %g\n",i,nl,redo,nbad,worst);}}
  printf("(3) excluded leaves checked: %ld   (4) accepted leaves checked: %ld, evaluated twice (finer cells): %ld, smallest lower bound of H/m2^2: %.3g\n%s\n",nexc,nacc,redo,worst,nbad?"NOT CONFIRMED":"STATEMENT (C) CONFIRMED");}
