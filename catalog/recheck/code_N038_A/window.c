/* Own exact verifier (N038, deep reading A) for the hypotheses (a), (b), (c) of the window lemma,
   written from the text of the lemma only.  All final inequalities are checked in integer arithmetic,
   for every slope of the closed cell; floating point only proposes the test functions.

   Slope variable u = 3t/(1+t); cell [P0,P1]/Q0, Q0 = 2^34.
   case 1 (window at t=1):   shifts 3a+(b-a)v, v=u,           (a,b)=(j,i);
   case 2 (window at t=3/4): shifts 3a+(b-a)v, v=U=(3-u)/(1+u), (a,b)=(i_l, j_{l+1}).
   integer weights by class   same sign / exactly one zero / opposite signs / (0,0):
       4 nu_1 = (1,2,1,4)/4 ;  4 nu_0 = (3,3,2,2)/6 (case 1), (2,3,3,2)/6 (case 2) ;
       4 nu_h = 4 nu_0^2/nu_1 = (18,9,8,2)/18 (case 1), (8,9,18,2)/18 (case 2).

   (a)  int f_b^{-q} <= C rho^b : dual test with g piecewise linear (L_u^b phi rounded), a step function:
        (1/16) sum w a(x) r(x)^{q+1} <= rho a(y), x=(y-s)/4, r=g/L_u g.
   (b)  theta : psi step function, linear on the last cell, psi>0 inside: L_{nu0} psi >= theta psi;
        theta+: psi+ positive step function: L_{nu0} psi+ <= theta+ psi+.
   (c)  sigma : g>0 step function, S=L_{nuh} g/g, a>0 step function:
        sum nu_h(d) (a S^{q-1})((y-s_d)/4) <= sigma a(y).
   Output per cell: P0 P1 rho theta theta+ sigma, in units 10^-6, rounded in the safe direction. */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
#include <stdint.h>
#include <assert.h>
typedef __int128 i128; typedef unsigned __int128 u128; typedef int64_t i64;
#define FB 20
static const i64 Q0=(i64)1<<34;
static inline i64 fdiv(i128 a,i128 b){ i128 q=a/b,r=a%b; if(r!=0&&((r<0)!=(b<0)))q--; return (i64)q; }
static inline i64 cdiv(i128 a,i128 b){ return -fdiv(-a,b); }
static int A_[9],B_[9]; static i64 slo[9],shi[9];
static int cls(int a,int b){ if(a==0&&b==0)return 3; if(a==0||b==0)return 1; return a==b?0:2; }
static void setcell(i64 v0,i64 v1){ int n=0; for(int a=-1;a<=1;a++)for(int b=-1;b<=1;b++){ int d=b-a; A_[n]=a;B_[n]=b;
    slo[n]=3*a*Q0+d*(d>=0?v0:v1); shi[n]=3*a*Q0+d*(d>=0?v1:v0); n++; } }
