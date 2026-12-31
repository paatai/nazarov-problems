// Curated by Paata Ivanisvili
// Rigorous lower bound of E(s) = int int lam b_1^(s'-1) da_1 db_1 (R12: lam; R13: lam^) for all s in an interval, together with H > 0, G > 0 everywhere.
// Taylor models in (xi,eta,sigma): polynomial with interval coefficients + remainder; s = s_m+h_m z, z = z_c+h_z sigma.
// g++ -O2 -march=native -frounding-math -ffp-contract=off -fopenmp -o cert12 cert12.cpp ; ./cert12 terms zmin zmax nz tol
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
#define LZ 3
#endif
const int D=DEG,NC=(D+1)*(D+2)/2; constexpr int n3(){int n=0;for(int l=0;l<=LZ;++l)n+=(D-l+1)*(D-l+2)/2;return n;} const int N3=n3();
typedef std::array<I,NC> J2; struct TM{std::array<I,N3> c;double r;};
static int IX[D+1][D+1],IA[NC],IB[NC]; static int Ti[N3],Tj[N3],Tl[N3],Td[N3],T0[LZ+1];
struct P2{int b,c;}; static std::vector<P2> ML[NC],M3[N3],RC[N3]; struct RT{int g,a,s;}; static std::vector<std::vector<RT>> PT; static std::vector<int> ORD;
static const I PI=mk(0x1.921fb54442d18p+1,0x1.921fb54442d19p+1); static const I ZERO=I{0,0};
static bool isz(I a){return a.n==0&&a.h==0;}
static void init(){int c=0;for(int k=0;k<=D;++k)for(int i=0;i<=k;++i){IX[i][k-i]=c;IA[c]=i;IB[c]=k-i;++c;}
  for(int a=0;a<NC;++a)for(int b=0;b<NC;++b)if(IA[a]+IB[a]+IA[b]+IB[b]<=D)ML[a].push_back({b,IX[IA[a]+IA[b]][IB[a]+IB[b]]});
  PT.resize(NC);for(int t=1;t<NC;++t)for(int g=1;g<=t;++g){int i=IA[t]-IA[g],j=IB[t]-IB[g];if(i>=0&&j>=0)PT[t].push_back({g,IX[i][j],IA[g]+IB[g]});}
  int n=0;for(int l=0;l<=LZ;++l){T0[l]=n;for(int q=0;q<NC&&IA[q]+IB[q]<=D-l;++q){Ti[n]=IA[q];Tj[n]=IB[q];Tl[n]=l;Td[n]=IA[q]+IB[q]+l;++n;}}
  auto id=[&](int i,int j,int l){return T0[l]+IX[i][j];};
  for(int a=0;a<N3;++a)for(int b=0;b<N3;++b)if(Td[a]+Td[b]<=D&&Tl[a]+Tl[b]<=LZ){int k=id(Ti[a]+Ti[b],Tj[a]+Tj[b],Tl[a]+Tl[b]);M3[a].push_back({b,k});if(a!=0)RC[k].push_back({a,b});}
  for(int d=0;d<=D;++d)for(int a=0;a<N3;++a)if(Td[a]==d)ORD.push_back(a);}
