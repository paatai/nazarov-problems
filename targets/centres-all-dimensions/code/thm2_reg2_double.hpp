// Curated by Paata Ivanisvili
// Theorem 2 (d=4), region II. Box: rho in [r0,r1], T in [T0,T1], P=int_T^1 s^2/(1-T) in [P0,P1], s_j=sigma(T j/J) in [l_j,u_j] (j<J), s_J=1.
#pragma once
#include <cmath>
#include <algorithm>
#include <cstdio>
#include "nu_table.h"
using namespace std;
#ifndef JJ
#define JJ 5
#define XJ {0,0.05,0.15,0.35,0.65,1.0}
#endif
const int J=JJ; const double PI=3.14159265358979323846; const double xx[J+1]=XJ;
struct Bx{double r0,r1,T0,T1,P0,P1,l[J+1],u[J+1];};
static double Tt(double A){double al=sqrt(max(A*A-1,0.0));return (al-atan(al)+KP_LO*sqrt(PI/2)*(A-1))/(2*PI);}
static double Ainv(double v){ if(v<=0) return 1; double lo=1,hi=2; while(Tt(hi)<v) hi*=2; for(int i=0;i<50;i++){double m=(lo+hi)/2; if(Tt(m)<=v) lo=m; else hi=m;} return hi+1e-9;}
static bool tighten(Bx&b){ // concavity on [0,T] in the variable x=j/J, sigma nondecreasing, <=1
  for(int it=0;it<2;it++) for(int i=0;i<J;i++){
    b.u[i]=min(b.u[i],min(1.0,b.u[i+1])); if(i) b.l[i]=max(b.l[i],b.l[i-1]);
    for(int a=0;a<i;a++) for(int c=i+1;c<=J;c++){double t=(xx[i]-xx[a])/(xx[c]-xx[a]); b.l[i]=max(b.l[i],(1-t)*b.l[a]+t*b.l[c]);}
    for(int c=i+1;c<=J;c++) for(int a=c+1;a<=J;a++) b.u[i]=min(b.u[i],b.u[c]+(b.u[c]-b.l[a])*(xx[c]-xx[i])/(xx[a]-xx[c]));
    for(int a=0;a<i;a++) for(int c=a+1;c<i;c++) b.u[i]=min(b.u[i],b.u[c]+(b.u[c]-b.l[a])*(xx[i]-xx[c])/(xx[c]-xx[a]));
    // sigma(0)>=0: sigma(x)>=x
    b.l[i]=max(b.l[i],xx[i]);
    if(b.l[i]>b.u[i]+1e-13) return false; }
  return true; }
