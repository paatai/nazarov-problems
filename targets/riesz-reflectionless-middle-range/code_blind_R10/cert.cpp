// Curated by Paata Ivanisvili
// Rigorous check that the scaled 4x4 matrix is positive definite (Taylor forms with interval coefficients).
// g++ -O2 -march=native -frounding-math -ffp-contract=off -fopenmp -o cert cert.cpp ; ./cert terms.txt e(milli)
#include "ival.h"
#include <vector>
#include <map>
#include <array>
#include <string>
#include <cstring>
#include <omp.h>
#ifndef DEG
#define DEG 7
#endif
const int D=DEG, NC=(D+1)*(D+2)/2;
static int IX[D+1][D+1]; static int IA[NC],IB[NC];
struct Tri{int a,b,c;}; static std::vector<Tri> MUL;           // products of 2-dim. jets
struct RT{int g,a,s;}; static std::vector<RT> POWT;            // for powers: (gamma,alpha-gamma)
static std::vector<std::vector<RT>> POW2;
typedef std::array<I,NC> J2; typedef std::array<I,D+1> J1;
static void init(){int c=0;for(int k=0;k<=D;++k)for(int i=0;i<=k;++i){IX[i][k-i]=c;IA[c]=i;IB[c]=k-i;++c;}
  for(int a=0;a<NC;++a)for(int b=0;b<NC;++b)if(IA[a]+IB[a]+IA[b]+IB[b]<=D)MUL.push_back({a,b,IX[IA[a]+IA[b]][IB[a]+IB[b]]});
  POW2.resize(NC);
  for(int t=1;t<NC;++t)for(int g=1;g<=t;++g){int i=IA[t]-IA[g],j=IB[t]-IB[g];if(i>=0&&j>=0)POW2[t].push_back({g,IX[i][j],IA[g]+IB[g]});}}
static J2 z2(){J2 r;r.fill(pt(0));return r;} static J1 z1(){J1 r;r.fill(pt(0));return r;}
static J2 mul(const J2&a,const J2&b){J2 r=z2();for(auto&t:MUL)r[t.c]=r[t.c]+a[t.a]*b[t.b];return r;}
static J1 mul(const J1&a,const J1&b){J1 r=z1();for(int i=0;i<=D;++i)for(int j=0;i+j<=D;++j)r[i+j]=r[i+j]+a[i]*b[j];return r;}
static J2 outer(const J1&a,const J1&b){J2 r;for(int c=0;c<NC;++c)r[c]=a[IA[c]]*b[IB[c]];return r;}
static J2 add(const J2&a,const J2&b){J2 r;for(int c=0;c<NC;++c)r[c]=a[c]+b[c];return r;}
// f^beta for f_0>0 : k f_0 g_t = sum_{0<g<=t} (beta|g|-(k-|g|)) f_g g_{t-g}
static J2 powj(const J2&f,I be){J2 g;g[0]=iexp(be*ilog(f[0]));I fi=inv(f[0]);
  for(int t=1;t<NC;++t){int k=IA[t]+IB[t];I s=pt(0);for(auto&q:POW2[t])s=s+(be*pt(q.s)-pt(k-q.s))*f[q.g]*g[q.a];g[t]=s*fi*inv(pt(k));}return g;}
static J1 powj(const J1&f,I be){J1 g;g[0]=iexp(be*ilog(f[0]));I fi=inv(f[0]);
  for(int k=1;k<=D;++k){I s=pt(0);for(int i=1;i<=k;++i)s=s+(be*pt(i)-pt(k-i))*f[i]*g[k-i];g[k]=s*fi*inv(pt(k));}return g;}
// ---------------------------------------------------------------- term lists
struct Ent{int i,k; std::vector<std::array<int,3>> grp; // (g, first, last) index ranges in list
  struct Tm{int g,t,u;I c;}; std::vector<Tm> tm; std::vector<std::pair<long,I>> sp; std::vector<std::array<long,7>> negk; std::vector<I> negc;};
