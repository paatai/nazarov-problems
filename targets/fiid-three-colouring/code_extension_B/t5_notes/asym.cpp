// Curated by Paata Ivanisvili
// Greedy list 3-colouring of T_d with NON-symmetric colours: types u (full list, a=d), and (a,L) with L the 2-list missing colour m
// (m = 0,1,2), a = 0..d-1.  Exposure of each uncoloured half-edge at rate 1 (s-time) with colour law pi; list L hit by a colour in L
// is forced to the other colour of L.  Control: direction Ahat of activated exposures per colour + priority order of types per colour.
// Search for policies that reach B=sum a(a-2)z < 0 while the cascade matrix M/S has spectral radius < 1.
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <vector>
#include <random>
#include <algorithm>
using namespace std;
int d; const double DS=2e-3; const int NP=6;   // phases
struct Pol{ double len[NP]; double A[NP][3]; int pr[NP]; };   // pr: allocation rule index
struct St{ double u; double z[3][8]; };                         // z[m][a]: missing colour m
static inline double rho3(double p,double q,double r){ // max eigenvalue of [[0,r,q],[r,0,p],[q,p,0]] (p=pair(1,2) etc.) via cubic
  double s=p*p+q*q+r*r, t=2*p*q*r; double y=sqrt(s/3)*2; if(s<=0) return 0; double c=t/2/pow(s/3,1.5); if(c>1)c=1; if(c<-1)c=-1; return y*cos(acos(c)/3); }
double run(const Pol&P,bool verb,double&tstop){
  St x; x.u=1; for(int m=0;m<3;m++) for(int a=0;a<8;a++) x.z[m][a]=0;
  double best=1e9; double s=0;
  for(int j=0;j<NP;j++){ int steps=(int)(P.len[j]/DS)+1; for(int it=0;it<steps;it++){
    double S=d*x.u,Bt=d*(d-2)*x.u,H[3]={0,0,0};
    for(int m=0;m<3;m++) for(int a=1;a<d;a++){ S+=a*x.z[m][a]; Bt+=a*(a-2)*x.z[m][a]; H[m]+=a*(a-1)*x.z[m][a]; }
    // M: hit by colour c on list missing m (c != m) produces colour 3-c-m. M[c][c']= H[m] with m=3-c-c'
    if(S<1e-6){tstop=s; return best;}
    if(Bt/S<best) best=Bt/S; if(Bt<0){tstop=s; return Bt/S;}
    // pi = A (S-M)^{-1}, normalised; solve 3x3 by iteration
    double A[3]={P.A[j][0],P.A[j][1],P.A[j][2]}; double pi[3]; double v[3]={A[0],A[1],A[2]},w[3];
    for(int c=0;c<3;c++) pi[c]=A[c]; for(int k=0;k<400;k++){ for(int c=0;c<3;c++){ int c1=(c+1)%3,c2=(c+2)%3; w[c]=(v[c1]*H[3-c1-c]+v[c2]*H[3-c2-c])/S; } double e=0; for(int c=0;c<3;c++){pi[c]+=w[c];e=max(e,fabs(w[c]));v[c]=w[c];} if(e<1e-12) break; if(k==399||e>1e6){tstop=s; return best;} }
    double tot=pi[0]+pi[1]+pi[2]; for(int c=0;c<3;c++) pi[c]/=tot;
    double Ac[3]; for(int c=0;c<3;c++){ int c1=(c+1)%3,c2=(c+2)%3; Ac[c]=S*pi[c]-(pi[c1]*H[3-c1-c]+pi[c2]*H[3-c2-c]); if(Ac[c]<0) Ac[c]=0; }
    // allocation: colour c on types u or list missing m != c; rule: order of candidate (m,a)
    double al_u=0, al[3][8]={{0}}; double cu=x.u/DS, cz[3][8]; for(int m=0;m<3;m++) for(int a=0;a<d;a++) cz[m][a]=x.z[m][a]/DS;
    for(int c=0;c<3;c++){ double need=Ac[c]; int rule=P.pr[j]; 
      struct Cand{int kind,m,a; double key;}; Cand cd[16]; int nc=0;
      cd[nc++]={0,0,d,(double)((rule&1)?-100:100)};
      for(int m=0;m<3;m++) if(m!=c) for(int a=1;a<d;a++){ double key=0; int r2=(rule>>1)&3; if(r2==0) key=-a; else if(r2==1) key=a; else if(r2==2) key=-H[m]*1000-a; else key=H[m]*1000-a; cd[nc++]={1,m,a,key}; }
      sort(cd,cd+nc,[](const Cand&p,const Cand&q){return p.key<q.key;});
      for(int i=0;i<nc&&need>1e-14;i++){ double &cap= cd[i].kind==0? cu : cz[cd[i].m][cd[i].a]; double r=min(cap*0.98,need/cd[i].a); if(r<=0) continue; cap-=r; need-=r*cd[i].a; if(cd[i].kind==0) al_u+=r; else al[cd[i].m][cd[i].a]+=r; }
      if(need>1e-9*S){tstop=s; return best;} }
    St y=x; y.u=x.u+DS*(-d*x.u-al_u);
    for(int m=0;m<3;m++) for(int a=0;a<d;a++){ double in=(a+1<d)? (a+1)*pi[m]*x.z[m][a+1] : 0; if(a==d-1) in+=d*pi[m]*x.u; y.z[m][a]=x.z[m][a]+DS*(-a*x.z[m][a]+in-al[m][a]); }
    if(y.u<0) y.u=0; for(int m=0;m<3;m++) for(int a=0;a<d;a++) if(y.z[m][a]<0) y.z[m][a]=0;
    x=y; s+=DS; }
  }
  tstop=s; return best; }
