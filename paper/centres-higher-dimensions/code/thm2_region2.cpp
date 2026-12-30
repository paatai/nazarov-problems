// Curated by Paata Ivanisvili
// Theorem 2 (d=4), region II. Box: rho in [r0,r1], T in [T0,T1], P=int_T^1 s^2/(1-T) in [P0,P1], s_i=sigma(x_i T) in [l_i,u_i], s_J=1.
// eval() returns a verified lower bound of  int M dnu/rho + c* G/rho - (C*/3) r  (see Section 2 of constructor_A.md).
#include <vector>
#include <cstdio>
#include <cstdlib>
#include <omp.h>
#include "ivl.hpp"
using namespace std;
const int J=5; const double xx[J+1]={0,0.05,0.15,0.35,0.65,1.0};
struct Bx{double r0,r1,T0,T1,P0,P1,l[J+1],u[J+1];};
static bool tighten(Bx&b){ const double e=1e-13; // consequences of concavity and monotonicity, with a safety margin e
  for(int it=0;it<2;it++) for(int i=0;i<J;i++){
    b.u[i]=min(b.u[i],min(1.0,b.u[i+1])); if(i) b.l[i]=max(b.l[i],b.l[i-1]);
    for(int a=0;a<i;a++) for(int c=i+1;c<=J;c++){double t=(xx[i]-xx[a])/(xx[c]-xx[a]); b.l[i]=max(b.l[i],(1-t)*b.l[a]+t*b.l[c]-e);}
    for(int c=i+1;c<=J;c++) for(int a=c+1;a<=J;a++) b.u[i]=min(b.u[i],b.u[c]+(b.u[c]-b.l[a])*(xx[c]-xx[i])/(xx[a]-xx[c])+e);
    for(int a=0;a<i;a++) for(int c=a+1;c<i;c++) b.u[i]=min(b.u[i],b.u[c]+(b.u[c]-b.l[a])*(xx[i]-xx[c])/(xx[c]-xx[a])+e);
    b.l[i]=max(b.l[i],xx[i]-e); if(b.l[i]>b.u[i]) return false; }
  return true; }
