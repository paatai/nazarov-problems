/* Curated by Paata Ivanisvili
   N114: exclusion of small inner radii.  x_m = point where rho_K is minimal, rho(x_m)=mu' ; K lies in the strip |s|<=mu'.
   For every plane section S through x_m: perimeter 2 pi, S in the strip and in the disc M, radius a=rho_e in x_m^perp.
   Weight W(r)=sin r sqrt(yy0^2-cos^2 r)_+ (r = angle from x_m): the mean over the planes through x_m of (1/2)int rho W is <= pi yy0^2/4 (Funk transform of rho <= 2 pi on tilted planes).
   Branch and bound: (1/2) int rho W >= pi yy0^2/4 + B (a^2 - r0(mu')) + SL for all S ; the mean of a^2 is >= r0 (perimeter of the equator section), so this is a contradiction.
   usage: inner y0 B n mu_lo mu_hi ncell */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#define PI 3.14159265358979323846
#define NMAX 100
#define NL 24
#define G 4
#define SL 0.0005
static double MM,yy0,B; static int n; static double lam[NL]; static long evals=0,maxev; static double th[NMAX],RQ[NMAX][G],WQ[NMAX][G];
static const double gx[4]={-.8611363115940526,-.3399810435848563,.3399810435848563,.8611363115940526},gw[4]={.3478548451374538,.6521451548625461,.6521451548625461,.3478548451374538};
static double beta(double v){ double t=PI*PI/4-v*v,b=t>1?sqrt(t):1.0,K=(PI/2)*(1-1/b),lo=0,hi=PI/2; for(int i=0;i<60;i++){ double m=(lo+hi)/2; if(m-sin(m)<K) lo=m; else hi=m; } return b*cos(hi); }
static double betainv(double m){ double lo=1.0,hi=1.2113; for(int i=0;i<60;i++){ double t=(lo+hi)/2; if(beta(t)<m) lo=t; else hi=t; } return hi; }
static double chordint(int i,int j,double Ri,double Rj){ /* (1/2) int rho W over rays th_i..th_j on the chord */
  double a=th[i],b=th[j],S=sin(b-a),v=0; for(int c=i;c<j;c++) for(int g=0;g<G;g++){ double r=RQ[c][g]; v+=WQ[c][g]*S/(sin(b-r)/Ri+sin(r-a)/Rj); } return .5*v; }
static double r0f(double mu){ double D=sqrt(MM*MM-mu*mu),lo=.3,hi=1.5; for(int i=0;i<60;i++){ double a=(lo+hi)/2,k=fmax((D-a)/mu,0); if(a+mu*sqrt(1+k*k)<PI/2) lo=a; else hi=a; } return lo; }
/* sup of lam*len-(1/2)int rho W over arcs from (0,m) to (a_e,0), region: s<=mb, z<=ab+te*s, disc */
static void J(const double m[2],const double a[2],double te,double out[2][2][NL]){ static double R[NMAX],W[NMAX][NL],I[NMAX][NMAX],D[NMAX][NMAX]; evals++;
  for(int i=1;i<n;i++){ double s=sin(th[i]),c=cos(th[i]),r=MM; { double q=m[1]/s; if(q<1){ double t=betainv(q); if(t<r) r=t; } } if(m[1]/c<r) r=m[1]/c; double b=s-te*c; if(b>1e-12&&a[1]/b<r) r=a[1]/b; R[i]=r; }
  for(int i=1;i<n;i++) for(int j=i+1;j<n;j++){ I[i][j]=chordint(i,j,R[i],R[j]); D[i][j]=sqrt(R[i]*R[i]+R[j]*R[j]-2*R[i]*R[j]*cos(th[j]-th[i])); }
  for(int e=0;e<2;e++){ for(int i=n-1;i>=1;i--){ double Ie=chordint(i,n,R[i],a[e]),De=sqrt(R[i]*R[i]+a[e]*a[e]-2*R[i]*a[e]*cos(th[n]-th[i])); for(int l=0;l<NL;l++) W[i][l]=lam[l]*De-Ie;
      for(int j=i+1;j<n;j++) for(int l=0;l<NL;l++){ double v=lam[l]*D[i][j]-I[i][j]+W[j][l]; if(v>W[i][l]) W[i][l]=v; } }
    for(int q=0;q<2;q++){ double I0=chordint(0,n,m[q],a[e]),D0=hypot(m[q],a[e]); for(int l=0;l<NL;l++) out[q][e][l]=lam[l]*D0-I0;
      for(int j=1;j<n;j++){ double Ij=chordint(0,j,m[q],R[j]),Dj=sqrt(R[j]*R[j]+m[q]*m[q]-2*R[j]*m[q]*cos(th[j])); for(int l=0;l<NL;l++){ double v=lam[l]*Dj-Ij+W[j][l]; if(v>out[q][e][l]) out[q][e][l]=v; } } } } }