/* ---------- step functions, half line cells k=0..M-1, even ------------- */
static inline int mir(i64 c){ return (int)(c>=0?c:-1-c); }
/* ranges of image cells for x-cell k under 4x+s ; */
static inline void fw(int k,int n,int M,i64*lo,i64*hi){ *lo=4*(i64)k+fdiv((i128)slo[n]*M,Q0); *hi=4*(i64)k+4+cdiv((i128)shi[n]*M,Q0)-1; }
/* cells of x=(y-s)/4 for y in cell k */
static inline void bw(int k,int n,int M,i64*lo,i64*hi){ *lo=fdiv((i128)k*Q0-(i128)shi[n]*M,(i128)4*Q0); *hi=cdiv((i128)(k+1)*Q0-(i128)slo[n]*M,(i128)4*Q0)-1; }
static i64 *Flo,*Fhi,*Blo,*Bhi;
static void tables(int M){ for(int n=0;n<9;n++)for(int k=0;k<M;k++){ fw(k,n,M,&Flo[n*(i64)M+k],&Fhi[n*(i64)M+k]); bw(k,n,M,&Blo[n*(i64)M+k],&Bhi[n*(i64)M+k]); } }
static double upd(const double*f,int M,int k,const int*w){ double t=0; for(int n=0;n<9;n++){ i64 lo=Flo[n*(i64)M+k],hi=Fhi[n*(i64)M+k]; if(lo<-M)lo=-M; if(hi>M-1)hi=M-1; double v=0; for(i64 c=lo;c<=hi;c++){ double z=f[mir(c)]; if(z>v)v=z; } t+=w[cls(A_[n],B_[n])]*v; } return t; }
static i64 upi(const i64*f,int M,int k,const int*w){ i64 t=0; for(int n=0;n<9;n++){ i64 lo=Flo[n*(i64)M+k],hi=Fhi[n*(i64)M+k]; if(lo<-M)lo=-M; if(hi>M-1)hi=M-1; i64 v=0; for(i64 c=lo;c<=hi;c++){ i64 z=f[mir(c)]; if(z>v)v=z; } t+=w[cls(A_[n],B_[n])]*v; } return t; }
/* infimum; the last cell counts as 0 */
static double dnd(const double*f,int M,int k,const int*w){ double t=0; for(int n=0;n<9;n++){ i64 lo=Flo[n*(i64)M+k],hi=Fhi[n*(i64)M+k]; if(lo<=-M||hi>=M-1)continue; double v=1e300; for(i64 c=lo;c<=hi;c++){ double z=f[mir(c)]; if(z<v)v=z; } t+=w[cls(A_[n],B_[n])]*v; } return t; }
static i64 dni(const i64*f,int M,int k,const int*w){ i64 t=0; for(int n=0;n<9;n++){ i64 lo=Flo[n*(i64)M+k],hi=Fhi[n*(i64)M+k]; if(lo<=-M||hi>=M-1)continue; i64 v=INT64_MAX; for(i64 c=lo;c<=hi;c++){ i64 z=f[mir(c)]; if(z<v)v=z; } t+=w[cls(A_[n],B_[n])]*v; } return t; }
static double *d1,*d2,*d3; static i64 *i1,*i2,*i3;
static i64 theta_low(int M,const int*w0){ /* returns floor(10^6 theta) */
  for(int k=0;k<M;k++) d1[k]=(M-k)/(double)M;
  int wext=w0[0];
  for(int it=0;it<80;it++){ double m=0; for(int k=0;k<M-1;k++){ d2[k]=dnd(d1,M,k,w0)/6; if(d2[k]>m)m=d2[k]; }
    double v=fmin(d1[M-4],fmin(d1[M-3],d1[M-2])); d2[M-1]=wext/6.0*v; for(int k=0;k<M;k++) d1[k]=d2[k]/m; }
  for(int k=0;k<M;k++){ i1[k]=(i64)floor(ldexp(d1[k],30)); if(i1[k]<1) return 0; }
  i64 best=INT64_MAX;
  for(int k=0;k<M-1;k++){ i64 t=dni(i1,M,k,w0); i64 r=fdiv((i128)1000000*t,(i128)6*i1[k]); if(r<best)best=r; }
  { i64 v=i1[M-4]; if(i1[M-3]<v)v=i1[M-3]; if(i1[M-2]<v)v=i1[M-2]; i64 r=fdiv((i128)1000000*wext*v,(i128)6*i1[M-1]); if(r<best)best=r; }
  /* on [1-1/(4M),1): L psi >= 4 nu0(ext)*4 psi, factor 16 nu0(ext) = 4 wext/6 >= 1 */
  if(4*wext<6) return 0; if(best>1000000)best=1000000; return best; }
static i64 theta_up(int M,const int*w0){ for(int k=0;k<M;k++) d1[k]=1;
  for(int it=0;it<80;it++){ double m=0; for(int k=0;k<M;k++){ d2[k]=upd(d1,M,k,w0)/6; if(d2[k]>m)m=d2[k]; } for(int k=0;k<M;k++) d1[k]=d2[k]/m; }
  for(int k=0;k<M;k++) i1[k]=(i64)ceil(ldexp(d1[k],30))+1;
  i64 best=0; for(int k=0;k<M;k++){ i64 t=upi(i1,M,k,w0); i64 r=cdiv((i128)1000000*t,(i128)6*i1[k]); if(r>best)best=r; }
  if(best<1000000)best=1000000; return best; }
