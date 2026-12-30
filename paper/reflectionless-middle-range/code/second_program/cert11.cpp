// Curated by Paata Ivanisvili
// Rigorous check that the scaled 4x4 matrix M(p;s) is positive definite for all p and all s in J.
// Taylor forms with interval coefficients in (t, angle, z); s-7/5 = g0+g1 z, z in [-1,1].
// g++ -O2 -march=native -frounding-math -ffp-contract=off -fopenmp -o cert11 cert11.cpp ; ./cert11 terms11.txt 110 [chart tlo thi]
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
#ifndef LZ
#define LZ 4
#endif
const int D=DEG, NC=(D+1)*(D+2)/2;                 // jets in (xi,eta) of degree <= D ; powers of sigma up to LZ
static int DL[LZ+1];                               // degree in (xi,eta) used for the coefficient of sigma^l
static int IX[D+1][D+1],IA[NC],IB[NC],CNT[D+1];    // CNT[d] = number of index pairs of degree <= d
struct Tri{int a,b,c;}; static std::vector<Tri> MUL; static int MCNT[D+1];
struct RT{int g,a,s;}; static std::vector<std::vector<RT>> PT;
typedef std::array<I,NC> J2; typedef std::array<I,D+1> J1;
static void init(){int c=0;for(int k=0;k<=D;++k){for(int i=0;i<=k;++i){IX[i][k-i]=c;IA[c]=i;IB[c]=k-i;++c;}CNT[k]=c;}
  for(int d=0;d<=D;++d){for(int a=0;a<NC;++a)for(int b=0;b<NC;++b)if(IA[a]+IB[a]+IA[b]+IB[b]==d)MUL.push_back({a,b,IX[IA[a]+IA[b]][IB[a]+IB[b]]});MCNT[d]=MUL.size();}
  PT.resize(NC);for(int t=1;t<NC;++t)for(int g=1;g<=t;++g){int i=IA[t]-IA[g],j=IB[t]-IB[g];if(i>=0&&j>=0)PT[t].push_back({g,IX[i][j],IA[g]+IB[g]});}
  for(int l=0;l<=LZ;++l)DL[l]=std::max(D-l,1);}
static J2 z2(){J2 r;r.fill(pt(0));return r;} static J1 z1(){J1 r;r.fill(pt(0));return r;}
static J2 mulT(const J2&a,const J2&b,int d){J2 r=z2();int n=MCNT[d];for(int q=0;q<n;++q){const Tri&t=MUL[q];r[t.c]=r[t.c]+a[t.a]*b[t.b];}return r;}
static J2 mul(const J2&a,const J2&b){return mulT(a,b,D);}
static J1 mul(const J1&a,const J1&b){J1 r=z1();for(int i=0;i<=D;++i)for(int j=0;i+j<=D;++j)r[i+j]=r[i+j]+a[i]*b[j];return r;}
static J2 outer(const J1&a,const J1&b){J2 r;for(int c=0;c<NC;++c)r[c]=a[IA[c]]*b[IB[c]];return r;}
static J2 powj(const J2&f,I be){J2 g;g[0]=iexp(be*ilog(f[0]));I fi=inv(f[0]);
  for(int t=1;t<NC;++t){int k=IA[t]+IB[t];I s=pt(0);for(auto&q:PT[t])s=s+(be*pt(q.s)-pt(k-q.s))*f[q.g]*g[q.a];g[t]=s*fi*inv(pt(k));}return g;}
static J1 powj(const J1&f,I be){J1 g;g[0]=iexp(be*ilog(f[0]));I fi=inv(f[0]);
  for(int k=1;k<=D;++k){I s=pt(0);for(int i=1;i<=k;++i)s=s+(be*pt(i)-pt(k-i))*f[i]*g[k-i];g[k]=s*fi*inv(pt(k));}return g;}
