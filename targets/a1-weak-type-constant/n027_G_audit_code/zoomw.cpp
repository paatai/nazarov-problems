// Curated by Paata Ivanisvili
// g on a nonuniform grid refined at a = b = C0; lower type (linear interpolation of concave functions, lower interpolation in the level); D(c) = g(c,c) near C
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <vector>
#include <algorithm>
using namespace std; int n,K; double Q; typedef vector<double> V; V x,pl;
#define A(M,i,j) M[(size_t)(i)*(n)+(j)]
static double hull(double*v,int inc,int*st){ int m=0; for(int t=0;t<n;t++){ double vt=v[(size_t)t*inc]; while(m>=2){int b=st[m-1],a=st[m-2]; double va=v[(size_t)a*inc],vb=v[(size_t)b*inc]; if((vb-va)*(x[t]-x[a])<=(vt-va)*(x[b]-x[a])) m--; else break;} st[m++]=t;} double ch=0; for(int r=0;r+1<m;r++){int a=st[r],b=st[r+1]; double va=v[(size_t)a*inc],s=(v[(size_t)b*inc]-va)/(x[b]-x[a]); for(int t=a+1;t<b;t++){double y=va+s*(x[t]-x[a]); double&q=v[(size_t)t*inc]; if(y>q){ch=max(ch,y-q);q=y;}}} return ch; }
int main(int argc,char**argv){ Q=atof(argv[1]); double C0=atof(argv[2]); double du=atof(argv[3]),ratio=atof(argv[4]),rmin=atof(argv[5]); int it=atoi(argv[6]); double B=atof(argv[7]); double w0=argc>9?atof(argv[9]):0.5;
  for(double t=0;t<=B+1e-9;t+=du)x.push_back(t); for(double r=rmin;r<du/(ratio-1);r*=ratio){x.push_back(C0-r);if(C0+r<B)x.push_back(C0+r);} x.push_back(C0); sort(x.begin(),x.end()); V z; for(double t:x) if(z.empty()||t-z.back()>rmin*0.3) z.push_back(t); x=z; n=x.size();
  pl.push_back(0); double pm=rmin*rmin*0.05; double lr=1.12; for(double p=pm;p<0.12;p*=lr)pl.push_back(p); double p0=pl.back(); int kk=80; for(int k=1;k<=kk;k++)pl.push_back(p0+(1-p0)*k/kk); K=pl.size()-1; fprintf(stderr,"n %d levels %d\n",n,K+1);
  size_t N2=(size_t)n*n; V g(N2); vector<V> X(K+1,V(N2));
  auto base=[&](double a,double b){ if(a>b)swap(a,b); if(a<=0) return Q-b/2; return b<=2*Q? Q*(1-a/(2*Q))*(1-b/(2*Q)):(1-a/b)*(Q-b/2); };
  for(int i=0;i<n;i++)for(int j=0;j<n;j++){ A(g,i,j)=base(x[i],x[j]); for(int k=0;k<=K;k++) A(X[k],i,j)=(i==0||j==0)?Q-fabs(x[i]-x[j])/2:(i==j?max(pl[k]*(Q-1),base(x[i],x[j])):-1e9);}  
  for(int s=0;s<it;s++){ double c1=0;
#pragma omp parallel for schedule(dynamic,1)
    for(int k=0;k<=K;k++){ vector<int> st(n+2); V&M=X[k]; for(size_t q=0;q<N2;q++) if(g[q]>M[q])M[q]=g[q]; for(int r=0;r<60;r++){ double c=0; for(int i=0;i<n;i++)c=max(c,hull(&A(M,i,0),1,st.data())); for(int j=0;j<n;j++)c=max(c,hull(&A(M,0,j),n,st.data())); if(c<1e-15)break; } }
    V N=g;
#pragma omp parallel for schedule(dynamic,1)
    for(int i=1;i<n;i++){ V row(n); for(int jp=0;jp<n;jp++){ double gp=A(g,i,jp); if(gp<=0) continue; double q=gp/Q; int k=upper_bound(pl.begin(),pl.end(),q)-pl.begin()-1; if(k>=K)k=K-1; double w=(q-pl[k])/(pl[k+1]-pl[k]); 
        for(int j=0;j<n;j++){ double a=A(X[k],i,j),b=A(X[k+1],i,j),r=a; if(k>=1) r=max(r,a+(q-pl[k])*(a-A(X[k-1],i,j))/(pl[k]-pl[k-1])); if(k+2<=K) r=max(r,b-(pl[k+1]-q)*(A(X[k+2],i,j)-b)/(pl[k+2]-pl[k+1])); row[j]=min(r,(1-w)*a+w*b); }
        int m=0; for(int j=0;j<n;j++){ double bm=(x[j]-w0*x[jp])/(1-w0); if(bm<0)continue; if(bm>x[n-1])break; while(m<n-2&&x[m+1]<bm)m++; double f=(bm-x[m])/(x[m+1]-x[m]); double v=w0*gp+(1-w0)*(row[m]+f*(row[m+1]-row[m])); if(v>A(N,i,j))A(N,i,j)=v; } } }
    for(int i=0;i<n;i++)for(int j=0;j<=i;j++){ double v=max(A(N,i,j),A(N,j,i)); double d=v-A(g,i,j); if(d>c1)c1=d; A(g,i,j)=A(g,j,i)=v; }
    vector<int> st(n+2); for(int r=0;r<6;r++){for(int i=0;i<n;i++)hull(&A(g,i,0),1,st.data());for(int j=0;j<n;j++)hull(&A(g,0,j),n,st.data());}
    if(c1<1e-14){fprintf(stderr,"converged %d\n",s);break;} if(s==it-1)fprintf(stderr,"change %.2e\n",c1); }
  if(argc>8){FILE*fo=fopen(argv[8],"wb"); int nn=n; fwrite(&nn,4,1,fo); fwrite(x.data(),8,n,fo); fwrite(g.data(),8,N2,fo); fclose(fo);} double C=0; for(int i=1;i<n;i++) if(A(g,i,i)>1e-13) C=x[i];
  { V gap(N2,1e9); for(int i=1;i<n;i++){ V row(n); for(int jp=0;jp<n;jp++){ double gp=A(g,i,jp); if(gp<=0) continue; double q=gp/Q; int k=upper_bound(pl.begin(),pl.end(),q)-pl.begin()-1; if(k>=K)k=K-1; double w=(q-pl[k])/(pl[k+1]-pl[k]);
        for(int j=0;j<n;j++){ double a=A(X[k],i,j),b=A(X[k+1],i,j),r=a; if(k>=1) r=max(r,a+(q-pl[k])*(a-A(X[k-1],i,j))/(pl[k]-pl[k-1])); if(k+2<=K) r=max(r,b-(pl[k+1]-q)*(A(X[k+2],i,j)-b)/(pl[k+2]-pl[k+1])); row[j]=min(r,(1-w)*a+w*b); }
        int m=0; for(int j=0;j<n;j++){ if(x[j]-x[jp]<0.03*C) continue; double bm=(x[j]-w0*x[jp])/(1-w0); if(bm>x[n-1])break; while(m<n-2&&x[m+1]<bm)m++; double f=(bm-x[m])/(x[m+1]-x[m]); double v=w0*gp+(1-w0)*(row[m]+f*(row[m+1]-row[m])); gap[(size_t)i*n+j]=min(gap[(size_t)i*n+j],A(g,i,j)-v); } } }
    int iC=0; for(int i=0;i<n;i++) if(x[i]<=C) iC=i;
    for(int j=iC+1;j<n;j++){ int l=iC; double sl=-A(g,iC,j)/(x[j]-x[iC]); while(l>0&&fabs(A(g,l-1,j)+sl*(x[j]-x[l-1]))<2e-6) l--; double gb=1e9; int gi=0; for(int i=1;i<=iC;i++) if(gap[(size_t)i*n+j]<1e-9){gi=i;} printf("b/C %.4f  A_g(b)/C %.4f  largest a/C with S=g at this b: %.4f  min gap in zone a: ",x[j]/C,x[l]/C,x[gi]/C); for(int i=l;i<=iC;i++) gb=min(gb,gap[(size_t)i*n+j]); printf("%.2e\n",gb);} } printf("Q %.3f last positive %.6f\n",Q,C); for(int i=1;i<n;i++) if(x[i]>0.7*C&&x[i]<=C*1.0001) printf("%.6f %.6e\n",x[i],A(g,i,i)); }
