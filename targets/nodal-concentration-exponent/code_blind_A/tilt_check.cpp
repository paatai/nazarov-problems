// Theorem 2 of the report: the Gaussian tilt  f_n + xi,  Cov(xi) = (A^2/alpha) * projection to W = span{Y_n^m : |m| >= n cos(alpha)}.
// Prints E N(f_n + xi)/n^2 (N = number of nodal domains - 1), the loss (a_n - E N/n^2)/alpha and the entropy of the tilt per n and alpha,
//   H/(alpha n) = dim W (b - log(1+b))/(2 alpha n),  b = A^2/alpha.
// Both quotients must stay between positive constants when alpha -> 0 (n large): loss ~ alpha n^2 at entropy ~ alpha n.
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <vector>
#include <random>
#include <algorithm>
using namespace std;
static vector<int> par;
static int fnd(int a){ while(par[a]!=a){ par[a]=par[par[a]]; a=par[a]; } return a; }
static void uni(int a,int b){ a=fnd(a); b=fnd(b); if(a!=b){ if(a<b) par[b]=a; else par[a]=b; } }
int main(int argc,char**argv){
  int n=atoi(argv[1]), ns=atoi(argv[2]); double A=atof(argv[3]); unsigned seed=atoi(argv[4]); double step=0.3;
  vector<double> al={0}; for(int i=5;i<argc;i++) al.push_back(atof(argv[i])); if(argc<=5) al={0,0.05,0.1,0.2,0.3,0.4,0.6}; int nA=al.size();
  int NT=(int)ceil(M_PI*n/step), NP=(int)ceil(2*M_PI*n/step); NP=(NP+7)/8*8;
  vector<float> pm((size_t)NT*(n+1)); vector<double> th(NT); for(int i=0;i<NT;i++) th[i]=M_PI*(i+0.5)/NT;
  for(int i=0;i<NT;i++){ double x=cos(th[i]),s=sin(th[i]);
    for(int m=0;m<=n;m++){ double lg=0; for(int k=1;k<=m;k++) lg+=0.5*log((2*k-1.0)/(2*k)); double pmm=exp(lg+m*log(s));
      double a=pmm*sqrt(2*m+1.0),b=0; for(int l=m+1;l<=n;l++){ double C1=sqrt((4.0*l*l-1)/((double)l*l-m*m)),B1=l>m+1?sqrt((((l-1.0)*(l-1.0)-m*m))/(4.0*(l-1.0)*(l-1.0)-1)):0; double c=C1*(x*a-B1*b); b=a; a=c; }
      pm[(size_t)i*(n+1)+m]=a/sqrt(2*n+1.0); } }
  vector<float> C((size_t)(n+1)*NP),Z((size_t)(n+1)*NP); for(int m=0;m<=n;m++) for(int k=0;k<NP;k++){ C[(size_t)m*NP+k]=cos(2*M_PI*((long long)m*k%NP)/NP); Z[(size_t)m*NP+k]=sin(2*M_PI*((long long)m*k%NP)/NP); }
  mt19937_64 rng(seed); normal_distribution<double> N01; int V=NT*NP+2; par.resize(V); vector<float> f(V); vector<double> xi(n+1),et(n+1),S(nA,0),S2(nA,0),D(nA,0),D2(nA,0); double v0=0;
  for(int c=1;c<=ns;c++){ for(int m=0;m<=n;m++){ xi[m]=N01(rng)*(m?sqrt(2.0):1); et[m]=m?N01(rng)*sqrt(2.0):0; }
    for(int q=0;q<nA;q++){ double cut=q?n*cos(al[q]):1e9, fac=q?sqrt(1+A*A/al[q]):1;
      for(int i=0;i<NT;i++){ float*g=&f[(size_t)i*NP]; for(int k=0;k<NP;k++) g[k]=0; const float*p=&pm[(size_t)i*(n+1)];
        for(int m=0;m<=n;m++){ if(fabsf(p[m])<1e-9f) continue; double F=m>=cut?fac:1; float a=F*xi[m]*p[m],b=F*et[m]*p[m]; const float*cc=&C[(size_t)m*NP],*zz=&Z[(size_t)m*NP]; for(int k=0;k<NP;k++) g[k]+=a*cc[k]+b*zz[k]; } }
      f[V-2]=xi[0]; f[V-1]=xi[0]*(n%2?-1:1); for(int i=0;i<V;i++) par[i]=i;
      for(int k=0;k<NP;k++){ if((f[k]>0)==(f[V-2]>0)) uni(k,V-2); int l=(NT-1)*NP+k; if((f[l]>0)==(f[V-1]>0)) uni(l,V-1); }
      for(int i=0;i<NT;i++) for(int k=0;k<NP;k++){ int k1=k+1==NP?0:k+1,a=i*NP+k,b=i*NP+k1; bool s=f[a]>0,s1=f[b]>0; if(s==s1) uni(a,b);
        if(i+1<NT){ int e=a+NP,g=b+NP; bool s2=f[e]>0,s3=f[g]>0; if(s==s2) uni(a,e); if(s==s3&&s1==s2&&s!=s1){ float m=f[a]+f[b]+f[e]+f[g]; if((m>0)==s) uni(a,g); else uni(b,e); } } }
      int cnt=0; for(int i=0;i<V;i++) cnt+=par[i]==i; double v=(cnt-1)/(double)n/n; if(!q) v0=v; S[q]+=v; S2[q]+=v*v; D[q]+=v0-v; D2[q]+=(v0-v)*(v0-v); } }
  printf("n=%d, A=%.1f, %d samples\n",n,A,ns);
  for(int q=0;q<nA;q++){ double m=S[q]/ns,se=sqrt((S2[q]/ns-m*m)/ns); if(!q){ printf(" no tilt:    E N/n^2 = %.5f +- %.5f\n",m,se); continue; }
    double sd=sqrt((D2[q]/ns-D[q]*D[q]/ns/ns)/ns); int dim=0; for(int mm=0;mm<=n;mm++) if(mm>=n*cos(al[q])) dim+=2; double b=A*A/al[q],H=0.5*dim*(b-log(1+b));
    printf(" alpha=%.2f: E N/n^2 = %.5f +- %.5f   loss %.5f +- %.5f (same f_n)   loss/alpha = %.4f   dim W = %d   H/(alpha n) = %.2f   loss*n/H = %.4f +- %.4f\n",al[q],m,se,D[q]/ns,sd,D[q]/ns/al[q],dim,H/al[q]/n,D[q]/ns*n/H,sd*n/H); }
}
