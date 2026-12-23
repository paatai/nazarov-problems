/* Curated by Paata Ivanisvili
   N114, NOTE_A4.md, Section 6.3: the lower planar bound on cells of the parameters (rho0, rho_e, kappa, R*, r*).
   For fixed vertices the functional is convex in rho0 and in rho_e, so the corners of the cells suffice; the region is taken for the whole cell.
   usage: lower_cells table shift n [first cell] [last cell]     (table: lines "log rho0  L"; the target is L-shift at the nodes, linear in rho0 between them)
   Adaptive subdivision; every accepted cell has slack >= SL (room for the second-order error of the nodes). */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
#ifndef MU
#define MU 0.56
#endif
#define PI 3.14159265358979323846
#define NMAX 200
#define NL 16
static double MM; static int n; static double lam[NL]; static long evals=0;
static double sn[NMAX],cs[NMAX];
static double bfun(double v){ double t=PI*PI/4-v*v; return t>1?sqrt(t):1.0; }
static double beta(double v){ double b=bfun(v),K=(PI/2)*(1-1/b),lo=0,hi=PI/2; if(K>=hi-1) return 0; for(int i=0;i<60;i++){ double m=(lo+hi)/2; if(m-sin(m)<K) lo=m; else hi=m; } return b*cos(hi); }
static inline double I_(double z1,double s1,double z2,double s2){ double d=z2-z1; if(fabs(d)<1e-7) return (s1-s2)/z1; return (s1*z2-s2*z1)/d*log(z2/z1); }
/* J[a][e][l]: sup of lam*length - int over arcs from (0,r0[a]) to (re[e],0) in the region; returns 0 if infeasible */
static int Jcell(const double r0[2],const double re[2],double lineA,double t0,double lineE,double te,double Mx,double ang,double rad,double J[2][2][NL]){
  static double z[NMAX],s[NMAX],I[NMAX][NMAX],D[NMAX][NMAX],W[NMAX][NL]; int k=n-1; evals++;
  for(int i=0;i<k;i++){ double S=sn[i+1],C=cs[i+1],a=C-t0*S,b=S-te*C,R=Mx; if(a>1e-12&&lineA/a<R) R=lineA/a; if(b>1e-12&&lineE/b<R) R=lineE/b; z[i]=R*S; s[i]=R*C; }
  double qz=0,qs=0,u0=sin(ang),u1=cos(ang); int q=0,iq=-1;
  if(rad>0){ double a=u1-t0*u0,b=u0-te*u1,R=Mx; if(a>1e-12&&lineA/a<R) R=lineA/a; if(b>1e-12&&lineE/b<R) R=lineE/b; if(R<rad) return 0; q=1; qz=rad*u0; qs=rad*u1; for(int i=0;i<k;i++) if((i+1)*PI/2/n<ang) iq=i; }
  for(int i=0;i<k;i++) for(int j=i+1;j<k;j++){ 
    if(q&&i<=iq&&j>iq){ double den=u0*(s[j]-s[i])-u1*(z[j]-z[i]),rc=(z[i]*s[j]-z[j]*s[i])/den; if(rc<rad){ I[i][j]=I_(z[i],s[i],qz,qs)+I_(qz,qs,z[j],s[j]); D[i][j]=hypot(qz-z[i],qs-s[i])+hypot(z[j]-qz,s[j]-qs); continue; } }
    I[i][j]=I_(z[i],s[i],z[j],s[j]); D[i][j]=hypot(z[j]-z[i],s[j]-s[i]); }
  for(int e=0;e<2;e++){ double zE=re[e];
    for(int i=k-1;i>=0;i--){ double Ie,De; int comp=0; if(q&&i<=iq){ double rc=(-zE*s[i])/(u0*(-s[i])-u1*(zE-z[i])); if(rc<rad) comp=1; }
      if(comp){ Ie=I_(z[i],s[i],qz,qs)+I_(qz,qs,zE,0); De=hypot(qz-z[i],qs-s[i])+hypot(zE-qz,qs); } else { Ie=I_(z[i],s[i],zE,0); De=hypot(zE-z[i],s[i]); }
      for(int l=0;l<NL;l++) W[i][l]=-Ie+lam[l]*De;
      for(int j=i+1;j<k;j++){ double a=-I[i][j],d=D[i][j]; for(int l=0;l<NL;l++){ double v=a+lam[l]*d+W[j][l]; if(v>W[i][l]) W[i][l]=v; } } }
    for(int a=0;a<2;a++){ double r=r0[a]; double best[NL]; { int comp=0; double I0,D0; if(q){ double rc=(-zE*r)/(u0*(-r)-u1*zE); if(rc<rad) comp=1; }
        if(comp){ I0=r*log(qz/(2*r))+I_(qz,qs,zE,0); D0=hypot(qz,qs-r)+hypot(zE-qz,qs); } else { I0=r*log(zE/(2*r)); D0=hypot(zE,r); } for(int l=0;l<NL;l++) best[l]=-I0+lam[l]*D0; }
      for(int j=0;j<k;j++){ double I0,D0; int comp=0; if(q&&j>iq){ double rc=(-z[j]*r)/(u0*(s[j]-r)-u1*z[j]); if(rc<rad) comp=1; }
        if(comp){ I0=r*log(qz/(2*r))+I_(qz,qs,z[j],s[j]); D0=hypot(qz,qs-r)+hypot(z[j]-qz,s[j]-qs); } else { I0=r*log(z[j]/(2*r)); D0=hypot(z[j],s[j]-r); }
        for(int l=0;l<NL;l++){ double v=-I0+lam[l]*D0+W[j][l]; if(v>best[l]) best[l]=v; } }
      for(int l=0;l<NL;l++) J[a][e][l]=best[l]; } }
  return 1; }
