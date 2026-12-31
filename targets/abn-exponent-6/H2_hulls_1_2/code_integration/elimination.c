// Curated by Paata Ivanisvili
// elimination.c : own check (integrator) of Section 4 of the blind proof for hulls 1.2 (blind_reconstruction_hulls12.md): there is no solution of the constraints (H), (C), (A), (B) with e > 10^-6.
// Every level is an upper bound in interval arithmetic (ivlevel.h of the hostile auditor). usage: elimination table M [first cell]; table = step function Phi with (Q0)-(Q2) for lambda_0 = .6944 (< 25/36), from phi_table.c.
// Unknowns: D in [.03,.2] (M cells), R(x_i), L(x_i) on the grid X (outer masses). prop: consequences of the constraints for the intervals [a,b] of the unknowns, always rounded to the safe side (TI);
// (B1): R(x_i), L(x_i) < rs[i]; (B2): levels of three blocks; (C): R(x_i)+L(x_j) >= D-Phi(x_i+x_j); (Z), (A): for central windows R(x_k)-R(x_i) < g*(x_k,e). rec: both halves of an interval are tested, an empty half is cut off, otherwise the box is split.
#include "ivlevel.h"
#include <string.h>
#define N 12
#define TI 1e-11
static const double X[N]={0,.01,.02,.035,.05,.07,.09,.12,.14,.16,.18,.19999}; static int K; static double mu[600],Ph[600]; static long nb=0,lv=0; static iv one={-1,1};
static double Phi(double m){ for(int k=0;k<=K;k++) if(m<=mu[k]) return Ph[k]; return 1e9; }
static double W1(double m,double r){ iv L[2]={sub(one,ex(m)),ex(m)},G[1]={ex(r)}; lv++; return levelup(2,L,G,0); }
static double W2(double m2,double l,double m1,double r){ iv L[3]={ex(m2),sub(sub(one,ex(m1)),ex(m2)),ex(m1)},G[2]={ex(l),ex(r)}; lv++; return levelup(3,L,G,1); }
static double W3(double x,double e,double g){ iv L[2]={sub(add(one,ex(e)),ex(x)),ex(x)},G[1]={ex(g)}; lv++; return levelup(2,L,G,0); }
typedef struct { double a[2][N],b[2][N]; } Box; static double D0,D1,thr,rs[N];                       // a <= value <= b; index 0: R, 1: L
#define NE 4001
static double gs[N][NE];                                                                          // smallest known g with W3(x_k,e,g) <= 1, e rounded up to a multiple of 5e-5
static double gstar(int k,double e){ int i=(int)(e/5e-5)+1; if(i>=NE) return 1e9; if(gs[k][i]>0) return gs[k][i]; double E=i*5.0000001e-5,h=.3; if(!(W3(X[k],E,h)<=1)) return gs[k][i]=1e9; double l=1e-7; for(int t=0;t<26;t++){ double m=sqrt(l*h); if(W3(X[k],E,m)<=1) h=m; else l=m; } return gs[k][i]=h; }
static int prop(Box*B,int mx){ // 1: empty; the propagation of the constraints, at most mx rounds
  for(int it=0;it<mx;it++){ double ch=0;
#define UP(s,i,v) { double v_=(v)+TI; if(v_<B->b[s][i]){ if(B->b[s][i]-v_>ch) ch=B->b[s][i]-v_; B->b[s][i]=v_; } }
#define LO(s,i,v) { double v_=(v)-TI; if(v_>B->a[s][i]){ if(v_-B->a[s][i]>ch) ch=v_-B->a[s][i]; B->a[s][i]=v_; } }
    for(int s=0;s<2;s++){ for(int i=1;i<N;i++) UP(s,i,B->b[s][i-1]) for(int i=N-2;i>=0;i--) LO(s,i,B->a[s][i+1]) UP(s,0,.2-B->a[1-s][0]) for(int i=1;i<N;i++) UP(s,i,rs[i]) }
    if(B->b[0][0]+B->b[1][0]<D0-TI) return 1; if(B->b[0][7]+B->b[1][7]<=1e-6) return 1;
    for(int s=0;s<2;s++) LO(s,0,D0-B->b[1-s][0])
    for(int i=0;i<N;i++) for(int j=0;j<N;j++){ double P=(i+j)?Phi(X[i]+X[j]+TI):0; LO(0,i,D0-P-B->b[1][j]) LO(1,j,D0-P-B->b[0][i]) }                                     // (C)
    double ra=B->b[0][0],la=B->b[1][0]; double m1=0,m2=0; for(int c=0;c<3;c++){ double r=c==0?ra:(c==1?fmin(ra,.2-0.):fmax(0,.2-la)),l=c==0?fmin(la,fmax(0,.2-ra)):(c==1?fmin(la,fmax(0,.2-r)):la); if(2*r+l>m1)m1=2*r+l; if(2*l+r>m2)m2=2*l+r; }   // maxima of 2R(0)+L(0), 2L(0)+R(0)
    for(int i=0;i<N;i++) for(int j=0;j<N;j++) if(3*X[i]+2*X[j]+m1<=1+3*B->a[0][i]+2*B->a[1][j]-TI&&3*X[j]+2*X[i]+m2<=1+3*B->a[1][j]+2*B->a[0][i]-TI){ double e=B->b[0][i]+B->b[1][j]; if(e<=0) return 1; // (Z),(A)
      for(int k=1;k<i;k++){ double g=gstar(k,e); if(g<1e8){ UP(0,k,B->b[0][i]+g) LO(0,i,B->a[0][k]-g) } } for(int k=1;k<j;k++){ double g=gstar(k,e); if(g<1e8){ UP(1,k,B->b[1][j]+g) LO(1,j,B->a[1][k]-g) } } }
    for(int i=1;i<N;i++) for(int j=1;j<N;j++){ double r=B->a[0][i],l=B->a[1][j]; if(r<1./1001+TI||l<1./1001+TI) continue; if(W2(X[j],l,X[i],r)<thr) return 1;                          // (B2)
      if(it%4==0){ double h=B->b[0][i]; if(h>r+1e-5&&W2(X[j],l,X[i],h)<thr){ double lo=r; for(int t=0;t<7;t++){ double m=.5*(lo+h); if(W2(X[j],l,X[i],m)<thr) h=m; else lo=m; } UP(0,i,h) } h=B->b[1][j]; if(h>l+1e-5&&W2(X[j],h,X[i],r)<thr){ double lo=l; for(int t=0;t<7;t++){ double m=.5*(lo+h); if(W2(X[j],m,X[i],r)<thr) h=m; else lo=m; } UP(1,j,h) } } }
    for(int s=0;s<2;s++) for(int i=0;i<N;i++) if(B->a[s][i]>B->b[s][i]+3*TI) return 1;
    if(ch<2e-5) break; } return 0; }
