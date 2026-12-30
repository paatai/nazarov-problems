// Curated by Paata Ivanisvili
// Theorem 2 (d=4), region I (small rho). Box: rho in [r0,r1] (r0=0 allowed), P=int_H^1 s^2/(1-H) in [P0,P1], H=rho*eta_J, s_k=sigma(rho*eta_k) in [l_k,u_k], k=0..J.
#pragma once
#include <cmath>
#include <algorithm>
#include <cstdio>
#include "nu_table.h"
using namespace std;
#ifndef J1
#define J1 5
#define EJ {0,0.15,0.4,0.8,1.4,2.5}
#endif
const int J=J1; const double PI=3.14159265358979323846; const double et[J+1]=EJ;
struct Bx{double r0,r1,P0,P1,l[J+1],u[J+1];};
static double Tt(double A){double al=sqrt(max(A*A-1,0.0));return (al-atan(al)+KP_LO*sqrt(PI/2)*(A-1))/(2*PI);}
static double Ainv(double v){ if(v<=0) return 1; double lo=1,hi=2; while(Tt(hi)<v) hi*=2; for(int i=0;i<50;i++){double m=(lo+hi)/2; if(Tt(m)<=v) lo=m; else hi=m;} return hi+1e-9;}
static bool tighten(Bx&b){ for(int it=0;it<2;it++) for(int i=0;i<=J;i++){ b.u[i]=min(b.u[i],1.0);
    for(int a=0;a<i;a++) for(int c=i+1;c<=J;c++){double t=(et[i]-et[a])/(et[c]-et[a]); b.l[i]=max(b.l[i],(1-t)*b.l[a]+t*b.l[c]);}
    for(int c=i+1;c<=J;c++) for(int a=c+1;a<=J;a++) b.u[i]=min(b.u[i],b.u[c]+(b.u[c]-b.l[a])*(et[c]-et[i])/(et[a]-et[c]));
    for(int a=0;a<i;a++) for(int c=a+1;c<i;c++) b.u[i]=min(b.u[i],b.u[c]+(b.u[c]-b.l[a])*(et[i]-et[c])/(et[c]-et[a]));
    if(b.l[i]>b.u[i]+1e-13) return false; }
  // if sigma(H)<1-H then T>H and P>=1/3; always P>=(1-H)^2/3
  double H1=b.r1*et[J]; if(b.u[J]<1-H1) b.P0=max(b.P0,1.0/3-1e-13); b.P0=max(b.P0,(1-H1)*(1-H1)/3); if(b.P0>b.P1) return false;
  return true; }
static double I2(double a,double b){return (a*a+a*b+b*b)/3;} static double I3(double a,double b){return (a+b)*(a*a+b*b)/4;}
static double evalb(const Bx&b,double*info=nullptr){
  double Af=0; for(int j=0;j<NC;j++){double m=0; for(int i=0;i<=J;i++) m=max(m,NUM[j]*b.l[i]-NUC[j]*et[i]); Af+=m;}
  double u2[J],u3[J],l2[J];
  for(int i=0;i<J;i++){ double d=et[i+1]-et[i],a0=9,a1=9,b0=9,b1=9; if(i>0){double sl=(b.u[i]-b.l[i-1])*d/(et[i]-et[i-1]);a0=b.u[i];a1=b.u[i]+sl;} if(i+2<=J){double sl=(b.u[i+1]-b.l[i+2])*d/(et[i+2]-et[i+1]);b1=b.u[i+1];b0=b.u[i+1]+sl;}
    double sa[2],sb[2],w[2]; int n=1; w[0]=1; double da=a0-b0,db=a1-b1; if(da<=0&&db<=0){sa[0]=a0;sb[0]=a1;} else if(da>=0&&db>=0){sa[0]=b0;sb[0]=b1;} else {double t=da/(da-db),v=a0+t*(a1-a0); n=2;w[0]=t;w[1]=1-t; if(da<0){sa[0]=a0;sb[0]=v;sa[1]=v;sb[1]=b1;} else {sa[0]=b0;sb[0]=v;sa[1]=v;sb[1]=a1;}}
    u2[i]=u3[i]=0; for(int k=0;k<n;k++){double p=sa[k],q=sb[k]; // cut at 1
       double c1=min(1.0,max(0.0,p)),c2=min(1.0,max(0.0,q)); double x2,x3; if((p-1)*(q-1)<0){double t=(1-p)/(q-p); if(p<1){x2=t*I2(c1,1)+(1-t);x3=t*I3(c1,1)+(1-t);} else {x2=t+(1-t)*I2(1,c2);x3=t+(1-t)*I3(1,c2);}} else {x2=I2(c1,c2);x3=I3(c1,c2);} u2[i]+=w[k]*d*x2;u3[i]+=w[k]*d*x3;}
    l2[i]=d*I2(b.l[i],b.l[i+1]); }
  double su=0; for(int i=0;i<J;i++) su+=u2[i]; double m=b.P1*(1-b.r0*et[J])+b.r1*su; double r=min(1.0,1.125-0.125/m), rhs=CBIG_UP/3*r;
  double PH=(1-b.r1*et[J])*b.P0, g=0,A=1e9; if(info){info[0]=Af;info[1]=r;info[2]=0;info[3]=1;}
  if(Af>rhs&&!info) return Af-rhs; double mar=Af-rhs;
  double Pl[J+1]; Pl[J]=PH; for(int i=J-1;i>=0;i--) Pl[i]=Pl[i+1]+b.r0*l2[i];
  for(int it=0;it<15;it++){ double An=Ainv(b.r1*(rhs-CSTAR_LO*g)); if(An>=A-1e-6) break; A=An; double y=0,f[J+1],q[J+1]; f[0]=1;q[0]=0;
    for(int k=1;k<=J;k++){ y+=A*u2[k-1]+2*b.r1*u3[k-1]/(1-b.r1*et[k]); f[k]=cbrt(Pl[k]/(Pl[k]+b.r1*y)); q[k]=y/(Pl[k]+b.r0*y); }
    double best=0; for(int K=1;K<=J;K++){ // polygon through the concave majorant of points 0..K
      int st[J+1],n=0; for(int i=0;i<=K;i++){ while(n>1&&(f[st[n-1]]-f[st[n-2]])*(et[i]-et[st[n-2]])<=(f[i]-f[st[n-2]])*(et[st[n-1]]-et[st[n-2]])) n--; st[n++]=i; }
      double s=0; for(int i=0;i+1<n;i++) s+=(et[st[i+1]]-et[st[i]])*I3(f[st[i]],f[st[i+1]]); s-=0.25*(q[K]+et[K]); best=max(best,s);} g=best;
    mar=Af+CSTAR_LO*g-rhs; if(info){info[2]=g;info[3]=A;} if(mar>0&&!info) return mar; }
  return mar; }