/* radius at angle am of the hull of A=(0,a), R e(r), E=(e,0), minimized over r in [r1,r2] */
static double hullrad(double a,double e,double R,double r1,double r2,double am){ double m=1e9; for(int i=0;i<=8;i++){ double r=r1+(r2-r1)*i/8,v; double x=R*sin(r),y=R*cos(r),u0=sin(am),u1=cos(am);
    if(r<=am) v=(am-r<1e-12)?R:(x*0-e*y)/(u0*(0-y)-u1*(e-x)); else v=(0*y-x*a)/(u0*(y-a)-u1*(x)); if(v<m) m=v; } return m; }

#define SL 0.002
typedef struct { double a[5],b[5]; } Cell;   /* rho0, rho_e, kappa, R*, r* */
static double tolQ, Ta,Tb,Ra,Rb;             /* target linear in rho0 on [Ra,Rb] */
static double target(double r){ return Ta+(Tb-Ta)*(r-Ra)/(Rb-Ra); }
static double slackof(const Cell*c){
  double r0[2]={c->a[0],c->b[0]},re[2]={c->a[1],c->b[1]},R0=fmax(c->a[3],fmax(r0[0],re[0])),R1=c->b[3];
  if(R1<re[0]||R1<r0[0]) return 9;                                  /* R* is at least rho0 and rho_e */
  if(re[1]<beta(r0[0])||re[0]>bfun(r0[0])) return 9;                /* (6.1) for V=A_0 */
  double tm=fmin(sqrt(fmax(re[1]*re[1]/MU/MU-1,0)),re[1]/r0[0]); if(c->a[2]>tm||c->b[2]<-tm) return 9;
  double t0=fmin(sqrt(fmax(r0[1]*r0[1]/MU/MU-1,0)),r0[1]/re[0]),rm=(c->a[4]+c->b[4])/2,PR=0,PL=0,be=beta(R0);
  PR=hullrad(r0[0],re[0],R0,c->a[4],c->b[4],rm)-tolQ; if(PR<MU) PR=0;
  if(be>MU){ PL=hullrad(r0[0],re[0],be,PI/2-c->b[4],PI/2-c->a[4],PI/2-rm)-tolQ; if(PL<.3) PL=0; }
  double A[2][2][NL],B[2][2][NL];
  if(!Jcell(r0,re,r0[1],t0,re[1],fmin(c->b[2],tm),R1,rm,PR,A)) return 9; if(!Jcell(r0,re,r0[1],t0,re[1],fmin(-c->a[2],tm),R1,PI/2-rm,PL,B)) return 9;
  double best=-9; for(int l=0;l<NL;l++){ double m=9; for(int a=0;a<2;a++) for(int e=0;e<2;e++){ double v=lam[l]*PI-A[a][e][l]-B[a][e][l]-target(r0[a]); if(v<m) m=v; } if(m>best) best=m; } return best; }
static long cells,maxev; static int fail; static double minslack;
static void rec(const Cell*c,int depth){ static const double sc[5]={.012,.05,.25,.02,.15};
  if(fail) return; double g=slackof(c); if(g>=SL){ cells++; if(g<minslack) minslack=g; return; }
  if(depth>60||evals>maxev){ fail=1; printf("  FAIL slack %.4f rho0 %.4f-%.4f rho_e %.4f-%.4f kappa %.3f-%.3f R* %.4f-%.4f r* %.1f-%.1f\n",g,c->a[0],c->b[0],c->a[1],c->b[1],c->a[2],c->b[2],c->a[3],c->b[3],c->a[4]*180/PI,c->b[4]*180/PI); return; }
  int k=0; double w=-1; for(int i=0;i<5;i++){ double q=(c->b[i]-c->a[i])/sc[i]; if(q>w){ w=q;k=i; } }
  Cell d=*c; double m=(c->a[k]+c->b[k])/2; d.b[k]=m; rec(&d,depth+1); d=*c; d.a[k]=m; rec(&d,depth+1); }
int main(int c,char**v){ double sh=atof(v[2]); n=atoi(v[3]); MM=sqrt(PI*PI/4-1); for(int l=0;l<NL;l++) lam[l]=.35+.13*l; tolQ=MM*PI/2/n;
  for(int i=0;i<=n;i++){ sn[i]=sin(i*PI/2/n); cs[i]=cos(i*PI/2/n); }
  double Y[200],L[200]; int N=0; FILE*f=fopen(v[1],"r"); char buf[300]; while(fgets(buf,300,f)) if(buf[0]!='#'&&sscanf(buf,"%lf %lf",&Y[N],&L[N])==2){ if(getenv("RHO_TABLE")) Y[N]=log(Y[N]); N++; } fclose(f);
  int i0=c>4?atoi(v[4]):0,i1=c>5?atoi(v[5]):N-2; int bad=0;
  for(int i=i0;i<=i1&&i+1<N;i++){ Ra=i?exp(Y[i]):MU; Rb=(i+2==N)?MM:exp(Y[i+1]); Ta=L[i]-sh; Tb=L[i+1]-sh; fail=0; minslack=9; cells=0; long e0=evals; maxev=evals+4000000;
    Cell q={{Ra,MU,-1.93,Ra,0},{Rb,MM,1.93,MM,PI/2}}; rec(&q,0); if(fail) bad++;
    printf("rho0 in [%.4f,%.4f] target %.4f %.4f : %s  cells %ld  evals %ld  min accepted slack %.4f\n",Ra,Rb,Ta,Tb,fail?"NOT VERIFIED":"verified",cells,evals-e0,minslack); fflush(stdout); }
  printf("%s\n",bad?"some cells not verified":"all verified"); return 0; }