struct Chart{std::string name; std::vector<Ent> en;
  std::vector<std::array<long,3>> U,G; std::vector<std::array<int,2>> T;       // unique keys
  std::map<std::array<long,3>,int> mu,mg; std::map<std::array<int,2>,int> mt;
  std::vector<long> UE,UG; };
static Chart CH[3]; static long EE;
static int getu(Chart&c,std::array<long,3>k){auto it=c.mu.find(k);if(it!=c.mu.end())return it->second;int n=c.U.size();c.mu[k]=n;c.U.push_back(k);return n;}
static int getg(Chart&c,std::array<long,3>k){auto it=c.mg.find(k);if(it!=c.mg.end())return it->second;int n=c.G.size();c.mg[k]=n;c.G.push_back(k);return n;}
static int gett(Chart&c,std::array<int,2>k){auto it=c.mt.find(k);if(it!=c.mt.end())return it->second;int n=c.T.size();c.mt[k]=n;c.T.push_back(k);return n;}
static void load(const char*fn){FILE*f=fopen(fn,"r");char nm[8],w[8];int i,k,n,m;CH[0].name="I";CH[1].name="0";CH[2].name="inf";
  while(fscanf(f,"%7s %7s %d %d %d %d",w,nm,&i,&k,&n,&m)==6){int c=!strcmp(nm,"I")?0:!strcmp(nm,"0")?1:2;Chart&C=CH[c];Ent E;E.i=i;E.k=k;
    for(int a=0;a<m;++a){long ex;double l,h;if(fscanf(f,"%7s %ld %la %la",w,&ex,&l,&h)!=4)abort();E.sp.push_back({ex,mk(l,h)});}
    for(int a=0;a<n;++a){long v[7];double l,h;for(int b=0;b<7;++b)if(fscanf(f,"%ld",&v[b])!=1)abort();if(fscanf(f,"%la %la",&l,&h)!=2)abort();
      Ent::Tm t;t.c=mk(l,h);t.t=gett(C,{(int)v[3],(int)v[4]});
      if(c==0){t.u=getu(C,{v[0],v[5],v[6]});t.g=getg(C,{v[1],v[2],0});}      // S^E X^a Y^b | P^ep C^g
      else{t.u=getu(C,{v[0],v[2],0});t.g=getg(C,{v[1],v[5],v[6]});}          // S^E C^g | r^er X^a Y^b
      if(v[0]<0){E.negk.push_back({v[0],v[1],v[2],v[3],v[4],v[5],v[6]});E.negc.push_back(t.c);}
      E.tm.push_back(t);}
    std::sort(E.tm.begin(),E.tm.end(),[](const Ent::Tm&a,const Ent::Tm&b){return a.g!=b.g?a.g<b.g:a.t<b.t;});
    C.en.push_back(E);}
  fclose(f);}