// log f: |a| f_0 g_a = |a| f_a - sum_{0<g<a} |g| g_g f_{a-g} ;  exp f: |a| g_a = sum_{0<g<=a} |g| f_g g_{a-g}
static J2 logj(const J2&f){J2 g;g[0]=ilog(f[0]);I fi=inv(f[0]);for(int t=1;t<NC;++t){int k=IA[t]+IB[t];I s=pt(k)*f[t];for(auto&q:PT[t])if(q.g!=t)s=s-pt(q.s)*g[q.g]*f[q.a];g[t]=s*fi*inv(pt(k));}return g;}
static J2 expj(const J2&f){J2 g;g[0]=iexp(f[0]);for(int t=1;t<NC;++t){int k=IA[t]+IB[t];I s=pt(0);for(auto&q:PT[t])s=s+pt(q.s)*f[q.g]*g[q.a];g[t]=s*inv(pt(k));}return g;}
// ---------------------------------------------------------------- term lists
struct Tm{int g,t,u;I c;};
struct Item{int n,tau,kz;std::vector<Tm> tm;std::vector<std::pair<long,I>> sp;std::vector<std::array<long,7>> negk;std::vector<I> negc;};
struct Chart{std::string name;std::vector<Item> it;std::vector<std::array<int,3>> tau;
  std::vector<std::array<long,3>> U,G;std::vector<std::array<int,2>> T;std::map<std::array<long,3>,int> mu,mg;std::map<std::array<int,2>,int> mt;};
static Chart CH[3];static long EE;static I G0,G1;
static const int ENT[9][2]={{0,0},{1,1},{2,2},{3,3},{0,2},{0,3},{1,2},{1,3},{2,3}};static int EN[4][4];
template<class K>static int getk(std::map<K,int>&m,std::vector<K>&v,K k){auto it=m.find(k);if(it!=m.end())return it->second;int n=v.size();m[k]=n;v.push_back(k);return n;}
static void load(const char*fn){FILE*f=fopen(fn,"r");char nm[8],w[8];CH[0].name="I";CH[1].name="0";CH[2].name="inf";double a,b,c,d;
  if(fscanf(f,"%7s %la %la %la %la",w,&a,&b,&c,&d)!=5||w[0]!='P')abort();G0=mk(a,b);G1=mk(c,d);
  for(auto&r:EN)for(int&x:r)x=-1;for(int n=0;n<9;++n)EN[ENT[n][0]][ENT[n][1]]=EN[ENT[n][1]][ENT[n][0]]=n;
  int i,k,t0,t1,t2,kz,n,m;while(fscanf(f,"%7s %7s %d %d %d %d %d %d %d %d",w,nm,&i,&k,&t0,&t1,&t2,&kz,&n,&m)==10){if(w[0]!='E')abort();
    int ch=!strcmp(nm,"I")?0:!strcmp(nm,"0")?1:2;Chart&C=CH[ch];Item E;E.n=EN[i][k];E.kz=kz;std::array<int,3> ta={t0,t1,t2};E.tau=-1;
    for(size_t q=0;q<C.tau.size();++q)if(C.tau[q]==ta)E.tau=q;if(E.tau<0){E.tau=C.tau.size();C.tau.push_back(ta);}
    for(int q=0;q<m;++q){long ex;double l,h;if(fscanf(f,"%7s %ld %la %la",w,&ex,&l,&h)!=4||w[0]!='D')abort();E.sp.push_back({ex,mk(l,h)});}
    for(int q=0;q<n;++q){long v[7];double l,h;for(int b=0;b<7;++b)if(fscanf(f,"%ld",&v[b])!=1)abort();if(fscanf(f,"%la %la",&l,&h)!=2)abort();
      Tm t;t.c=mk(l,h);t.t=getk(C.mt,C.T,std::array<int,2>{(int)v[3],(int)v[4]});
      if(ch==0){t.u=getk(C.mu,C.U,std::array<long,3>{v[0],v[5],v[6]});t.g=getk(C.mg,C.G,std::array<long,3>{v[1],v[2],0});}
      else{t.u=getk(C.mu,C.U,std::array<long,3>{v[0],v[2],0});t.g=getk(C.mg,C.G,std::array<long,3>{v[1],v[5],v[6]});}
      if(v[0]<0){E.negk.push_back({v[0],v[1],v[2],v[3],v[4],v[5],v[6]});E.negc.push_back(t.c);}
      E.tm.push_back(t);}
    std::sort(E.tm.begin(),E.tm.end(),[](const Tm&a,const Tm&b){return a.g!=b.g?a.g<b.g:a.t<b.t;});C.it.push_back(E);}
  fclose(f);}
