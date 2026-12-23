// Curated by Paata Ivanisvili
// Paper audit 2: own verifier of the conditions (P) and (P') of the paper, written from the text of the paper (Sections 2-5) and from the format in README.txt only.
// Intervals of binary64 numbers; every operation is done in the mode "to nearest" and then widened by more than one unit in the last place.
// Upper bounds: natural interval extension and mean value form with constant theta, theta'.   Usage: own_P < certs_nN.txt
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <vector>
#include <string>
#include <iostream>
#include <sstream>
#include <algorithm>
using namespace std;
static inline double dn(double x){return x-(fabs(x)*0x1p-52+0x1p-1060);}
static inline double up(double x){return x+(fabs(x)*0x1p-52+0x1p-1060);}
struct I{double a,b; I(double x=0):a(x),b(x){} I(double x,double y):a(x),b(y){}};
static inline I operator+(I x,I y){return I(dn(x.a+y.a),up(x.b+y.b));}
static inline I operator-(I x,I y){return I(dn(x.a-y.b),up(x.b-y.a));}
static inline I operator-(I x){return I(-x.b,-x.a);}
static inline I operator*(I x,I y){double p=x.a*y.a,q=x.a*y.b,s=x.b*y.a,t=x.b*y.b;return I(dn(min(min(p,q),min(s,t))),up(max(max(p,q),max(s,t))));}
static inline I inv(I x){if(!(x.a>0||x.b<0)){fprintf(stderr,"division by zero\n");exit(3);}return I(dn(1/x.b),up(1/x.a));}
static inline I sqr(I x){double p=x.a*x.a,q=x.b*x.b;if(x.a<=0&&x.b>=0)return I(0,up(max(p,q)));return I(max(0.,dn(min(p,q))),up(max(p,q)));}
static inline I isqrt(I x){double l=max(x.a,0.);return I(max(0.,dn(sqrt(l))),up(sqrt(max(x.b,0.))));}
static I ipow(I x,int k){ // x.a >= 0 (x.a > 0 for k<0)
  if(k<0)return inv(ipow(x,-k)); I r(1); for(int i=0;i<k;i++)r=I(max(0.,dn(r.a*x.a)),up(r.b*x.b)); return r;}
static double ipow(double x,int k){return pow(x,k);}
static double sqr(double x){return x*x;} static double inv(double x){return 1/x;}
struct J{I v,d[3];};
static inline J operator+(const J&x,const J&y){J r;r.v=x.v+y.v;for(int i=0;i<3;i++)r.d[i]=x.d[i]+y.d[i];return r;}
static inline J operator-(const J&x,const J&y){J r;r.v=x.v-y.v;for(int i=0;i<3;i++)r.d[i]=x.d[i]-y.d[i];return r;}
static inline J operator*(const J&x,const J&y){J r;r.v=x.v*y.v;for(int i=0;i<3;i++)r.d[i]=x.d[i]*y.v+x.v*y.d[i];return r;}
static inline J operator+(const J&x,I y){J r=x;r.v=x.v+y;return r;}
static inline J operator-(const J&x,I y){J r=x;r.v=x.v-y;return r;}
static inline J operator*(const J&x,I y){J r;r.v=x.v*y;for(int i=0;i<3;i++)r.d[i]=x.d[i]*y;return r;}
static inline J operator*(I y,const J&x){return x*y;}
static inline J sqr(const J&x){J r;r.v=sqr(x.v);I t=x.v*I(2);for(int i=0;i<3;i++)r.d[i]=t*x.d[i];return r;}
static inline J inv(const J&x){J r;r.v=inv(x.v);I t=-sqr(r.v);for(int i=0;i<3;i++)r.d[i]=t*x.d[i];return r;}
static J ipow(const J&x,int k){J r;r.v=ipow(x.v,k);I t= k==0?I(0):I(k)*ipow(x.v,k-1);for(int i=0;i<3;i++)r.d[i]= k==0?I(0):t*x.d[i];return r;}
// second order in (rho,c)
struct H{I v,r,c,rr,rc,cc;};
static H operator+(const H&x,const H&y){return H{x.v+y.v,x.r+y.r,x.c+y.c,x.rr+y.rr,x.rc+y.rc,x.cc+y.cc};}
static H operator-(const H&x,const H&y){return H{x.v-y.v,x.r-y.r,x.c-y.c,x.rr-y.rr,x.rc-y.rc,x.cc-y.cc};}
static H operator*(const H&x,const H&y){I two(2);return H{x.v*y.v,x.r*y.v+x.v*y.r,x.c*y.v+x.v*y.c,x.rr*y.v+two*x.r*y.r+x.v*y.rr,x.rc*y.v+x.r*y.c+x.c*y.r+x.v*y.rc,x.cc*y.v+two*x.c*y.c+x.v*y.cc};}
static H operator+(H x,I y){x.v=x.v+y;return x;} static H operator-(H x,I y){x.v=x.v-y;return x;}
static H operator*(const H&x,I y){return H{x.v*y,x.r*y,x.c*y,x.rr*y,x.rc*y,x.cc*y};} static H operator*(I y,const H&x){return x*y;}

