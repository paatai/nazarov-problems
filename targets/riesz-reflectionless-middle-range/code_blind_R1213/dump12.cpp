// Curated by Paata Ivanisvili
// test helper: runs the function rec of cert12.cpp on single boxes (stdin: kind ua ub va vb strip ; ub=99: -log 2, vb=99: pi, va=98: pi/2) and prints the Taylor model of the integrand
#define NOMAIN
#include "cert12.cpp"
static void hook(int k,int zi,int side,bool alt,double loss,const TM&F,const TM&H){printf("model %d %d %d %d %a %a %a %a\n",k,zi,side,(int)alt,loss,CF.zc[zi],CF.hz[zi],F.r);for(int n=0;n<N3;++n)printf("%d %d %d %a %a\n",Ti[n],Tj[n],Tl[n],lo(F.c[n]),hi(F.c[n]));}
int main(int ac,char**av){init();fesetround(FE_UPWARD);load(av[1]);CF.nz=1;CF.tol=CF.tolS=1e300;CF.T[0]=CF.T[1]=100;CF.T[2]=150;moments();HOOK=hook;int k,st;double ua,ub,va,vb,za,zb;
  while(scanf("%d %lf %lf %lf %lf %lf %lf %d",&k,&ua,&ub,&va,&vb,&za,&zb,&st)==8){CF.zc.assign(1,0.5*(za+zb));CF.hz.assign(1,std::max(zb-CF.zc[0],CF.zc[0]-za));Box B;B.ua=pt(ua);B.ub=ub==99?-ilog(pt(2)):pt(ub);B.va=va==98?pt(0.5)*PI:pt(va);B.vb=vb==99?PI:pt(vb);
    printf("box %a %a %a %a\n",0.5*(lo(B.ua)+hi(B.ub)),0.5*(hi(B.ub)-lo(B.ua)),0.5*(lo(B.va)+hi(B.vb)),0.5*(hi(B.vb)-lo(B.va)));Stat S;rec(k,B,std::vector<int>(1,0),0,st,S);printf("end %ld\n",S.ok);}}