// ---------------------------------------------------------------- jets in (xi,eta) of all items and of the functions L_tau
// mode 0: normal box. mode 1: limit strip, only terms with exponent 0 of S. mode 2: limit strip, only terms with positive exponent, S^E in [0,Smax^(E-0.067 E1)].
static bool eval(const Chart&C,int ch,I t0,double h1,I p0,double h2,int mode,std::vector<J2>&out,std::vector<J2>&Lt){
  I H1=pt(h1),H2=pt(h2);bool tail=mode>0;
  auto Sp=[&](long E){J1 r=z1();I e=rat(E,1000);if(tail){if(E==0)r[0]=pt(1);else if(E>0)r[0]=mk(0,hi(iexp(e*pt(hi(t0)))));return r;}
    r[0]=iexp(e*t0);I q=e*H1;for(int k=1;k<=D;++k)r[k]=r[k-1]*q*inv(pt(k));return r;};
  J1 S=Sp(1000),S2=Sp(2000),c=z1(),s=z1(),one=z1();one[0]=pt(1);I c0=icos(p0),s0=isin(p0),w=pt(1);
  for(int k=0;k<=D;++k){if(k)w=w*H2*inv(pt(k));I dc=(k%4==0)?c0:(k%4==1)?-s0:(k%4==2)?-c0:s0,ds=(k%4==0)?s0:(k%4==1)?c0:(k%4==2)?-s0:-c0;c[k]=dc*w;s[k]=ds*w;}
  std::vector<J1> T(C.T.size());std::vector<J2> G(C.G.size());
  {std::vector<J1> pc(5),ps(5);pc[0]=one;ps[0]=one;for(int i=1;i<5;++i){pc[i]=mul(pc[i-1],c);ps[i]=mul(ps[i-1],s);}for(size_t i=0;i<T.size();++i)T[i]=mul(pc.at(C.T[i][0]),ps.at(C.T[i][1]));}
  // U tables: for slope E1 (first component of tau) in tail mode 2 the exponent is lowered by 67*E1
  std::map<long,J1> SE;auto SPOW=[&](long E)->const J1&{auto it=SE.find(E);if(it==SE.end())it=SE.emplace(E,Sp(E)).first;return it->second;};
  J2 rr=z2(),DD=z2(),logC,logB;
  {J1 S2s=S;double sg=(ch==0)?2.0:-2.0;for(auto&x:S2s)x=x*pt(sg);rr=outer(S2s,c);rr[0]=rr[0]+pt(1);for(int k=0;k<=D;++k)rr[IX[k][0]]=rr[IX[k][0]]+S2[k];}
  if(!(lo(rr[0])>0))return false;
  logB=logj(rr);for(auto&x:logB)x=x*pt(0.5);
  std::vector<J1> UF(C.U.size());                  // the factor of U without the power of S
  if(ch==0){
    J1 q=S2;q[0]=q[0]+pt(1);J1 X=powj(q,rat(-1,2)),y=powj(q,rat(1,2));y[0]=y[0]+pt(1);J1 Y=powj(y,pt(-1));
    std::vector<J1> pX(14),pY(5);pX[0]=one;pY[0]=one;for(int i=1;i<14;++i)pX[i]=mul(pX[i-1],X);for(int i=1;i<5;++i)pY[i]=mul(pY[i-1],Y);
    for(size_t i=0;i<UF.size();++i)UF[i]=mul(pX.at(C.U[i][1]),pY.at(C.U[i][2]));
    J2 cc=rr;cc[0]=cc[0]+pt(1);for(auto&x:cc)x=x*pt(0.5);logC=logj(cc);
    std::map<long,J2> a,b;for(size_t i=0;i<G.size();++i){long e1=C.G[i][0],e2=C.G[i][1];if(!a.count(e1))a[e1]=powj(rr,rat(e1,2000));if(!b.count(e2))b[e2]=powj(cc,rat(e2,2000));G[i]=mul(a[e1],b[e2]);}
    J2 q2=z2();for(int k=0;k<=D;++k){q2[IX[0][k]]=q2[IX[0][k]]+pt(2)*c[k];q2[IX[k][0]]=q2[IX[k][0]]+S[k];}
    J2 w2=mul(q2,outer(S,one));
    if(mag(w2[0])<=0.05){const int K=40;I be=rat(EE,2000);std::vector<I> bi(K+1);bi[0]=pt(1);for(int k=1;k<=K;++k)bi[k]=bi[k-1]*(be-pt(k-1))*inv(pt(k));
      std::array<I,D+1> F;for(int j=0;j<=D;++j){I sm=pt(0);for(int k=K;k>=j+1;--k){double bn=1;for(int m=1;m<=j;++m)bn=bn*(k-1-j+m)/m;bn=std::nearbyint(bn);sm=sm*w2[0]+bi[k]*pt(bn);}F[j]=sm+pm(1e-22);}
      J2 dl=w2;dl[0]=pt(0);J2 B=z2();for(int j=D;j>=0;--j){B=mul(B,dl);B[0]=B[0]+F[j];}DD=mul(q2,B);}
    else{if(tail)return false;J2 Pe=powj(rr,rat(EE,2000));Pe[0]=Pe[0]-pt(1);DD=mul(Pe,outer(Sp(-1000),one));}
  }else{
    J1 cc=S2;cc[0]=cc[0]+pt(1);for(auto&x:cc)x=x*pt(0.5);logC=logj(outer(cc,one));std::map<long,J1> cg;
    for(size_t i=0;i<UF.size();++i){auto&k=C.U[i];if(!cg.count(k[1]))cg[k[1]]=powj(cc,rat(k[1],2000));UF[i]=cg[k[1]];}
    J2 q=rr;if(ch==1)q[0]=q[0]+pt(1);else for(int k=0;k<=D;++k)q[IX[k][0]]=q[IX[k][0]]+S2[k];
    J2 X=powj(q,rat(-1,2)),y=powj(q,rat(1,2));if(ch==1)y[0]=y[0]+pt(1);else for(int k=0;k<=D;++k)y[IX[k][0]]=y[IX[k][0]]+S[k];J2 Y=powj(y,pt(-1));
    std::vector<J2> pX(14),pY(5);pX[0]=z2();pX[0][0]=pt(1);pY[0]=pX[0];for(int i=1;i<14;++i)pX[i]=mul(pX[i-1],X);for(int i=1;i<5;++i)pY[i]=mul(pY[i-1],Y);
    std::map<long,J2> a;for(size_t i=0;i<G.size();++i){auto&k=C.G[i];if(!a.count(k[0]))a[k[0]]=powj(rr,rat(k[0],2000));G[i]=mul(mul(a[k[0]],pX.at(k[1])),pY.at(k[2]));}
  }
  std::vector<J1> U0(C.U.size()),U1(C.U.size());bool need1=false;for(auto&t:C.tau)if(t[0]!=0)need1=true;
  for(size_t i=0;i<U0.size();++i){long E=C.U[i][0];
    auto pick=[&](long e1)->J1{if(mode==0)return mul(SPOW(E),UF[i]);if(mode==1)return (E==0&&e1==0)?UF[i]:z1();if(E<=0)return z1();long E2=E-67*e1;if(E2<=0)abort();return mul(SPOW(E2),UF[i]);};
    U0[i]=pick(0);if(need1)U1[i]=(mode==0)?U0[i]:(E>67?pick(1):z1());}
  out.assign(C.it.size(),z2());
  for(size_t n=0;n<C.it.size();++n){const Item&E=C.it[n];int e1=C.tau[E.tau][0];if(e1!=0&&e1!=1)abort();const std::vector<J1>&U=e1?U1:U0;J2 acc=z2();size_t i=0;
    if(e1&&mode==2)for(auto&x:E.tm)if(C.U[x.u][0]<=67)abort();
    while(i<E.tm.size()){int g=E.tm[i].g;J2 in=z2();while(i<E.tm.size()&&E.tm[i].g==g){int t=E.tm[i].t;J1 sm=z1();
        while(i<E.tm.size()&&E.tm[i].g==g&&E.tm[i].t==t){auto&x=E.tm[i];for(int k=0;k<=D;++k)sm[k]=sm[k]+x.c*U[x.u][k];++i;}
        for(int q=0;q<NC;++q)in[q]=in[q]+sm[IA[q]]*T[t][IB[q]];}
      J2 a=mul(in,G[g]);for(int q=0;q<NC;++q)acc[q]=acc[q]+a[q];}
    for(auto&x:E.sp){if(mode==1&&x.first!=0)continue;if(mode==2&&x.first==0)continue;J1 e0=z1();e0[0]=x.second;J2 a=mul(DD,outer(SPOW(x.first),e0));for(int q=0;q<NC;++q)acc[q]=acc[q]+a[q];}
    if(mode==2&&E.negk.size()){ // terms r^(-0.2)*coef; the sum of all coefficients over tau is 0 for every power of z (checked exactly in gen11.py)
      long E0=E.negk[0][0];I b=pt(0);for(size_t q=0;q<E.negk.size();++q){auto&k=E.negk[q];if(k[0]!=E0||k[6]!=0)abort();
        b=b+pt(mag(E.negc[q]))*(rat(6*(labs(k[1])+labs(k[2])),2000)+pt(4.0*labs(k[5]))+pt(1));}
      I v=iexp(rat(E0+1000,1000)*pt(hi(t0)))*b;acc[0]=acc[0]+pm(hi(v));}
    out[n]=acc;}
  Lt.assign(C.tau.size(),z2());
  for(size_t q=0;q<C.tau.size();++q){auto&t=C.tau[q];for(int k=0;k<NC;++k)Lt[q][k]=pt(t[1])*logB[k]+pt(t[2])*logC[k];
    if(t[0]&&!tail){Lt[q][0]=Lt[q][0]+pt(t[0])*t0;Lt[q][IX[1][0]]=Lt[q][IX[1][0]]+pt(t[0])*H1;}}
  return true;}