// ---------------- jets in (xi,eta)
static J2 z2(){J2 r;r.fill(ZERO);return r;} static J2 cst(I a){J2 r=z2();r[0]=a;return r;}
static J2 mul(const J2&a,const J2&b){J2 r=z2();for(int x=0;x<NC;++x){if(isz(a[x]))continue;I u=a[x];for(auto&p:ML[x])r[p.c]=r[p.c]+u*b[p.b];}return r;}
static J2 add(const J2&a,const J2&b){J2 r;for(int c=0;c<NC;++c)r[c]=a[c]+b[c];return r;} static J2 scl(I k,const J2&a){J2 r;for(int c=0;c<NC;++c)r[c]=isz(a[c])?ZERO:k*a[c];return r;}
static J2 powj(const J2&f,I be){J2 g;g[0]=iexp(be*ilog(f[0]));I fi=inv(f[0]);for(int t=1;t<NC;++t){int k=IA[t]+IB[t];I s=ZERO;for(auto&q:PT[t])if(!isz(f[q.g]))s=s+(be*pt(q.s)-pt(k-q.s))*f[q.g]*g[q.a];g[t]=isz(s)?ZERO:s*fi*inv(pt(k));}return g;}
static J2 logj(const J2&f){J2 g;g[0]=ilog(f[0]);I fi=inv(f[0]);for(int t=1;t<NC;++t){int k=IA[t]+IB[t];I s=pt(k)*f[t];for(auto&q:PT[t])if(q.g!=t&&!isz(f[q.a]))s=s-pt(q.s)*g[q.g]*f[q.a];g[t]=isz(s)?ZERO:s*fi*inv(pt(k));}return g;}
static J2 expj(const J2&f){J2 g;g[0]=iexp(f[0]);for(int t=1;t<NC;++t){int k=IA[t]+IB[t];I s=ZERO;for(auto&q:PT[t])if(!isz(f[q.g]))s=s+pt(q.s)*f[q.g]*g[q.a];g[t]=isz(s)?ZERO:s*inv(pt(k));}return g;}
static void trig(I v,I h,J2&c,J2&s){c=z2();s=z2();I c0=icos(v),s0=isin(v),w=pt(1);for(int k=0;k<=D;++k){if(k)w=w*h*inv(pt(k));I dc=(k%4==0)?c0:(k%4==1)?-s0:(k%4==2)?-c0:s0,ds=(k%4==0)?s0:(k%4==1)?c0:(k%4==2)?-s0:-c0;c[IX[0][k]]=dc*w;s[IX[0][k]]=ds*w;}}
static J2 sinc(I v,I h){J2 r=z2();I w=pt(1);for(int j=0;j<=D;++j){if(j)w=w*h;I s=ZERO;for(int k=20;2*k>=j;--k){double b=1;for(int m=1;m<=j;++m)b=b*(2*k-j+m)/m;b=std::nearbyint(b);I f=pt(1);for(int m=2;m<=2*k+1;++m)f=f*inv(pt(m));I p=pt(1);for(int m=0;m<2*k-j;++m)p=p*v;I t=pt(b)*f*p;s=(k%2)?s-t:s+t;}r[IX[0][j]]=(s+pm(1e-22))*w;}return r;} // |v|<=1.6
static J2 lin(I a,I h,int dir){J2 r=z2();r[0]=a;r[dir?IX[0][1]:IX[1][0]]=h;return r;}
// ---------------- Taylor models
static TM tz(){TM r;r.c.fill(ZERO);r.r=0;return r;} static TM tcon(I a){TM r=tz();r.c[0]=a;return r;}
static double trng(const TM&a){double s=a.r;for(auto&x:a.c)s+=mag(x);return s;}
static TM tadd(const TM&a,const TM&b){TM r;for(int n=0;n<N3;++n)r.c[n]=a.c[n]+b.c[n];r.r=a.r+b.r;return r;} static TM tsub(const TM&a,const TM&b){TM r;for(int n=0;n<N3;++n)r.c[n]=a.c[n]-b.c[n];r.r=a.r+b.r;return r;}
static TM tscl(I k,const TM&a){TM r;for(int n=0;n<N3;++n)r.c[n]=k*a.c[n];r.r=mag(k)*a.r;return r;}
static TM tmul(const TM&a,const TM&b){TM r=tz();double A[D+1][LZ+1]={},B[D+1][LZ+1]={},sa=0,sb=0,o=0;
  for(int x=0;x<N3;++x){double m=mag(a.c[x]);if(m!=0){A[Td[x]][Tl[x]]+=m;I u=a.c[x];for(auto&p:M3[x])r.c[p.c]=r.c[p.c]+u*b.c[p.b];}B[Td[x]][Tl[x]]+=mag(b.c[x]);}
  for(int d=0;d<=D;++d)for(int l=0;l<=LZ;++l){sa+=A[d][l];sb+=B[d][l];}
  for(int d=0;d<=D;++d)for(int l=0;l<=LZ&&l<=d;++l)if(A[d][l]>0)for(int e=0;e<=D;++e)for(int m=0;m<=LZ&&m<=e;++m)if(d+e>D||l+m>LZ)o+=A[d][l]*B[e][m];
  r.r=o+a.r*sb+b.r*sa+a.r*b.r;return r;}
// reciprocal; ok=false if the model does not prove f>0 on the box
static TM trec(const TM&f,bool&ok){double m[N3],g[N3];for(int n=0;n<N3;++n)m[n]=0.5*(hi(f.c[n])+lo(f.c[n]));TM r=tz();if(!(f.c[0].n+f.r<0)||!std::isfinite(m[0])){ok=false;return r;}
  g[0]=1/m[0];for(int q=1;q<N3;++q){int n=ORD[q];double s=0;for(auto&p:RC[n])s+=m[p.b]*g[p.c];g[n]=-g[0]*s;} // RC: b=n1 (non-constant), c=n2
  double G=0;for(int n=0;n<N3;++n){r.c[n]=pt(g[n]);G+=std::fabs(g[n]);}TM e=tmul(f,r);e.c[0]=e.c[0]-pt(1);double ep=trng(e);if(!(ep<0.9)){ok=false;return r;}r.r=G*ep/(-(ep-1));return r;}