// ---------------------------------------------------------------- evaluation of all entries as jets
// S = exp(t), t in t0+h1*[-1,1]; angle in p0+h2*[-1,1]; t0,p0 intervals (centre or whole box). tail: S in [0,Smax], constant in xi.
static bool eval(const Chart&C,int ch,I t0,double h1,I p0,double h2,bool tail,std::vector<J2>&out){
  I H1=pt(h1),H2=pt(h2);
  auto Sp=[&](long E){J1 r=z1();I e=rat(E,1000);if(tail){if(E==0)r[0]=pt(1);else if(E>0){I v=iexp(e*pt(hi(t0)));r[0]=mk(0,hi(v));}else r[0]=pt(0);return r;}
    r[0]=iexp(e*t0);I q=e*H1;for(int k=1;k<=D;++k)r[k]=r[k-1]*q*inv(pt(k));return r;};
  J1 S=Sp(1000),S2=Sp(2000),c=z1(),s=z1();I c0=icos(p0),s0=isin(p0),w=pt(1);
  for(int k=0;k<=D;++k){if(k)w=w*H2*inv(pt(k));I dc=(k%4==0)?c0:(k%4==1)?-s0:(k%4==2)?-c0:s0,ds=(k%4==0)?s0:(k%4==1)?c0:(k%4==2)?-s0:-c0;c[k]=dc*w;s[k]=ds*w;}
  std::vector<J1> T(C.T.size()),U(C.U.size());std::vector<J2> G(C.G.size());
  {std::vector<J1> pc(4),ps(4);pc[0]=z1();pc[0][0]=pt(1);ps[0]=pc[0];for(int i=1;i<4;++i){pc[i]=mul(pc[i-1],c);ps[i]=mul(ps[i-1],s);}
   for(size_t i=0;i<T.size();++i)T[i]=mul(pc.at(C.T[i][0]),ps.at(C.T[i][1]));}
  J1 one=z1();one[0]=pt(1);std::map<long,J1> SE;auto SPOW=[&](long E)->const J1&{auto it=SE.find(E);if(it==SE.end())it=SE.emplace(E,Sp(E)).first;return it->second;};
  J2 rr=z2(),DD=z2();
  // rr = 1 + 2 sg S cos + S^2
  {J1 S2s=S;double sg=(ch==0)?2.0:-2.0;for(auto&x:S2s)x=x*pt(sg);rr=outer(S2s,c);rr[0]=rr[0]+pt(1);for(int k=0;k<=D;++k)rr[IX[k][0]]=rr[IX[k][0]]+S2[k];}
  if(ch!=0){if(!(lo(rr[0])>0))return false;}
  if(ch==0){ // X=(1+r^2)^(-1/2), Y=1/(1+sqrt(1+r^2)) in one variable; P^2=rr, C=(1+P^2)/2
    J1 q=S2;q[0]=q[0]+pt(1);J1 X=powj(q,rat(-1,2)),y=powj(q,rat(1,2));y[0]=y[0]+pt(1);J1 Y=powj(y,pt(-1));
    std::vector<J1> pX(12),pY(4);pX[0]=one;pY[0]=one;for(int i=1;i<12;++i)pX[i]=mul(pX[i-1],X);for(int i=1;i<4;++i)pY[i]=mul(pY[i-1],Y);
    for(size_t i=0;i<U.size();++i){auto&k=C.U[i];U[i]=mul(mul(SPOW(k[0]),pX.at(k[1])),pY.at(k[2]));}
    J2 cc=rr;cc[0]=cc[0]+pt(1);for(auto&x:cc)x=x*pt(0.5);
    std::map<long,J2> a,b;for(size_t i=0;i<G.size();++i){long e1=C.G[i][0],e2=C.G[i][1];if(!a.count(e1))a[e1]=powj(rr,rat(e1,2000));if(!b.count(e2))b[e2]=powj(cc,rat(e2,2000));G[i]=mul(a[e1],b[e2]);}
    // DD=(P^e-1)/r = (2cos+r) B(w), w=r(2cos+r), B(w)=sum_{k>=1} binom(e/2,k) w^(k-1)
    J2 q2=z2();for(int k=0;k<=D;++k){q2[IX[0][k]]=q2[IX[0][k]]+pt(2)*c[k];q2[IX[k][0]]=q2[IX[k][0]]+S[k];}
    J1 e0=z1();e0[0]=pt(1);J2 w2=mul(q2,outer(S,e0));
    if(mag(w2[0])<=0.05){const int K=40;I be=rat(EE,2000);std::vector<I> bi(K+1);bi[0]=pt(1);for(int k=1;k<=K;++k)bi[k]=bi[k-1]*(be-pt(k-1))*inv(pt(k));
      std::array<I,D+1> F;for(int j=0;j<=D;++j){I sm=pt(0);for(int k=K;k>=j+1;--k){double bn=1;for(int m=1;m<=j;++m)bn=bn*(k-1-j+m)/m; bn=std::nearbyint(bn);sm=sm*w2[0]+bi[k]*pt(bn);}F[j]=sm+pm(1e-22);}
      J2 dl=w2;dl[0]=pt(0);J2 B=z2();for(int j=D;j>=0;--j){B=mul(B,dl);B[0]=B[0]+F[j];}DD=mul(q2,B);}
    else{ if(tail)return false;J2 Pe=powj(rr,rat(EE,2000));Pe[0]=Pe[0]-pt(1);DD=mul(Pe,outer(Sp(-1000),e0));}
  }else{ // r^2 (resp. (r/P)^2) = rr ; C=(1+S^2)/2 ; chart 0: X=(1+rr)^(-1/2), Y=1/(1+sqrt(1+rr)) ; chart inf: XP=(S^2+rr)^(-1/2), YP=1/(S+sqrt(S^2+rr))
    J1 cc=S2;cc[0]=cc[0]+pt(1);for(auto&x:cc)x=x*pt(0.5);std::map<long,J1> cg;
    for(size_t i=0;i<U.size();++i){auto&k=C.U[i];if(!cg.count(k[1]))cg[k[1]]=powj(cc,rat(k[1],2000));U[i]=mul(SPOW(k[0]),cg[k[1]]);}
    J2 q=rr;if(ch==1)q[0]=q[0]+pt(1);else for(int k=0;k<=D;++k)q[IX[k][0]]=q[IX[k][0]]+S2[k];
    J2 X=powj(q,rat(-1,2)),y=powj(q,rat(1,2));if(ch==1)y[0]=y[0]+pt(1);else for(int k=0;k<=D;++k)y[IX[k][0]]=y[IX[k][0]]+S[k];J2 Y=powj(y,pt(-1));
    std::vector<J2> pX(12),pY(4);pX[0]=z2();pX[0][0]=pt(1);pY[0]=pX[0];for(int i=1;i<12;++i)pX[i]=mul(pX[i-1],X);for(int i=1;i<4;++i)pY[i]=mul(pY[i-1],Y);
    std::map<long,J2> a;for(size_t i=0;i<G.size();++i){auto&k=C.G[i];if(!a.count(k[0]))a[k[0]]=powj(rr,rat(k[0],2000));G[i]=mul(mul(a[k[0]],pX.at(k[1])),pY.at(k[2]));}
  }
  out.assign(C.en.size(),z2());
  for(size_t n=0;n<C.en.size();++n){const Ent&E=C.en[n];J2 acc=z2();size_t i=0;
    while(i<E.tm.size()){int g=E.tm[i].g;J2 in=z2();while(i<E.tm.size()&&E.tm[i].g==g){int t=E.tm[i].t;J1 sm=z1();
        while(i<E.tm.size()&&E.tm[i].g==g&&E.tm[i].t==t){auto&x=E.tm[i];if(!(tail&&C.U[x.u][0]<0))for(int k=0;k<=D;++k)sm[k]=sm[k]+x.c*U[x.u][k];++i;}
        for(int q=0;q<NC;++q)in[q]=in[q]+sm[IA[q]]*T[t][IB[q]];}
      acc=add(acc,mul(in,G[g]));}
    for(auto&x:E.sp){J1 e0=z1();e0[0]=x.second;acc=add(acc,mul(DD,outer(SPOW(x.first),e0)));}
    if(tail&&E.negk.size()){ // sum of the coefficients is 0 for r=0 (checked exactly in gen.py): |P^ep C^g X^a-1|<=2(|ep|/2000+|g|/2000)*3r+a r^2
      long E0=E.negk[0][0];I b=pt(0);for(size_t q=0;q<E.negk.size();++q){auto&k=E.negk[q];if(k[0]!=E0||k[6]!=0)abort();
        b=b+pt(mag(E.negc[q]))*(rat(6*(labs(k[1])+labs(k[2])),2000)+pt(4.0*labs(k[5])));}
      I v=iexp(rat(E0+1000,1000)*pt(hi(t0)))*b;acc[0]=acc[0]+pm(hi(v));}
    out[n]=acc;}
  return true;}