// ---------------------------------------------------------------- coefficients of sigma^l (l=0..LZ) for a z-interval with base z (point or interval) and half size hz
typedef std::vector<std::array<J2,9>> Pol;          // [l][entry]
static void assemble(const Chart&C,const std::vector<J2>&N,const std::vector<J2>&Lt,I z,double hz,int l0,int l1,Pol&P){
  int nt=C.tau.size();I sg=G0+G1*z,HZ=pt(hz);std::vector<std::vector<J2>> Ps(nt);
  for(int t=0;t<nt;++t){bool triv=C.tau[t][0]==0&&C.tau[t][1]==0&&C.tau[t][2]==0;Ps[t].assign(LZ+1,z2());
    if(triv){Ps[t][0][0]=pt(1);continue;}
    J2 A,B;for(int k=0;k<NC;++k){A[k]=sg*Lt[t][k];B[k]=G1*HZ*Lt[t][k];}Ps[t][0]=expj(A);for(int l=1;l<=l1;++l){Ps[t][l]=mul(Ps[t][l-1],B);for(auto&x:Ps[t][l])x=x*inv(pt(l));}}
  I zp[5];zp[0]=pt(1);for(int k=1;k<5;++k)zp[k]=zp[k-1]*z;I hp[5];hp[0]=pt(1);for(int k=1;k<5;++k)hp[k]=hp[k-1]*HZ;const double BIN[5][5]={{1},{1,1},{1,2,1},{1,3,3,1},{1,4,6,4,1}};
  std::vector<std::vector<std::array<J2,4>>> K(nt,std::vector<std::array<J2,4>>(9));std::vector<std::vector<std::array<bool,4>>> used(nt,std::vector<std::array<bool,4>>(9,{false,false,false,false}));
  for(auto&a:K)for(auto&b:a)for(auto&c:b)c=z2();
  for(size_t n=0;n<C.it.size();++n){auto&E=C.it[n];if(E.kz>3)abort();for(int l=0;l<=E.kz&&l<=l1;++l){I f=pt(BIN[E.kz][l])*zp[E.kz-l]*hp[l];for(int q=0;q<NC;++q)K[E.tau][E.n][l][q]=K[E.tau][E.n][l][q]+f*N[n][q];used[E.tau][E.n][l]=true;}}
  for(int l=l0;l<=l1;++l)for(int e=0;e<9;++e){J2 a=z2();for(int t=0;t<nt;++t){bool triv=C.tau[t][0]==0&&C.tau[t][1]==0&&C.tau[t][2]==0;for(int b=0;b<=l&&b<4;++b)if(used[t][e][b]){
        if(triv){if(l==b)for(int q=0;q<NC;++q)a[q]=a[q]+K[t][e][b][q];}else{J2 c=mulT(Ps[t][l-b],K[t][e][b],DL[l]);for(int q=0;q<CNT[DL[l]];++q)a[q]=a[q]+c[q];}}}
      P[l][e]=a;}}