typedef std::array<J2,LZ+1> Pol;
// ---------------- term lists
struct Tmm{int in;I c;};struct Gp{int out;std::vector<Tmm> t;};struct Item{int e,tau,kz;std::vector<Gp> g;};
struct List{std::vector<std::array<long,3>> U;std::vector<std::array<long,5>> G;std::map<std::array<long,3>,int> mu;std::map<std::array<long,5>,int> mg;std::vector<Item> it;std::vector<std::array<int,3>> tau;long w[5];int ws[5];bool outU;};
static List LS[3];static I SM,HM,S1;static long s1i,EE;static int MODE;static const long ONE=100000;
static const int ENT[12][2]={{0,0},{1,1},{2,2},{3,3},{0,2},{1,2},{0,3},{1,3},{2,3},{0,4},{1,4},{2,4}};static int NE;
static int chn(const char*s){return !strcmp(s,"I")?0:!strcmp(s,"0")?1:2;}
static void load(const char*fn){FILE*f=fopen(fn,"r");if(!f)abort();char w[8],nm[8];double a,b,c,d;if(fscanf(f,"%7s %la %la %la %la %ld %ld %d",w,&a,&b,&c,&d,&s1i,&EE,&MODE)!=8)abort();SM=mk(a,b);HM=mk(c,d);S1=rat(s1i,ONE);NE=MODE?12:9;
  struct RawT{int u,g;I c;};
  while(fscanf(f,"%7s %7s",w,nm)==2){List&L=LS[chn(nm)];
    if(w[0]=='W'){for(int i=0;i<5;++i)if(fscanf(f,"%ld %d",&L.w[i],&L.ws[i])!=2)abort();continue;}
    if(w[0]!='E')abort();int i,k,t0,t1,t2,kz,n;if(fscanf(f,"%d %d %d %d %d %d %d",&i,&k,&t0,&t1,&t2,&kz,&n)!=7)abort();Item E;E.kz=kz;E.e=-1;for(int q=0;q<12;++q)if(ENT[q][0]==i&&ENT[q][1]==k)E.e=q;if(E.e<0||kz>3)abort();
    std::array<int,3> ta={t0,t1,t2};E.tau=-1;for(size_t q=0;q<L.tau.size();++q)if(L.tau[q]==ta)E.tau=q;if(E.tau<0){E.tau=L.tau.size();L.tau.push_back(ta);}
    std::vector<RawT> R;bool I0=&L==&LS[0];
    for(int q=0;q<n;++q){long v[8];double l,h;for(int b=0;b<8;++b)if(fscanf(f,"%ld",&v[b])!=1)abort();if(fscanf(f,"%la %la",&l,&h)!=2)abort(); // v: E eb g ic js a b d
      std::array<long,3> uk=I0?std::array<long,3>{v[0],v[5],v[6]}:std::array<long,3>{v[0],v[2],0};std::array<long,5> gk=I0?std::array<long,5>{v[1],v[2],v[3],v[4],v[7]}:std::array<long,5>{v[1],v[5],v[6],v[3],v[4]};
      if(!L.mu.count(uk)){L.mu[uk]=L.U.size();L.U.push_back(uk);}if(!L.mg.count(gk)){L.mg[gk]=L.G.size();L.G.push_back(gk);}R.push_back({L.mu[uk],L.mg[gk],mk(l,h)});}
    L.outU=I0;std::map<int,std::vector<Tmm>> M;for(auto&t:R)M[I0?t.u:t.g].push_back({I0?t.g:t.u,t.c});for(auto&x:M)E.g.push_back({x.first,x.second});L.it.push_back(E);}
  fclose(f);}
// ---------------- cells: 0 Dx(list I) 1 D0(list 0) 2 Dinf(list inf) 3 Q-a(0) 4 Q-b(inf) 5 Q+(inf) 6 T(inf) 7 Ml(0) 8 Mr(0) ; R=2
static const int KL[9]={0,1,2,1,2,2,2,1,1};static const char*KN[9]={"Dx","D0","Dinf","Q-a","Q-b","Q+","T","Ml","Mr"};
struct Box{I ua,ub,va,vb;};static const long SGB=1600; // |s-s_m| <= 0.016
struct Geo{J2 ls,S,co,si,w;bool wok;};  // w: smooth part of the weight ; wok=false: weight only bounded, w[0]=[0,max]
static bool geo(int kind,I u,I h1,I v,I h2,int side,int strip,double S0,Geo&g){J2 ct,st;trig(v,h2,ct,st);g.wok=true;I N=S1+pt(1),half=pt(0.5);
  if(kind<=4){g.co=ct;g.si=st;if(strip){g.ls=z2();g.S=cst(mk(0,S0));}else{g.ls=lin(u,h1,0);g.S=expj(g.ls);}
    if(side==0)g.w=powj(st,S1-pt(1));else{I vp=side>0?v:PI-v;if(vp.n>0)vp.n=0;g.w=powj(sinc(vp,side>0?h2:-h2),S1-pt(1));}return true;}
  J2 U=lin(u,h1,0),V=lin(v,h2,1);
  if(kind==5){J2 q=mul(ct,ct);q[0]=q[0]+pt(3);J2 L=add(powj(q,half),scl(pt(-1),ct)),el=logj(scl(pt(2),L)),t=mul(U,el);t[0]=t[0]-ilog(pt(2));J2 r=expj(t),a1=mul(r,ct),b1=mul(r,st);a1[0]=a1[0]+pt(1);J2 P=add(mul(a1,a1),mul(b1,b1)),lP=scl(half,logj(P));
    g.ls=scl(pt(-1),lP);g.S=expj(g.ls);g.co=mul(a1,g.S);g.si=mul(b1,g.S);J2 w=mul(expj(scl(N,add(t,g.ls))),el);J2 sp;if(side==0)sp=powj(st,S1-pt(1));else sp=powj(sinc(v,h2),S1-pt(1));g.w=mul(w,sp);return true;}
  if(kind==6){J2 q=scl(pt(-1),mul(V,V));q[0]=q[0]+pt(4);J2 lt=scl(half,logj(q)),t=mul(U,lt),b1=expj(t),P=add(mul(V,V),mul(b1,b1)),lP=scl(half,logj(P));g.ls=scl(pt(-1),lP);g.S=expj(g.ls);g.co=mul(V,g.S);g.si=mul(b1,g.S);g.w=mul(expj(add(scl(N,g.ls),scl(S1,t))),lt);return true;}
  J2 a1=scl(half,ct),o=scl(pt(-1),U);o[0]=o[0]+pt(1);J2 hs=scl(half,st),b1=add(mul(hs,o),U);if(kind==8){a1=scl(pt(-1),a1);a1[0]=a1[0]+pt(1);}J2 P=add(mul(a1,a1),mul(b1,b1));if(!(lo(P[0])>0))return false;
  g.ls=scl(half,logj(P));g.S=expj(g.ls);J2 Si=expj(scl(pt(-1),g.ls));g.co=mul(a1,Si);g.si=mul(b1,Si);J2 j=scl(pt(-1),hs);j[0]=j[0]+pt(1);j=mul(j,hs);
  if(lo(b1[0])>0){g.w=mul(mul(expj(scl(-N,g.ls)),powj(b1,S1-pt(1))),j);}else{g.wok=false;double bm=hi(b1[0]);I m=iexp(-N*g.ls[0])*iexp((S1-pt(1))*ilog(pt(bm)))*mk(0,hi(j[0]));g.w=cst(mk(0,hi(m)));}
  return true;}
