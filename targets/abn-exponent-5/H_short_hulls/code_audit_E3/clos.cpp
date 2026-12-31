// Curated by Paata Ivanisvili : own table Phi for (Q0)-(Q2) of LEVELS_ONLY_E.md. Suprema over lengths by adaptive boxes (only domain monotonicity and
// Lemma G are used, no (M1)-(M4)). mode b: build in double precision (heuristic); mode v: verify in interval arithmetic (proof).
#include "ilev.hpp"
#include <vector>
#include <cstring>
#include <ctime>
namespace dbl {
#include "their/lev3.h"
}
static bool IV=false; static long nev=0;
static double E(int n,const double*L,const double*G,int i){ nev++; if(IV) return lev_up(n,L,G,i); double w[4]; dbl::lev(n,L,G,w); return w[i]*(1+3e-5); }
static const double UP=1+4e-16, DN=1-4e-16;
// sup over 0<x<=mu of the level of the right block of [1-x|c'|x], c'>=c : <= need ?
static bool ok2(double mu,double c,double need){ double x2=mu; double r=1.01; for(int t=0;t<200;t++){ { double L[2]={1.,x2},G[1]={c}; if(E(2,L,G,1)<=need) return true; }
    double x1=x2/r*DN; double L[2]={(1-x1)+4e-16,x2},G[1]={c}; if(E(2,L,G,1)>need){ if(r<1.0011) return false; r=1+(r-1)*.4; continue; } x2=x1; r=1+(r-1)*1.6; if(r>2)r=2; } return false; }
// box x in [x1,x2], y in [y1,y2]: all sets [1-x-y|>=c|x|>=cp|y] are contained in one of the two sets
static double box(double x1,double x2,double y1,double y2,double c,double cp){ double b=9; double A=(1-x1-y1)+4e-16, dx=(x2-x1)*UP; if(y2<=0){ double L[2]={A,x2},G[1]={c}; return E(2,L,G,1); }
  double g1=(cp-dx)*DN, g2=(c-dx)*DN; if(g1>0&&(g1/cp>g2/c||g2<=0)){ double L[3]={A,x2,y2},G[2]={c,g1}; b=E(3,L,G,1); } else if(g2>0){ double L[3]={A,x2,y2},G[2]={g2,cp}; b=E(3,L,G,1); } return b; }
static bool rec(double x1,double x2,double y1,double y2,double c,double cp,double need,int dep){ if(box(x1,x2,y1,y2,c,cp)<=need) return true; if(dep<=0) return false;
  double cx=(x2-x1)/x2+.5*(x2-x1)/(c>cp?c:cp), cy=(y2-y1)*.35+(y2-y1)/(y2+cp+1e-300)*(y1>0?.05:.02); if(cx>cy){ double m=.5*(x1+x2); if(x1<.6*x2) m=std::max(x1,.75*x2); return rec(m,x2,y1,y2,c,cp,need,dep-1)&&rec(x1,m,y1,y2,c,cp,need,dep-1); }
  double m=.5*(y1+y2); return rec(x1,x2,m,y2,c,cp,need,dep-1)&&rec(x1,x2,y1,m,c,cp,need,dep-1); }
static bool ok3(double xb,double mu,double c,double cp,double need){ double x2=xb; for(int t=0;t<60;t++){ if(x2<cp*.5||x2<c*.5){ double L[3]={1.,x2,mu}; double g1=(cp-x2)*DN,g2=(c-x2)*DN; bool f=g1/cp>g2/c; double G[2]={f?c:g2,f?g1:cp}; if(E(3,L,G,1)<=need) return true; }
    double x1=x2/1.06*DN; if(!rec(x1,x2,0,(mu-x1)*UP,c,cp,need,16)) return false; x2=x1; } return false; }
