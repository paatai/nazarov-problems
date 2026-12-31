/* Curated by Paata Ivanisvili */
/* Fast evaluation of U* (Theorem 3 of constructor_A.md), own implementation for the hostile audit 1 of N027. Variable u=1-m/Q. */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
#define NG 40
static double Q,KAP,LK,*VAL; static int KN,NC; static double cx[64],bw[64],gx[NG],gw[NG];
static double *GR,*GL_,*GWt,*KP; /* r and ell at the Gauss nodes of the full intervals, weights (in m), powers of kappa */
static void gauss(void){ for(int i=0;i<NG;i++){ double x=cos(M_PI*(i+0.75)/(NG+0.5)),p1,p2,pp; for(int it=0;it<100;it++){ p1=1;p2=0; for(int j=0;j<NG;j++){double p3=p2;p2=p1;p1=((2*j+1)*x*p2-j*p3)/(j+1);} pp=NG*(x*p1-p2)/(x*x-1); double dx=p1/pp; x-=dx; if(fabs(dx)<1e-16)break;} gx[i]=x; gw[i]=2/((1-x*x)*pp*pp);} }
static double Rk(int k,double xi){ if(k<=0)return 0; if(k>=KN)return VAL[(KN-1)*NC+NC-1]; double num=0,den=0; for(int i=0;i<NC;i++){double d=xi-cx[i]; if(fabs(d)<1e-15)return VAL[k*NC+i]; double w=bw[i]/d; num+=w*VAL[k*NC+i]; den+=w;} return num/den; }
static int kidx(double u){ if(u>=1)return 0; int k=(int)floor(log(u)/LK+1e-13); if(k<0)k=0; return k; }
static double R(double u){ if(u>=KAP)return 0; if(u<=0)return VAL[(KN-1)*NC+NC-1]; int k=kidx(u); if(k>=KN)return VAL[(KN-1)*NC+NC-1]; double xi=(2*u/KP[k]-1-KAP)/(1-KAP); return Rk(k,xi);} 
static double ell(double u){ return R(KAP*u)-R(u);} 
static double CST;
static void load(const char*fn){ FILE*f=fopen(fn,"r"); if(!f){perror(fn);exit(1);} if(fscanf(f,"%lf %d %d",&Q,&KN,&NC)!=3)exit(1); VAL=malloc(sizeof(double)*KN*NC); for(int i=0;i<KN*NC;i++) if(fscanf(f,"%lf",VAL+i)!=1)exit(1); fclose(f); KAP=1-1/Q; LK=log(KAP); for(int i=0;i<NC;i++){double th=(2*i+1)*M_PI/(2*NC); cx[i]=cos(th); bw[i]=((i%2)?-1:1)*sin(th);} gauss(); KP=malloc(sizeof(double)*(KN+2)); for(int k=0;k<KN+2;k++)KP[k]=pow(KAP,k);
 GR=malloc(sizeof(double)*KN*NG);GL_=malloc(sizeof(double)*KN*NG);GWt=malloc(sizeof(double)*KN*NG); CST=0; for(int i=0;i<NC;i++) if(VAL[(KN-1)*NC+i]>CST)CST=VAL[(KN-1)*NC+i];
 for(int k=0;k<KN;k++)for(int i=0;i<NG;i++){ double u=KP[k]*(1+KAP+(1-KAP)*gx[i])/2; GR[k*NG+i]=Rk(k,gx[i]); GWt[k*NG+i]=Q*gw[i]*KP[k]*(1-KAP)/2; } for(int k=0;k<KN;k++)for(int i=0;i<NG;i++){ GL_[k*NG+i]=Rk(k+1,gx[i])-GR[k*NG+i]; if(k+1>=KN)GL_[k*NG+i]=1e-300; } }
