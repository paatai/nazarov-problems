// Monte Carlo for nu_rho(T): mean number per unit area of nodal components of diameter <= rho
// of U = g + T cos(x+phi), g the random plane wave.  Same g for all T (common random numbers).
// g = 32^(-1/2) sum_{j<32} a_j cos(k_j.y)+b_j sin(k_j.y), k_j equispaced on the half circle: covariance J_0(r)+O(J_64(r)).
// Every closed nodal component is the outer boundary of exactly one nodal domain, and has the same diameter;
// so nodal domains of diameter <= rho are counted.  A domain is counted if its first pixel lies in the inner window.
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <vector>
#include <random>
#include <algorithm>
using namespace std;
static const int NX=500, MW=32, ND=32;
static const float H=0.25f;
static float U[NX][NX], G[NX][NX];
static int par[NX*NX];
static int fnd(int a){ while(par[a]!=a){ par[a]=par[par[a]]; a=par[a]; } return a; }
static void uni(int a,int b){ a=fnd(a); b=fnd(b); if(a!=b){ if(a<b) par[b]=a; else par[a]=b; } }
int main(int argc,char**argv){
  int nconf=atoi(argv[1]); unsigned seed=atoi(argv[2]);
  vector<double> Ts={0,0.4,0.55,0.7,0.85,1.0}; vector<double> rhos={5.5,6,7,8,10,12};
  int nT=Ts.size(), nR=rhos.size(); double margin=12.5;
  mt19937_64 rng(seed); normal_distribution<double> N01; uniform_real_distribution<double> Un(0,2*M_PI);
  vector<double> S(nT*nR,0), D(nT*nR,0), D2(nT*nR,0), S2(nT*nR,0);
  double cd[ND],sd[ND]; for(int d=0;d<ND;d++){ cd[d]=cos(M_PI*d/ND); sd[d]=sin(M_PI*d/ND); }
  vector<float> cx(MW*NX),sx(MW*NX);
  double inner=(NX*H-2*margin); double area=inner*inner;
  vector<float> lo,hi; vector<int> id(NX*NX);
  for(int c=0;c<nconf;c++){
    double rot=Un(rng); static double kx[MW],ky[MW],a[MW],b[MW];
    for(int j=0;j<MW;j++){ double t=rot+M_PI*j/MW; kx[j]=cos(t); ky[j]=sin(t); a[j]=N01(rng)/sqrt(MW); b[j]=N01(rng)/sqrt(MW);
      for(int i=0;i<NX;i++){ cx[j*NX+i]=cos(kx[j]*i*H); sx[j*NX+i]=sin(kx[j]*i*H);} }
    for(int y=0;y<NX;y++){ float*g=G[y]; for(int i=0;i<NX;i++) g[i]=0;
      for(int j=0;j<MW;j++){ double t=ky[j]*y*H; float A=a[j]*cos(t)+b[j]*sin(t), B=b[j]*cos(t)-a[j]*sin(t); const float*C=&cx[j*NX],*Z=&sx[j*NX];
        for(int i=0;i<NX;i++) g[i]+=A*C[i]+B*Z[i]; } }
    double phi=Un(rng); vector<double> cnt(nT*nR,0);
    for(int it=0;it<nT;it++){
      static float add[NX]; for(int i=0;i<NX;i++) add[i]=Ts[it]*cos(i*H+phi);
      for(int y=0;y<NX;y++) for(int i=0;i<NX;i++) U[y][i]=G[y][i]+add[i];
      for(int i=0;i<NX*NX;i++) par[i]=i;
      for(int y=0;y<NX;y++) for(int i=0;i<NX;i++){ bool s=U[y][i]>0; int p=y*NX+i;
        if(i+1<NX && (U[y][i+1]>0)==s) uni(p,p+1);
        if(y+1<NX && (U[y+1][i]>0)==s) uni(p,p+NX);
        if(i+1<NX && y+1<NX){ bool s1=U[y][i+1]>0,s2=U[y+1][i]>0,s3=U[y+1][i+1]>0;
          if(s==s3 && s1==s2 && s!=s1){ float m=U[y][i]+U[y][i+1]+U[y+1][i]+U[y+1][i+1]; if((m>0)==s) uni(p,p+NX+1); else uni(p+1,p+NX); } } }
      int nc=0; for(int i=0;i<NX*NX;i++) if(fnd(i)==i) id[i]=nc++;
      lo.assign((size_t)nc*ND,1e9f); hi.assign((size_t)nc*ND,-1e9f);
      auto put=[&](int p,double x,double y){ int k=id[fnd(p)]; float*l=&lo[(size_t)k*ND],*h=&hi[(size_t)k*ND];
        for(int d=0;d<ND;d++){ float v=cd[d]*x+sd[d]*y; if(v<l[d]) l[d]=v; if(v>h[d]) h[d]=v; } };
      for(int y=0;y<NX;y++) for(int i=0;i<NX;i++){ float u=U[y][i]; int p=y*NX+i;
        if(i+1<NX){ float v=U[y][i+1]; if((u>0)!=(v>0)){ double t=u/(u-v); put(p,(i+t)*H,y*H); put(p+1,(i+t)*H,y*H);} }
        if(y+1<NX){ float v=U[y+1][i]; if((u>0)!=(v>0)){ double t=u/(u-v); put(p,i*H,(y+t)*H); put(p+NX,i*H,(y+t)*H);} } }
      for(int p=0;p<NX*NX;p++) if(par[p]==p){ double y=(p/NX)*H,x=(p%NX)*H; if(x<margin||x>=margin+inner||y<margin||y>=margin+inner) continue;
        int k=id[p]; float w=0; for(int d=0;d<ND;d++) w=max(w,hi[(size_t)k*ND+d]-lo[(size_t)k*ND+d]);
        for(int r=0;r<nR;r++) if(w<=rhos[r]) cnt[it*nR+r]+=1; } }
    for(int it=0;it<nT;it++) for(int r=0;r<nR;r++){ double v=cnt[it*nR+r]/area, d=v-cnt[r]/area; S[it*nR+r]+=v; S2[it*nR+r]+=v*v; D[it*nR+r]+=d; D2[it*nR+r]+=d*d; }
    if((c+1)%500==0||c+1==nconf){ FILE*f=fopen(argv[3],"w"); double n=c+1; fprintf(f,"configurations %d, inner area %.0f\n",c+1,area);
      for(int r=0;r<nR;r++){ fprintf(f,"rho=%-5g nu(0)=%.6e +- %.1e\n",rhos[r],S[r]/n,sqrt((S2[r]/n-S[r]*S[r]/n/n)/n));
        for(int it=1;it<nT;it++){ double m=D[it*nR+r]/n, se=sqrt((D2[it*nR+r]/n-m*m)/n), T=Ts[it];
          fprintf(f,"   T=%.1f  (nu(T)-nu(0))/nu(0)=%9.5f +- %.5f   /T^2: %9.5f   /T^4: %9.5f +- %.5f\n",T,m*n/S[r],se*n/S[r],m*n/S[r]/T/T,m*n/S[r]/pow(T,4),se*n/S[r]/pow(T,4)); } }
      fclose(f); } }
}
