// Curated by Paata Ivanisvili
// Tests of verify_M.cpp (not part of the proof). The file includes verify_M.cpp unchanged.
//   ./verify_M_tests CERT evali            reads lines "region u v", prints the intervals of the 10 entries of the scaled matrix and of the scaled H
//   ./verify_M_tests CERT jets N SEED Q    N random cells in every region: at 6 random points of each cell the value of every entry (computed directly
//                                          at the point) must lie in (Taylor polynomial of order Q at the centre)+-(remainder bound of the cell)
#define main verify_main
#include "verify_M.cpp"
#undef main
#include <random>
int main(int argc,char**argv){ fesetround(FE_UPWARD); initjets(); if(argc<3||!load(argv[1])){printf("cannot read the certificate\n");return 2;} string mode=argv[2];
  if(mode=="evali"){ int r;double u,v; setq(1); while(scanf("%d %lf %lf",&r,&u,&v)==3){ Cell C={(Reg)r,u,0,v,0,false,0}; J o[4][4],h; if(!build(C,false,o,h))return 3; for(int i=0;i<4;i++)for(int j=i;j<4;j++)printf("%.17g %.17g ",lo(o[i][j].c[0]),hi(o[i][j].c[0])); printf("%.17g %.17g\n",lo(h.c[0]),hi(h.c[0])); } return 0; }
  int N=atoi(argv[3]); mt19937_64 g(atoi(argv[4])); int q=atoi(argv[5]); auto rnd=[&](double a,double b){return a+(b-a)*((g()>>12)/4503599627370496.0);}; long tests=0,bad=0; double maxrem=0,maxgap=0,maxw=0;
  for(int r=0;r<4;r++)for(int n=0;n<N;n++){ Cell C; C.r=(Reg)r;C.end=false;C.T=0; if(r<3){C.hu=ldexp(1.0,-3-(int)(g()%4));C.hv=ldexp(1.0,-4-(int)(g()%4));C.u0=ldexp(floor(ldexp(n%2?rnd(-40,-1.2):rnd(-5,-1.2),20)),-20);C.v0=ldexp(floor(ldexp(rnd(0.1,3.1),20)),-20);} else { C.hu=C.hv=ldexp(1.0,-5-(int)(g()%4)); do{C.u0=ldexp(floor(ldexp(rnd(-2.7,2.7),20)),-20);C.v0=ldexp(floor(ldexp(rnd(0.05,2.7),20)),-20);}while(hypot(C.u0-1,C.v0)<0.4||hypot(C.u0,C.v0)<0.4); }
    static J b[4][4],bh,p[4][4],ph,o[4][4],oh; setq(q+1); if(!build(C,true,b,bh))return 3; setq(q); if(!build(C,false,p,ph))return 3;
    double rem[11]; const J*bp[11],*pp[11],*op[11]; int k=0; for(int i=0;i<4;i++)for(int j=i;j<4;j++){bp[k]=&b[i][j];pp[k]=&p[i][j];op[k]=&o[i][j];k++;} bp[10]=&bh;pp[10]=&ph;op[10]=&oh;
    for(k=0;k<11;k++){ double s=0; for(int c=NCq[q];c<NCq[q+1];c++){double t=mag(bp[k]->c[c]);for(int i=0;i<ex_[c];i++)t*=C.hu;for(int i=0;i<ey_[c];i++)t*=C.hv;s+=t;} rem[k]=s; maxrem=mx(maxrem,s); }
    for(int t=0;t<6;t++){ double x=t<4?((t&1)?C.hu:-C.hu):ldexp(floor(ldexp(rnd(-C.hu,C.hu),30)),-30),y=t<4?((t&2)?C.hv:-C.hv):ldexp(floor(ldexp(rnd(-C.hv,C.hv),30)),-30); Cell D=C; D.u0=C.u0+x;D.v0=C.v0+y;D.hu=D.hv=0; setq(0); if(!build(D,false,o,oh))return 3; setq(q);
      for(k=0;k<11;k++){ I s=pt(0); for(int c=0;c<NCq[q];c++){ I m=pp[k]->c[c]; for(int i=0;i<ex_[c];i++)m=m*pt(x); for(int i=0;i<ey_[c];i++)m=m*pt(y); s=s+m; } I w=op[k]->c[0]; double gap=mx(lo(w)-hi(s),lo(s)-hi(w)); tests++; maxw=mx(maxw,hi(s)-lo(s)); if(gap>rem[k]){bad++; if(bad<10)printf("VIOLATION region %d u %.5f v %.5f entry %d gap %.3g rem %.3g\n",r,C.u0,C.v0,k,gap,rem[k]);} if(rem[k]>0&&gap>0)maxgap=mx(maxgap,gap/rem[k]); } } }
  printf("jets: order %d, cells %d, tests %ld, violations %ld, largest remainder bound %.3g, largest ratio (error/bound) %.3g, largest width of the polynomial value %.3g\n",q,4*N,tests,bad,maxrem,maxgap,maxw); return bad?1:0; }