static i64 sigma_up(int M,const int*wh,int q,int b){ /* r=q, returns ceil(10^6 sigma) */
  for(int k=0;k<M;k++) d1[k]=1;
  for(int it=0;it<b;it++){ double m=0; for(int k=0;k<M;k++){ d2[k]=upd(d1,M,k,wh)/18; if(d2[k]>m)m=d2[k]; } for(int k=0;k<M;k++) d1[k]=d2[k]/m; }
  for(int k=0;k<M;k++) i1[k]=(i64)ceil(ldexp(d1[k],28))+1;             /* g */
  for(int k=0;k<M;k++){ i64 t=upi(i1,M,k,wh); u128 S=(((u128)t)<<FB)/((u128)18*(u128)i1[k])+1; assert(S<((u128)1<<26));
    u128 z=(u128)1<<FB; for(int e=0;e<q-1;e++) z=((z*S)>>FB)+1; assert(z<((u128)1<<38)); i2[k]=(i64)z; }   /* >= 2^FB S^{q-1} */
  for(int k=0;k<M;k++) d1[k]=1;
  for(int it=0;it<60;it++){ double m=0; for(int k=0;k<M;k++) d3[k]=d1[k]*i2[k];
    for(int k=0;k<M;k++){ double t=0; for(int n=0;n<9;n++){ i64 lo=Blo[n*(i64)M+k],hi=Bhi[n*(i64)M+k]; if(lo<-M)lo=-M; if(hi>M-1)hi=M-1; double v=0; for(i64 c=lo;c<=hi;c++){ double z=d3[mir(c)]; if(z>v)v=z; } t+=wh[cls(A_[n],B_[n])]*v; } d2[k]=t; if(t>m)m=t; }
    for(int k=0;k<M;k++){ d1[k]=d2[k]/m; if(d1[k]<1e-5)d1[k]=1e-5; } }
  for(int k=0;k<M;k++) i1[k]=(i64)ceil(ldexp(d1[k],20));
  i64 best=0;
  for(int k=0;k<M;k++){ i128 t=0; for(int n=0;n<9;n++){ i64 lo=Blo[n*(i64)M+k],hi=Bhi[n*(i64)M+k]; if(lo<-M)lo=-M; if(hi>M-1)hi=M-1; i64 v=0; for(i64 c=lo;c<=hi;c++){ i64 z=i1[mir(c)]*i2[mir(c)]; if(z>v)v=z; } t+=(i128)wh[cls(A_[n],B_[n])]*v; }
    i64 r=cdiv((i128)1000000*t,(i128)72*i1[k]*((i64)1<<FB)); if(r>best)best=r; }
  if(best<1000000)best=1000000; return best; }
/* ---------- (a): inverse moment of order q, law nu_1, slope variable u ------------------ */
static double *e0,*e1,*ad,*td; static i64 *G,*Rc,*AA;
static void Lstep(double*in,double*out,int M,double u){ for(int k=0;k<=M;k++){ double x=(double)k/M,s=0;
    for(int a=-1;a<=1;a++)for(int b=-1;b<=1;b++){ double y=fabs(4*x+3*a+(b-a)*u); if(y>=1)continue; double t=y*M; int l=(int)t; if(l>=M)l=M-1; s+=(2-abs(a))*(2-abs(b))/4.0*(in[l]+(in[l+1]-in[l])*(t-l)); } out[k]=s; } }