static double wid(const Box*B){ double t=0; for(int s=0;s<2;s++) for(int i=0;i<N;i++) t+=B->b[s][i]-B->a[s][i]; return t; }
static int rec(Box B,int d){ nb++; if(prop(&B,60)) return 1; Box P0,Q0; for(;;){ double best=-1,W=wid(&B); int cut=0; for(int i=N-1;i>=0&&!cut;i--) for(int s=0;s<2&&!cut;s++){ double w=B.b[s][i]-B.a[s][i]; if(w<1e-3&&w<.6*(B.b[s][i]+1e-7)) continue; if(w<1e-6) continue; double m=w>4*B.a[s][i]+1e-6&&w>.01?B.a[s][i]+.35*w:B.a[s][i]+.5*w; Box P=B,Q=B; P.b[s][i]=m; Q.a[s][i]=m; int e1=prop(&P,5),e2=prop(&Q,5); if(e1&&e2) return 1; if(e1){ B=Q; cut=1; } else if(e2){ B=P; cut=1; } else { double a=W-wid(&P),b=W-wid(&Q),q=fmin(a,b)+.2*fmax(a,b); if(q>best){ best=q; P0=P; Q0=Q; } } }
    if(cut) continue; if(best<0||d>60||nb>300000){ printf("NOT CLOSED: D=[%.5f,%.5f] depth %d\n R:",D0,D1,d); for(int i=0;i<N;i++) printf(" [%.4f,%.4f]",B.a[0][i],B.b[0][i]); printf("\n L:"); for(int i=0;i<N;i++) printf(" [%.4f,%.4f]",B.a[1][i],B.b[1][i]); printf("\n"); return 0; }
    if(!rec(P0,d+1)) return 0; return rec(Q0,d+1); } }
int main(int c,char**v){ FILE*f=fopen(v[1],"r"); double lam; if(!f||fscanf(f,"%d %lf",&K,&lam)!=2||lam>.6944) return 1; for(int k=0;k<=K;k++) if(fscanf(f,"%lf %lf",mu+k,Ph+k)!=2) return 1; int M=c>2?atoi(v[2]):40; fesetround(FE_UPWARD); int bad=0;
  for(int n=c>3?atoi(v[3]):0;n<M&&!bad;n++){ D0=.03+.17*n/M-1e-12; D1=.03+.17*(n+1)/M+1e-12; thr=1/(1+D1)-1e-12; rs[0]=1; for(int i=1;i<N;i++){ double l=1.2e-7,h=.2; if(!(W1(X[i],h)<thr)){ rs[i]=.2; continue; } if(W1(X[i],l)<thr) h=l; else for(int t=0;t<34;t++){ double m=sqrt(l*h); if(W1(X[i],m)<thr) h=m; else l=m; } rs[i]=h; }
    Box B; for(int s=0;s<2;s++) for(int i=0;i<N;i++){ B.a[s][i]=0; B.b[s][i]=.2; } long b0=nb; int ok=rec(B,0); bad+=!ok; printf("D in [%.5f,%.5f]: %s, boxes %ld, levels %ld\n",D0,D1,ok?"closed":"NOT CLOSED",nb-b0,lv); fflush(stdout); }
  printf("%s: %ld boxes, %ld levels\n",bad?"FAILED":"ALL CELLS CLOSED",nb,lv); return bad; }
