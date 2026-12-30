/* Curated by Paata Ivanisvili
   Branch and bound for T2, d=7, t<=0.99.  All integrals are bounded from below by chord (trapezoid) sums of concave functions.
   Variables c,t,y,h,mu.  Compile: gcc -O3 -march=native -fopenmp l8bb.c -o l8bb -lm */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
#include <omp.h>
#define N 96
#define NP 8
#define NT0 9
#define NS 9
static double C[N+1],S[N+1],ff[N+1],hh[N],qx[NP+1],wq[NP+1],chi[NT0][N+1],T0[NT0]={0,0.05,0.12,0.25,0.45,0.65,0.9,1.2,1.7};
static double ss[NS]={.78,.81,.84,.87,.90,.925,.95,.97,.985};
static const double E5=2.1276921621409746,E6=2.3499640074665633;static double SAFE=1e-7;
static double phi(double x){return exp(-x*x/2)/sqrt(2*M_PI);} static double Qf(double x){return .5*erfc(x/sqrt(2));}
static void init(void){ /* graded grid: fine near pi/2 */ { int k=0; double a=M_PI/2-.42; for(int i=0;i<30;i++) ff[k++]=a*i/30; for(int i=0;i<58;i++) ff[k++]=M_PI/2-.42*pow(.012/.42,i/58.); for(int i=0;i<=8;i++) ff[k++]=M_PI/2-.012*(1-i/8.); if(k!=N+1) exit(1);} for(int i=0;i<=N;i++){C[i]=cos(ff[i]);S[i]=sin(ff[i]);} C[N]=0;S[N]=1;S[0]=0;C[0]=1; for(int i=0;i<N;i++)hh[i]=ff[i+1]-ff[i];
  double x[NP+1]; for(int i=0;i<=NP;i++){x[i]=cos(i*M_PI/NP);qx[i]=(1+x[i])/2;wq[i]=0;}
  for(int i=0;i<NP;i++){double a=i*M_PI/NP,b=(i+1)*M_PI/NP,xm=(sin(b)-sin(a))/(b-a),wl=(xm-x[i+1])/(x[i]-x[i+1]); wq[i]+=wl/NP; wq[i+1]+=(1-wl)/NP;}
  for(int k=0;k<NT0;k++){ double g[N+1]; for(int i=0;i<=N;i++){ if(i==N){g[i]=1;continue;} double R=T0[k]/C[i]; g[i]=erf(R/sqrt(2))-sqrt(2/M_PI)*R*exp(-R*R/2);} 
    double dl[N+1]; memset(dl,0,sizeof dl);
    for(int i=0;i<N;i++) for(int j=1;j<400;j++){ double f=ff[i]+hh[i]*j/400.,R=T0[k]/cos(f),v=erf(R/sqrt(2))-sqrt(2/M_PI)*R*exp(-R*R/2),ch=g[i]+(g[i+1]-g[i])*j/400.,e=ch-v; if(e>dl[i])dl[i]=e; if(e>dl[i+1])dl[i+1]=e; }
    for(int i=0;i<=N;i++){ chi[k][i]=g[i]-dl[i]*1.05-1e-8; if(chi[k][i]<0)chi[k][i]=0; } } }
/* half integral of max(alpha cos, alpha1 cos + sqrt(R sin^2 - V cos^2)_+ ), lower bound */
static double I2(double al,double a1,double R,double V){ double s=0,q0=R*S[0]*S[0]-V*C[0]*C[0]; for(int i=0;i<N;i++){ double q1=R*S[i+1]*S[i+1]-V*C[i+1]*C[i+1]; double u=al*(C[i]+C[i+1]),v=a1*(C[i]+C[i+1]); if(q0>=0&&q1>=0)v+=sqrt(q0)+sqrt(q1); s+=hh[i]*(u>v?u:v); q0=q1;} return .25*s; }
static double I3(double al,double a1,double R,double V){ /* int sin f max(...) df */
  double s=0,p0=sqrt(fmax(R*S[0]*S[0]-V*C[0]*C[0],0)); int ok0=(R*S[0]*S[0]-V*C[0]*C[0])>=0; 
  for(int i=0;i<N;i++){ double q=R*S[i+1]*S[i+1]-V*C[i+1]*C[i+1]; int ok1=q>=0; double p1=ok1?sqrt(q):0; double wl=2*S[i]+S[i+1],wr=S[i]+2*S[i+1];
    double cc=wl*C[i]+wr*C[i+1]; double u=al*cc,v=a1*cc; if(ok0&&ok1)v+=wl*p0+wr*p1; s+=hh[i]*(u>v?u:v); p0=p1;ok0=ok1;} return s/6; }
