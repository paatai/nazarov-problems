/* Curated by Paata Ivanisvili
   Audit of NOTE_A4.md, Lemma 4 with the extra condition "the arc passes above P".
   M1 = sup of lam*length - int (rho-rho0)dr/sin r over chains with vertices on the boundary of R, P allowed as a vertex (the claim of the note)
   M2 = the same, but with one more vertex V in the interior of R such that P lies on the edge from V to the next vertex, V a strict local maximum along this edge line.
   Random parameters; prints the cases with M2 > M1 + tol.   usage: lemma4 seed trials n mode(0 left arc: |P|=beta(R*), 1 right arc: |P|=R0<=R, 2 any P) lammax */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#define PI 3.14159265358979323846
#define MU 0.56
#define NM 400
static double bfun(double v){ double t=PI*PI/4-v*v; return t>0?sqrt(t):0; }
static double beta(double v){ double b=bfun(v),K=(PI/2)*(1-1/b),lo=0,hi=PI/2; if(b<1) return 1; if(K>=hi-1) return 0; for(int i=0;i<60;i++){ double m=(lo+hi)/2; if(m-sin(m)<K) lo=m; else hi=m; } return b*cos(hi); }
static double I_(double z1,double s1,double z2,double s2){ double d=z2-z1; if(fabs(d)<1e-9) return (s1-s2)/z1; return (s1*z2-s2*z1)/d*log(z2/z1); }
static double u01(void){ return rand()/(RAND_MAX+1.0); }
int main(int c,char**v){ srand(atoi(v[1])); long T=atol(v[2]); int n=atoi(v[3]),mode=atoi(v[4]); double lmax=atof(v[5]);
  static double z[NM],s[NM],F[NM],B[NM],ang[NM]; long bad=0,tot=0,loc=0; double worst=0,gap=9; 
  for(long t=0;t<T;t++){
    double MS=sqrt(PI*PI/4-1),r0=MU+(MS-MU)*u01(),re=MU+(fmin(MS,bfun(r0))-MU)*u01(); if(re<beta(r0)) continue; double R=fmax(r0,re)+(MS-fmax(r0,re))*u01();
    double t0=fmin(sqrt(fmax(r0*r0/MU/MU-1,0)),r0/re),tm=fmin(sqrt(fmax(re*re/MU/MU-1,0)),re/r0),te=tm*(2*u01()-1),lam=.35+(lmax-.35)*u01(); if(t0<1) continue; /* interior local maxima need a first edge of slope > 1 */
    double a=u01()*PI/2,rad; if(mode==0){ rad=beta(R); if(rad<MU) continue; } else if(mode==1) rad=R*(1-.03*u01()); else rad=MU+(R-MU)*u01();
    double us=sin(a),uc=cos(a),q=uc-t0*us,b=us-te*uc,Rb=R; if(q>1e-12&&r0/q<Rb) Rb=r0/q; if(b>1e-12&&re/b<Rb) Rb=re/b; if(Rb<=rad) continue; 
    double pz=rad*us,ps=rad*uc; int k=n-1; 
    for(int i=0;i<k;i++){ ang[i]=(i+1)*PI/2/n; double S=sin(ang[i]),C=cos(ang[i]),A=C-t0*S,Bq=S-te*C,r=R; if(A>1e-12&&r0/A<r) r=r0/A; if(Bq>1e-12&&re/Bq<r) r=re/Bq; z[i]=r*S; s[i]=r*C; }
    z[k]=re; s[k]=0; ang[k]=PI/2;
    /* value of an edge, with P inserted if the edge passes below P */
    #define EDGE(z1,s1,z2,s2) (-I_(z1,s1,z2,s2)+lam*hypot((z2)-(z1),(s2)-(s1)))
    #define FIRST(z2,s2) (-r0*log((z2)/(2*r0))+lam*hypot(z2,(s2)-r0))
    double best=-1e9; 
    for(int j=0;j<=k;j++){ /* F[j]: best chain from A0 to node j, above P */
      double f; int cr=ang[j]>a; double rc=cr?(-z[j]*r0)/(us*(s[j]-r0)-uc*z[j]):9; f=(cr&&rc<rad)?FIRST(pz,ps)+EDGE(pz,ps,z[j],s[j]):FIRST(z[j],s[j]);
      for(int i=0;i<j;i++){ double e; int cx=ang[i]<=a&&ang[j]>a; double r1=cx?(z[i]*s[j]-z[j]*s[i])/(us*(s[j]-s[i])-uc*(z[j]-z[i])):9; e=(cx&&r1<rad)?EDGE(z[i],s[i],pz,ps)+EDGE(pz,ps,z[j],s[j]):EDGE(z[i],s[i],z[j],s[j]); if(F[i]+e>f) f=F[i]+e; }
      F[j]=f; }
    best=F[k];
    B[k]=0; for(int i=k-1;i>=0;i--){ double w=-1e9; for(int j=i+1;j<=k;j++){ double e=EDGE(z[i],s[i],z[j],s[j])+B[j]; if(e>w) w=e; } B[i]=w; }  /* used only beyond P */
    /* M2 */
    double b2=-1e9,V[2]={0,0},W[2]={0,0}; int from=-2;
    for(int j=0;j<=k;j++) if(ang[j]>a){ double dz=pz-z[j],ds=ps-s[j],L=hypot(dz,ds); dz/=L; ds/=L;
      double g1=-1e9,g2=-1e9,Vz=0,Vs=0; int f1=-3; for(int h=0;h<4000;h++){ double tt=h*.0005,zz=pz+tt*dz,ss=ps+tt*ds; if(zz<=1e-6||hypot(zz,ss)>=R||ss>r0+t0*zz) break; double an=atan2(zz,ss),en=EDGE(zz,ss,z[j],s[j])+B[j];
        double x=-1e9; int fr=-3; double ez=z[j]-zz,es=s[j]-ss; if(zz*es-(ss-r0)*ez<=0){ x=FIRST(zz,ss); fr=-1; } /* convex at V */
        for(int i=0;i<k&&ang[i]<an;i++) if((zz-z[i])*es-(ss-s[i])*ez<=0){ double e=F[i]+EDGE(z[i],s[i],zz,ss); if(e>x){ x=e; fr=i; } } if(fr==-3) continue;
        if(h>=2&&g1>g2+1e-12&&g1>x+en+1e-12&&g1>b2){ b2=g1; V[0]=Vz; V[1]=Vs; W[0]=z[j]; W[1]=s[j]; from=f1; } g2=g1; g1=x+en; Vz=zz; Vs=ss; f1=fr; } }
    tot++; if(b2>-1e8) loc++; if(b2>best-gap) gap=best-b2; if(b2>best+1e-4){ bad++; if(b2-best>worst){ worst=b2-best; printf("M2-M1=%.5f (M1 %.5f) rho0 %.3f rhoe %.3f slope %.3f tilt %.3f R %.3f lam %.3f P: angle %.1f dist %.3f | V=(%.3f,%.3f) next (%.3f,%.3f) prev %d\n",b2-best,best,r0,re,t0,te,R,lam,a*180/PI,rad,V[0],V[1],W[0],W[1],from); fflush(stdout); } } }
  printf("mode %d lammax %.2f n %d: tested %ld, with an interior local maximum along the line through P %ld; M2>M1+1e-4 in %ld cases, largest excess %.5f, smallest M1-M2 %.5f\n",mode,lmax,n,tot,loc,bad,worst,gap); return 0; }