// ---------------------------------------------------------------- positivity test
static bool test(const Pol&M,double*sd,double&marg){
  double A[4][4],L[4][4]={},R[4][4]={};sd[0]=sd[1]=sd[2]=1;for(int i=0;i<4;++i)for(int k=0;k<4;++k){int n=EN[i][k];A[i][k]=n<0?0.:0.5*(hi(M[0][n][0])+lo(M[0][n][0]));if(!std::isfinite(A[i][k]))return false;}
  for(int i=0;i<4;++i)for(int k=0;k<=i;++k){double s=A[i][k];for(int j=0;j<k;++j)s-=L[i][j]*L[k][j];if(i==k){if(!(s>1e-9*A[i][i]))return false;L[i][i]=std::sqrt(s);}else L[i][k]=s/L[k][k];}
  for(int i=0;i<4;++i){R[i][i]=1/L[i][i];for(int k=0;k<i;++k){double s=0;for(int j=k;j<i;++j)s-=L[i][j]*R[j][k];R[i][k]=s/L[i][i];}}
  I E0[4][4];double B[4][4]={};sd[0]=sd[1]=sd[2]=0;
  for(int l=0;l<=LZ;++l)for(int c=0;c<CNT[DL[l]];++c){I X[4][4],Y[4][4];for(int i=0;i<4;++i)for(int k=0;k<4;++k)X[i][k]=EN[i][k]<0?pt(0):M[l][EN[i][k]][c];
    for(int i=0;i<4;++i)for(int k=0;k<4;++k){Y[i][k]=pt(0);for(int j=0;j<=i;++j)Y[i][k]=Y[i][k]+pt(R[i][j])*X[j][k];}
    int dg=IA[c]+IB[c]+l;for(int i=0;i<4;++i)for(int k=0;k<=i;++k){I z=pt(0);for(int j=0;j<=k;++j)z=z+Y[i][j]*pt(R[k][j]);if(dg==0)E0[i][k]=z;else{double m=mag(z);B[i][k]+=m;double f=m/dg;sd[0]+=f*IA[c];sd[1]+=f*IB[c];sd[2]+=f*l;}}}
  marg=1e9;for(int i=0;i<4;++i){double d=E0[i][i].n+B[i][i];for(int k=0;k<4;++k)if(k!=i){int a=std::max(i,k),b=std::min(i,k);d+=mag(E0[a][b])+B[a][b];}if(!(d<0))return false;marg=std::min(marg,-d);}
  return true;}
