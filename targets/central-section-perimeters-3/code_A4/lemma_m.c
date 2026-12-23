/* Curated by Paata Ivanisvili
   N114, Lemma M (constructor_A4.md, Section 4): if per_K = 2 pi, then rho_K >= 0.62.
   For every mu' in [mu_lo,mu_hi] and every curve S of the class described there we prove
        (1/2) int_{-pi/2}^{pi/2} rho_S W(|r|) dr  >=  pi y0^2/4 + SL,     W(r) = sin r sqrt(y0^2-cos^2 r)_+ , y0 in (0,1).
   The functional lam*length-(1/2)int rho W is convex in the radius of every vertex, so only polygons with vertices on the boundary of the admissible
   convex polygonal region occur; along a boundary segment between two nodes (length <= d) its second derivative is >= -sum l_i y0^2/(16 lam h_i^2),
   (l_i the adjacent edges, h_i the distance of their lines from 0), so the vertices can be moved to nodes at the cost computed in "slack" (constructor_A4.md, 6.3).
   Branch and bound in (mu', a=rho(pi/2), kappa), mu' <= a <= betainv(mu').
   Every computed quantity is a sum of at most 10^4 terms of size <= 10 with relative errors <= 10^-14 each: the total rounding error is < 10^-9 < SL/1000.
   compile without -ffast-math (sums may be reordered, which does not change the error bound):  gcc -O3 -march=native -fopenmp-simd -o lemma_m lemma_m.c -lm ;  usage: lemma_m N mu_lo mu_hi ncells y0 */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#define PI 3.14159265358979323846
#define NMAX 800
#define NL 44
#define SL 1e-5
static double Y0; static double MM, W0; static int N; static double lam[NL], th[NMAX], sn[NMAX], cs[NMAX]; static long evals=0,maxev; 
/* beta(v): lower bound; betainv(x): upper bound for the largest v with beta(v)<=x */
static double beta_lo(double v){ double t=PI*PI/4-v*v; if(t<=1) return t>1-1e-7?1-1e-9:1; double b=sqrt(t)*(1-1e-14),K=(PI/2)*(1-1/(b*(1+3e-14)))*(1+1e-13)+1e-15,lo=0,hi=2.5; for(int i=0;i<100;i++){ double m=(lo+hi)/2; if(m-sin(m)>K+1e-14) hi=m; else lo=m; } return b*cos(hi)*(1-1e-13)-1e-14; }
static double betainv_up(double x){ if(x>=1-2e-9) return MM; double lo=1.0,hi=MM; if(beta_lo(lo)>=x) return lo; for(int i=0;i<100;i++){ double t=(lo+hi)/2; if(beta_lo(t)>=x) hi=t; else lo=t; } return hi+1e-13; }
/* primitive functions for the weight dnu = sqrt(y0^2-y^2) dy, y=cos r : mass and first moment of r (moment by Gauss quadrature in t, y=y0 sin t) */
static double mass(double y1,double y2){ double a=asin(fmin(y1/Y0,1)),b=asin(fmin(y2/Y0,1)); return Y0*Y0/2*((b-a)+(sin(2*b)-sin(2*a))/2); }
static double moment(double y1,double y2){ static const double g[5]={-.9061798459386640,-.5384693101056831,0,.5384693101056831,.9061798459386640},w[5]={.2369268850561891,.4786286704993665,.5688888888888889,.4786286704993665,.2369268850561891}; double a=asin(fmin(y1/Y0,1)),b=asin(fmin(y2/Y0,1)),s=0; int M=8; for(int k=0;k<M;k++){ double l=a+(b-a)*k/M,h=(b-a)/M; for(int i=0;i<5;i++){ double t=l+h*(g[i]+1)/2,c=cos(t); s+=h/2*w[i]*Y0*Y0*c*c*acos(Y0*sin(t)); } } return s; }
/* J: sup over chains of lam*len-(1/2)int rho W ; m: two radii of the top point, a: two radii at pi/2 */