struct Cert{int n,e,Ni,Nj,Nm,a[4];double c1,c2,r,R,T0[4][4],T1[4][4],sg[4],ta[4],eta,Z,m10,m20,m1p,m2p;vector<double>al,be,om,t,ga,ze;vector<int>d,m;};
typedef vector<char> Act;
template<class T,class S> static void quad(const Cert&C,const double M[4][4],const T g[4],T&out){ // symmetric M
  out=sqr(g[0])*S(M[0][0]);for(int i=1;i<4;i++)out=out+sqr(g[i])*S(M[i][i]);
  for(int i=0;i<4;i++)for(int j=i+1;j<4;j++)out=out+(g[i]*g[j])*(S(2)*S(M[i][j]));}
template<class T,class S> static void Phi(const Cert&C,const T&rho,const T&D,const T&c,const Act&act,T&P0,T&P1,T&P2,T&b){
  T ri=inv(rho); T oD=(D*S(-1.))+S(1.); b=c*oD*ri; T bm=b-S(1.); T g[4],gd[4];
  for(int i=0;i<4;i++){T p=ipow(rho,C.a[i]);g[i]=p-S(1.);gd[i]=p*S((double)C.a[i]);}
  T q; quad<T,S>(C,C.T0,g,q); P0=q; T sg=g[0]*S(C.sg[0]); for(int i=1;i<4;i++)sg=sg+g[i]*S(C.sg[i]);
  P0=P0+(bm*sg)*S(2.)+sqr(bm)*S(C.eta);
  for(int j=0;j<C.Ni;j++) if(C.om[j]!=0) P0=P0+sqr(g[0]-g[1]*S(C.al[j])+S(C.be[j]))*S(C.om[j]);
  T cm=c-S(1.); P0=P0-(cm*S(C.m1p)+S(C.m10))*g[0]-(cm*S(C.m2p)+S(C.m20))*bm;
  quad<T,S>(C,C.T1,gd,P1); T tg=gd[0]*S(C.ta[0]); for(int i=1;i<4;i++)tg=tg+gd[i]*S(C.ta[i]);
  P2=(b*tg)*S(-2.); S nm=S((double)(C.n-1));
  for(int j=0;j<C.Nj;j++) if(act[j]&&C.ga[j]!=0){P0=P0+((ri*S(C.t[j]))-S(1.))*(nm*S(C.ga[j]));P1=P1-S(C.ga[j]);}
  for(int j=0;j<C.Nm;j++) if(C.ze[j]!=0){T w=ipow(rho,C.d[j]-1)*S(C.ze[j]); T Dm1=ipow(D,C.m[j]-1); T Dm=ipow(D,C.m[j]);
    P0=P0+(w*Dm)*nm; P1=P1+w*(Dm*S((double)C.d[j])-(Dm1*oD)*S((double)C.m[j])); P2=P2+(w*(Dm1*oD))*S((double)C.m[j]);}
}
template<class T,class S> static void ff(const Cert&C,const T&rho,const T&D,const T&c,const Act&act,double th,double thp,T&f0,T&f1){
  T P0,P1,P2,b; Phi<T,S>(C,rho,D,c,act,P0,P1,P2,b); T ri=inv(rho); T oD=(D*S(-1.))+S(1.);
  S R2=S(C.R)*S(C.R); S r2i=inv(S(C.r)*S(C.r)); T B=sqr(oD*ri)*R2-S(1.); T A=sqr(rho)*r2i-S(1.);
  f0=P0-D*S(th)+B*S(thp); T den=inv((sqr(b)*S(C.Z)+S(thp))*S(4.)); f1=f0+A*(P1+sqr(P2+S(th))*den);}