// ---------------- evaluation of all items (jets) ; strip: S in [0,S0], entry e is divided by S^(eps*cls)
static int cls(int e){return e==3?2:e>=6?1:0;}
static bool eval(int li,const Geo&g,int strip,double S0,long eps,std::vector<J2>&out,std::vector<J2>&Lt,J2&SX,long EX){
  List&L=LS[li];bool I0=li==0;J2 S2=mul(g.S,g.S),rr=scl(pt(I0?2.:-2.),mul(g.S,g.co));rr=add(rr,S2);J2 ww=rr;rr[0]=rr[0]+pt(1);if(!(lo(rr[0])>0))return false;
  J2 lB=scl(pt(0.5),logj(rr)),cc=I0?rr:S2;cc[0]=cc[0]+pt(1);cc=scl(pt(0.5),cc);J2 lC=logj(cc);
  J2 q=I0?S2:rr;if(li<=1)q[0]=q[0]+pt(1);else q=add(q,S2);J2 X=powj(q,rat(-1,2)),y=powj(q,rat(1,2));if(li<=1)y[0]=y[0]+pt(1);else y=add(y,g.S);J2 Y=powj(y,pt(-1));
  std::vector<J2> pX(14),pY(6),pc(8),ps(10);pX[0]=pY[0]=pc[0]=ps[0]=cst(pt(1));for(int i=1;i<14;++i)pX[i]=mul(pX[i-1],X);for(int i=1;i<6;++i)pY[i]=mul(pY[i-1],Y);for(int i=1;i<8;++i)pc[i]=mul(pc[i-1],g.co);for(int i=1;i<10;++i)ps[i]=mul(ps[i-1],g.si);
  J2 DD=z2();
  if(I0){J2 q2=scl(pt(2),g.co);q2=add(q2,g.S);
    if(mag(ww[0])<=0.05){const int K=40;I be=rat(EE,2*ONE);std::vector<I> bi(K+1);bi[0]=pt(1);for(int k=1;k<=K;++k)bi[k]=bi[k-1]*(be-pt(k-1))*inv(pt(k));
      std::array<I,D+1> F;for(int j=0;j<=D;++j){I sm=ZERO;for(int k=K;k>=j+1;--k){double bn=1;for(int m=1;m<=j;++m)bn=bn*(k-1-j+m)/m;bn=std::nearbyint(bn);sm=sm*ww[0]+bi[k]*pt(bn);}F[j]=sm+pm(1e-22);}
      J2 dl=ww;dl[0]=ZERO;J2 B=z2();for(int j=D;j>=0;--j){B=mul(B,dl);B[0]=B[0]+F[j];}DD=mul(q2,B);}
    else{if(strip)return false;J2 Pe=powj(rr,rat(EE,2*ONE));Pe[0]=Pe[0]-pt(1);DD=mul(Pe,expj(scl(pt(-1),g.ls)));}}
  std::map<long,J2> mS,mB,mC,mCi;std::map<std::array<long,2>,J2> mBC;
  auto pS=[&](long E)->const J2&{auto it=mS.find(E);if(it==mS.end())it=mS.emplace(E,E==0?cst(pt(1)):expj(scl(rat(E,ONE),g.ls))).first;return it->second;};
  auto pB=[&](long E)->const J2&{auto it=mB.find(E);if(it==mB.end())it=mB.emplace(E,E==0?cst(pt(1)):expj(scl(rat(E,ONE),lB))).first;return it->second;};
  auto pC=[&](long E)->const J2&{auto it=mC.find(E);if(it==mC.end())it=mC.emplace(E,E==0?cst(pt(1)):expj(scl(rat(E,2*ONE),lC))).first;return it->second;};
  auto Sst=[&](long E)->I{if(E<0)abort();if(E==0)return pt(1);return mk(0,hi(iexp(rat(E,ONE)*ilog(pt(S0)))));};
  size_t nu=L.U.size(),ng=L.G.size();std::vector<J2> UF(nu),GF(ng),UU;
  for(size_t i=0;i<nu;++i){auto&k=L.U[i];UF[i]=I0?mul(pX.at(k[1]),pY.at(k[2])):pC(k[1]);}
  if(!strip){UU.resize(nu);for(size_t i=0;i<nu;++i)UU[i]=mul(pS(L.U[i][0]),UF[i]);}
  for(size_t i=0;i<ng;++i){auto&k=L.G[i];if(I0){std::array<long,2> bc={k[0],k[1]};auto it=mBC.find(bc);if(it==mBC.end())it=mBC.emplace(bc,mul(pB(k[0]),pC(k[1]))).first;J2 a=it->second;if(k[2])a=mul(pc.at(k[2]),a);if(k[3])a=mul(ps.at(k[3]),a);if(k[4]){if(k[4]!=1)abort();a=mul(DD,a);}GF[i]=a;}
    else{J2 a=pB(k[0]);if(k[1])a=mul(pX.at(k[1]),a);if(k[2])a=mul(pY.at(k[2]),a);if(k[3])a=mul(pc.at(k[3]),a);if(k[4])a=mul(ps.at(k[4]),a);GF[i]=a;}}
  out.assign(L.it.size(),z2());
  for(size_t n=0;n<L.it.size();++n){const Item&E=L.it[n];J2 acc=z2();
    if(strip){ // sum first all terms with the same power of S (cancellations), then multiply by the range of the power
      int c=cls(E.e);long lw=c*eps+SGB*std::labs(L.tau[E.tau][0]);std::map<long,J2> by;
      for(auto&g1:E.g)for(auto&t:g1.t){int u=L.outU?g1.out:t.in,v=L.outU?t.in:g1.out;long Ex=L.U[u][0];auto it=by.find(Ex);if(it==by.end())it=by.emplace(Ex,z2()).first;J2 a=mul(UF[u],GF[v]);for(int q1=0;q1<NC;++q1)it->second[q1]=it->second[q1]+t.c*a[q1];}
      for(auto&x:by){I f=Sst(x.first-lw);for(int q1=0;q1<NC;++q1)acc[q1]=acc[q1]+f*x.second[q1];}out[n]=acc;continue;}
    const std::vector<J2>&U=UU;
    for(auto&g1:E.g){J2 in=z2();const std::vector<J2>&T=L.outU?GF:U;for(auto&t:g1.t){const J2&a=T[t.in];for(int q1=0;q1<NC;++q1)in[q1]=in[q1]+t.c*a[q1];}J2 a=mul(L.outU?U[g1.out]:GF[g1.out],in);for(int q1=0;q1<NC;++q1)acc[q1]=acc[q1]+a[q1];}
    out[n]=acc;}
  Lt.assign(L.tau.size()+1,z2());for(size_t t=0;t<L.tau.size();++t){auto&k=L.tau[t];for(int c=0;c<NC;++c)Lt[t][c]=pt(k[1])*lB[c]+pt(k[2])*lC[c]+(strip?ZERO:pt(k[0])*g.ls[c]);}
  int vs=L.ws[3];if(!strip)Lt[L.tau.size()]=scl(pt(-vs),g.ls);          // S^(-vs*sg) for the weight
  SX=EX==0?cst(pt(1)):strip?cst(mk(0,hi(Sst(EX)))):pS(EX);return true;}