struct Pc{double t0,t1; Iv a,b;}; // piece of a cell: upper bound of sigma, linear from a to b
static double eval(const Bx&b){
  Iv q1=Iv(b.T1)/Iv(b.r0); double Af=0; for(int j=0;j<NC;j++){double m=max(0.0,(Iv(NUM[j])-Iv(NUC[j])*q1).a); for(int i=0;i<J;i++) m=max(m,(Iv(NUM[j])*Iv(b.l[i])-Iv(NUC[j])*q1*Iv(xx[i])).a); Af=dn(Af+m);}
  Pc pc[J][2]; int np[J]; Iv u2[J],u3[J],l2[J];
  for(int i=0;i<J;i++){ Iv dx=Iv(xx[i+1])-Iv(xx[i]); Iv a0,a1,b0,b1; bool L1=i>0,L2=i+2<=J;
    if(L1){a0=Iv(b.u[i]); a1=a0+(Iv(b.u[i])-Iv(b.l[i-1]))*dx/(Iv(xx[i])-Iv(xx[i-1]));}
    b1=Iv(b.u[i+1]); b0=b1; if(L2) b0=imin(b1,b1+(b1-Iv(b.l[i+2]))*dx/(Iv(xx[i+2])-Iv(xx[i+1])));
    np[i]=1; if(!L1) pc[i][0]={0,1,b0,b1}; else { double da=a0.b-b0.b,db=a1.b-b1.b; if(da<=0&&db<=0) pc[i][0]={0,1,a0,a1}; else if(da>=0&&db>=0) pc[i][0]={0,1,b0,b1}; else {double t=da/(da-db); t=min(1.0,max(0.0,t)); np[i]=2; if(da<0){pc[i][0]={0,t,a0,lin(a0,a1,t)};pc[i][1]={t,1,lin(b0,b1,t),b1};} else {pc[i][0]={0,t,b0,lin(b0,b1,t)};pc[i][1]={t,1,lin(a0,a1,t),a1};} } }
    u2[i]=u3[i]=Iv(0); for(int k=0;k<np[i];k++){Pc&p=pc[i][k]; p.a=imax(p.a,Iv(0));p.b=imax(p.b,Iv(0)); Iv d=(Iv(p.t1)-Iv(p.t0))*dx; u2[i]=u2[i]+d*I2(p.a,p.b); u3[i]=u3[i]+d*I3(p.a,p.b);}
    l2[i]=dx*I2(Iv(b.l[i]),Iv(i+1<J?b.l[i+1]:1.0)); }
  // upper bound r for int s^3/int s^2: every r with Gr(r)<=0
  auto Gr=[&](double r){ Iv t(0); for(int i=0;i<J;i++){ Iv dx=Iv(xx[i+1])-Iv(xx[i]); Iv c0(b.l[i]),c1(i+1<J?b.l[i+1]:1.0); for(int k=0;k<np[i];k++) for(int h=0;h<2;h++){ Pc&p=pc[i][k]; double w=(p.t1-p.t0)/2; if(w<=0) continue; double t0=p.t0+w*h,t1=h?p.t1:p.t0+w; Iv d=(Iv(t1)-Iv(t0))*dx;
        Iv ua=lin(p.a,p.b,h*0.5),ub=lin(p.a,p.b,(h+1)*0.5),la=lin(c0,c1,t0),lb=lin(c0,c1,t1); double um=max(ua.b,ub.b),lM=max(la.b,lb.b),wd=max(0.0,max(up(ua.b-la.a),up(ub.b-lb.a)));
        Iv e=Iv(um)*Iv(um)+Iv(um)*Iv(lM)+Iv(lM)*Iv(lM)-Iv(r)*(Iv(max(0.0,min(ua.a,ub.a)))+Iv(max(0.0,min(la.a,lb.a)))); t=t+d*(I3(la,lb)-Iv(r)*I2(la,lb)); if(e.b>0) t=t+d*Iv(wd)*Iv(e.b); } }
    double m=-1e9; for(double T:{b.T0,b.T1}) for(double P:{b.P0,b.P1}) m=max(m,(Iv(T)*t+(Iv(1)-Iv(T))*((Iv(1.125)-Iv(r))*Iv(P)-Iv(0.125))).b); return m; };
  double r=1; if(Gr(1.0)<=0){ double lo=0.5,hi=1; for(int it=0;it<24;it++){double m=(lo+hi)/2; if(Gr(m)<=0) hi=m; else lo=m;} r=hi; }
  Iv rhs=Iv(CBIG_UP)/Iv(3)*Iv(r); double mar=(Iv(Af)-rhs).a; if(mar>0) return mar;
  Iv Pil[J+1]; Pil[J]=(Iv(1)-Iv(b.T1))*Iv(b.P0); for(int i=J-1;i>=0;i--) Pil[i]=Pil[i+1]+Iv(b.T0)*l2[i];
  double Gb=0,A=1e9; for(int it=0;it<12;it++){ double An=Aupper((Iv(b.r1)*rhs-Iv(CSTAR_LO)*Iv(Gb)).b); if(An>=A-1e-6) break; A=An;
    double X[J+3],F[J+3]; int n=1; X[0]=0;F[0]=1; Iv Y(0); for(int k=1;k<=J;k++){ Iv one=Iv(1)-Iv(b.T1)*Iv(xx[k]); if(one.a<1e-9) break; Y=Y+Iv(b.T1)*(Iv(A)*u2[k-1]+Iv(2)*Iv(b.r1)*u3[k-1]/one); if(Pil[k].a<=0) break; X[n]=dn(b.T0*xx[k]); F[n]=max(0.0,icbrt(Iv(Pil[k].a)/(Iv(Pil[k].a)+Iv(Y.b))).a); n++; }
    X[n]=1;F[n]=0;n++; int st[J+3],m=0; for(int i=0;i<n;i++){ while(m>1&&(F[st[m-1]]-F[st[m-2]])*(X[i]-X[st[m-2]])<=(F[i]-F[st[m-2]])*(X[st[m-1]]-X[st[m-2]])) m--; st[m++]=i; }
    Iv g(-0.25); for(int i=0;i+1<m;i++) g=g+(Iv(X[st[i+1]])-Iv(X[st[i]]))*I3(Iv(F[st[i]]),Iv(F[st[i+1]])); Gb=max(0.0,g.a);
    mar=(Iv(Af)+Iv(CSTAR_LO)*Iv(Gb)/Iv(b.r1)-rhs).a; if(mar>0) return mar; }
  return mar; }