static void choose(const Cert&C,double rho,double D,double c,double rlo,double Dlo,const Act&act,double&th,double&thp){ // heuristic: theta-terms with the worst values of D and B on the box
  double P0,P1,P2,b; Phi<double,double>(C,rho,D,c,act,P0,P1,P2,b); double h=rlo/(1-Dlo),A=rho*rho/(C.r*C.r)-1,B=max(0.,C.R*C.R/(h*h)-1),z0=C.Z*b*b; A=max(A,1e-9); D=Dlo; double best=1e300;
  auto inner=[&](double tp,double&t){double w=z0+tp; t=2*D*w/A-P2; if(P1+(P2+t)*(P2+t)/(4*w)<0)t=-P2+2*sqrt(max(0.,-P1*w)); t=max(t,0.); double f0=P0-t*D+tp*B,f1=f0+A*(P1+(P2+t)*(P2+t)/(4*w)); return max(f0,f1);};
  static const double G[]={0,.003,.01,.03,.06,.1,.16,.25,.4,.6,.9,1.4,2,3,5,8,13,25,60,200,1e3,5e3,3e4,2e5,2e6,3e7}; const int NG=26; int kb=0; for(int k=0;k<NG;k++){double t,f=inner(G[k]*z0,t); if(f<best){best=f;kb=k;th=t;thp=G[k]*z0;}}
  double lo=kb?G[kb-1]:0,hi=kb<NG-1?G[kb+1]:G[kb]; for(int it=0;it<12;it++){double x=lo+(hi-lo)/3,y=hi-(hi-lo)/3,t,t2,fx=inner(x*z0,t),fy=inner(y*z0,t2); if(fx<best){best=fx;th=t;thp=x*z0;} if(fy<best){best=fy;th=t2;thp=y*z0;} if(fx<fy)hi=y;else lo=x;}}
struct Box{double a[3],b[3];int dep;};
static long nbox; static double worst; static long limit;
static double Hup(const Cert&C,double r1,double r2){ // upper bound of H on [r1,r2]
  I r2q=sqr(I(C.r)); I t=isqrt((I(1)-r2q*inv(sqr(I(r2))))*(sqr(I(C.R))-r2q)); return min(C.R,(r2q*inv(I(r1))+t).b);}
static bool run(const Cert&C,vector<Box> st,const Act&act){
  while(!st.empty()){ Box q=st.back(); st.pop_back(); if(++nbox>limit){printf(" limit at rho %.6f D %.6f c %.6f",q.a[0],q.a[1],q.a[2]);return false;}
    double Hu=Hup(C,q.a[0],q.b[0]); if((I(q.a[0])*inv(I(1)-I(q.a[1]))).a>Hu) continue; // rho/(1-D) > H(rho): outside of the domain
    double m[3];for(int i=0;i<3;i++)m[i]=.5*(q.a[i]+q.b[i]); double th,thp; choose(C,m[0],m[1],m[2],q.a[0],q.a[1],act,th,thp);
    J x[3];for(int i=0;i<3;i++){x[i].v=I(q.a[i],q.b[i]);x[i].d[i]=I(1);} J f[2]; ff<J,I>(C,x[0],x[1],x[2],act,th,thp,f[0],f[1]); I p[2]; ff<I,I>(C,I(m[0]),I(m[1]),I(m[2]),act,th,thp,p[0],p[1]);
    double sc[3]={0,0,0},u[2]; for(int k=0;k<2;k++){I s=p[k];for(int i=0;i<3;i++){I dx=I(q.a[i],q.b[i])-I(m[i]);I t=f[k].d[i]*dx;s=s+t;sc[i]=max(sc[i],t.b);}u[k]=min(s.b,f[k].v.b);}
    double w=max(u[0],u[1]); if(w<0){worst=max(worst,w);continue;}
    if(q.dep>90){printf(" depth at rho %.6f D %.6f c %.6f: %g %g",m[0],m[1],m[2],p[0].b,p[1].b);return false;}
    int k=0;for(int i=1;i<3;i++)if(sc[i]>sc[k])k=i; Box u1=q,u2=q;u1.dep=u2.dep=q.dep+1;u1.b[k]=m[k];u2.a[k]=m[k];st.push_back(u1);st.push_back(u2);}
  return true;}
