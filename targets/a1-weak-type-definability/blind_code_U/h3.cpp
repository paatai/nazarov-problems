// Curated by Paata Ivanisvili
// exploratory: lattice solution with ALL jumps, landing function = full 2-D majorant Z_q (recomputed by hull iteration)
#include <cstdio>
#include <cstdlib>
#include <vector>
#include <cmath>
#include <algorithm>
using namespace std;
int N; vector<double> x; typedef vector<vector<double>> Mat;
double hull(vector<double>&f){ static vector<int> st; st.resize(N+1); int s=0; for(int i=0;i<=N;i++){ while(s>=2){int a=st[s-2],b=st[s-1]; if((f[b]-f[a])*(x[i]-x[a])<=(f[i]-f[a])*(x[b]-x[a])) s--; else break;} st[s++]=i; }
  double m=0; for(int k=0;k+1<s;k++){int a=st[k],b=st[k+1]; for(int i=a+1;i<b;i++){ double v=f[a]+(f[b]-f[a])*(x[i]-x[a])/(x[b]-x[a]); if(v>f[i]){m=max(m,(v-f[i])); f[i]=v;}}} return m; }
double bih(Mat&Z,double tol){ int it=0; double ch=1; vector<double> c(N+1); while(ch>tol&&it<2000){ ch=0; it++; for(int i=0;i<=N;i++) ch=max(ch,hull(Z[i])); for(int j=0;j<=N;j++){ for(int i=0;i<=N;i++) c[i]=Z[i][j]; ch=max(ch,hull(c)); for(int i=0;i<=N;i++) Z[i][j]=c[i]; } } return it; }
double interp(const vector<double>&f,double v){ int a=0,b=N; while(b-a>1){int m=(a+b)/2; if(x[m]<=v)a=m; else b=m;} return f[a]+(f[b]-f[a])*(v-x[a])/(x[b]-x[a]); }
int main(int argc,char**argv){
  int M=atoi(argv[1]), n=atoi(argv[2]); int outer=atoi(argv[3]); N=M*n+1; x.assign(N+1,0.0);
  for(int j=0;j<n;j++) for(int k=0;k<M;k++) x[N-1-j*M-(M-1-k)]=ldexp(0.5+k/(2.0*M),-j); x[N]=1;
  Mat Z(N+1,vector<double>(N+1,0.0));
  auto base=[&](){ double ch=1; int it=0; while(ch>1e-12&&it<3000){ ch=0; it++; for(int i=N-1;i>=1;i--){ auto&f=Z[i]; for(int j=N-M;j>=1;j--){ double w=0.5*f[j+M]+x[j]*x[i]*(1-x[i]); if(w>f[j]){ch=max(ch,w-f[j]); f[j]=w;} } ch=max(ch,hull(f)); } for(int i=0;i<=N;i++) for(int j=0;j<i;j++){ double m=max(Z[i][j],Z[j][i]); Z[i][j]=Z[j][i]=m; } } };
  base(); Mat Z0=Z;
  for(int o=0;o<outer;o++){ double w1=0; 
    for(int i=N-1;i>=1;i--) for(int jp=N;jp>M;jp--){ double q=x[i]*x[jp]; Mat W=Z; for(int k=0;k<=N;k++){ W[k][0]=max(W[k][0],q*(1-x[k])); W[0][k]=max(W[0][k],q*(1-x[k])); } bih(W,1e-8);
      for(int l=1;l<jp;l++){ double vm=2*x[l]-x[jp]; if(vm<0) continue; double rhs=0.5*Z[i][jp]+0.5*interp(W[i],vm); double d=rhs-Z[i][l]; if(d>1e-10){ w1=max(w1,d/x[l]); Z[i][l]=rhs; Z[l][i]=max(Z[l][i],rhs);} } }
    base(); double md=0; int mi=0,mj=0; for(int i=1;i<N;i++) for(int j=1;j<N;j++) if((Z[i][j]-Z0[i][j])/x[j]>md){md=(Z[i][j]-Z0[i][j])/x[j]; mi=i;mj=j;}
    printf("outer %d max raise %.3e; total change/v %.3e at u=%.4f v=%.4f\n",o,w1,md,x[mi],x[mj]); fflush(stdout); if(w1<1e-7) break; }
  FILE*fo=fopen(argv[4],"w"); int lev=n-2; fprintf(fo,"%d %d %d\n",M,n,lev);
  for(int i=1;i<=N;i++){ for(int k=0;k<=M;k++){ int j=N-1-lev*M-(M-1)+k; double v=x[j]; fprintf(fo,"%.10g ",Z[i][j]/v-x[i]*(1-x[i])*log2(1/v)); } fprintf(fo,"\n"); } fclose(fo);
  for(double u:{0.125,0.25,0.375,0.5,0.75}){ int i=1; while(x[i]<u-1e-12)i++; printf("u=%.3f: ",u); for(int k=0;k<M;k+=M/4){ int j=N-1-lev*M-(M-1)+k; printf("S=%.6f (base %.6f)  ",Z[i][j]/x[j]-u*(1-u)*log2(1/x[j]),Z0[i][j]/x[j]-u*(1-u)*log2(1/x[j])); } printf("\n"); }
}