/* the region for one half, for given mu2 (upper end of the mu'-cell), a2, te:  strip s<=mu2 ; line z<=a2+te*s ; convex polygon H containing
   {|x|<=R_c(r)}, R_c(r)=M if mu2/sin r>=1, else betainv(mu2/sin r) (nonincreasing in r). Boundary nodes: all rays and the corners. */
#define KMAX (NMAX+8)
static double Hz[NMAX],Hs[NMAX],H_m=-1;
static void hull(double m2){ if(m2==H_m) return; H_m=m2; double De=PI/2/N; static double z[NMAX],s[NMAX]; static int st[NMAX]; int k=0;
  for(int i=0;i<=N;i++){ double r=MM; if(i>0){ double q=(i>1)?m2/sn[i-1]:2; if(q<1) r=betainv_up(q); } r/=cos(De)*(1-1e-14); z[i]=r*sn[i]; s[i]=r*cs[i]; }
  for(int i=0;i<=N;i++){ while(k>=2){ int a=st[k-2],b=st[k-1]; if((z[b]-z[a])*(s[i]-s[b])-(s[b]-s[a])*(z[i]-z[b])>=0) k--; else break; } st[k++]=i; }
  for(int q=0;q+1<k;q++){ int a=st[q],b=st[q+1]; double A=(z[b]-z[a])/(s[a]*z[b]-s[b]*z[a]),B=(s[a]-s[b])/(s[a]*z[b]-s[b]*z[a]); for(int i=a;i<=b;i++){ double r=(1+1e-13)/(A*cs[i]+B*sn[i]); Hz[i]=r*sn[i]; Hs[i]=r*cs[i]; } } }
