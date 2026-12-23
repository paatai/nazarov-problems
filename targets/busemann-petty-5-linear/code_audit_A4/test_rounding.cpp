// Curated by Paata Ivanisvili
// Test of the outward rounding of ../code_A4/verify4.cpp.  The functions of that file are called at random points and boxes; all input and output numbers are printed
// as hexadecimal floating-point numbers and are compared with exact rational values by test_rounding.py.
//   g++ -O2 -frounding-math -ffp-contract=off -o /tmp/test_rounding test_rounding.cpp ; /tmp/test_rounding SEED POINTS < ../code_A4/certs_n9.txt | python3 test_rounding.py ../code_A4/certs_n9.txt
#define main verify4_main
#include "../code_A4/verify4.cpp"
#undef main
#include <random>
static mt19937_64 G; static double U(){ return ldexp((double)(G()>>11),-53); }
static void pr(const I&a){ printf(" %a %a",-a.m,a.h); }
int main(int argc,char**argv){ G.seed(atoi(argv[1])); int pts=atoi(argv[2]); int id=0;
  // 1. powers: point intervals and short intervals
  for(int t=0;t<400;t++) for(int a=-24;a<=46;a++){ if(a==0) continue; double x=0.55+1.4*U(),y=t%2?x:x+U()*1e-3; fesetround(FE_UPWARD); I p=ipow(I(x,y),a); J j; j.v=I(x,y); j.d[0]=I(1.0); J q=ipow(j,a); fesetround(FE_TONEAREST); printf("P %d %a %a",a,x,y); pr(p); pr(q.v); pr(q.d[0]); printf("\n"); }
  // 2. the multipliers nu_l and lambda_l as in the function spectral
  bool first=true;
  while(readCert()){ int n=C.n;
    if(first){ first=false; fesetround(FE_UPWARD); I nu(1.0); for(int l=2;l<=70000;l+=2){ int j=l/2; nu=-(nu*I((double)(2*j-1))/I((double)(n-3+2*j))); if(l<200||(l&(l-1))==0||l%9998==0){ fesetround(FE_TONEAREST); printf("N %d %d",n,l); pr(nu); printf("\n"); fesetround(FE_UPWARD); } } fesetround(FE_TONEAREST); }
    // 3. the two functions of (P) with derivatives, and the bound used in verifyBox, on random boxes (width 0 in every third case)
    for(int t=0;t<pts;t++){ double w=t%3==0?0:pow(10,-1.5-5*U()); double lo=C.r,hi=C.R; double xl=lo+(hi-lo)*U(),xu=min(hi,xl+w*(hi-lo)*U()); double nd=1e9; for(double s:C.t){ if(s>xl&&s<xu) xu=s; } (void)nd;
      fesetround(FE_UPWARD); double DM=min(1.0,max(Dmax(xl,xu),0.0)); fesetround(FE_TONEAREST); double Dl=DM*U()*(t%4?1:0),Du=min(DM,Dl+w*U()); double cl=C.c1+(C.c2-C.c1)*U(),cu=min(C.c2,cl+w*(C.c2-C.c1)*U());
      Box b; b.l[0]=xl;b.u[0]=xu;b.l[1]=Dl;b.u[1]=Du;b.l[2]=cl;b.u[2]=cu; int seg=0; while(seg<C.nt&&C.t[seg]<=xl) seg++; if(xl==xu&&seg>0&&C.t[seg-1]==xl) continue;
      fesetround(FE_UPWARD); double mid[3]; for(int i=0;i<3;i++) mid[i]=min(max(0.5*(b.l[i]+b.u[i]),b.l[i]),b.u[i]);
      double t2; double th=thopt(mid[0],mid[1],mid[2],seg,t2); J X[3]; for(int i=0;i<3;i++){ X[i].v=I(b.l[i],b.u[i]); X[i].d[i]=I(1.0);} J V1,V2; V12(X[0],X[1],X[2],seg,th,t2,V1,V2);
      I M1,M2; V12(I(mid[0]),I(mid[1]),I(mid[2]),seg,th,t2,M1,M2); I w1=M1,w2=M2; for(int i=0;i<3;i++){ I dx=I(b.l[i],b.u[i])-I(mid[i]); w1=w1+V1.d[i]*dx; w2=w2+V2.d[i]*dx; }
      double v1=min(w1.hi(),V1.v.hi()),v2=min(w2.hi(),V2.v.hi()); fesetround(FE_TONEAREST);
      printf("B %d %d %a %a %a %a %a %a %a %a %a %a %a",id,seg,b.l[0],b.u[0],b.l[1],b.u[1],b.l[2],b.u[2],th,t2,DM,v1,v2); pr(V1.v); pr(V2.v); for(int i=0;i<3;i++) pr(V1.d[i]); for(int i=0;i<3;i++) pr(V2.d[i]); printf("\n"); }
    id++; }
  return 0; }
