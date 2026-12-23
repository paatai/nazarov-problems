// Curated by Paata Ivanisvili
// Test of the enclosures of ../code_A6/verify6.cpp (outward rounding, new functions): P_l(t), the bound B(l), and the two functions of (P) with the new terms.
//   g++ -O2 -frounding-math -ffp-contract=off -o /tmp/test_rounding6 test_rounding6.cpp ; /tmp/test_rounding6 SEED POINTS < ../code_A6/certs_n13.txt | python3 test_rounding6.py ../code_A6/certs_n13.txt
#define main verify6_main
#include "../code_A6/verify6.cpp"
#undef main
#include <random>
static mt19937_64 G; static double U(){ return ldexp((double)(G()>>11),-53); }
static void pr(const I&a){ printf(" %a %a",-a.m,a.h); }
int main(int argc,char**argv){ G.seed(atoi(argv[1])); int pts=atoi(argv[2]); int id=0; bool first=true;
  while(readCert()){
    if(first||!C.ti.empty()){ vector<double> T(C.tc); if(first) T={0.0,0.99,-0.7,0.05,0.5403023058681398}; first=false;
      for(double t:T){ fesetround(FE_UPWARD); Leg L; L.init(t,C.n,1024); for(int l=2;l<=1024;l+=(l<40?2:(l<200?22:206))){ I p=L.P(l); double b=L.B(l); fesetround(FE_TONEAREST); printf("L %d %d %a %a",C.n,l,t,b); pr(p); printf("\n"); fesetround(FE_UPWARD); } fesetround(FE_TONEAREST); } }
    for(int t=0;t<pts;t++){ double w=t%3==0?0:pow(10,-1.5-5*U()); double lo=C.r,hi=C.R; double xl=lo+(hi-lo)*U(),xu=min(hi,xl+w*(hi-lo)*U()); for(double s:C.t) if(s>xl&&s<xu) xu=s;
      fesetround(FE_UPWARD); double DM=min(1.0,max(Dmax(xl,xu),0.0)); fesetround(FE_TONEAREST); double Dl=DM*U()*(t%4?1:0),Du=min(DM,Dl+w*U()); double cl=C.c1+(C.c2-C.c1)*U(),cu=min(C.c2,cl+w*(C.c2-C.c1)*U());
      Box b; b.l[0]=xl;b.u[0]=xu;b.l[1]=Dl;b.u[1]=Du;b.l[2]=cl;b.u[2]=cu; int seg=0; while(seg<C.nt&&C.t[seg]<=xl) seg++;
      fesetround(FE_UPWARD); double mid[3]; for(int i=0;i<3;i++) mid[i]=min(max(0.5*(b.l[i]+b.u[i]),b.l[i]),b.u[i]);
      double t2; double th=thopt(mid[0],mid[1],mid[2],seg,t2); J X[3]; for(int i=0;i<3;i++){ X[i].v=I(b.l[i],b.u[i]); X[i].d[i]=I(1.0);} J V1,V2; V12(X[0],X[1],X[2],seg,th,t2,V1,V2);
      I M1,M2; V12(I(mid[0]),I(mid[1]),I(mid[2]),seg,th,t2,M1,M2); I w1=M1,w2=M2; for(int i=0;i<3;i++){ I dx=I(b.l[i],b.u[i])-I(mid[i]); w1=w1+V1.d[i]*dx; w2=w2+V2.d[i]*dx; }
      double v1=min(w1.hi(),V1.v.hi()),v2=min(w2.hi(),V2.v.hi()); fesetround(FE_TONEAREST);
      printf("B %d %d %a %a %a %a %a %a %a %a %a %a %a",id,seg,b.l[0],b.u[0],b.l[1],b.u[1],b.l[2],b.u[2],th,t2,DM,v1,v2); pr(V1.v); pr(V2.v); for(int i=0;i<3;i++) pr(V1.d[i]); for(int i=0;i<3;i++) pr(V2.d[i]); printf("\n"); }
    id++; }
  return 0; }