struct Stat{long ok=0,skip=0,fail=0,ev=0,zt=0;double mh1=9,mh2=9,mhz=9,marg=9;};
struct ZI{double a,b;};
static bool polz(const Chart&C,const std::vector<J2>&Nc,const std::vector<J2>&Nb,const std::vector<J2>&Lc,const std::vector<J2>&Lb,ZI zi,Pol&P){
  double zc=0.5*(zi.a+zi.b),hz=std::max(std::max(zi.b-zc,-(zi.a-zc)),std::max(zc-zi.a,-(zc-zi.b)));Pol Q(LZ+1),Q2(LZ+1);
  assemble(C,Nc,Lc,pt(zc),hz,0,LZ-1,P);assemble(C,Nb,Lb,pt(zc),hz,0,LZ-1,Q);
  assemble(C,Nc,Lc,mk(zi.a,zi.b),hz,LZ,LZ,P);assemble(C,Nb,Lb,mk(zi.a,zi.b),hz,LZ,LZ,Q);
  for(int l=0;l<=LZ;++l)for(int e=0;e<9;++e)for(int c=(DL[l]>0?CNT[DL[l]-1]:0);c<CNT[DL[l]];++c)P[l][e][c]=Q[l][e][c];
  return true;}
static void rec(const Chart&C,int ch,double ta,double tb,double pa,double pb,std::vector<ZI> zl,int dep,Stat&S){
  double tc=0.5*(ta+tb),pc=0.5*(pa+pb),h1=std::max(std::max(tb-tc,-(ta-tc)),tc-ta),h2=std::max(std::max(pb-pc,-(pa-pc)),pc-pa);I T=mk(ta,tb),Pp=mk(pa,pb);
  if(ch!=0){I s=iexp(T),c=icos(Pp);I a=pt(1)-pt(2)*s*c+s*s;double u=hi(a);if(ch==2){I b=a*inv(s*s);u=hi(b);}if(u<0.25){S.skip++;return;}}
  std::vector<J2> Nc,Nb,Lc,Lb;std::vector<ZI> rest;double tot[3]={0,0,0};S.ev++;
  if(eval(C,ch,pt(tc),h1,pt(pc),h2,0,Nc,Lc)&&eval(C,ch,T,h1,Pp,h2,0,Nb,Lb)){Pol P(LZ+1);
    while(!zl.empty()){ZI z=zl.back();zl.pop_back();double sd[3],mg;S.zt++;polz(C,Nc,Nb,Lc,Lb,z,P);
      if(test(P,sd,mg)){S.ok++;S.mh1=std::min(S.mh1,h1);S.mh2=std::min(S.mh2,h2);S.mhz=std::min(S.mhz,0.5*(z.b-z.a));S.marg=std::min(S.marg,mg);continue;}
      double m=std::max(sd[0],sd[1]);if(sd[2]>0.6*m&&z.b-z.a>1./300){double c=0.5*(z.a+z.b);zl.push_back({z.a,c});zl.push_back({c,z.b});}
      else{rest.push_back(z);for(int q=0;q<3;++q)tot[q]+=sd[q];}}
  }else{rest=zl;tot[0]=h1;tot[1]=h2;}
  if(rest.empty())return;
  if(dep==0){S.fail+=rest.size();for(auto&z:rest)fprintf(stderr,"FAIL chart %s t=[%.17g,%.17g] angle=[%.17g,%.17g] z=[%g,%g]\n",C.name.c_str(),ta,tb,pa,pb,z.a,z.b);return;}
  if(tot[0]>tot[1]){rec(C,ch,ta,tc,pa,pb,rest,dep-1,S);rec(C,ch,tc,tb,pa,pb,rest,dep-1,S);}else{rec(C,ch,ta,tb,pa,pc,rest,dep-1,S);rec(C,ch,ta,tb,pc,pb,rest,dep-1,S);}}