// coefficients of sigma^l
static void sgpow(const J2&L,I z,I hz,int l1,Pol&P){J2 A=scl(HM*z,L),B=scl(HM*hz,L);P[0]=expj(A);for(int l=1;l<=l1;++l){P[l]=mul(B,P[l-1]);I k=inv(pt(l));for(auto&x:P[l])x=x*k;}}
static void assemble(const List&L,const std::vector<J2>&N,const std::vector<J2>&Lt,I z,I hz,int l0,int l1,std::vector<Pol>&P){int nt=L.tau.size();std::vector<Pol> Ps(nt);std::vector<char> tr(nt);
  for(int t=0;t<nt;++t){tr[t]=L.tau[t][0]==0&&L.tau[t][1]==0&&L.tau[t][2]==0;if(!tr[t])sgpow(Lt[t],z,hz,l1,Ps[t]);}
  I zp[4],hp[4];zp[0]=hp[0]=pt(1);for(int k=1;k<4;++k){zp[k]=zp[k-1]*z;hp[k]=hp[k-1]*hz;}const double BIN[4][4]={{1},{1,1},{1,2,1},{1,3,3,1}};
  std::vector<std::array<J2,4>> K(nt*NE);std::vector<std::array<char,4>> used(nt*NE,{0,0,0,0});for(auto&a:K)for(auto&b:a)b=z2();
  for(size_t n=0;n<L.it.size();++n){auto&E=L.it[n];for(int l=0;l<=E.kz&&l<=l1;++l){I f=pt(BIN[E.kz][l])*zp[E.kz-l]*hp[l];auto&k=K[E.tau*NE+E.e][l];for(int q=0;q<NC;++q)k[q]=k[q]+f*N[n][q];used[E.tau*NE+E.e][l]=1;}}
  P.resize(NE);for(int e=0;e<NE;++e)for(int l=l0;l<=l1;++l){J2 a=z2();for(int t=0;t<nt;++t)for(int b=0;b<=l&&b<4;++b)if(used[t*NE+e][b]){if(tr[t]){if(b==l)a=add(a,K[t*NE+e][b]);}else a=add(a,mul(Ps[t][l-b],K[t*NE+e][b]));}P[e][l]=a;}}
