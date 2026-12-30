// Curated by Paata Ivanisvili
// Quotient I/S for the example with N ~ 2^R, R up to several thousand. Coefficients a(n) = (-1)^n A(p(n)) (constant on runs),
// lambda(n) = n - (beta/pi) log p(n), holes at p(n). f(1/2-u) = sum_p A(p) p^{-i beta_u} e(-(p+1)u) (1-e(-(L-1)u))/(1-e(-u)).
// u = binary expansion with R+70 random digits. usage: bigR R K beta x0 samples_per_scale
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
#include <stdint.h>
#include <omp.h>
static double Af(double x){ double ly=x*M_LN2; return (1-exp(-0.5*ly))/ly; } // x = log2 y
static uint64_t rng(uint64_t*s){ uint64_t z=(*s+=0x9E3779B97F4A7C15ULL); z=(z^(z>>30))*0xBF58476D1CE4E5B9ULL; z=(z^(z>>27))*0x94D049BB133111EBULL; return z^(z>>31); }
static double fracshift(const unsigned char*b,int x){ // frac(2^x u), digits b[1],b[2],...
  double v=0,w=0.5; for(int j=1;j<=60;j++){ if(b[x+j]) v+=w; w*=0.5; } return v; }
int main(int argc,char**argv){
  int R=atoi(argv[1]); double K=atof(argv[2]),beta=atof(argv[3]); int x0=atoi(argv[4]); int ns=atoi(argv[5]);
  int*d=calloc(R+1,sizeof(int)); int dm=0; double S=0,H2=0; long runs=0;
  for(int x=x0;x<R;x++){ int e=(int)ceil(log2(K*x)-1e-12); if(e<0)e=0; if(e>x-1)e=x-1; d[x]=e; if(e>dm)dm=e; runs+=1L<<e; }
  double**lg=malloc((dm+1)*sizeof(double*));
  for(int e=0;e<=dm;e++){ long D=1L<<e; lg[e]=malloc(D*sizeof(double)); for(long r=0;r<D;r++) lg[e][r]=log1p((double)r/D); }
  // S = sum_{n kept} A/n  (lower bound for sum |a_j|/j), and Sj with the true index
  double Sj=0,cnt=0;
  for(int x=x0;x<R;x++){ long D=1L<<d[x]; double L=ldexp(1,x-d[x]);
    for(long r=0;r<D;r++){ double lp=x+lg[d[x]][r]/M_LN2, a=Af(lp); H2+=a*a;
      if(x<=22){ double p=ldexp(1,x)+r*L; for(double n=p+1;n<p+L;n++){ cnt++; S+=a/n; Sj+=a/cnt; } }
      else { double t=log1p(1.0/(D+r)); S+=a*t; Sj+=a*t; } } }
  // minimal gap check: phase decrease per step must be <=1
  double mg=0; for(int x=x0;x<R;x++){ double s=beta/M_PI*log1p(1.0/(1L<<d[x])); if(s>mg)mg=s; }
  double tot=0,totG=0,totH=0,var=0; double*per=calloc(R+3,sizeof(double));
  #pragma omp parallel for schedule(dynamic,1) reduction(+:tot,totG,totH,var)
  for(int i=1;i<=R+1;i++){
    uint64_t st=12345+7919ULL*i; unsigned char*b=calloc(R+200,1); double m1=0,m2=0,mg1=0,mh=0;
    int nn = i<=12? 16*ns : ns;
    for(int s=0;s<nn;s++){
      memset(b,0,R+200); b[i+1]=1; for(int j=i+2;j<R+130;j++) b[j]=rng(&st)&1;
      double u=fracshift(b,0), v=fracshift(b,i); // v=2^i u in [1/2,1)
      double bu=beta*(1-2*u);
      double den = i<40 ? ldexp(sin(M_PI*u),i) : M_PI*v; // 2^i sin(pi u)
      double sr=0,si=0,gr=0,gi=0,hr=0,hi=0;
      for(int x=x0;x<R;x++){ int e=d[x]; long D=1L<<e; int l=x-e;
        double fl=fracshift(b,l), fx=fracshift(b,x);
        double a1=fl-u; a1-=floor(a1+0.5); double a2=fl-floor(fl+0.5); // (L-1)u, L u mod 1 in [-1/2,1/2)
        double c1=sin(M_PI*a1)/den, c2=sin(M_PI*a2)/den; double hs=ldexp(1.0,-i);
        double Tr=0,Ti=0;
        const double*q=lg[e]; double x2=x*M_LN2;
        #pragma omp simd reduction(+:Tr,Ti)
        for(long r=0;r<D;r++){ double ly=x2+q[r]; double A=(1-exp(-0.5*ly))/ly; double ph=-bu*ly-2*M_PI*(fx+r*fl-floor(r*fl)); Tr+=A*cos(ph); Ti+=A*sin(ph); }
        // factor for f: e(-(p+1)u) * e(-(a1-u)/2) * sin(pi a1)/sin(pi u) ; for G: e(-pu) e(-(a2-u)/2) sin(pi a2)/sin(pi u)
        double t1=-2*M_PI*(u+(a1-u)/2), t2=-2*M_PI*((a2-u)/2);
        sr+=c1*(Tr*cos(t1)-Ti*sin(t1)); si+=c1*(Tr*sin(t1)+Ti*cos(t1));
        gr+=c2*(Tr*cos(t2)-Ti*sin(t2)); gi+=c2*(Tr*sin(t2)+Ti*cos(t2));
        hr+=hs*Tr; hi+=hs*Ti; }
      double F=hypot(sr,si); m1+=F; m2+=F*F; mg1+=hypot(gr,gi); mh+=hypot(hr,hi); }
    m1/=nn; m2/=nn; tot+=0.5*m1; totG+=0.5*mg1/nn; totH+=0.5*mh/nn; var+=0.25*(m2-m1*m1)/nn; per[i]=0.5*m1; free(b); }
  printf("R=%d K=%g beta=%g x0=%d runs=%ld maxstep=%.3f | S=%.4f Sj=%.4f | half-int: f %.4f (+-%.4f) smooth+steps %.4f holes %.4f [L2 bound %.4f] | I/S = %.4f\n",
    R,K,beta,x0,runs,mg,S,Sj,tot,sqrt(var),totG,totH,sqrt(H2)/2,2*tot/Sj);
  if(argc>6){ for(int i=1;i<=R+1;i++) if(i<=10||i%(R/16)==0) printf("  i=%d  int_{U_i}|f| = %.5f   times i: %.4f\n",i,per[i],per[i]*i); }
}