static void rectail(const Chart&C,int ch,double tm,double pa,double pb,std::vector<ZI> zl,int dep,Stat&S){
  double pc=0.5*(pa+pb),h2=std::max(std::max(pb-pc,-(pa-pc)),pc-pa);std::vector<J2> Nc,Nb,Lc,Lb,Np,Lp;std::vector<ZI> rest;S.ev++;I Pp=mk(pa,pb);
  if(eval(C,ch,pt(tm),0,pt(pc),h2,1,Nc,Lc)&&eval(C,ch,pt(tm),0,Pp,h2,1,Nb,Lb)&&eval(C,ch,pt(tm),0,Pp,h2,2,Np,Lp)){Pol P(LZ+1),Q(LZ+1);
    while(!zl.empty()){ZI z=zl.back();zl.pop_back();double sd[3],mg;S.zt++;polz(C,Nc,Nb,Lc,Lb,z,P);
      assemble(C,Np,Lp,mk(z.a,z.b),0,0,0,Q);for(int e=0;e<9;++e)P[0][e][0]=P[0][e][0]+Q[0][e][0];   // terms with positive exponent: range over the whole box
      if(test(P,sd,mg)){S.ok++;S.mh2=std::min(S.mh2,h2);S.mhz=std::min(S.mhz,0.5*(z.b-z.a));S.marg=std::min(S.marg,mg);continue;}
      if(sd[2]>0.6*sd[1]&&z.b-z.a>1./300){double c=0.5*(z.a+z.b);zl.push_back({z.a,c});zl.push_back({c,z.b});}else rest.push_back(z);}
  }else rest=zl;
  if(rest.empty())return;if(dep==0){S.fail+=rest.size();fprintf(stderr,"FAIL strip chart %s angle=[%.17g,%.17g]\n",C.name.c_str(),pa,pb);return;}
  rectail(C,ch,tm,pa,pc,rest,dep-1,S);rectail(C,ch,tm,pc,pb,rest,dep-1,S);}