static TM totm(const Pol&C,const Pol&B){TM r=tz();for(int n=0;n<N3;++n){int l=Tl[n],q=IX[Ti[n]][Tj[n]];I v=Td[n]==D?B[l][q]:C[l][q];double m=0.5*(hi(v)+lo(v));I d=v-pt(m);r.c[n]=pt(m);r.r+=mag(d);}return r;}
struct Acc{I e[LZ+1];double r,ls;Acc(){for(auto&x:e)x=ZERO;r=ls=0;}void ad(const Acc&o){for(int l=0;l<=LZ;++l)e[l]=e[l]+o.e[l];r+=o.r;ls+=o.ls;}}; // ls: bound for the loss from t1^2/G1<=t1^2/G (only relevant for the upper bound)
struct Cfg{int nz;std::vector<double> zc,hz;double tol,tolS;double T[3];};static Cfg CF;
struct Stat{std::vector<Acc> A;long ok=0,ev=0,fail=0,alt=0;double h1=9,h2=9;Stat(){A.resize(CF.nz);}void ad(const Stat&s){for(int i=0;i<CF.nz;++i)A[i].ad(s.A[i]);ok+=s.ok;ev+=s.ev;fail+=s.fail;alt+=s.alt;h1=std::min(h1,s.h1);h2=std::min(h2,s.h2);}};
// moments int_{-1}^{1}(1+x)^(s'-1) x^j dx
static std::vector<I> MU;static void moments(){MU.resize(D+1);for(int j=0;j<=D;++j){I s=ZERO;for(int i=0;i<=j;++i){double b=1;for(int m=1;m<=i;++m)b=b*(j-i+m)/m;b=std::nearbyint(b);I t=pt(b)*iexp((S1+pt(i))*ilog(pt(2)))*inv(S1+pt(i));s=((j-i)%2)?s-t:s+t;}MU[j]=s;}}
struct Models{std::vector<TM> M;TM w,sn,sx;};
static TM lam(const std::vector<TM>&M,const TM&sn,const TM&sx,bool&ok,bool&alt,double&loss,double*G0){ok=true;alt=false;loss=0;TM i0=trec(M[0],ok);if(!ok)return i0;TM i1=trec(M[1],ok);if(!ok)return i1;TM p0=tmul(M[4],i0),p1=tmul(M[5],i1);
  TM G=tsub(tsub(M[2],tmul(p0,M[4])),tmul(p1,M[5]));*G0=0.5*(hi(G.c[0])+lo(G.c[0]));TM iG=trec(G,ok);if(!ok)return iG;TM t0=tsub(tsub(M[8],tmul(p0,M[6])),tmul(p1,M[7]));
  TM r=tsub(tsub(tsub(M[3],tmul(tmul(M[6],M[6]),i0)),tmul(tmul(M[7],M[7]),i1)),tmul(tmul(t0,t0),iG));if(!MODE)return r;
  I n1=(S1-pt(2))/(S1+pt(2));TM t1=tsub(tsub(M[11],tmul(p0,M[9])),tmul(p1,M[10])),t2=tmul(t1,t1);TM q=tadd(tmul(tmul(M[9],M[9]),i0),tmul(tmul(M[10],M[10]),i1));
  TM den=tadd(tmul(sn,G),tscl(pt(2)*S1,tmul(sx,M[1])));bool o2=true;TM id=trec(den,o2);TM tt;if(o2)tt=tmul(tmul(t2,sn),id);
  if(!o2||tt.r>1e-3*trng(r)){TM ta=tmul(t2,iG);double ls=hi(n1)*trng(ta);if(!o2||ls<tt.r){alt=true;loss=ls;tt=ta;}} // upper bound t1^2/G for t1^2/G1
  return tsub(r,tscl(n1,tadd(q,tt)));}
static void scores(const std::vector<TM>&M,double G0,double*sd){auto c0=[&](int e){return 0.5*(hi(M[e].c[0])+lo(M[e].c[0]));};double d[5];d[0]=1/std::sqrt(std::max(c0(0),1e-300));d[1]=1/std::sqrt(std::max(c0(1),1e-300));if(!(G0>0))G0=std::max(c0(2),1e-12)*1e-2;d[2]=1/std::sqrt(G0);
  double q=std::fabs(c0(3));for(int i=0;i<3;++i){q+=c0(6+i)*c0(6+i)*d[i]*d[i];if(MODE)q+=0.2*c0(9+i)*c0(9+i)*d[i]*d[i];}d[3]=d[4]=1/std::sqrt(std::max(q,1e-300));sd[0]=sd[1]=sd[2]=0;
  for(int e=0;e<NE;++e){double f=d[ENT[e][0]]*d[ENT[e][1]];for(int n=1;n<N3;++n){double m=mag(M[e].c[n])*f*Td[n];sd[0]+=m*Ti[n];sd[1]+=m*Tj[n];sd[2]+=m*Tl[n];}}}