// ---------------------------------------------------------------- positivity test on a box
static int EN[4][4];
static bool test(const std::vector<J2>&M,double&sx,double&sy,double&marg){
  double A[4][4],L[4][4]={},R[4][4]={};for(int i=0;i<4;++i)for(int k=0;k<4;++k){int n=EN[i][k];A[i][k]=n<0?0.:0.5*(hi(M[n][0])+lo(M[n][0]));if(!std::isfinite(A[i][k]))return false;}
  sx=sy=1;
  for(int i=0;i<4;++i)for(int k=0;k<=i;++k){double s=A[i][k];for(int j=0;j<k;++j)s-=L[i][j]*L[k][j];if(i==k){if(!(s>1e-9*A[i][i]))return false;L[i][i]=std::sqrt(s);}else L[i][k]=s/L[k][k];}
  for(int i=0;i<4;++i){R[i][i]=1/L[i][i];for(int k=0;k<i;++k){double s=0;for(int j=k;j<i;++j)s-=L[i][j]*R[j][k];R[i][k]=s/L[i][i];}}
  I E0[4][4];double B[4][4]={};sx=sy=0;
  for(int c=0;c<NC;++c){I X[4][4],Y[4][4];for(int i=0;i<4;++i)for(int k=0;k<4;++k)X[i][k]=EN[i][k]<0?pt(0):M[EN[i][k]][c];
    for(int i=0;i<4;++i)for(int k=0;k<4;++k){Y[i][k]=pt(0);for(int j=0;j<=i;++j)Y[i][k]=Y[i][k]+pt(R[i][j])*X[j][k];}
    for(int i=0;i<4;++i)for(int k=0;k<=i;++k){I z=pt(0);for(int j=0;j<=k;++j)z=z+Y[i][j]*pt(R[k][j]);if(c==0)E0[i][k]=z;else{double m=mag(z);B[i][k]+=m;if(IA[c]>IB[c])sx+=m;else if(IB[c]>IA[c])sy+=m;}}}
  marg=1e9;
  for(int i=0;i<4;++i){double d=E0[i][i].n+B[i][i];for(int k=0;k<4;++k)if(k!=i){int a=std::max(i,k),b=std::min(i,k);d+=mag(E0[a][b])+B[a][b];}  // d >= -(E_ii - sum|E_ik|)
    if(!(d<0))return false;marg=std::min(marg,-d);}
  return true;}