// (P') on the box N with one constant theta; the box may be subdivided
static bool nearN(const Cert&C,double del,double&th){
  Act act(C.Nj,0); double P0,P1,P2,b; J x[3]; double q[3]={1.,0.,1.+del/2}; for(int i=0;i<3;i++){x[i].v=I(q[i]);x[i].d[i]=I(1);} J j0,j1,j2,jb; Phi<J,I>(C,x[0],x[1],x[2],act,j0,j1,j2,jb);
  double S=j0.d[1].b; P1=j1.v.b;P2=j2.v.b;b=jb.v.a; if(!(P1<0))return false; double w=2*sqrt(-P1*C.Z*b*b); double lo=max(max(S,-P2-w),0.),hi=-P2+w; if(!(lo<hi))return false; th=.5*(lo+hi);
  vector<Box> st; Box N; N.a[0]=1-del;N.b[0]=1+del;N.a[1]=0;N.b[1]=del;N.a[2]=1;N.b[2]=1+del;N.dep=0; st.push_back(N); long cnt=0;
  while(!st.empty()){Box B=st.back();st.pop_back();if(++cnt>200000)return false; for(int i=0;i<3;i++){x[i]=J();x[i].v=I(B.a[i],B.b[i]);x[i].d[i]=I(1);} Phi<J,I>(C,x[0],x[1],x[2],act,j0,j1,j2,jb);
    I K=j1.v+sqr(j2.v+I(th))*inv(I(4)*I(C.Z)*sqr(jb.v)); if(K.b<0&&j0.d[1].b<th)continue; if(B.dep>12)return false; int k=B.dep%3; double m=.5*(B.a[k]+B.b[k]);Box u=B,v=B;u.dep=v.dep=B.dep+1;u.b[k]=m;v.a[k]=m;st.push_back(u);st.push_back(v);}
  // Hessian of (rho,c) -> Phi_0(rho,0,c)
  const int M=8; for(int i=0;i<M;i++)for(int k=0;k<M;k++){ I r(dn(1-del+2*del*i/M),up(1-del+2*del*(i+1)/M)),c(dn(1+del*k/M),up(1+del*(k+1)/M)); I o(1),z(0);
    auto pw=[&](int a){H h; h.v=ipow(r,a);h.r= a?I(a)*ipow(r,a-1):z;h.rr= (a==0||a==1)?z:I((double)a*(a-1))*ipow(r,a-2);h.c=h.rc=h.cc=z;return h;};
    H cc{c,z,o,z,z,z}; H bm=cc*pw(-1)-o; H g[4]; for(int j=0;j<4;j++)g[j]=pw(C.a[j])-o; H F=g[0]*g[0]*I(C.T0[0][0]); for(int s=0;s<4;s++)for(int t=s;t<4;t++)if(s+t)F=F+g[s]*g[t]*(I(s==t?1:2)*I(C.T0[s][t]));
    H sg=g[0]*I(C.sg[0]);for(int j=1;j<4;j++)sg=sg+g[j]*I(C.sg[j]); F=F+bm*sg*I(2)+bm*bm*I(C.eta); for(int j=0;j<C.Ni;j++){H y=g[0]-g[1]*I(C.al[j]);F=F+y*y*I(C.om[j]);}
    H cm=cc-o; F=F-cm*g[0]*I(C.m1p)-cm*bm*I(C.m2p); if(!(F.rr.b<0&&F.cc.b<0&&(F.rr*F.cc-sqr(F.rc)).a>0))return false;}
  return true;}