static double H3(double al,double a1,double V,double L1,double L2){ double s=0; for(int i=0;i<=NP;i++) s+=wq[i]*I3(al,a1,L2+(L1-L2)*qx[i],V); return s; }
static double Dint(double c,double P2,double th,double a,double b){ double s=0; for(int i=0;i<N;i++){ double u=c*(C[i]+C[i+1]); double q0=P2*S[i]*S[i]-th*C[i]*C[i],q1=P2*S[i+1]*S[i+1]-th*C[i+1]*C[i+1]; if(q0>=0&&q1>=0){double v=sqrt(q0)+sqrt(q1); if(v>u)u=v;} double l0=a*C[i]+b*S[i],l1=a*C[i+1]+b*S[i+1]; if(l0>=0&&l1>=0&&l0+l1>u)u=l0+l1; s+=hh[i]*u;} return .25*s; }
static double Lam(double m,double a,double k){ if(m<=a) return a+sqrt(2/M_PI)*k; return m+sqrt(2/M_PI)*k-(m-a)*erf(k/(sqrt(2)*(m-a))); }
static double C1f(double s,double c,double thm,double thp,double bv,double mu){ double e=5./7*mu*E5,sum=0; for(int i=0;i<N;i++){ double m=c*(C[i]+C[i+1])/2; double q0=s*(1-thp)*S[i]*S[i]-thp*C[i]*C[i],q1=s*(1-thp)*S[i+1]*S[i+1]-thp*C[i+1]*C[i+1]; if(q0>=0&&q1>=0){double v=(sqrt(q0)+sqrt(q1))/2; if(v>m)m=v;} sum+=hh[i]*Lam(m,bv*(C[i]+C[i+1])/2,e);} return .5*sum; }
static double ATf(double c,double thp,double bv,double mu){ double e1=6./7*mu*E6,best=0; double gl[N],gr[N]; int w[N];
  for(int i=0;i<N;i++){ double u0=c*C[i],u1=c*C[i+1]; double q0=S[i]*S[i]-thp,q1=S[i+1]*S[i+1]-thp; if(q0>=0&&q1>=0){double v0=sqrt(q0),v1=sqrt(q1); if(v0+v1>u0+u1){u0=v0;u1=v1;}} gl[i]=u0;gr[i]=u1; }
  for(int k=0;k<NT0;k++){ double s=0; for(int i=0;i<N;i++) s+=hh[i]*(gl[i]*(2*chi[k][i]+chi[k][i+1])+gr[i]*(chi[k][i]+2*chi[k][i+1])); s*=.5/6; double t0=T0[k],b; 
    double tc=c>bv? e1/(c-bv):1e9; if(tc<=t0) b=c*phi(t0); else { double pc=tc<30?phi(tc):0,qc=tc<30?Qf(tc):0; b=bv*(phi(t0)-pc)+e1*(Qf(t0)-qc)+c*pc; } s+=sqrt(M_PI/2)*b; if(s>best)best=s; } return best; }
typedef struct {double l[5],u[5];} Box;
static double a3=6./392;
static double Uup(const Box*b){ double c1=b->u[0],c0=b->l[0],t0=b->l[1],mu0=b->l[4],mu1=b->u[4]; double z1=(6*c1-t0)/5,zt=t0*(6*c0-t0)/5; if(zt<0)zt=0; double U=fmin(z1+mu1/5,z1*16/15);
  double ms=fmin(fmax(.125,mu0),mu1); double r3=1-ms*ms-.25*(1-ms+5./7*zt); U=fmin(U,1.4*sqrt(fmax(r3,0)));
  double be=1,kq=49./48*pow(6./49*(48./7-1),2); 
  double t1=b->u[1],perp=(a3+4./49)*sqrt(fmax(1-t0*t0,0))+2./49*mu1; for(int i=0;i<12;i++){ double r=5./7-10./49*zt+mu1*(a3+sqrt(pow(2./7*be+a3*t1,2)+perp*perp))-kq*mu0*mu0; be=fmin(be,sqrt(fmax(r,0))); } U=fmin(U,1.4*be); return U+1e-9; }