struct Stat{long ok=0,skip=0,fail=0,ev=0;double mh1=9,mh2=9,marg=9;};
static void rec(const Chart&C,int ch,double ta,double tb,double pa,double pb,int dep,Stat&S){
  double tc=0.5*(ta+tb),pc=0.5*(pa+pb),h1=std::max(tb-tc,tc-ta),h2=std::max(pb-pc,pc-pa);h1=std::max(h1,-(ta-tc));h2=std::max(h2,-(pa-pc));
  I T=mk(ta,tb),Pp=mk(pa,pb);
  if(ch!=0){ // skip boxes inside {r<1/2}
    I s=iexp(T),c=icos(Pp);I a=pt(1)-pt(2)*s*c+s*s; double u=hi(a); if(ch==2){I b=a*inv(s*s);u=hi(b);} if(u<0.25){S.skip++;return;}}
  std::vector<J2> Mc,Mb;double sx=1,sy=1,mg=0;bool ok=false;
  // cheap rejection of large boxes near x
  S.ev++;
  if(eval(C,ch,pt(tc),h1,pt(pc),h2,false,Mc)&&eval(C,ch,T,h1,Pp,h2,false,Mb)){
    for(size_t n=0;n<Mc.size();++n)for(int c=0;c<NC;++c)if(IA[c]+IB[c]==D)Mc[n][c]=Mb[n][c];
    ok=test(Mc,sx,sy,mg);}
  if(ok){S.ok++;S.mh1=std::min(S.mh1,h1);S.mh2=std::min(S.mh2,h2);S.marg=std::min(S.marg,mg);return;}
  if(dep==0){S.fail++;fprintf(stderr,"FAIL chart %s t=[%.17g,%.17g] psi=[%.17g,%.17g]\n",C.name.c_str(),ta,tb,pa,pb);return;}
  bool splitx=(sx==sy)?(h1>h2):(sx>sy);
  if(splitx){rec(C,ch,ta,tc,pa,pb,dep-1,S);rec(C,ch,tc,tb,pa,pb,dep-1,S);}else{rec(C,ch,ta,tb,pa,pc,dep-1,S);rec(C,ch,ta,tb,pc,pb,dep-1,S);}}