int main(){ ios::sync_with_stdio(false); string all,line; while(getline(cin,line)){if(!line.empty()&&line[0]=='#')continue; all+=line+"\n";} stringstream ss(all); auto num=[&](double&x){string s;ss>>s;x=strtod(s.c_str(),nullptr);};
  int four,id=0,good=0; long tot=0; double W=-1e300; Cert C; while(ss>>C.n>>four>>C.e>>C.Ni>>C.Nj>>C.Nm){ id++; num(C.c1);num(C.c2);num(C.r);num(C.R);for(int i=0;i<4;i++)ss>>C.a[i];
    for(int i=0;i<4;i++)for(int j=0;j<4;j++)num(C.T0[i][j]);for(int i=0;i<4;i++)for(int j=0;j<4;j++)num(C.T1[i][j]);for(int i=0;i<4;i++)num(C.sg[i]);for(int i=0;i<4;i++)num(C.ta[i]);
    num(C.eta);num(C.Z);num(C.m10);num(C.m20);num(C.m1p);num(C.m2p); C.al.assign(C.Ni,0);C.be=C.om=C.al;for(int j=0;j<C.Ni;j++){num(C.al[j]);num(C.be[j]);num(C.om[j]);} C.t.assign(C.Nj,0);C.ga=C.t;for(int j=0;j<C.Nj;j++){num(C.t[j]);num(C.ga[j]);}
    C.d.assign(C.Nm,0);C.m=C.d;C.ze.assign(C.Nm,0);for(int j=0;j<C.Nm;j++){ss>>C.d[j]>>C.m[j];num(C.ze[j]);}
    bool ok=four==4&&C.a[0]==C.n-1&&C.a[1]==C.n+2&&1<=C.c1&&C.c1<=C.c2&&0<C.r&&C.r<C.R&&C.Z>0; for(int i=0;i<4;i++)for(int j=0;j<4;j++)ok=ok&&C.T0[i][j]==C.T0[j][i]&&C.T1[i][j]==C.T1[j][i];
    for(double x:C.om)ok=ok&&x>=0; for(double x:C.ga)ok=ok&&x>=0; for(double x:C.ze)ok=ok&&x>=0; for(double x:C.t)ok=ok&&x>0; for(int x:C.m)ok=ok&&x>=1; if(!ok)printf(" [not a set of multipliers]");
    double del=0,th=0; if(C.e){ok=ok&&C.c1==1&&C.m10==0&&C.m20==0;for(double x:C.be)ok=ok&&x==0; bool f=false; for(int k=6;k<24&&!f;k++){del=ldexp(1.,-k);bool g=true;for(double x:C.t)g=g&&x<=1-del; if(g)f=nearN(C,del,th);} ok=ok&&f; if(!f)printf(" [no delta]");}
    double Dm=up((I(1)-I(C.r)*inv(I(C.R))).b); vector<double> rb={C.r,C.R},db={0,Dm},cb={C.c1,C.c2}; for(double x:C.t)if(x>C.r&&x<C.R)rb.push_back(x);
    if(C.e){if(1-del>C.r&&1-del<C.R)rb.push_back(1-del);if(1+del>C.r&&1+del<C.R)rb.push_back(1+del);if(del<Dm)db.push_back(del);if(1+del<C.c2)cb.push_back(1+del);}
    for(auto v:{&rb,&db,&cb}){sort(v->begin(),v->end());v->erase(unique(v->begin(),v->end()),v->end());}
    bool edge=false; for(double x:C.t)if(x==C.R)edge=true; nbox=0;worst=-1e300;limit=60000000; if(ok) for(size_t i=0;i+1<rb.size()+(edge?1:0)&&ok;i++){ double r1=rb[i],r2= i+1<rb.size()?rb[i+1]:rb[i]; Act act(C.Nj,0);for(int j=0;j<C.Nj;j++)act[j]= (r1<r2)? C.t[j]>=r2 : C.t[j]>r1;
      vector<Box> st; for(size_t k=0;k+1<db.size();k++)for(size_t l=0;l+1<cb.size();l++){Box q;q.dep=0;q.a[0]=r1;q.b[0]=r2;q.a[1]=db[k];q.b[1]=db[k+1];q.a[2]=cb[l];q.b[2]=cb[l+1]; if(C.e&&r1>=1-del&&r2<=1+del&&q.b[1]<=del&&q.b[2]<=1+del)continue; st.push_back(q);} ok=run(C,st,act);}
    tot+=nbox; if(ok){good++;W=max(W,worst);} printf("%d e=%d c [%.10g,%.10g] r %.6f R %.6f delta %g boxes %ld worst %.3g %s\n",id,C.e,C.c1,C.c2,C.r,C.R,del,nbox,worst,ok?"OK":"FAILED"); fflush(stdout);}
  printf("TOTAL %d sets, (P) or (P') proved for %d, boxes %ld, largest accepted bound %.3g\n",id,good,tot,W); return 0;}