static long epsS(int li){long m=1L<<40;for(auto&E:LS[li].it){int c=cls(E.e);if(!c)continue;for(auto&g:E.g){auto up=[&](int u){long v=LS[li].U[u][0]-SGB*std::labs(LS[li].tau[E.tau][0]);m=std::min(m,v/c);};if(LS[li].outU)up(g.out);else for(auto&t:g.t)up(t.in);}}return m;}
static void(*HOOK)(int kind,int zi,int side,bool alt,double loss,const TM&F,const TM&H)=nullptr;
static void rec(int kind,Box B,std::vector<int> zl,int dep,int strip,Stat&S){
  int li=KL[kind];List&L=LS[li];I uc=pt(0.5)*(B.ua+B.ub),h1=strip?ZERO:pt(0.5)*(B.ub-B.ua),vc=pt(0.5)*(B.va+B.vb),h2=pt(0.5)*(B.vb-B.va);I ub=hull(B.ua,B.ub),vb=hull(B.va,B.vb);
  int side=0;if(kind<=5){if(B.va.n==0&&B.va.h==0)side=1;else if(kind<=4&&hi(B.vb)>=0x1.921fb54442d18p+1)side=-1;}
  double S0=strip?hi(iexp(pt(-CF.T[li]))):0;long eps=strip?epsS(li):0,EX=L.w[2]-L.w[1]-2*ONE;Geo gc,gb;std::vector<J2> Nc,Nb,Lc,Lb;J2 Xc,Xb;std::vector<int> rest;double sx=0,sy=0;S.ev++;
  bool ok=geo(kind,uc,h1,vc,h2,side,strip,S0,gc)&&geo(kind,ub,h1,vb,h2,side,strip,S0,gb)&&eval(li,gc,strip,S0,eps,Nc,Lc,Xc,EX)&&eval(li,gb,strip,S0,eps,Nb,Lb,Xb,EX);
  if(ok){Pol wc,wb,a,b;for(auto&x:wc)x=z2();wb=wc;a=b=wc;TM w2;if(gb.wok){wc[0]=gc.w;wb[0]=gb.w;w2=totm(wc,wb);}else{w2=tz();double m=hi(gb.w[0]);w2.c[0]=pt(0.5*m);w2.r=0.5*m;}
    a[0]=mul(gc.si,gc.si);b[0]=mul(gb.si,gb.si);TM sn=totm(a,b);a[0]=Xc;b[0]=Xb;TM sX=totm(a,b);if(strip){sX=tz();double m=hi(Xb[0]);if(EX==0)sX.c[0]=pt(1);else{sX.c[0]=pt(0.5*m);sX.r=0.5*m;}}
    int vs=L.ws[3];
    for(int zi:zl){I zc=pt(CF.zc[zi]),hz=pt(CF.hz[zi]),zb=mk(-(CF.hz[zi]-CF.zc[zi]),CF.zc[zi]+CF.hz[zi]);std::vector<Pol> Pc,Pb,Qc,Qb;
      assemble(L,Nc,Lc,zc,hz,0,LZ-1,Pc);assemble(L,Nb,Lb,zc,hz,0,LZ-1,Pb);assemble(L,Nc,Lc,zb,hz,LZ,LZ,Qc);assemble(L,Nb,Lb,zb,hz,LZ,LZ,Qb);
      std::vector<TM> M(NE);for(int e=0;e<NE;++e){Pc[e][LZ]=Qc[e][LZ];Pb[e][LZ]=Qb[e][LZ];M[e]=totm(Pc[e],Pb[e]);}
      bool o,alt;double loss,G0=0,sd[3];TM la=lam(M,sn,sX,o,alt,loss,&G0);bool acc=false;Acc A;
      if(o){TM F=tmul(la,w2);if(vs&&!strip){Pol c1,b1,c2,b2;sgpow(Lc.back(),zc,hz,LZ-1,c1);sgpow(Lb.back(),zc,hz,LZ-1,b1);sgpow(Lc.back(),zb,hz,LZ,c2);sgpow(Lb.back(),zb,hz,LZ,b2);c1[LZ]=c2[LZ];b1[LZ]=b2[LZ];F=tmul(F,totm(c1,b1));}
        if(HOOK)HOOK(kind,zi,side,alt,loss*trng(w2)*1.05,F,M[1]);
        std::array<I,D+1> mv;I hs=h2;if(side){hs=iexp(S1*ilog(h2));for(int j=0;j<=D;++j)mv[j]=(side<0&&j%2)?-MU[j]:MU[j];}else for(int j=0;j<=D;++j)mv[j]=j%2?ZERO:pt(2)*inv(pt(j+1));
        I fac=hs;if(strip){long x=2*eps-(vs?SGB:0);if(x<=0)abort();fac=fac*iexp(rat(2*eps,ONE)*pt(-CF.T[li]))*inv(rat(2*eps,ONE));if(vs){double t=hi(iexp(rat(x,ONE)*ilog(pt(S0)))*inv(rat(x,ONE)));F.r=trng(F);F.c.fill(ZERO);fac=hs*pt(t);}}else fac=fac*h1;
        for(int n=0;n<N3;++n){int i=Ti[n];if(strip?i!=0:i%2!=0)continue;I t=F.c[n]*mv[Tj[n]]*(strip?pt(1):pt(2)*inv(pt(i+1)));A.e[Tl[n]]=A.e[Tl[n]]+t*fac;}
        A.r=F.r*mag(mv[0])*(strip?1.:2.)*mag(fac);double ls=loss*trng(w2)*mag(mv[0])*(strip?1.:2.)*mag(fac)*(vs&&!strip?hi(iexp(pt(SGB*1.0000001e-5)*pt(mag(ub)))):1.)*1.001;double tl=strip?CF.tolS:CF.tol;if(alt)A.ls=ls;acc=A.r<=tl&&(!alt||ls<=tl);}
      if(acc){S.A[zi].ad(A);S.ok++;if(alt)S.alt++;S.h1=std::min(S.h1,mag(h1));S.h2=std::min(S.h2,mag(h2));continue;}
      rest.push_back(zi);scores(M,G0,sd);double t=sd[0]+sd[1];if(std::isfinite(t)&&t>0){sx+=sd[0]/t;sy+=sd[1]/t;}}
  }else rest=zl;
  if(rest.empty())return;
  if(dep==0){S.fail+=rest.size();fprintf(stderr,"FAIL cell %s u=[%.17g,%.17g] v=[%.17g,%.17g]\n",KN[kind],lo(B.ua),hi(B.ub),lo(B.va),hi(B.vb));return;}
  double lu=hi(B.ub)-lo(B.ua),lv=hi(B.vb)-lo(B.va);bool spu=!strip&&(sx+sy>0?sx>sy:lu>lv);if(!strip){if(lu>12*lv)spu=true;if(lv>12*lu)spu=false;}
  if(spu){double m=0.5*(lo(B.ua)+hi(B.ub));Box b1=B,b2=B;b1.ub=pt(m);b2.ua=pt(m);rec(kind,b1,rest,dep-1,strip,S);rec(kind,b2,rest,dep-1,strip,S);}
  else{double m=0.5*(lo(B.va)+hi(B.vb));Box b1=B,b2=B;b1.vb=pt(m);b2.va=pt(m);rec(kind,b1,rest,dep-1,strip,S);rec(kind,b2,rest,dep-1,strip,S);}}