static void rectail(const Chart&C,int ch,double tm,double pa,double pb,int dep,Stat&S){
  double pc=0.5*(pa+pb),h2=std::max(pb-pc,pc-pa);std::vector<J2> Mc,Mb;double sx,sy,mg=0;bool ok=false;S.ev++;
  if(eval(C,ch,pt(tm),0,pt(pc),h2,true,Mc)&&eval(C,ch,pt(tm),0,mk(pa,pb),h2,true,Mb)){for(size_t n=0;n<Mc.size();++n)for(int c=0;c<NC;++c)if(IA[c]+IB[c]==D)Mc[n][c]=Mb[n][c];ok=test(Mc,sx,sy,mg);}
  if(ok){S.ok++;S.mh2=std::min(S.mh2,h2);S.marg=std::min(S.marg,mg);return;}
  if(dep==0){S.fail++;fprintf(stderr,"FAIL tail chart %s psi=[%.17g,%.17g]\n",C.name.c_str(),pa,pb);return;}
  rectail(C,ch,tm,pa,pc,dep-1,S);rectail(C,ch,tm,pc,pb,dep-1,S);}
static int dump(int ac,char**av){ // terms e dump ch ta tb pa pb : prints the Taylor form of all entries on a box
  fesetround(FE_UPWARD);int ch=atoi(av[4]);Chart&C=CH[ch];double ta=atof(av[5]),tb=atof(av[6]),pa=atof(av[7]),pb=atof(av[8]),tc=0.5*(ta+tb),pc=0.5*(pa+pb),h1=std::max(tb-tc,-(ta-tc)),h2=std::max(pb-pc,-(pa-pc));
  bool tail=ac>9;std::vector<J2> Mc,Mb;bool a=tail?eval(C,ch,pt(tb),0,pt(pc),h2,true,Mc)&&eval(C,ch,pt(tb),0,mk(pa,pb),h2,true,Mb):eval(C,ch,pt(tc),h1,pt(pc),h2,false,Mc)&&eval(C,ch,mk(ta,tb),h1,mk(pa,pb),h2,false,Mb);
  if(!a){printf("invalid\n");return 1;}printf("%a %a %a %a\n",tc,h1,pc,h2);
  for(size_t n=0;n<Mc.size();++n)for(int c=0;c<NC;++c){I v=(IA[c]+IB[c]==D)?Mb[n][c]:Mc[n][c];printf("%d %d %d %d %a %a\n",C.en[n].i,C.en[n].k,IA[c],IB[c],lo(v),hi(v));}
  return 0;}
