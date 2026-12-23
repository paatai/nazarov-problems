// Random spherical harmonics of degree n: joint samples of N_rho(f_n) and h_n = n(n+1) int (f^4-6f^2+3).
// Output: mean and variance of N_rho, E h_n^2, E[(N-EN) h_n]/n^2, to be compared with 576 b_rho log n + O(1).
// Grid: Gauss-Legendre nodes in cos(theta) (exact integral of f^4) times equispaced phi; both poles are extra vertices.
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <vector>
#include <random>
#include <algorithm>
#include <string>
#include <array>
using namespace std;
static vector<int> par;
static int fnd(int a){ while(par[a]!=a){ par[a]=par[par[a]]; a=par[a]; } return a; }
static void uni(int a,int b){ a=fnd(a); b=fnd(b); if(a!=b){ if(a<b) par[b]=a; else par[a]=b; } }
int main(int argc,char**argv){
  int n=atoi(argv[1]), ns=atoi(argv[2]); unsigned seed=atoi(argv[3]); double step=argc>5?atof(argv[5]):0.25;
  int NT=(int)ceil(M_PI*n/step), NP=(int)ceil(2*M_PI*n/step); NP=(NP+7)/8*8;
  vector<double> rhos={5.5,6,7,8,10,12}; int nR=rhos.size(); double rmax=rhos.back()/n;
  vector<double> th(NT),w(NT);                      // Gauss-Legendre
  for(int i=0;i<NT;i++){ double x=cos(M_PI*(i+0.75)/(NT+0.5)),d=1; for(int it=0;it<100;it++){ double p0=1,p1=x; for(int k=2;k<=NT;k++){ double p2=((2*k-1)*x*p1-(k-1)*p0)/k; p0=p1; p1=p2; } d=NT*(x*p1-p0)/(x*x-1); double dx=p1/d; x-=dx; if(fabs(dx)<1e-15) break; } th[i]=acos(x); w[i]=2/((1-x*x)*d*d); }
  vector<float> pm((size_t)NT*(n+1));               // p_m(theta): normalised, sum_{|m|<=n} p_m^2 = 1
  double worst=0;
  for(int i=0;i<NT;i++){ double x=cos(th[i]),s=sin(th[i]),tot=0;
    for(int m=0;m<=n;m++){ double lg=0; for(int k=1;k<=m;k++) lg+=0.5*log((2*k-1.0)/(2*k)); double pmm=exp(lg+m*log(s)); // sqrt((2m)!)/(2^m m!) s^m
      double a=pmm*sqrt(2*m+1.0),b=0; for(int l=m+1;l<=n;l++){ double A=sqrt((4.0*l*l-1)/((double)l*l-m*m)),B=l>m+1?sqrt((((l-1.0)*(l-1.0)-m*m))/(4.0*(l-1.0)*(l-1.0)-1)):0; double c=A*(x*a-B*b); b=a; a=c; }
      double v=a/sqrt(2*n+1.0); pm[(size_t)i*(n+1)+m]=v; tot+=(m?2:1)*v*v; }
    worst=max(worst,fabs(tot-1)); }
  vector<float> C((size_t)(n+1)*NP),Z((size_t)(n+1)*NP); for(int m=0;m<=n;m++) for(int k=0;k<NP;k++){ C[(size_t)m*NP+k]=cos(2*M_PI*((long long)m*k%NP)/NP); Z[(size_t)m*NP+k]=sin(2*M_PI*((long long)m*k%NP)/NP); }
  mt19937_64 rng(seed); normal_distribution<double> N01;
  int V=NT*NP+2; par.resize(V); vector<float> f(V); vector<int> id(V); vector<double> xi(n+1),et(n+1);
  vector<double> S(nR,0),S2(nR,0),X(nR,0),X2(nR,0); double H2=0,H1=0,H4=0;
  const int ND=32; double cd[ND],sd[ND]; for(int d=0;d<ND;d++){ cd[d]=cos(M_PI*d/ND); sd[d]=sin(M_PI*d/ND); }
  struct Cr{int a,b; float x,y,z;}; vector<Cr> cr; vector<float> bb; 
  vector<float> cp(NP),sp(NP); for(int k=0;k<NP;k++){ cp[k]=cos(2*M_PI*k/NP); sp[k]=sin(2*M_PI*k/NP); }
  double EN[8]={0};
  for(int c=1;c<=ns;c++){
    for(int m=0;m<=n;m++){ xi[m]=N01(rng)*(m?sqrt(2.0):1); et[m]=m?N01(rng)*sqrt(2.0):0; }
    double I4=0,I2=0;
    for(int i=0;i<NT;i++){ float*g=&f[(size_t)i*NP]; for(int k=0;k<NP;k++) g[k]=0; const float*p=&pm[(size_t)i*(n+1)];
      for(int m=0;m<=n;m++){ float A=xi[m]*p[m],B=et[m]*p[m]; if(fabsf(p[m])<1e-9f) continue; const float*cc=&C[(size_t)m*NP],*zz=&Z[(size_t)m*NP]; for(int k=0;k<NP;k++) g[k]+=A*cc[k]+B*zz[k]; }
      double q4=0,q2=0; for(int k=0;k<NP;k++){ double t=g[k]*g[k]; q2+=t; q4+=t*t; } I4+=w[i]*q4*2*M_PI/NP; I2+=w[i]*q2*2*M_PI/NP; }
    double h=n*(n+1.0)*(I4-6*I2+12*M_PI);
    f[V-2]=xi[0]; f[V-1]=xi[0]*(n%2?-1:1);
    for(int i=0;i<V;i++) par[i]=i;
    for(int k=0;k<NP;k++){ if((f[k]>0)==(f[V-2]>0)) uni(k,V-2); int l=(NT-1)*NP+k; if((f[l]>0)==(f[V-1]>0)) uni(l,V-1); }
    cr.clear();
    auto add=[&](int a,int b,double ta,double pa,double tb,double pb){ double t=f[a]/(f[a]-f[b]),T=ta+t*(tb-ta),P=pa+t*(pb-pa); cr.push_back({a,b,(float)(sin(T)*cos(P)),(float)(sin(T)*sin(P)),(float)cos(T)}); };
    double dp=2*M_PI/NP;
    for(int i=0;i<NT;i++) for(int k=0;k<NP;k++){ int k1=k+1==NP?0:k+1,a=i*NP+k,b=i*NP+k1; bool s=f[a]>0,s1=f[b]>0; if(s==s1) uni(a,b); else add(a,b,th[i],k*dp,th[i],(k+1)*dp);
      if(i+1<NT){ int e=a+NP,g=b+NP; bool s2=f[e]>0,s3=f[g]>0; if(s==s2) uni(a,e); else add(a,e,th[i],k*dp,th[i+1],k*dp);
        if(s==s3&&s1==s2&&s!=s1){ float m=f[a]+f[b]+f[e]+f[g]; if((m>0)==s) uni(a,g); else uni(b,e); } } }
    for(int k=0;k<NP;k++){ if((f[k]>0)!=(f[V-2]>0)) add(V-2,k,0,k*dp,th[0],k*dp); int l=(NT-1)*NP+k; if((f[l]>0)!=(f[V-1]>0)) add(V-1,l,M_PI,k*dp,th[NT-1],k*dp); }
    int nc=0; for(int i=0;i<V;i++) id[i]=par[i]==i?nc++:-1;
    bb.assign((size_t)nc*6,0); for(int q=0;q<nc;q++) for(int j=0;j<3;j++){ bb[q*6+j]=9; bb[q*6+3+j]=-9; }
    for(auto&r:cr){ r.a=id[fnd(r.a)]; r.b=id[fnd(r.b)]; float v[3]={r.x,r.y,r.z}; for(int q:{r.a,r.b}) for(int j=0;j<3;j++){ bb[q*6+j]=min(bb[q*6+j],v[j]); bb[q*6+3+j]=max(bb[q*6+3+j],v[j]); } }
    static vector<int> sm; sm.assign(nc,-1); int ks=0; vector<array<double,9>> fr;
    for(int q=0;q<nc;q++){ float*B=&bb[q*6]; if(B[3]<B[0]) continue; double m=max({B[3]-B[0],B[4]-B[1],B[5]-B[2]}); if(m>rmax*1.001) continue; double o[3]={B[0]+B[3],B[1]+B[4],B[2]+B[5]},l=sqrt(o[0]*o[0]+o[1]*o[1]+o[2]*o[2]); for(double&t:o) t/=l;
      double u[3]; if(fabs(o[2])<0.9){ u[0]=-o[1]; u[1]=o[0]; u[2]=0; } else { u[0]=0; u[1]=-o[2]; u[2]=o[1]; } l=sqrt(u[0]*u[0]+u[1]*u[1]+u[2]*u[2]); for(double&t:u) t/=l;
      fr.push_back({u[0],u[1],u[2],o[1]*u[2]-o[2]*u[1],o[2]*u[0]-o[0]*u[2],o[0]*u[1]-o[1]*u[0],0,0,0}); sm[q]=ks++; }
    static vector<float> lo,hi; static vector<int> il,ih; lo.assign((size_t)ks*ND,9); hi.assign((size_t)ks*ND,-9); il.assign((size_t)ks*ND,0); ih.assign((size_t)ks*ND,0);
    for(int j=0;j<(int)cr.size();j++){ auto&r=cr[j]; for(int q:{r.a,r.b}){ int k=sm[q]; if(k<0) continue; auto&F=fr[k]; float X1=F[0]*r.x+F[1]*r.y+F[2]*r.z,Y1=F[3]*r.x+F[4]*r.y+F[5]*r.z; for(int d=0;d<ND;d++){ float v=cd[d]*X1+sd[d]*Y1; size_t t=(size_t)k*ND+d; if(v<lo[t]){lo[t]=v;il[t]=j;} if(v>hi[t]){hi[t]=v;ih[t]=j;} } } }
    double cnt[8]={0};
    for(int k=0;k<ks;k++){ int best=0; float W=-1; for(int d=0;d<ND;d++){ size_t t=(size_t)k*ND+d; if(hi[t]-lo[t]>W){W=hi[t]-lo[t];best=d;} } size_t t=(size_t)k*ND+best; auto&p=cr[il[t]],&q=cr[ih[t]];
      double ch=sqrt(pow(p.x-q.x,2)+pow(p.y-q.y,2)+pow(p.z-q.z,2)),D=2*asin(min(1.0,ch/2))*n; for(int r=0;r<nR;r++) if(D<=rhos[r]) cnt[r]+=1; }
    H1+=h; H2+=h*h; H4+=h*h*h*h;
    if(c==1) for(int r=0;r<nR;r++) EN[r]=cnt[r];
    for(int r=0;r<nR;r++){ double v=cnt[r]-EN[r]; S[r]+=v; S2[r]+=v*v; X[r]+=v*h; X2[r]+=v*v*h*h; }
    if(c%200==0||c==ns){ FILE*o=fopen(argv[4],"w"); double q=c,L=log((double)n),n2=(double)n*n; double vh=H2/q; fprintf(o,"n=%d samples %d grid %dx%d step %.3f |sum p_m^2-1|<%.1e\n E h_n=%.3g +- %.2g   E h_n^2/n^2=%.2f +- %.2f   (576 log n=%.2f)\n",n,c,NT,NP,step,worst,H1/q,sqrt(vh/q),vh/n2,sqrt((H4/q-vh*vh)/q)/n2,576*L);
      for(int r=0;r<nR;r++){ double m=S[r]/q,var=S2[r]/q-m*m,cv=X[r]/q-m*H1/q,se=sqrt(max(0.0,X2[r]/q-pow(X[r]/q,2))/q); fprintf(o," rho=%-4g EN/(4 pi n^2)=%.6f +- %.1e  VarN/n^2=%.5f  Cov(N,h)/n^2=%9.4f +- %.4f  slope Cov/Var h=%.6f +- %.6f  corr=%.4f  (VarN-slope^2 Var h)/n^2=%.5f\n",rhos[r],(m+EN[r])/(4*M_PI*n2),sqrt(var/q)/(4*M_PI*n2),var/n2,cv/n2,se/n2,cv/vh,se/vh,cv/sqrt(var*vh),(var-cv*cv/vh)/n2); }
      fclose(o); }
  }
}
