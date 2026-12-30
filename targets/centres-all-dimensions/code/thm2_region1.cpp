// Curated by Paata Ivanisvili
// Theorem 2 (d=4), region I (small rho). Box: rho in [r0,r1] (r0=0 allowed), P=int_H^1 s^2/(1-H) in [P0,P1], H=rho*eta_J, s_k=sigma(rho*eta_k) in [l_k,u_k].
// eval() returns a verified lower bound of  int M dnu/rho + c* G/rho - (C*/3) r  (see Section 2 of constructor_A.md).
#include <vector>
#include <cstdio>
#include <cstdlib>
#include <omp.h>
#include "ivl.hpp"
using namespace std;
const int J=5; const double et[J+1]={0,0.15,0.4,0.8,1.4,2.5};
struct Bx{double r0,r1,P0,P1,l[J+1],u[J+1];};
static bool tighten(Bx&b){ const double e=1e-13; for(int it=0;it<2;it++) for(int i=0;i<=J;i++){ b.u[i]=min(b.u[i],1.0);
    for(int a=0;a<i;a++) for(int c=i+1;c<=J;c++){double t=(et[i]-et[a])/(et[c]-et[a]); b.l[i]=max(b.l[i],(1-t)*b.l[a]+t*b.l[c]-e);}
    for(int c=i+1;c<=J;c++) for(int a=c+1;a<=J;a++) b.u[i]=min(b.u[i],b.u[c]+(b.u[c]-b.l[a])*(et[c]-et[i])/(et[a]-et[c])+e);
    for(int a=0;a<i;a++) for(int c=a+1;c<i;c++) b.u[i]=min(b.u[i],b.u[c]+(b.u[c]-b.l[a])*(et[i]-et[c])/(et[c]-et[a])+e);
    if(b.l[i]>b.u[i]) return false; }
  double H1=b.r1*et[J]; if(b.u[J]<1-H1-1e-12) b.P0=max(b.P0,1.0/3-1e-12); b.P0=max(b.P0,(1-H1)*(1-H1)/3-1e-12); return b.P0<=b.P1; }
struct Pc{double t0,t1; Iv a,b;};
static double eval(const Bx&b){
  double Af=0; for(int j=0;j<NC;j++){double m=0; for(int i=0;i<=J;i++) m=max(m,(Iv(NUM[j])*Iv(b.l[i])-Iv(NUC[j])*Iv(et[i])).a); Af=dn(Af+m);}
  Iv u2[J],u3[J],l2[J];
  for(int i=0;i<J;i++){ Iv d=Iv(et[i+1])-Iv(et[i]),a0,a1,b0,b1; bool L1=i>0,L2=i+2<=J;
    if(L1){a0=Iv(b.u[i]);a1=a0+(a0-Iv(b.l[i-1]))*d/(Iv(et[i])-Iv(et[i-1]));} if(L2){b1=Iv(b.u[i+1]);b0=b1+(b1-Iv(b.l[i+2]))*d/(Iv(et[i+2])-Iv(et[i+1]));}
    Pc q[2]; int n=1; if(!L1) q[0]={0,1,b0,b1}; else if(!L2) q[0]={0,1,a0,a1}; else {double da=a0.b-b0.b,db=a1.b-b1.b; if(da<=0&&db<=0) q[0]={0,1,a0,a1}; else if(da>=0&&db>=0) q[0]={0,1,b0,b1}; else {double t=min(1.0,max(0.0,da/(da-db))); n=2; if(da<0){q[0]={0,t,a0,lin(a0,a1,t)};q[1]={t,1,lin(b0,b1,t),b1};} else {q[0]={0,t,b0,lin(b0,b1,t)};q[1]={t,1,lin(a0,a1,t),a1};}}}
    u2[i]=u3[i]=Iv(0); auto add=[&](double t0,double t1,Iv p,Iv r){ if(t1<=t0) return; p=imax(p,Iv(0));r=imax(r,Iv(0)); Iv w=(Iv(t1)-Iv(t0))*d; u2[i]=u2[i]+w*I2(p,r);u3[i]=u3[i]+w*I3(p,r);};
    for(int k=0;k<n;k++){ Pc p=q[k]; double A=p.a.b,B=p.b.b; if(A>=1&&B>=1) add(p.t0,p.t1,Iv(1),Iv(1)); else if(A<=1&&B<=1) add(p.t0,p.t1,p.a,p.b); else { double t=min(1.0,max(0.0,(1-A)/(B-A))),tm=p.t0+(p.t1-p.t0)*t; double tt=p.t1>p.t0?(tm-p.t0)/(p.t1-p.t0):0; Iv v=lin(p.a,p.b,tt); v=Iv(v.a,v.b+1e-13); if(A<1){add(p.t0,tm,p.a,v);add(tm,p.t1,Iv(1),Iv(1));} else {add(p.t0,tm,Iv(1),Iv(1));add(tm,p.t1,v,p.b);} } }
    l2[i]=d*I2(Iv(b.l[i]),Iv(b.l[i+1])); }
  Iv su(0); for(int i=0;i<J;i++) su=su+u2[i]; Iv m=Iv(b.P1)*(Iv(1)-Iv(b.r0)*Iv(et[J]))+Iv(b.r1)*su; double r=min(1.0,(Iv(1.125)-Iv(0.125)/Iv(m.b)).b);
  Iv rhs=Iv(CBIG_UP)/Iv(3)*Iv(r); double mar=(Iv(Af)-rhs).a; if(mar>0) return mar;
  Iv Pl[J+1]; Pl[J]=(Iv(1)-Iv(b.r1)*Iv(et[J]))*Iv(b.P0); for(int i=J-1;i>=0;i--) Pl[i]=Pl[i+1]+Iv(b.r0)*l2[i];
  double g=0,A=1e9; for(int it=0;it<12;it++){ double An=Aupper((Iv(b.r1)*(rhs-Iv(CSTAR_LO)*Iv(g))).b); if(An>=A-1e-6) break; A=An; Iv y(0); double f[J+1],q[J+1]; f[0]=1;q[0]=0;
    for(int k=1;k<=J;k++){ y=y+Iv(A)*u2[k-1]+Iv(2)*Iv(b.r1)*u3[k-1]/(Iv(1)-Iv(b.r1)*Iv(et[k])); f[k]=max(0.0,icbrt(Iv(Pl[k].a)/(Iv(Pl[k].a)+Iv(b.r1)*Iv(y.b))).a); q[k]=(Iv(y.b)/(Iv(Pl[k].a)+Iv(b.r0)*Iv(y.b))).b; }
    double best=0; for(int K=1;K<=J;K++){ int st[J+1],n=0; for(int i=0;i<=K;i++){ while(n>1&&(f[st[n-1]]-f[st[n-2]])*(et[i]-et[st[n-2]])<=(f[i]-f[st[n-2]])*(et[st[n-1]]-et[st[n-2]])) n--; st[n++]=i; }
      Iv s(0); for(int i=0;i+1<n;i++) s=s+(Iv(et[st[i+1]])-Iv(et[st[i]]))*I3(Iv(f[st[i]]),Iv(f[st[i+1]])); s=s-Iv(0.25)*(Iv(q[K])+Iv(et[K])); best=max(best,s.a);} g=best;
    mar=(Iv(Af)+Iv(CSTAR_LO)*Iv(g)-rhs).a; if(mar>0) return mar; }
  return mar; }
