// Curated by Paata Ivanisvili
// test helper: prints the Taylor forms of cert11.cpp on boxes read from stdin (chart ta tb pa pb za zb strip)
#define NOMAIN
#include "cert11.cpp"
int main(int ac,char**av){init();load(av[1]);EE=atol(av[2]);fesetround(FE_UPWARD);int ch,tail;double ta,tb,pa,pb,za,zb;
  while(scanf("%d %lf %lf %lf %lf %lf %lf %d",&ch,&ta,&tb,&pa,&pb,&za,&zb,&tail)==8){Chart&C=CH[ch];double tc=0.5*(ta+tb),pc=0.5*(pa+pb),zc=0.5*(za+zb),h1=std::max(std::max(tb-tc,-(ta-tc)),tc-ta),h2=std::max(std::max(pb-pc,-(pa-pc)),pc-pa),hz=std::max(std::max(zb-zc,-(za-zc)),std::max(zc-za,-(zc-zb)));
    std::vector<J2> Nc,Nb,Lc,Lb,Np,Lp;Pol P(LZ+1),Q(LZ+1);bool ok;
    if(!tail)ok=eval(C,ch,pt(tc),h1,pt(pc),h2,0,Nc,Lc)&&eval(C,ch,mk(ta,tb),h1,mk(pa,pb),h2,0,Nb,Lb);
    else ok=eval(C,ch,pt(tb),0,pt(pc),h2,1,Nc,Lc)&&eval(C,ch,pt(tb),0,mk(pa,pb),h2,1,Nb,Lb)&&eval(C,ch,pt(tb),0,mk(pa,pb),h2,2,Np,Lp);
    if(!ok){printf("invalid\n");continue;}
    polz(C,Nc,Nb,Lc,Lb,ZI{za,zb},P);if(tail){assemble(C,Np,Lp,mk(za,zb),0,0,0,Q);for(int e=0;e<9;++e)P[0][e][0]=P[0][e][0]+Q[0][e][0];}
    printf("box %a %a %a %a %a %a\n",tc,h1,pc,h2,zc,hz);
    for(int l=0;l<=LZ;++l)for(int e=0;e<9;++e)for(int c=0;c<CNT[DL[l]];++c)printf("%d %d %d %d %d %a %a\n",ENT[e][0],ENT[e][1],IA[c],IB[c],l,lo(P[l][e][c]),hi(P[l][e][c]));}
  return 0;}