/* returns margin lower bound: M_low - U ; status -1 infeasible */
static double margin(const Box*b,int*inf){ double c=b->l[0],t0=b->l[1],t1=b->u[1],y0=b->l[2],y1=b->u[2],h0=b->l[3],h1=b->u[3],mu0=b->l[4],mu1=b->u[4]; *inf=0;
  if((6*b->u[0]-t0)/5<15./16-1e-9){*inf=1;return 1;} double U=Uup(b); if(U<1-1e-9||mu0>5./16*U+1e-9){*inf=1;return 1;}
  double thm=t0*y0,thp=t1*y1; if(thp>1)thp=1; double q0=I2(t0,0,1-thp,thp); /* J_0 */
  double ys=(1+t1)/(2*(1+h1*h1*t1)); if(ys<y0)ys=y0; if(ys>y1)ys=y1; double R1=1-t1*ys*(1-ys+t1)-h1*h1*t1*t1*(1-ys*ys); if(R1<0)R1=0; double yv=.5; if(yv<y0)yv=y0; if(yv>y1)yv=y1; double V1=t1*(1+t1)*yv*(1-yv);
  double q1=I2(t0,thm,R1,V1); double J=q0>q1?q0:q1; double A=I2(c,0,1-thp,thp); double sy=sqrt(fmax(1-y1*y1,0));
  double P2=y1>0? h0*h0*t0*sy*sy/y1:0; double Dv=Dint(c,P2,thp,.5*(c+y0),.5*(h0*sy-sqrt(fmax(1-t0*t0,0))/6)); double fh=fmax(A,Dv); double v=J+fh-U-SAFE; if(v>0) return v;
  double bv=sqrt(fmax(25*U*U-mu1*mu1,0))/7; double at=ATf(c,thp,bv,mu0); double v2=J+fmax(fh,at)-U-SAFE; if(v2>0) return v2; double worst=1e9; double fa=fmax(A,at);
  for(int i=-1;i<NS;i++){ double up=i+1<NS?ss[i+1]:1; double f1=fa; if(i>=0){double x=C1f(ss[i],c,thm,thp,bv,mu0); if(x>f1)f1=x;} double w=f1+J-U-SAFE; 
    if(w<=0&&up<1){ double tr=1-thp,L=fmin(tr,up*(1-thm)); if(L<tr/2)L=tr/2; double x=H3(c,0,thp,L,tr-L); if(x>f1)f1=x; double sh=J; x=H3(t0,0,thp,L,tr-L); if(x>sh)sh=x; w=f1+sh-U-SAFE; if(w<=0){ double L2=fmin(R1,(1+t1)*up*(1-thm)); if(L2<R1/2)L2=R1/2; x=H3(t0,thm,V1,L2,R1-L2); if(x>sh)sh=x; w=f1+sh-U-SAFE; } }
    if(w<worst)worst=w; if(worst<=0) break; }
  return v2>worst?v2:worst; }
int main(int argc,char**argv){ init(); if(getenv("SAFE")) SAFE=atof(getenv("SAFE")); double tlo=atof(argv[1]),thi=atof(argv[2]); double minw=argc>3?atof(argv[3]):1e-4; double mulo=0; if(getenv("MULO")) mulo=atof(getenv("MULO")); 
  if(argc>4){ /* point test */ Box b; for(int i=0;i<5;i++)b.l[i]=b.u[i]=atof(argv[4+i]); int inf; double m=margin(&b,&inf); printf("U %.6f margin %.6f inf %d\n",Uup(&b),m,inf); return 0; }
  int nc=16,nt=24,ny=4,nm=16; long tot=0,infe=0,bad=0; double minmar=1e9; 
  #pragma omp parallel for collapse(4) schedule(dynamic,1) reduction(+:tot,infe,bad) reduction(min:minmar)
  for(int ic=0;ic<nc;ic++)for(int it=0;it<nt;it++)for(int iy=0;iy<ny;iy++)for(int im=0;im<nm;im++){
    Box*st=malloc(sizeof(Box)*4000); int sp=0; Box b; b.l[0]=.76+.24*ic/nc;b.u[0]=.76+.24*(ic+1)/nc; b.l[1]=tlo+(thi-tlo)*it/nt;b.u[1]=tlo+(thi-tlo)*(it+1)/nt; b.l[2]=(double)iy/ny;b.u[2]=(iy+1.)/ny;b.l[3]=0;b.u[3]=1;b.l[4]=mulo+(.4-mulo)*im/nm;b.u[4]=mulo+(.4-mulo)*(im+1)/nm; st[sp++]=b;
    while(sp>0){ b=st[--sp]; tot++; int inf; double m=margin(&b,&inf); if(inf){infe++;continue;} if(m>0){ if(m<minmar)minmar=m; continue;}
      double sy0=sqrt(fmax(1-b.l[2]*b.l[2],0)),sy1=sqrt(fmax(1-b.u[2]*b.u[2],0)); double w[5]={1.3*(b.u[0]-b.l[0]),.6*(b.u[1]-b.l[1])+.2*(sqrt(1-b.l[1]*b.l[1])-sqrt(fmax(1-b.u[1]*b.u[1],0))),fmax(.5*b.u[1]*(b.u[2]-b.l[2]),.35*b.u[3]*(sy0-sy1)),.35*b.u[1]*sy0*(b.u[3]-b.l[3]),.5*(b.u[4]-b.l[4])}; int k=0; for(int i=1;i<5;i++) if(w[i]>w[k])k=i;
      if(w[k]<minw||sp>3990){ bad++; 
        #pragma omp critical
        if(bad<3) printf("bad box c[%.5f,%.5f] t[%.5f,%.5f] y[%.4f,%.4f] h[%.4f,%.4f] mu[%.5f,%.5f] margin %.5f\n",b.l[0],b.u[0],b.l[1],b.u[1],b.l[2],b.u[2],b.l[3],b.u[3],b.l[4],b.u[4],m);
        continue; }
      Box b2=b; double md=(b.l[k]+b.u[k])/2; b.u[k]=md; b2.l[k]=md; st[sp++]=b; st[sp++]=b2; }
    free(st); }
  printf("t in [%.4f,%.4f], mu >= %.4f: boxes %ld infeasible %ld unresolved %ld  (positive margins, SAFE=%.0e subtracted)\n",tlo,thi,mulo,tot,infe,bad,SAFE); return 0; }