#ifndef NOMAIN
int main(int ac,char**av){init();fesetround(FE_UPWARD);load(av[1]);double z0=atof(av[2]),z1=atof(av[3]);CF.nz=atoi(av[4]);CF.tol=atof(av[5]);int only=ac>6?atoi(av[6]):-1;moments();CF.T[0]=CF.T[1]=100;CF.T[2]=150;CF.tolS=1e-6;
  if(std::max(std::fabs(z0),std::fabs(z1))*hi(HM)>SGB*1e-5)abort();
  {double st=(z1-z0)/CF.nz;for(int i=0;i<CF.nz;++i){double a=i==0?z0:z0+st*i,b=i==CF.nz-1?z1:z0+st*(i+1);double c=0.5*(a+b);CF.zc.push_back(c);CF.hz.push_back(std::max(b-c,c-a));}}
  I l2=ilog(pt(2)),hp=pt(0.5)*PI;struct Job{int k;Box b;int strip;};std::vector<Job> J;auto grid=[&](int k,I ua,I ub,int nu,I va,I vb,int nv){for(int i=0;i<nu;++i)for(int j=0;j<nv;++j){auto cut=[](I a,I b,int n,int i){if(i==0)return a;if(i==n)return b;double x=lo(a)+(hi(b)-lo(a))*i/n;return pt(x);};J.push_back({k,{cut(ua,ub,nu,i),cut(ua,ub,nu,i+1),cut(va,vb,nv,j),cut(va,vb,nv,j+1)},0});}};
  grid(0,pt(-100),pt(-20),20,pt(0),PI,8);grid(0,pt(-20),pt(-6),7,pt(0),PI,8);grid(0,pt(-6),-l2,12,pt(0),PI,8);grid(1,pt(-100),pt(-20),20,pt(0),PI,8);grid(1,pt(-20),pt(-6),7,pt(0),PI,8);grid(1,pt(-6),-l2,12,pt(0),PI,8);grid(2,pt(-150),pt(-20),33,pt(0),PI,8);grid(2,pt(-20),pt(-6),7,pt(0),PI,8);grid(2,pt(-6),-l2,12,pt(0),PI,8);
  grid(3,-l2,pt(0),3,hp,PI,4);grid(4,-l2,pt(0),3,hp,PI,4);grid(5,pt(0),pt(1),3,pt(0),hp,4);grid(6,pt(0),pt(1),3,pt(0),pt(1),3);grid(7,pt(0),pt(1),4,pt(0),hp,4);grid(8,pt(0),pt(1),4,pt(0),hp,4);
  for(int k=0;k<3;++k)for(int j=0;j<8;++j)J.push_back({k,{pt(0),pt(0),j==0?pt(0):pt(lo(PI)*j/8),j==7?PI:pt(lo(PI)*(j+1)/8)},1});
  std::vector<int> all;for(int i=0;i<CF.nz;++i)all.push_back(i);std::vector<Stat> C(12);double t0=omp_get_wtime();
  #pragma omp parallel
  {fesetround(FE_UPWARD);std::vector<Stat> P(12);
    #pragma omp for schedule(dynamic,1)
    for(size_t q=0;q<J.size();++q){if(only>=0&&J[q].k!=only)continue;Stat s;rec(J[q].k,J[q].b,all,30,J[q].strip,s);P[J[q].strip?9+J[q].k:J[q].k].ad(s);
      #pragma omp critical
      {printf("box %s%s u=[%.10g,%.10g] v=[%.10g,%.10g]: models %ld skipped 0 failed %ld int(z_c of every z-interval)",KN[J[q].k],J[q].strip?" strip":"",lo(J[q].b.ua),hi(J[q].b.ub),lo(J[q].b.va),hi(J[q].b.vb),s.ok,s.fail);for(auto&a:s.A)printf(" %.8e",0.5*(lo(a.e[0])+hi(a.e[0])));printf(" err %.1e\n",s.A[0].r);fflush(stdout);}}
    #pragma omp critical
    {for(int i=0;i<12;++i)C[i].ad(P[i]);}}
  Stat T;for(int i=0;i<12;++i){auto&s=C[i];if(!s.ev)continue;T.ad(s);printf("CELL %-5s%s models %ld (with t1^2/G: %ld) evaluations %ld failed %ld smallest half sizes %.3g %.3g ; integrals at z_c:",i<9?KN[i]:KN[i-9],i<9?"":" strip",s.ok,s.alt,s.ev,s.fail,s.h1,s.h2);for(auto&a:s.A)printf(" %.6f(+-%.1e)",0.5*(lo(a.e[0])+hi(a.e[0])),a.r);printf("\n");}
  double mn=9;for(int i=0;i<CF.nz;++i){auto&a=T.A[i];double d=a.e[0].n+a.r;for(int l=1;l<=LZ;++l)d+=mag(a.e[l]);double u=hi(a.e[0])+a.r+a.ls;for(int l=1;l<=LZ;++l)u+=mag(a.e[l]);mn=std::min(mn,-d);double sl=lo(SM)+hi(HM)*(CF.zc[i]-CF.hz[i]),sr=lo(SM)+hi(HM)*(CF.zc[i]+CF.hz[i]);
    printf("RESULT s in [%.7f,%.7f]: E(s_c)=%.7f slope %.2e, error %.2e ; E(s) >= %.7f , E(s) <= %.7f for all s in this interval\n",sl,sr,0.5*(lo(a.e[0])+hi(a.e[0])),0.5*(lo(a.e[1])+hi(a.e[1])),a.r,-d,u);}
  printf("SUMMARY %s: models %ld, evaluations %ld, failed %ld ; %s ; min lower bound %.7f ; tol %.1e degrees %d,%d ; time %.1f s\n",av[1],T.ok,T.ev,T.fail,T.fail==0?"H>0 and G>0 everywhere":"NOT COMPLETE",mn,CF.tol,D,LZ,omp_get_wtime()-t0);}
#endif