static int unit(){fesetround(FE_UPWARD);srand48(7);for(int i=0;i<4000;++i){auto rn=[&](){double x=(drand48()-0.5)*std::ldexp(1.0,(int)(drand48()*20-10));return x;};double a=rn(),b=rn(),c=rn(),d=rn();if(a>b)std::swap(a,b);if(c>d)std::swap(c,d);
    I x=mk(a,b),y=mk(c,d),p=x*y,s=x+y,q=x-y;I iv=(c>0||d<0)?inv(y):pt(0);double z=drand48()*60-40;I ex=expd(z),lg=logd(std::fabs(b)+1e-9),co=cosd(drand48()>2?0:std::fabs(z)/13),si=sind(std::fabs(z)/13);
    printf("%a %a %a %a  %a %a  %a %a  %a %a  %a %a  %a %a %a  %a %a %a  %a %a %a  %a %a\n",a,b,c,d,lo(p),hi(p),lo(s),hi(s),lo(q),hi(q),lo(iv),hi(iv),z,lo(ex),hi(ex),std::fabs(b)+1e-9,lo(lg),hi(lg),std::fabs(z)/13,lo(co),hi(co),lo(si),hi(si));}return 0;}
int main(int ac,char**av){if(ac>1&&!strcmp(av[1],"unit"))return unit();init();load(av[1]);EE=atol(av[2]);if(ac>3&&!strcmp(av[3],"dump"))return dump(ac,av);int only=ac>3?atoi(av[3]):-1;double tlo=ac>4?atof(av[4]):-1e9,thi=ac>5?atof(av[5]):1e9;
  const double PI1=0x1.921fb54442d19p+1; // > pi
  const double TT[3]={-80,-80,-150},TE[3]={-0.693,0,0};
  for(int ch=0;ch<3;++ch){if(only>=0&&ch!=only)continue;Chart&C=CH[ch];for(int i=0;i<4;++i)for(int k=0;k<4;++k)EN[i][k]=-1;
    for(size_t n=0;n<C.en.size();++n){EN[C.en[n].i][C.en[n].k]=n;EN[C.en[n].k][C.en[n].i]=n;}
    std::vector<std::array<double,4>> bx;const int NP=8;double t=TT[ch];
    while(t<TE[ch]){double u=std::min(t+(t<-6?2.0:0.5),TE[ch]);if(u>tlo&&t<thi)for(int p=0;p<NP;++p){double a=PI1*p/NP,b=p==NP-1?PI1:PI1*(p+1)/NP;bx.push_back({t,u,a,b});}t=u;}
    Stat tot;double t0=omp_get_wtime();
    #pragma omp parallel
    {fesetround(FE_UPWARD);Stat S;
      #pragma omp for schedule(dynamic,1)
      for(size_t i=0;i<bx.size();++i)rec(C,ch,bx[i][0],bx[i][1],bx[i][2],bx[i][3],40,S);
      #pragma omp critical
      {tot.ok+=S.ok;tot.skip+=S.skip;tot.fail+=S.fail;tot.ev+=S.ev;tot.mh1=std::min(tot.mh1,S.mh1);tot.mh2=std::min(tot.mh2,S.mh2);tot.marg=std::min(tot.marg,S.marg);}
    }
    printf("chart %s: verified boxes %ld, skipped (r<1/2) %ld, failed %ld, evaluations %ld; smallest half sizes %.3g %.3g; smallest margin %.3g; time %.1f s\n",C.name.c_str(),tot.ok,tot.skip,tot.fail,tot.ev,tot.mh1,tot.mh2,tot.marg,omp_get_wtime()-t0);
    if(ac<=4){fesetround(FE_UPWARD);Stat S;for(int p=0;p<NP;++p){double a=PI1*p/NP,b=p==NP-1?PI1:PI1*(p+1)/NP;rectail(C,ch,TT[ch],a,b,30,S);}
      printf("chart %s tail (small variable <= exp(%g)): verified intervals %ld, failed %ld; smallest half size %.3g; smallest margin %.3g\n",C.name.c_str(),TT[ch],S.ok,S.fail,S.mh2,S.marg);}
    fflush(stdout);}
}