/* integrals over m in [m0,m1] <-> u in [u1,u0]; type 0: 1/(b-r); 1: (b-r)/ell^2; 2: (b-r)(a-r)/ell^2 */
static double integ(int ty,double a,double b,double u1,double u0){ if(u1>=u0)return 0; double s=0; int k0=kidx(u0*(1-1e-15)),k1=(u1<=0)?KN-1:kidx(u1); if(k1>=KN)k1=KN-1; for(int k=k0;k<=k1;k++){ double hi=fmin(u0,KP[k]),lo=fmax(u1,KP[k+1]); if(hi<=lo)continue; if(k==0){ double m0=Q*(1-hi),m1=Q*(1-lo); /* here r=0, ell=2m: exact integrals */ if(ty==0)s+=(m1-m0)/b; else if(ty==1)s+=b/4*(1/m0-1/m1); else s+=a*b/4*(1/m0-1/m1); continue;} int full=(hi==KP[k]&&lo==KP[k+1]); for(int i=0;i<NG;i++){ double r,w,l=0; if(full){r=GR[k*NG+i];w=GWt[k*NG+i]; if(ty)l=GL_[k*NG+i];} else {double u=lo+(hi-lo)*(1+gx[i])/2,xi=(2*u/KP[k]-1-KAP)/(1-KAP); r=Rk(k,xi); w=Q*gw[i]*(hi-lo)/2; if(ty)l=Rk(k+1,xi)-r;} double v= ty==0? 1/(b-r) : ty==1? (b-r)/(l*l) : (b-r)*(a-r)/(l*l); s+=w*v; } } return s; }
static double uA(double a){ /* u-value of A(a) */ if(a<=0)return KAP; if(a>=CST)return 0; double lo=log(1e-13),hi=log(KAP); for(int i=0;i<80;i++){double x=(lo+hi)/2; if(R(exp(x))>a)lo=x; else hi=x;} return exp((lo+hi)/2);} 
/* S and h with n given through un (u-value of A(a)) and uM (u-value of M(b)) */
static double Sf(double a,double b,double un,double uM){ if(un>=uM) return 1-integ(0,a,b,un,1.0); return 0.5-integ(1,a,b,un,uM);} 
static double hf(double a,double b,double un,double uM){ double n=Q*(1-un); if(un>=uM) return b-n-(b-a)*Sf(a,b,un,uM); double Mb=Q*(1-uM),rb=R(uM); return b-Mb-(b-rb)/2+(a-rb)/2-integ(2,a,b,un,uM);} 
static double UMb(double b){ return b>=CST?0:fmin(1.0,uA(b)/KAP);} 
static double Hp(double p,double a,double b,double una,double uM){ /* a<=b, p=1-t/Q */ double al=R(KAP*p); if(al>=a||KAP*p<=una) return hf(a,b,una,uM); return hf(al,b,KAP*p,uM)+(a-al)*Sf(al,b,KAP*p,uM);} 
static double Ustar(double a,double b,double s,double*pbest){ if(a>b){double t=a;a=b;b=t;} if(a<=0){ if(pbest)*pbest=1; return s-fabs(b-a)/2;} double una=uA(a),uM=UMb(b),pa=una/KAP; if(pa<1e-13)pa=1e-13; if(pa>1)pa=1;
 #define BR(p) (Q*(1-(p))*(1-s/Q)+Hp((p),a,b,una,uM))
 if(s>=Q){ if(pbest)*pbest=pa; return s-(a+b)/2+Hp(pa,a,b,una,uM);} 
 int NS=24; double x0=log(pa),bv=1e300; int bi=0; double lp[32]; for(int i=0;i<=NS;i++){lp[i]=x0*(1-(double)i/NS); double v=BR(exp(lp[i])); if(v<bv){bv=v;bi=i;}} double lo=lp[bi>0?bi-1:0],hi=lp[bi<NS?bi+1:NS],gr=0.6180339887498949; double c=hi-gr*(hi-lo),d=lo+gr*(hi-lo),fc=BR(exp(c)),fd=BR(exp(d)); for(int it=0;it<45;it++){ if(fc<fd){hi=d;d=c;fd=fc;c=hi-gr*(hi-lo);fc=BR(exp(c));} else {lo=c;c=d;fc=fd;d=lo+gr*(hi-lo);fd=BR(exp(d));} } double v=BR(exp((lo+hi)/2)); if(pbest)*pbest=exp((lo+hi)/2); if(v<bv)bv=v; return s-(a+b)/2+bv; }