static double I2(double a,double b){return (a*a+a*b+b*b)/3;} static double I3(double a,double b){return (a+b)*(a*a+b*b)/4;}
static double evalb(const Bx&b,double*info=nullptr){
  double q1=b.T1/b.r0;
  double Af=0; for(int j=0;j<NC;j++){double m=max(0.0,NUM[j]-NUC[j]*q1); for(int i=0;i<J;i++) m=max(m,NUM[j]*b.l[i]-NUC[j]*q1*xx[i]); Af+=m;}
  // upper envelope pieces per cell i=[i,i+1]*dx
  double u2[J],u3[J],l2[J]; double sx0[J][2],sx1[J][2],sa[J][2],sb[J][2]; int ns[J];
  for(int i=0;i<J;i++){ const double dx=xx[i+1]-xx[i]; double a0=9,a1=9,b0=9,b1=9; bool L1=i>0,L2=i+2<=J;
    if(L1){double sl=(b.u[i]-b.l[i-1])*dx/(xx[i]-xx[i-1]); a0=b.u[i]; a1=b.u[i]+sl;} else {a0=a1=1.0;}
    if(L2){double sl=(b.u[i+1]-b.l[i+2])*dx/(xx[i+2]-xx[i+1]); b1=b.u[i+1]; b0=b.u[i+1]+sl;} else {b0=b1=1.0;}
    b0=min(b0,b.u[i+1]); // monotone: sigma<=sigma(x_{i+1})
    if(!L1){a0=9;a1=9;}
    double da=a0-b0,db=a1-b1; ns[i]=1; sx0[i][0]=0;sx1[i][0]=1;
    if(da<=0&&db<=0){sa[i][0]=a0;sb[i][0]=a1;} else if(da>=0&&db>=0){sa[i][0]=b0;sb[i][0]=b1;}
    else {double t=da/(da-db),v=a0+t*(a1-a0); ns[i]=2; sx1[i][0]=t; sx0[i][1]=t; sx1[i][1]=1; if(da<0){sa[i][0]=a0;sb[i][0]=v;sa[i][1]=v;sb[i][1]=b1;} else {sa[i][0]=b0;sb[i][0]=v;sa[i][1]=v;sb[i][1]=a1;}}
    u2[i]=u3[i]=0; for(int k=0;k<ns[i];k++){sa[i][k]=min(1.0,max(0.0,sa[i][k]));sb[i][k]=min(1.0,max(0.0,sb[i][k])); double d=(sx1[i][k]-sx0[i][k])*dx; u2[i]+=d*I2(sa[i][k],sb[i][k]);u3[i]+=d*I3(sa[i][k],sb[i][k]);}
    l2[i]=dx*I2(b.l[i],i+1<J?b.l[i+1]:1.0); }
  // sup of r=int s^3/int s^2
  auto G=[&](double r){ double t=0; for(int i=0;i<J;i++){ const double dx=xx[i+1]-xx[i]; double la0=b.l[i],lb0=i+1<J?b.l[i+1]:1.0; for(int k=0;k<ns[i];k++) for(int h=0;h<2;h++){ double x0=sx0[i][k]+(sx1[i][k]-sx0[i][k])*h/2,x1=sx0[i][k]+(sx1[i][k]-sx0[i][k])*(h+1)/2,d=(x1-x0)*dx; if(d<=0) continue;
        double ua=sa[i][k]+(sb[i][k]-sa[i][k])*h/2,ub=sa[i][k]+(sb[i][k]-sa[i][k])*(h+1)/2,la=min(ua,la0+(lb0-la0)*x0),lb=min(ub,la0+(lb0-la0)*x1);
        double um=max(ua,ub),lM=max(la,lb),wd=max(ua-la,ub-lb),e=um*um+um*lM+lM*lM-r*(min(ua,ub)+min(la,lb)); t+=d*(I3(la,lb)-r*I2(la,lb)+(e>0?wd*e:0)); } }
    double m=-9; for(double T:{b.T0,b.T1}) for(double P:{b.P0,b.P1}) m=max(m,T*t+(1-T)*((1.125-r)*P-0.125)); return m; };
  double lo=0.5,hi=1; if(G(1.0)>0) hi=1; else for(int it=0;it<30;it++){double m=(lo+hi)/2; if(G(m)<=0) hi=m; else lo=m;} double r=hi, rhs=CBIG_UP/3*r;
  if(info){info[0]=Af;info[1]=r;info[2]=0;info[3]=1;}
  double mar=Af-rhs; if(mar>0&&!info) return mar;
  double Gb=0,A=1e9; double Pil[J+1]; Pil[J]=(1-b.T1)*b.P0; for(int i=J-1;i>=0;i--) Pil[i]=Pil[i+1]+b.T0*l2[i];
  for(int it=0;it<15;it++){ double An=Ainv(b.r1*rhs-CSTAR_LO*Gb); if(An>=A-1e-6) break; A=An;
    double X[J+3],F[J+3]; int n=0; X[0]=0;F[0]=1; n=1; double Y=0;
    for(int k=1;k<=J;k++){ Y+=b.T1*(A*u2[k-1]+2*b.r1*u3[k-1]/max(1e-9,1-b.T1*xx[k])); double x=b.T0*xx[k]; double f=Pil[k]>0?cbrt(Pil[k]/(Pil[k]+Y)):0; X[n]=x;F[n]=f; n++; }
    X[n]=1;F[n]=0;n++;
    int st[J+3],m=0; for(int i=0;i<n;i++){ while(m>1&&(F[st[m-1]]-F[st[m-2]])*(X[i]-X[st[m-2]])<=(F[i]-F[st[m-2]])*(X[st[m-1]]-X[st[m-2]])) m--; if(m>0&&X[i]<=X[st[m-1]]&&F[i]<=F[st[m-1]]) continue; st[m++]=i; }
    double g=0; for(int i=0;i+1<m;i++) g+=(X[st[i+1]]-X[st[i]])*I3(F[st[i]],F[st[i+1]]); Gb=max(0.0,g-0.25);
    mar=Af+CSTAR_LO*Gb/b.r1-rhs; if(info){info[2]=Gb;info[3]=A;} if(mar>0) return mar; }
  return mar; }