static void addst(Stat&a,const Stat&S){a.ok+=S.ok;a.skip+=S.skip;a.fail+=S.fail;a.ev+=S.ev;a.zt+=S.zt;a.mh1=std::min(a.mh1,S.mh1);a.mh2=std::min(a.mh2,S.mh2);a.mhz=std::min(a.mhz,S.mhz);a.marg=std::min(a.marg,S.marg);}
#ifndef NOMAIN
int main(int ac,char**av){init();load(av[1]);EE=atol(av[2]);int only=ac>3?atoi(av[3]):-1;double tlo=ac>4?atof(av[4]):-1e9,thi=ac>5?atof(av[5]):1e9;
  const double PI1=0x1.921fb54442d19p+1,TT[3]={-80,-80,-150},TE[3]={-0.693,0,0};std::vector<ZI> zz;for(int i=0;i<4;++i)zz.push_back({-1+0.5*i,-0.5+0.5*i});
  for(int ch=0;ch<3;++ch){if(only>=0&&ch!=only)continue;Chart&C=CH[ch];std::vector<std::array<double,4>> bx;const int NP=8;double t=TT[ch];
    while(t<TE[ch]){double u=std::min(t+(t<-6?1.0:0.25),TE[ch]);if(u>tlo&&t<thi)for(int p=0;p<NP;++p)bx.push_back({t,u,PI1*p/NP,p==NP-1?PI1:PI1*(p+1)/NP});t=u;}
    Stat tot;double t0=omp_get_wtime();
    #pragma omp parallel
    {fesetround(FE_UPWARD);Stat S;
      #pragma omp for schedule(dynamic,1)
      for(int i=(int)bx.size()-1;i>=0;--i){Stat Q;rec(C,ch,bx[i][0],bx[i][1],bx[i][2],bx[i][3],zz,40,Q);addst(S,Q);
        #pragma omp critical
        {printf("box chart %s t=[%.17g,%.17g] angle=[%.17g,%.17g] s in J: verified %ld skipped %ld failed %ld\n",C.name.c_str(),bx[i][0],bx[i][1],bx[i][2],bx[i][3],Q.ok,Q.skip,Q.fail);fflush(stdout);}}
      #pragma omp critical
      addst(tot,S);}
    printf("SUMMARY chart %s: initial boxes %zu, verified boxes (t,angle,s) %ld, skipped (r<1/2) %ld, failed %ld, evaluations %ld, tests %ld; smallest half sizes t %.3g angle %.3g z %.3g; smallest margin %.3g; time %.1f s\n",C.name.c_str(),bx.size(),tot.ok,tot.skip,tot.fail,tot.ev,tot.zt,tot.mh1,tot.mh2,tot.mhz,tot.marg,omp_get_wtime()-t0);
    if(ac<=4){fesetround(FE_UPWARD);Stat S;for(int p=0;p<NP;++p)rectail(C,ch,TT[ch],PI1*p/NP,p==NP-1?PI1:PI1*(p+1)/NP,zz,30,S);
      printf("SUMMARY chart %s limit strip (small variable <= exp(%g)): verified %ld, failed %ld; smallest half sizes angle %.3g z %.3g; smallest margin %.3g\n",C.name.c_str(),TT[ch],S.ok,S.fail,S.mh2,S.mhz,S.marg);}
    fflush(stdout);}
}
#endif