static i64 rho_up(int b,int GG,int RR,i64 P0,i64 P1,int q){ setcell(P0,P1);
  int Mg=1,Mr=1; for(int i=0;i<b+GG;i++)Mg*=4; for(int i=0;i<b+RR;i++)Mr*=4; int Ma=Mr/4, ratio=Mr/Mg; double um=0.5*(P0+P1)/(double)Q0;
  for(int k=0;k<=Mg;k++) e0[k]=1-(double)k/Mg; for(int s=0;s<b;s++){ Lstep(e0,e1,Mg,um); double*t=e0;e0=e1;e1=t; }
  double mx=0; for(int k=0;k<=Mg;k++) if(e0[k]>mx)mx=e0[k]; double sc=ldexp(1,30)/mx; int J=Mg>>(2*b+2); if(J<4)J=4; assert(J%4==0||ratio%4==0);
  i64 c=(i64)floor(e0[Mg-J]*sc/J); if(c<1)return -1; for(int k=0;k<Mg-J;k++){ G[k]=(i64)floor(e0[k]*sc); if(G[k]<1)return -1; } for(int j=0;j<=J;j++) G[Mg-j]=(i64)j*c;
  int kt=Mr-(J*ratio)/4;
  for(int k=0;k<Mr;k++){ if(k>=kt){ Rc[k]=(i64)1<<FB; continue; }        /* L_u g >= g(4x-3)/4 = g on the tail */
    int kg=k/ratio,rr=k%ratio; i64 ga=G[kg]*(ratio-rr)+G[kg+1]*rr,gb=G[kg]*(ratio-rr-1)+G[kg+1]*(rr+1),u_=ga>gb?ga:gb; i64 S=0;
    for(int n=0;n<9;n++){ i64 lo=4*(i64)k+fdiv((i128)slo[n]*Mr,Q0),hi=4*(i64)k+4+cdiv((i128)shi[n]*Mr,Q0); if(lo<=-Mr||hi>=Mr)continue;
      i64 a1=lo<0?-lo:lo,a2=hi<0?-hi:hi; i64 v1=G[a1/ratio]*(ratio-a1%ratio)+((a1%ratio)?G[a1/ratio+1]*(a1%ratio):0),v2=G[a2/ratio]*(ratio-a2%ratio)+((a2%ratio)?G[a2/ratio+1]*(a2%ratio):0); i64 mn=v1<v2?v1:v2;
      for(i64 y=cdiv(lo,ratio);y<=fdiv(hi,ratio);y++){ i64 v=G[y<0?-y:y]*ratio; if(v<mn)mn=v; } S+=(2-abs(A_[n]))*(2-abs(B_[n]))*mn; }
    if(S<=0)return -1; u128 R=((((u128)u_*4)<<FB)/(u128)S)+1; if(R>=((u128)1<<24))return -1; u128 z=(u128)1<<FB; for(int e=0;e<q+1;e++) z=((z*R)>>FB)+1; assert(z<((u128)1<<42)); Rc[k]=(i64)z; }
  for(int k=0;k<Ma;k++) ad[k]=1; double m=1;
  for(int it=0;it<50;it++){ m=0; for(int k=0;k<Ma;k++){ double t=0; for(int n=0;n<9;n++){ i64 lo=k+fdiv(-(i128)shi[n]*Ma,Q0),hi=k-fdiv((i128)slo[n]*Ma,Q0); if(lo<-Mr)lo=-Mr; if(hi>Mr-1)hi=Mr-1; double v=0; for(i64 cc=lo;cc<=hi;cc++){ int d=mir(cc); double z=ad[d>>2]*Rc[d]; if(z>v)v=z; } t+=(2-abs(A_[n]))*(2-abs(B_[n]))*v; } td[k]=t; if(t>m)m=t; }
    for(int k=0;k<Ma;k++){ ad[k]=td[k]/m; if(ad[k]<1e-5)ad[k]=1e-5; } }
  for(int k=0;k<Ma;k++) AA[k]=(i64)ceil(ldexp(ad[k],20)); i64 best=0;
  for(int k=0;k<Ma;k++){ i128 t=0; for(int n=0;n<9;n++){ i64 lo=k+fdiv(-(i128)shi[n]*Ma,Q0),hi=k-fdiv((i128)slo[n]*Ma,Q0); if(lo<-Mr)lo=-Mr; if(hi>Mr-1)hi=Mr-1; i64 v=0; for(i64 cc=lo;cc<=hi;cc++){ int d=mir(cc); i64 z=AA[d>>2]*Rc[d]; if(z>v)v=z; } t+=(i128)((2-abs(A_[n]))*(2-abs(B_[n])))*v; }
    i64 r=cdiv((i128)1000000*t,(i128)16*AA[k]*((i64)1<<FB)); if(r>best)best=r; }
  if(best<1000000)best=1000000; return best; }

