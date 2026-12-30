// Curated by Paata Ivanisvili
// Harness around verify_S.cpp (unchanged, only main is renamed): prints the enclosures that the program computes, for comparison with own_M.py.
// mode P: value of the scaled matrix at one point; mode C: Taylor polynomials with remainders on one cell (as in the function cell()), coefficients as intervals.
#define main main_verify
#include "/tmp/mr/paper/reflectionless-middle-range/code/verify_S.cpp"
#undef main
int main(int argc,char**argv){ fesetround(FE_UPWARD); initjets(); if(!load("/tmp/mr/run/cert_S_1333_1400.txt"))return 2; char md; int reg,end; double u0,hu,v0,hv,T,s0,hs; const int q=8;
  static J b[10],bh;
  while(scanf(" %c %d %d %lf %lf %lf %lf %lf %lf %lf",&md,&reg,&end,&u0,&hu,&v0,&hv,&T,&s0,&hs)==10){ Cell C={(Reg)reg,u0,hu,v0,hv,(bool)end,T,s0,hs};
    if(md=='P'){ if(!build(C,false,false,q,1,b,bh)){printf("bad\n");continue;} for(int e=0;e<11;e++){const J&x=e<10?b[e]:bh; printf("%.17g %.17g ",lo(x.c[0]),hi(x.c[0]));} printf("\n"); continue; }
    // copy of the lines of cell() that compute the polynomials P and the remainders rem, without the splitting
    double pu[QM+2],pv[QM+2]; pu[0]=pv[0]=1; for(int i=1;i<=q+1;i++){pu[i]=pu[i-1]*(C.end?0:C.hu);pv[i]=pv[i-1]*C.hv;} const double hs2=hs*hs; static Poly P; P.q=q; memset((void*)P.c,0,sizeof(P.c)); double rm[11]; memset(rm,0,sizeof(rm));
    build(C,false,true,Q3,2,b,bh); for(int e=0;e<11;e++){ const J&x=e<10?b[e]:bh; for(int i=0;i<=Q3;i++)for(int j=0;i+j<=Q3;j++)P.c[e][2][idx(i,j)]=((pt(hs)*pt(hs))*(pt(pu[i])*pt(pv[j])))*x.c[2*NB+idx(i,j)]; }
    build(C,true,true,Q3+1,2,b,bh); for(int e=0;e<11;e++){ const J&x=e<10?b[e]:bh; double r=0; for(int j=0;j<=Q3+1;j++)r+=hs2*mag(x.c[2*NB+idx(Q3+1-j,j)])*(pu[Q3+1-j]*pv[j]); rm[e]=r; }
    build(C,true,false,q+1,1,b,bh); for(int e=0;e<11;e++){ const J&x=e<10?b[e]:bh; double r=rm[e]; for(int j=0;j<=q+1;j++)r+=(mag(x.c[idx(q+1-j,j)])+hs*mag(x.c[NB+idx(q+1-j,j)]))*(pu[q+1-j]*pv[j]); P.rem[e]=r; }
    build(C,false,false,q,1,b,bh); for(int e=0;e<11;e++){ const J&x=e<10?b[e]:bh; for(int i=0;i<=q;i++)for(int j=0;i+j<=q;j++){ I w=pt(pu[i])*pt(pv[j]); P.c[e][0][idx(i,j)]=w*x.c[idx(i,j)]; P.c[e][1][idx(i,j)]=(pt(hs)*w)*x.c[NB+idx(i,j)]; } }
    // evaluation at 6 normalized points (x,y,z) read from the input
    for(int k=0;k<6;k++){ double X,Y,Z; if(scanf("%lf %lf %lf",&X,&Y,&Z)!=3)return 3; for(int e=0;e<11;e++){ I r=pt(0); I xp[QP+1],yp[QP+1]; xp[0]=yp[0]=pt(1); for(int i=1;i<=QP;i++){xp[i]=xp[i-1]*pt(X);yp[i]=yp[i-1]*pt(Y);} I zp[3]={pt(1),pt(Z),pt(Z)*pt(Z)}; for(int c=0;c<3;c++)for(int i=0;i<=q;i++)for(int j=0;i+j<=q;j++)r=r+P.c[e][c][idx(i,j)]*(xp[i]*yp[j])*zp[c]; r=r+iv(-P.rem[e],P.rem[e]); printf("%.17g %.17g ",lo(r),hi(r)); } printf("\n"); } }
  return 0; }