static double dmax,blen,s1,rzone;
static void J(const double m[2],const double a[2],double te,double out[2][2][NL]){ static double z[KMAX],s[KMAX],an[KMAX],w[KMAX],cb[KMAX],sb[KMAX],W[KMAX][NL]; static double Im[KMAX][KMAX],Dm[KMAX][KMAX]; evals++; hull(m[1]); double m2=m[1],a2=a[1]; int K=0;
  for(int i=0;i<=N;i++){ /* radial functions of the three lines as A cos r+B sin r (=1/rho) */
    double g1=cs[i]/m2,g2=(sn[i]-te*cs[i])/a2,g3=1/hypot(Hz[i],Hs[i]),g=g1; if(g2>g) g=g2; if(g3>g) g=g3; if(i==0) g=1/m2; if(i==N) g=1/a2; an[K]=th[i]; z[K]=sn[i]/g; s[K]=cs[i]/g; K++;
    if(i<N){ double A3,B3,den=Hs[i]*Hz[i+1]-Hs[i+1]*Hz[i]; A3=(Hz[i+1]-Hz[i])/den; B3=(Hs[i]-Hs[i+1])/den; double A[3]={1/m2,-te/a2,A3},B[3]={0,1/a2,B3},c[3]; int nc=0;
      for(int p=0;p<3;p++) for(int q=p+1;q<3;q++){ double dA=A[p]-A[q],dB=B[p]-B[q]; double r=atan2(-dA,dB); if(r<0) r+=PI; if(r>th[i]+1e-13&&r<th[i+1]-1e-13){ int o=3-p-q; double g0=A[p]*cos(r)+B[p]*sin(r),go=A[o]*cos(r)+B[o]*sin(r); if(go<=g0*(1+1e-12)) c[nc++]=r; } }
      if(nc>1&&c[1]<c[0]){ double t=c[0];c[0]=c[1];c[1]=t; } if(nc>2) nc=2; for(int q=0;q<nc;q++){ double r=c[q],gg=0; for(int p=0;p<3;p++){ double x=A[p]*cos(r)+B[p]*sin(r); if(x>gg) gg=x; } an[K]=r; z[K]=sin(r)/gg; s[K]=cos(r)/gg; K++; } } }
  /* weights of the cells between consecutive nodes */
  int L=K-1; for(int k=0;k<L;k++){ double r1=an[k],r2=an[k+1]; if(cos(r2)>=Y0-1e-15){ w[k]=0; cb[k]=1; sb[k]=0; continue; } double y1=k+1==L?0:cos(r2),y2=fmin(cos(r1),Y0); w[k]=mass(y1,y2); double rb=w[k]>1e-14?moment(y1,y2)/w[k]:(r1+r2)/2; cb[k]=cos(rb); sb[k]=sin(rb); }
  int c0=0; while(c0<L&&w[c0]==0) c0++;
  #define EDG(z1,s1,z2,s2,i,j,I,D) { double den=(s1)*(z2)-(s2)*(z1),A=((z2)-(z1))/den,B=((s1)-(s2))/den,v=0; int c1=(i)>c0?(i):c0; _Pragma("omp simd reduction(+:v)") for(int c=c1;c<(j);c++) v+=w[c]/(A*cb[c]+B*sb[c]); I=.5*v; D=sqrt(((z2)-(z1))*((z2)-(z1))+((s2)-(s1))*((s2)-(s1))); }
  dmax=blen=rzone=0; s1=1; for(int k=0;k<L;k++){ double d=hypot(z[k+1]-z[k],s[k+1]-s[k]); if(d>dmax) dmax=d; blen+=d; } for(int k=0;k<=L;k++) if(an[k]>=th[N-1]-1e-15){ double x=hypot(z[k],s[k]); if(x>rzone) rzone=x; if(k<L&&an[k]<=th[N-1]+1e-15) s1=s[k]; }
  for(int i=1;i<L;i++) for(int j=i+1;j<=L;j++) EDG(z[i],s[i],z[j],s[j],i,j,Im[i][j],Dm[i][j]);
  for(int e=0;e<2;e++){ for(int l=0;l<NL;l++) W[L][l]=lam[l]*fabs(a2-a[e]);
    for(int i=L-1;i>=1;i--){ double I,D; EDG(z[i],s[i],a[e],0.0,i,L,I,D); double *Wi=W[i]; for(int l=0;l<NL;l++) Wi[l]=lam[l]*D-I; for(int j=i+1;j<=L;j++){ double I1=Im[i][j],D1=Dm[i][j],*Wj=W[j]; for(int l=0;l<NL;l++){ double v=lam[l]*D1-I1+Wj[l]; if(v>Wi[l]) Wi[l]=v; } } }
    for(int q=0;q<2;q++){ double I0,D0; EDG(0.0,m[q],a[e],0.0,0,L,I0,D0); double b0=0; (void)b0; for(int l=0;l<NL;l++) out[q][e][l]=lam[l]*D0-I0; for(int st=0;st<2;st++){ double top=st?m2:m[q],ex=st?m2-m[q]:0; if(st){ EDG(0.0,top,a[e],0.0,0,L,I0,D0); for(int l=0;l<NL;l++){ double v=lam[l]*(D0+ex)-I0; if(v>out[q][e][l]) out[q][e][l]=v; } }
        for(int j=1;j<=L;j++){ EDG(0.0,top,z[j],s[j],0,j,I0,D0); for(int l=0;l<NL;l++){ double v=lam[l]*(D0+ex)-I0+W[j][l]; if(v>out[q][e][l]) out[q][e][l]=v; } } } } } }