static int w0[2][4]={{3,3,2,2},{2,3,3,2}}, wh[2][4]={{18,9,8,2},{8,9,18,2}};
static double Mval(i64 rho,i64 th,i64 tp,i64 sg,int q){ double lt=log(24.0/11)-2*log((double)tp/th); if(lt<=0)return 9; return (1+(log(rho*1e-6)+log(sg*1e-6)+2*q*log(1e6/th))/lt)/q; }
static long cnt=0; static double worstM=0;
static int attempt(int cas,i64 P0,i64 P1,int q,int nm,int GG,int RR,double lim){
  int M=1; for(int i=0;i<nm;i++)M*=4;
  i64 v0=P0,v1=P1; if(cas==2){ v0=fdiv((i128)(3*Q0-P1)*Q0,(i128)Q0+P1); v1=cdiv((i128)(3*Q0-P0)*Q0,(i128)Q0+P0); }
  setcell(v0,v1); tables(M); i64 th=theta_low(M,w0[cas-1]); if(th<900000) return 0; i64 tp=theta_up(M,w0[cas-1]);
  i64 sg=INT64_MAX; int sb=0; for(int b=1;b<=5;b++){ i64 s=sigma_up(M,wh[cas-1],q,b); if(s<sg){sg=s;sb=b;} }
  if(Mval(1000000,th,tp,sg,q)>=lim) return 0;
  i64 rho=-1; int bb=0; for(int b=2;b<=4;b++){ i64 r=rho_up(b,GG,RR,P0,P1,q); if(r>0&&(rho<0||r<rho)){ rho=r; bb=b; } if(rho>0&&Mval(rho,th,tp,sg,q)<lim) break; }
  if(rho<0) return 0; double Mv=Mval(rho,th,tp,sg,q); if(Mv>=lim) return 0;
  printf("%lld %lld %lld %lld %lld %lld  # u=%.8f..%.8f mesh=4^%d rho=%.5f(b%d) theta=%.5f theta+=%.5f sigma=%.5f(b%d) M=%.5f\n",(long long)P0,(long long)P1,(long long)rho,(long long)th,(long long)tp,(long long)sg,(double)P0/Q0,(double)P1/Q0,nm,rho*1e-6,bb,th*1e-6,tp*1e-6,sg*1e-6,sb,Mv); fflush(stdout); cnt++; if(Mv>worstM)worstM=Mv; return 1; }
int main(int argc,char**argv){ if(argc<9){ printf("usage: window case P0 P1 (units 2^-34) q nmax GG RR lim [first width in 2^-34]\n"); return 1; }
  int cas=atoi(argv[1]); i64 PA=atoll(argv[2]),PB=atoll(argv[3]); int q=atoi(argv[4]),nmax=atoi(argv[5]),GG=atoi(argv[6]),RR=atoi(argv[7]); double lim=atof(argv[8]); i64 st=argc>9?atoll(argv[9]):(i64)1<<20;
  int M=1; for(int i=0;i<nmax;i++)M*=4; size_t N=16; for(int i=0;i<4+RR;i++)N*=4;
  e0=malloc(N*8);e1=malloc(N*8);G=malloc(N*8);Rc=malloc(N*8);ad=malloc(N*8);td=malloc(N*8);AA=malloc(N*8);
  d1=malloc(M*8L);d2=malloc(M*8L);d3=malloc(M*8L);i1=malloc(M*8L);i2=malloc(M*8L);i3=malloc(M*8L);Flo=malloc(9L*M*8);Fhi=malloc(9L*M*8);Blo=malloc(9L*M*8);Bhi=malloc(9L*M*8);
  i64 p=PA; long fails=0;
  while(p<PB){ int ok=0; for(;st>=16&&!ok;){ i64 e=p+st; if(e>PB)e=PB; for(int nm=6;nm<=nmax&&!ok;nm++) if((double)(e-p)/Q0*2*pow(4,nm)<6) ok=attempt(cas,p,e,q,nm,GG,RR,lim); if(ok){ p=e; st*=2; } else st/=2; }
    if(!ok){ printf("FAIL at u=%.10f\n",(double)p/Q0); fails++; return 1; } }
  printf("# DONE case %d cells %ld fails %ld worst M %.5f\n",cas,cnt,fails,worstM); return 0; }