static double slack(double m1,double m2,double a1,double a2,double k1,double k2){ double m[2]={m1,m2},a[2]={a1,a2},A[2][2][NL],C[2][2][NL]; double tm=fmin(sqrt(fmax(a2*a2/m1/m1-1,0)),a2/m1); if(k1>tm||k2<-tm) return 9; if(k2>tm) k2=tm; if(k1<-tm) k1=-tm; 
  J(m,a,k2,A); J(m,a,-k1,C); double r0=r0f(m2),best=-9; for(int l=0;l<NL;l++){ double w=9; for(int q=0;q<2;q++) for(int e=0;e<2;e++){ double v=lam[l]*PI-A[q][e][l]-C[q][e][l]-PI*yy0*yy0/4-B*(a[e]*a[e]-r0); if(v<w) w=v; } if(w>best) best=w; } return best; }
static int fail; static double ms; static long cells;
static void rec(double m1,double m2,double a1,double a2,double k1,double k2,int d){ if(fail) return; double g=slack(m1,m2,a1,a2,k1,k2); if(g>=SL){ cells++; if(g<ms) ms=g; return; } if(d>40||evals>maxev){ fail=1; if(getenv("V")) printf("   fail: slack %.5f mu' %.4f a %.4f-%.4f kappa %.3f-%.3f\n",g,m1,a1,a2,k1,k2); return; }
  double q0=(m2-m1)/.01,q1=(a2-a1)/.03,q2=(k2-k1)/.15; if(q0>=q1&&q0>=q2){ double t=(m1+m2)/2; rec(m1,t,a1,a2,k1,k2,d+1); rec(t,m2,a1,a2,k1,k2,d+1);} else if(q1>=q2){ double t=(a1+a2)/2; rec(m1,m2,a1,t,k1,k2,d+1); rec(m1,m2,t,a2,k1,k2,d+1);} else { double t=(k1+k2)/2; rec(m1,m2,a1,a2,k1,t,d+1); rec(m1,m2,a1,a2,t,k2,d+1);} }
int main(int c,char**v){ yy0=atof(v[1]); B=atof(v[2]); n=atoi(v[3]); double l=atof(v[4]),h=atof(v[5]); int nc=atoi(v[6]); MM=sqrt(PI*PI/4-1); for(int i=0;i<NL;i++) lam[i]=.01*pow(1.2,i);
  double rs=acos(yy0); int n1=n/3; for(int i=0;i<=n;i++) th[i]=i<=n1?rs*i/n1:rs+(PI/2-rs)*pow((double)(i-n1)/(n-n1),1.0); for(int i=0;i<n;i++) for(int g=0;g<G;g++){ double r=th[i]+(th[i+1]-th[i])*(gx[g]+1)/2,q=yy0*yy0-cos(r)*cos(r); RQ[i][g]=r; WQ[i][g]=(th[i+1]-th[i])/2*gw[g]*sin(r)*(q>0?sqrt(q):0); }
  for(int i=0;i<nc;i++){ double m1=l+(h-l)*i/nc,m2=l+(h-l)*(i+1)/nc; fail=0; ms=9; cells=0; long e0=evals; maxev=evals+20000; double hi=betainv(m2); double tm=1.95; rec(m1,m2,r0f(m2),hi,-tm,tm,0); printf("mu' in [%.4f,%.4f] r0 %.4f: %s cells %ld evals %ld min slack %.5f\n",m1,m2,r0f(m2),fail?"no":"EXCLUDED",cells,evals-e0,ms); fflush(stdout); } return 0; }