static std::vector<double> mu,Ph; static double lam,zeta,rc;
static double needk(int k){ double G=Ph[k]; int j=k-1; while(j>=0&&Ph[j]>=(1-2*zeta)*G*DN) j--; return lam*((1-2*zeta)*G+(j>=0?mu[j]:0))*(1-4e-15); }
static double corner(double x,double y,double c,double cp){ double a,b=0; { double L[2]={1-x,x},G[1]={c}; double w[4]; dbl::lev(2,L,G,w); a=w[1]; } if(y>0){ double L[3]={1-x-y,x,y},G[2]={c,cp},w[4]; dbl::lev(3,L,G,w); b=w[1]; } return std::max(a,b); }
int main(int ac,char**av){ if(!strcmp(av[1],"b")){ lam=atof(av[2]); double mu0=atof(av[3]),q=atof(av[4]); zeta=atof(av[5]); rc=atof(av[6]); double sf=atof(av[7]),mb=atof(av[8]);
    double a=1e-6,b=2; for(int t=0;t<80;t++){ double G=sqrt(a*b); if(ok2(mu0,G/4,lam*G/2*.9999)) b=G; else a=G; } mu.push_back(mu0);Ph.push_back(b*1.0001); std::vector<std::vector<int>> ch; ch.push_back({});
    while(mu.back()<mb){ int k=mu.size(); mu.push_back(mu.back()*q); double g=std::max(Ph[k-1],Ph[k-1]*pow(q,k>40?.45:.5)*.99); Ph.push_back(g); std::vector<int> C; int bad=-1; long tr=0;
      while(1){ tr++; double G=Ph[k],need=needk(k)*sf; bool ok=ok2(mu[k],G,need); C.clear(); int jp=-2; std::vector<double> cl; for(double c=zeta*G;c<G;c*=rc) cl.push_back(c);
        auto cell=[&](int i,int&bj)->bool{ double c=cl[i],h=c*rc; if(h>G)h=G; bj=-5; if(ok2(mu[k],c,need)){bj=-9;return true;} int J=-1; while(J<k-1&&Ph[J+1]<G-h) J++; double bb=9; auto f=[&](int jj){ double cp=G-h-(jj>=0?Ph[jj]:0); if(cp<=0) return 9.; double m=jj>=0?mu[jj]:0; return corner(mu[k]-m,m,c,cp); };
          int st=std::max(1,J/20); if(jp>=-1){ for(int jj=std::max(-1,jp-6);jj<=std::min(J,jp+6);jj++){ double v=f(jj); if(v<bb){bb=v;bj=jj;} } if((bj==std::max(-1,jp-6)&&bj>-1)||(bj==std::min(J,jp+6)&&bj<J)) bj=-5; }
          if(bj<-1){ bb=9; for(int jj=J;jj>=-1;jj-=st){ double v=f(jj); if(v<bb){bb=v;bj=jj;} } int l=std::max(-1,bj-st),r=std::min(J,bj+st); for(int jj=l;jj<=r;jj++){ double v=f(jj); if(v<bb){bb=v;bj=jj;} } } jp=bj; if(bb>need) return false; double m=bj>=0?mu[bj]:0; double cp=G-h-(bj>=0?Ph[bj]:0)-1e-15; return ok3((mu[k]-m)*UP,mu[k],c,cp,need); };
        if(ok&&bad>=0&&bad<(int)cl.size()){ int bj; jp=-2; ok=cell(bad,bj); jp=-2; }
        for(int i=0;ok&&i<(int)cl.size();i++){ int bj; if(!cell(i,bj)){ ok=false; bad=i; break; } C.push_back(bj); if(bj==-9) break; } if(ok) break; Ph[k]*=1.0015; if(tr>2000){ fprintf(stderr,"stuck %g\n",mu[k]); return 1; } }
      ch.push_back(C); if(k%25==0) fprintf(stderr,"k=%d mu=%.4g Phi=%.5g Phi/mu^(2/3)=%.4f tries %ld t=%.0fs\n",k,mu[k],Ph[k],Ph[k]/pow(mu[k],2./3),tr,clock()/1e6); }
    printf("%zu %.17g %.17g %.17g\n",mu.size(),lam,zeta,rc); for(size_t k=0;k<mu.size();k++){ printf("%.17g %.17g %zu",mu[k],Ph[k],ch[k].size()); for(int j:ch[k]) printf(" %d",j); printf("\n"); } return 0; }
  // verification
  IV=true; FILE*f=fopen(av[2],"r"); size_t n; if(fscanf(f,"%zu %lf %lf %lf",&n,&lam,&zeta,&rc)!=4) return 1; std::vector<std::vector<int>> ch(n); mu.resize(n);Ph.resize(n); for(size_t k=0;k<n;k++){ size_t m; if(fscanf(f,"%lf %lf %zu",&mu[k],&Ph[k],&m)!=3) return 1; ch[k].resize(m); for(auto&j:ch[k]) if(fscanf(f,"%d",&j)!=1) return 1; }
  bool all=ok2(mu[0],Ph[0]/4*DN,lam*Ph[0]/2*DN); printf("lambda=%.10f K=%zu mu_0=%g Phi_0=%.5g zeta=%g rc=%g  (Q0): %s\n",lam,n-1,mu[0],Ph[0],zeta,rc,all?"ok":"FAILS"); long bad=0,cells=0;
  for(size_t k=1;k<n;k++){ if(!(Ph[k]>=Ph[k-1]&&mu[k]>mu[k-1])){bad++;continue;} double G=Ph[k],need=needk(k); if(!ok2(mu[k],G,need)){bad++;printf("Q1 fails k=%zu\n",k);} double c=zeta*G*DN; bool done=false; for(int j:ch[k]){ cells++; double h=c*rc; if(h>G)h=G; if(j==-9){ if(!ok2(mu[k],c,need)){bad++;printf("Q2 first case fails %zu\n",k);} done=true; break; } if(j<-1||j>=(int)k){bad++;break;}
        double m=j>=0?mu[j]:0,cp=(G-h-(j>=0?Ph[j]:0))-1e-15; if(!(cp>0)||!ok3((mu[k]-m)*UP,mu[k],c,cp,need)){bad++; if(bad<20)printf("Q2 fails k=%zu c=%g\n",k,c);} if(h>=G){done=true;break;} c=h*DN; } if(!done){bad++;printf("cells do not cover k=%zu\n",k);} }
  printf("(Q1),(Q2): %s ; levels %zu, cells %ld, interval evaluations %ld, time %.0f s\n",bad||!all?"NOT VERIFIED":"VERIFIED in interval arithmetic",n-1,cells,nev,clock()/1e6); return bad!=0; }