static double width(const Bx&b,int&k){ double w=0; k=-1; auto upd=[&](int i,double v){if(v>w){w=v;k=i;}}; upd(0,2.0*(b.r1-b.r0)); upd(1,0.45*(b.P1-b.P0)); for(int j=0;j<=J;j++){double c=((j?et[j]-et[j-1]:0)+(j<J?et[j+1]-et[j]:0)); upd(2+j,(0.2+0.3*min(c,1.0))*(b.u[j]-b.l[j]));} return w; }
static void halves(const Bx&b,int k,Bx&x,Bx&y){x=b;y=b;double m; if(k==0){m=(b.r0+b.r1)/2;x.r1=m;y.r0=m;} else if(k==1){m=(b.P0+b.P1)/2;x.P1=m;y.P0=m;} else {int j=k-2;m=(b.l[j]+b.u[j])/2;x.u[j]=m;y.l[j]=m;}}
struct St{long long n=0,ok=0,bad=0; double mm=1e9;};
static void rec(Bx b,St&s){ s.n++; if(!tighten(b)) return; double m=eval(b); if(m>1e-6){s.ok++;s.mm=min(s.mm,m);return;} int k; double w=width(b,k); if(w<3e-4||s.bad>3){s.bad++;return;} Bx x,y; halves(b,k,x,y); rec(x,s); rec(y,s); }
int main(){ const double R1=0.1; const int nr=6; vector<Bx> v; // P>=(1-H)^2/3>=(3/4)^2/3>0.15
  for(int i=0;i<nr;i++) for(int p=0;p<4;p++) for(int a=0;a<4;a++) for(int c=0;c<4;c++) for(int e=0;e<4;e++){ Bx b; b.r0=R1*i/nr;b.r1=i==nr-1?R1:R1*(i+1)/nr; b.P0=0.15+0.85*p/4;b.P1=p==3?1.0:0.15+0.85*(p+1)/4; for(int q=0;q<=J;q++){b.l[q]=0;b.u[q]=1;} b.l[0]=a/4.0;b.u[0]=(a+1)/4.0;b.l[2]=c/4.0;b.u[2]=(c+1)/4.0;b.l[4]=e/4.0;b.u[4]=(e+1)/4.0; v.push_back(b);} 
  St t; double w0=omp_get_wtime();
#pragma omp parallel for schedule(dynamic,1)
  for(size_t q=0;q<v.size();q++){ St s; rec(v[q],s);
#pragma omp critical
   {t.n+=s.n;t.ok+=s.ok;t.bad+=s.bad;t.mm=min(t.mm,s.mm);} }
  printf("region I, 0<rho<=%.2f: initial boxes %zu, processed %lld, verified %lld, NOT verified %lld, smallest accepted margin %.2g, time %.0f s\n",R1,v.size(),t.n,t.ok,t.bad,t.mm,omp_get_wtime()-w0); return t.bad!=0; }