int main(int argc,char**argv){ d=atoi(argv[1]); int N=atoi(argv[2]); int steps=atoi(argv[3]); mt19937_64 R(atoi(argv[4])); uniform_real_distribution<double> U(0,1);
  auto setA=[&](double*A){ double e[3]; double t=0; double w=U(R); int keep=R()%3, keep2=R()%3; for(int c=0;c<3;c++){ e[c]=-log(U(R)); if(w<0.35&&c!=keep) e[c]=0; else if(w<0.7&&c!=keep&&c!=keep2) e[c]=0; else if(U(R)<0.3) e[c]*=0.02; t+=e[c];} if(t<=0){e[0]=t=1;} for(int c=0;c<3;c++) A[c]=e[c]/t; };
  auto rnd=[&](){ Pol p; for(int j=0;j<NP;j++){ p.len[j]=-log(U(R))*0.3; setA(p.A[j]); p.pr[j]=R()%8; } return p; };
  double gb=1e9; for(int r=0;r<N;r++){ Pol p=rnd(); double ts; double v=run(p,false,ts); for(int i=0;i<steps;i++){ Pol q=p; int j=R()%NP; int w=R()%4; if(w==3) setA(q.A[j]); else if(w==0) q.len[j]*=exp((U(R)-0.5)*1.0); else if(w==1){ int c=R()%3; q.A[j][c]*=exp((U(R)-0.5)*3); double t=q.A[j][0]+q.A[j][1]+q.A[j][2]; if(t>0) for(int k=0;k<3;k++) q.A[j][k]/=t; else q.A[j][0]=1; } else q.pr[j]=R()%8; double ts2; double v2=run(q,false,ts2); if(v2<=v){p=q;v=v2;ts=ts2;} if(v<0) break; }
    if(v<gb){gb=v; printf("restart %d: best B/S = %.4f at s=%.3f\n",r,v,ts); for(int j=0;j<NP;j++) printf("   phase %d: len %.3f A=(%.3f,%.3f,%.3f) rule %d\n",j,p.len[j],p.A[j][0],p.A[j][1],p.A[j][2],p.pr[j]); fflush(stdout);} if(gb<0) break; }
}