/* phi: bound for l/h^2 of the edge from a boundary vertex with ordinate s in [s1,m2] to the end point (a1,0), D=a2-a1, c=sqrt(1+te_+^2) */
static double phi(double D,double c,double s,double a1){ double x=D+c*s; return x*x*x/(s*s*a1*a1); }
static double slack(double m1,double m2,double a1,double a2,double k1,double k2,int*bl){ double tm=fmin(sqrt(fmax(a2*a2/m1/m1-1,0)),a2/m1)*(1+1e-12)+1e-12; if(k1>tm||k2<-tm) return 9; if(k2>tm) k2=tm; if(k1<-tm) k1=-tm;
  double m[2]={m1,m2},a[2]={a1,a2},A[2][2][NL],C[2][2][NL],D=a2-a1,De=PI/2/N,te[2]={k2,-k1},d=0,B=0,E1=0,E2=0;
  for(int h=0;h<2;h++){ J(m,a,te[h],h?C:A); if(dmax>d) d=dmax; B+=blen; double c=te[h]>0?sqrt(1+te[h]*te[h]):1; E1+=.5*Y0*De*D*rzone*rzone/(a1*a2); E2+=fmax(phi(D,c,s1,a1),phi(D,c,m2,a1)); }
  double best=-9,q8=d*d/8*(1+1e-9),E3=2*q8*Y0/(sqrt(2)*m1);
  for(int l=0;l<NL;l++){ double w=9,cost=q8*Y0*Y0/(16*lam[l])*(2/(m1*m1)*(4*B+2*D+2*(m2-m1))); for(int q=0;q<2;q++) for(int e=0;e<2;e++){ double v=lam[l]*PI-A[q][e][l]-C[q][e][l]-W0-cost; if(e==0) v-=E1+E3+q8*Y0*Y0/(16*lam[l])*E2; if(v<w) w=v; } if(w>best){ best=w; *bl=l; } } return best; }
static int fail,lmin,lmax; static double ms; static long cells;
static void rec(double m1,double m2,double a1,double a2,double k1,double k2,int d){ if(fail) return; int bl=0; double g=slack(m1,m2,a1,a2,k1,k2,&bl); if(g>=SL){ if(g<8){ cells++; if(g<ms) ms=g; if(bl<lmin) lmin=bl; if(bl>lmax) lmax=bl; } return; }
  if(d>24||evals>maxev){ fail=1; printf("   not proved: slack %.6f mu' %.5f-%.5f a %.4f-%.4f kappa %.3f-%.3f lam %.3f\n",g,m1,m2,a1,a2,k1,k2,lam[bl]); return; }
  double q0=(m2-m1)/.004,q1=(a2-a1)/.02,q2=(k2-k1)/.15; if(q0>=q1&&q0>=q2){ double t=(m1+m2)/2; rec(m1,t,a1,a2,k1,k2,d+1); rec(t,m2,a1,a2,k1,k2,d+1);} else if(q1>=q2){ double t=(a1+a2)/2; rec(m1,m2,a1,t,k1,k2,d+1); rec(m1,m2,t,a2,k1,k2,d+1);} else { double t=(k1+k2)/2; rec(m1,m2,a1,a2,k1,t,d+1); rec(m1,m2,a1,a2,t,k2,d+1);} }
int main(int c,char**v){ N=atoi(v[1]); double l=atof(v[2]),h=atof(v[3]); int nc=atoi(v[4]); if(N>NMAX-10) return 1; Y0=atof(v[5]); MM=sqrt(PI*PI/4-1)*(1+1e-15); W0=PI*Y0*Y0/4; for(int i=0;i<NL;i++) lam[i]=.08*pow(1.12,i); 
  double De=PI/2/N; for(int i=0;i<=N;i++){ th[i]=i*De; sn[i]=sin(th[i]); cs[i]=cos(th[i]); } cs[N]=0;
  printf("N %d, W0 %.6f\n",N,W0); int bad=0;
  for(int i=0;i<nc;i++){ double m1=l+(h-l)*i/nc,m2=l+(h-l)*(i+1)/nc; fail=0; ms=9; cells=0; lmin=NL; lmax=0; long e0=evals; maxev=evals+20000; rec(m1,m2,m1,betainv_up(m2),-1.96,1.96,0); if(fail) bad++; printf("mu' in [%.5f,%.5f], a in [%.4f,%.4f]: %s  cells %ld evals %ld min slack %.5f (relative %.4f) lambda %.2f-%.2f\n",m1,m2,m1,betainv_up(m2),fail?"NOT PROVED":"excluded",cells,evals-e0,ms,ms/W0,lam[lmin==NL?0:lmin],lam[lmax]); fflush(stdout); }
  printf(bad?"NOT PROVED\n":"PROVED: no mu' in [%.4f,%.4f]\n",l,h); return bad; }
