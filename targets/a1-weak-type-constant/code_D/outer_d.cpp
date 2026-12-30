// Curated by Paata Ivanisvili
// first-order problem for Q->1 (d=1): E least, concave in u and v, E=0 at u=1 or v=1, E>=0; 2E(P)>=E(P+)+E_p(P-), p=u+ v+ ;
// E_p = least separately concave majorant of E with E_p(u,0)>=p(1-u), E_p(0,v)>=p(1-v)
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <vector>
#include <algorithm>
using namespace std; int n,K; vector<double> x; typedef vector<double> V;
#define A(M,i,j) M[(size_t)(i)*(n+1)+(j)]
static double hull(double*v,int inc,int*st){ int m=0; for(int t=0;t<=n;t++){ double vt=v[(size_t)t*inc]; while(m>=2){int b=st[m-1],a=st[m-2]; double va=v[(size_t)a*inc],vb=v[(size_t)b*inc]; if((vb-va)*(x[t]-x[a])<=(vt-va)*(x[b]-x[a])) m--; else break;} st[m++]=t;} double ch=0; for(int r=0;r+1<m;r++){int a=st[r],b=st[r+1]; double va=v[(size_t)a*inc],s=(v[(size_t)b*inc]-va)/(x[b]-x[a]); for(int t=a+1;t<b;t++){double y=va+s*(x[t]-x[a]); double&q=v[(size_t)t*inc]; if(y>q){ch=max(ch,y-q);q=y;}}} return ch; }
int main(int argc,char**argv){ n=atoi(argv[1]); K=atoi(argv[2]); int it=atoi(argv[3]); double gr=atof(argv[4]); x.resize(n+1); for(int i=0;i<=n;i++)x[i]=(double)i/n; (void)gr;
  V E((size_t)(n+1)*(n+1),0.0); vector<V> P(K+1,V((size_t)(n+1)*(n+1),0.0)); auto pk=[&](int k){return (double)k/K;};
  for(int k=0;k<=K;k++)for(int i=0;i<=n;i++)for(int j=0;j<=n;j++) A(P[k],i,j)=pk(k)*(1-x[i])*(1-x[j]);
  for(int s=0;s<it;s++){ double c1=0;
#pragma omp parallel for schedule(dynamic,1)
    for(int k=0;k<=K;k++){ vector<int> st(n+2); V&M=P[k]; for(size_t q=0;q<E.size();q++) if(E[q]>M[q])M[q]=E[q]; for(int i=0;i<=n;i++){A(M,i,0)=max(A(M,i,0),pk(k)*(1-x[i]));A(M,0,i)=max(A(M,0,i),pk(k)*(1-x[i]));} for(int r=0;r<60;r++){ double c=0; for(int i=0;i<=n;i++)c=max(c,hull(&A(M,i,0),1,st.data())); for(int j=0;j<=n;j++)c=max(c,hull(&A(M,0,j),n+1,st.data())); if(c<1e-13)break; } }
    V N=E;
#pragma omp parallel for schedule(dynamic,1)
    for(int i=0;i<=n;i++) for(int jp=0;jp<=n;jp++){ double p=x[i]*x[jp]; double z=p*K; int k=min((int)floor(z),K-1); double w=z-k; double ep=A(E,i,jp); for(int jm=(jp&1);jm<=n;jm+=2){ int j=(jp+jm)/2; double v=0.5*(ep+(1-w)*A(P[k],i,jm)+w*A(P[k+1],i,jm)); if(v>A(N,i,j))A(N,i,j)=v; } }
    for(int i=0;i<=n;i++)for(int j=0;j<=i;j++){ double v=max(A(N,i,j),A(N,j,i)); c1=max(c1,v-A(E,i,j)); A(E,i,j)=A(E,j,i)=v; }
    vector<int> st(n+2); for(int r=0;r<4;r++){for(int i=0;i<=n;i++)hull(&A(E,i,0),1,st.data());for(int j=0;j<=n;j++)hull(&A(E,0,j),n+1,st.data());}
    if(c1<1e-12){printf("converged %d\n",s);break;} if(s==it-1)printf("change %.2e\n",c1); }
  for(double u:{0.25,0.5,0.75}){ int i=(int)round(u*n); printf("u=%.2f  E(u,1/2)=%.6f  2E(u,1/2)-u(1-u)=%.6f ; 4E(u,1/4)-2u(1-u)=%.6f; 8E(u,1/8)-3u(1-u)=%.6f\n",u,A(E,i,n/2),2*A(E,i,n/2)-u*(1-u),4*A(E,i,n/4)-2*u*(1-u),8*A(E,i,n/8)-3*u*(1-u)); printf(" slopes dE/dv at v=k/16:"); for(int k=0;k<16;k++){int j=k*n/16; printf(" %.4f",(A(E,i,j+n/16)-A(E,i,j))*16);} printf("\n"); }
  FILE*fp=fopen("E.bin","wb"); fwrite(&n,4,1,fp); fwrite(E.data(),8,E.size(),fp); fclose(fp);
}
