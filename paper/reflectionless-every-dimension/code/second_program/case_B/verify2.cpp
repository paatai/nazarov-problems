// Curated by Paata Ivanisvili
// verify2 <file> <reg> <uLo> <uHi> <ns> <i0> <i1> [margin maxdepth root K]: proves F = N*S^- >= margin on {u in [uLo,uHi], theta in [0,pi]} for the s-parts i0..i1-1 of ns
#include "eval2.h"
#include <omp.h>
#include <atomic>
#include <cstring>
int main(int ac,char**av){
  Data D=readData(av[1]); int reg=atoi(av[2]); double uLo=atof(av[3]),uHi=atof(av[4]); int ns=atoi(av[5]),i0=atoi(av[6]),i1=atoi(av[7]); double margin=ac>8?atof(av[8]):1e-7; int maxd=ac>9?atoi(av[9]):60; double root=ac>10?atof(av[10]):0.25;
  int K=ac>11?atoi(av[11]):99; double slo=D.sm-D.hw,shi=D.sm+D.hw; bool okall=true;
  for(int is=i0;is<i1;is++){ std::atomic<int> nf{0}; // more than 200 failures: this s-part is given up (reported as failure)
    double hs=(shi-slo)/(2*ns)*(1+1e-12)+1e-15, sc=slo+(shi-slo)*(is+0.5)/ns; Model Mc,Mb; Mc.build(D,sc,0,K); Mb.build(D,sc,hs,K);
    long nu=(long)std::ceil((uHi-uLo)/root-1e-9),nt=(long)std::ceil(3.25/root-1e-9); long cnt=0,fail=0,skip=0; double minv=INFINITY,minL=INFINITY; Box bad{0,0,0,0}; int deep=0; double t0=omp_get_wtime();
    #pragma omp parallel for collapse(2) schedule(dynamic,1) reduction(+:cnt,fail,skip)
    for(long iu=0;iu<nu;iu++) for(long it=0;it<nt;it++){
      std::vector<std::pair<Box,int>> st; st.push_back({Box{uLo+root*(iu+0.5),root/2,root*(it+0.5),root/2},0}); double mv=INFINITY,mL=INFINITY; int dp=0;
      while(!st.empty()){ if(nf>200) break; auto [B,d]=st.back(); st.pop_back(); if(B.t-B.ht>3.14159266){continue;}
        if(reg==2){ // skip boxes inside |y-x|<=1/2 (covered by region 0)
          double s,c; sincos_pt(B.t,s,c); B1 cb={c,B.ht*(std::fabs(s)+0.5*B.ht)+1e-13},r=bexp(B1{B.u,B.hu}); B1 X=addc(r*r-2.0*(r*cb),1); if(X.c+X.r<0.25){skip++;continue;} }
        int dir; double val; double L=lowerBound(Mc,Mb,hs,reg,B,dir,&val); cnt++; mv=std::min(mv,val); dp=std::max(dp,d);
        if(L>margin){mL=std::min(mL,L);continue;}
        if(d>=maxd||val<=margin){fail++; nf++; 
          #pragma omp critical
          {bad=B;} continue;}
        Box a=B,b=B; if(dir==0){a.hu=b.hu=B.hu/2;a.u=B.u-a.hu;b.u=B.u+a.hu;} else {a.ht=b.ht=B.ht/2;a.t=B.t-a.ht;b.t=B.t+a.ht;} st.push_back({a,d+1}); st.push_back({b,d+1}); }
      #pragma omp critical
      {minv=std::min(minv,mv);minL=std::min(minL,mL);deep=std::max(deep,dp);} }
    printf("%s reg %d u[%g,%g] s-int %d/%d [%.7f,%.7f]: boxes %ld skipped %ld fail %ld  min centre value %.6g  min certified %.3g  depth %d  %.1fs",av[1]+strlen(av[1])-8,reg,uLo,uHi,is,ns,sc-hs,sc+hs,cnt,skip,fail,minv,minL,deep,omp_get_wtime()-t0); if(fail){printf("  FAIL near u=%.5f t=%.5f",bad.u,bad.t);okall=false;} printf("\n"); fflush(stdout);}
  printf(okall?"ALL OK\n":"NOT VERIFIED\n");}