static double width(const Bx&b,int&k){ double w=0; k=-1; auto upd=[&](int i,double v){if(v>w){w=v;k=i;}};
  upd(0,0.35*log(b.r1/b.r0)); upd(1,0.35*log(b.T1/b.T0)); upd(2,0.45*(1-0.5*(b.T0+b.T1))*(b.P1-b.P0)+0.02*(b.P1-b.P0));
  for(int j=0;j<J;j++){ double c=(j?xx[j]-xx[j-1]:0)+xx[j+1]-xx[j]; upd(3+j,(0.22+0.45*c)*(b.u[j]-b.l[j])); } return w; }
static void halves(const Bx&b,int k,Bx&x,Bx&y){ x=b;y=b; double m; if(k==0){m=sqrt(b.r0*b.r1);x.r1=m;y.r0=m;} else if(k==1){m=sqrt(b.T0*b.T1);x.T1=m;y.T0=m;} else if(k==2){m=(b.P0+b.P1)/2;x.P1=m;y.P0=m;} else {int j=k-3;m=(b.l[j]+b.u[j])/2;x.u[j]=m;y.l[j]=m;} }
struct St{long long n=0,ok=0,bad=0; double mm=1e9;};
static void rec(Bx b,St&s){ s.n++; if(!tighten(b)) return; double m=eval(b); if(m>1e-6){s.ok++;s.mm=min(s.mm,m);return;} int k; double w=width(b,k); if(w<2e-4||s.bad>3){s.bad++;return;} Bx x,y; halves(b,k,x,y); rec(x,s); rec(y,s); }
int main(){ const double R0=0.06,R1=2.0,t0=0.03; const int nr=30,nT=12; vector<Bx> v;
  // T<=rho/2: int M dnu >= rho*sum_j (m_j-c_j/2)_+
  double a=0; for(int j=0;j<NC;j++) a=dn(a+max(0.0,(Iv(NUM[j])-Iv(NUC[j])/Iv(2)).a)); const bool okT=a>(Iv(CBIG_UP)/Iv(3)).b; printf("T<=rho/2: int M dnu/rho >= %.6f > C*/3 <= %.6f : %s\n",a,(Iv(CBIG_UP)/Iv(3)).b,okT?"yes":"NO");
  double gr[nr+1],gT[nT+1]; for(int i=0;i<=nr;i++) gr[i]=i==0?R0:i==nr?R1:R0*pow(R1/R0,double(i)/nr); for(int j=0;j<=nT;j++) gT[j]=j==0?t0:j==nT?1.0:t0*pow(1/t0,double(j)/nT);
  for(int i=0;i<nr;i++) for(int j=0;j<nT;j++) for(int p=0;p<4;p++) for(int c=0;c<4;c++) for(int e=0;e<4;e++){ Bx b; b.r0=gr[i];b.r1=gr[i+1];b.T0=gT[j];b.T1=gT[j+1]; b.P0=p==0?0.3333333333:1.0/3+p/6.0; b.P1=p==3?1.0:1.0/3+(p+1)/6.0; for(int q=0;q<J;q++){b.l[q]=0;b.u[q]=1;} b.l[J]=b.u[J]=1; b.l[1]=c/4.0;b.u[1]=(c+1)/4.0;b.l[3]=e/4.0;b.u[3]=(e+1)/4.0; v.push_back(b);} 
  St t; double w0=omp_get_wtime();
#pragma omp parallel for schedule(dynamic,1)
  for(size_t q=0;q<v.size();q++){ St s; rec(v[q],s);
#pragma omp critical
   {t.n+=s.n;t.ok+=s.ok;t.bad+=s.bad;t.mm=min(t.mm,s.mm);} }
  printf("region II, %.2f<=rho<=%.0f, T>=%.2f: initial boxes %zu, processed %lld, verified %lld, NOT verified %lld, smallest accepted margin %.2g, time %.0f s\n",R0,R1,t0,v.size(),t.n,t.ok,t.bad,t.mm,omp_get_wtime()-w0); return t.bad!=0||!okT; }
