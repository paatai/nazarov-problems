// Test of Proposition 7.1: N(f_n;l) = number of components of {f_n=l} = number of components of the complement - 1.
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <vector>
#include <random>
#include <algorithm>
using namespace std;
static vector<int> par; static int fnd(int a){ while(par[a]!=a){ par[a]=par[par[a]]; a=par[a]; } return a; }
static void uni(int a,int b){ a=fnd(a); b=fnd(b); if(a!=b){ if(a<b) par[b]=a; else par[a]=b; } }
int main(int argc,char**argv){ int n=atoi(argv[1]),ns=atoi(argv[2]); unsigned seed=atoi(argv[3]); double step=0.25;
  int NT=(int)ceil(M_PI*n/step),NP=(int)ceil(2*M_PI*n/step); NP=(NP+7)/8*8; vector<double> th(NT); for(int i=0;i<NT;i++) th[i]=M_PI*(i+0.5)/NT;
  vector<float> pm((size_t)NT*(n+1));
  for(int i=0;i<NT;i++){ double x=cos(th[i]),s=sin(th[i]); for(int m=0;m<=n;m++){ double lg=0; for(int k=1;k<=m;k++) lg+=0.5*log((2*k-1.0)/(2*k)); double pmm=exp(lg+m*log(s));
      double a=pmm*sqrt(2*m+1.0),b=0; for(int l=m+1;l<=n;l++){ double A=sqrt((4.0*l*l-1)/((double)l*l-m*m)),B=l>m+1?sqrt((((l-1.0)*(l-1.0)-m*m))/(4.0*(l-1.0)*(l-1.0)-1)):0; double c=A*(x*a-B*b); b=a; a=c; }
      pm[(size_t)i*(n+1)+m]=a/sqrt(2*n+1.0); } }
  vector<float> C((size_t)(n+1)*NP),Z((size_t)(n+1)*NP); for(int m=0;m<=n;m++) for(int k=0;k<NP;k++){ C[(size_t)m*NP+k]=cos(2*M_PI*((long long)m*k%NP)/NP); Z[(size_t)m*NP+k]=sin(2*M_PI*((long long)m*k%NP)/NP); }
  mt19937_64 rng(seed); normal_distribution<double> G; int V=NT*NP+2; par.resize(V); vector<float> f(V); vector<double> xi(n+1),et(n+1);
  vector<double> lv={0,1.45,1.5,1.55,1.95,2,2.05}; int nl=lv.size(); vector<double> S(nl,0),S2(nl,0),X(nl,0); double Q2=0,Q1=0;
  for(int c=1;c<=ns;c++){ double q=0; for(int m=0;m<=n;m++){ xi[m]=G(rng)*(m?sqrt(2.0):1); et[m]=m?G(rng)*sqrt(2.0):0; q+=(xi[m]*xi[m]+et[m]*et[m])*(m?0.5:1); } q-=2*n+1; Q2+=q*q; Q1+=q;
    for(int i=0;i<NT;i++){ float*g=&f[(size_t)i*NP]; for(int k=0;k<NP;k++) g[k]=0; const float*p=&pm[(size_t)i*(n+1)]; for(int m=0;m<=n;m++){ if(fabsf(p[m])<1e-9f) continue; float A=xi[m]*p[m],B=et[m]*p[m]; const float*cc=&C[(size_t)m*NP],*zz=&Z[(size_t)m*NP]; for(int k=0;k<NP;k++) g[k]+=A*cc[k]+B*zz[k]; } }
    f[V-2]=xi[0]; f[V-1]=xi[0]*(n%2?-1:1);
    for(int t=0;t<nl;t++){ float L=lv[t]; for(int i=0;i<V;i++) par[i]=i;
      for(int k=0;k<NP;k++){ if((f[k]>L)==(f[V-2]>L)) uni(k,V-2); int l=(NT-1)*NP+k; if((f[l]>L)==(f[V-1]>L)) uni(l,V-1); }
      for(int i=0;i<NT;i++) for(int k=0;k<NP;k++){ int k1=k+1==NP?0:k+1,a=i*NP+k,b=i*NP+k1; bool s=f[a]>L,s1=f[b]>L; if(s==s1) uni(a,b); if(i+1<NT){ int e=a+NP,g=b+NP; bool s2=f[e]>L,s3=f[g]>L; if(s==s2) uni(a,e); if(s==s3&&s1==s2&&s!=s1){ float m=f[a]+f[b]+f[e]+f[g]-4*L; if((m>0)==s) uni(a,g); else uni(b,e); } } }
      int nc=0; for(int i=0;i<V;i++) nc+=par[i]==i; double N=nc-1; S[t]+=N; S2[t]+=N*N; X[t]+=N*q; } }
  double mq=Q1/ns,vq=Q2/ns-mq*mq; printf("n=%d samples %d  Var|f|^2/(2(2n+1))=%.3f mean q %.3f\n",n,ns,vq/(2*(2*n+1)),mq);
  for(int t=0;t<nl;t++){ double m=S[t]/ns,v=S2[t]/ns-m*m,cv=X[t]/ns-m*mq,b=cv/vq,res=v-cv*cv/vq; printf(" l=%.2f  mean/(4 pi n^2)=%.6f  Var/n^3=%.5f +- %.5f  slope/n=%.5f +- %.5f  residual var/n^3=%.5f\n",lv[t],m/(4*M_PI*n*n),v/pow(n,3),v*sqrt(2.0/ns)/pow(n,3),b/n,sqrt(res/vq/ns)/n,res/pow(n,3)); }
  for(int t: {2,5}){ double d=(S[t+1]-S[t-1])/ns/0.1; double b=-lv[t]*d/(2.0*(2*n+1)); printf(" l=%.2f: -l d/dl E N/(2(2n+1)n)=%.5f  main term of Var/n^3: %.5f\n",lv[t],b/n,b*b*2*(2*n+1)/pow(n,3)); } }
