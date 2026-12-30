// Curated by Paata Ivanisvili
// d = 1. Grid computation of g_0, g_1, ... and of g (nmax < 0). Usage: gn2 Q L N M nmax maxiter; writes g.bin (and g<n>.bin)
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <vector>
#include <algorithm>
using namespace std;
typedef vector<double> V;
int OUT=60; int N,M; double Q,L,h,kap;
inline double& A(V&f,int i,int j){return f[(size_t)i*(N+1)+j];}
static vector<int> st; static vector<double> qg; // relative q-nodes: 0 and a geometric sequence up to 1
inline int loc(double t,double&w){ int m; if(t<=qg[1])m=0; else {m=1+(int)(log(t/qg[1])/log(qg[2]/qg[1])); if(m>=M)m=M-1; while(m>1&&qg[m]>t)m--; while(m<M-1&&qg[m+1]<t)m++;} w=(t-qg[m])/(qg[m+1]-qg[m]); return m;}
double hullrow(V&f,int j){ // concave hull of row j (i = a coordinate), write back symmetrically
  st.clear(); double ch=0;
  for(int i=0;i<=N;i++){ double y=A(f,j,i);
    while(st.size()>=2){int p=st[st.size()-2],q=st.back(); double yp=A(f,j,p),yq=A(f,j,q);
      if((yq-yp)*(i-p) <= (y-yp)*(q-p)) st.pop_back(); else break;}
    st.push_back(i);}
  for(size_t s=0;s+1<st.size();s++){int p=st[s],q=st[s+1]; double yp=A(f,j,p),yq=A(f,j,q);
    for(int i=p+1;i<q;i++){double v=yp+(yq-yp)*(i-p)/(q-p); double o=A(f,j,i); if(v>o){ch=max(ch,v-o);A(f,j,i)=v;A(f,i,j)=v;}}}
  return ch;}
void hull(V&f,double tol){ for(int it=0;it<200;it++){double c=0; for(int j=N;j>=0;j--)c=max(c,hullrow(f,j)); if(c<tol)break;} }
int main(int c,char**v){ Q=atof(v[1]);L=atof(v[2]);N=atoi(v[3]);M=atoi(v[4]);int nmax=atoi(v[5]); if(c>6)OUT=atoi(v[6]);h=L/N;kap=1-1/Q;
  qg.assign(M+1,0); for(int m=1;m<=M;m++)qg[m]=pow(1e-5,double(M-m)/(M-1));
  auto base=[&](double q){V f((size_t)(N+1)*(N+1)); for(int i=0;i<=N;i++)for(int j=i;j<=N;j++){double a=i*h,b=j*h; double z= j==0?Q:(1-a/b)*(Q-b/2)+(a/b)*q; if(i==0)z=Q-b/2; A(f,i,j)=A(f,j,i)=z;} return f;};
  V g=base(0); hull(g,1e-10);
  auto at=[&](V&f,double a,double b){double x=a/h,y=b/h;int i=min(N-1,(int)x),j=min(N-1,(int)y);double u=x-i,w=y-j;return (1-u)*(1-w)*A(f,i,j)+u*(1-w)*A(f,i+1,j)+(1-u)*w*A(f,i,j+1)+u*w*A(f,i+1,j+1);};
  auto report=[&](int n,V&f,double Cp){ double b=Cp; while(b<L&&at(f,Cp,b)>0)b+=h/8; double lo=b-h/8,hi=b; for(int q=0;q<40;q++){double m=(lo+hi)/2; if(at(f,Cp,m)>0)lo=m;else hi=m;} double C=lo,s=C-Cp; double del=max(1.5*h,0.05*s); double k=(at(f,Cp,C-del)-at(f,Cp,C+del))/(2*del)/s; printf("n=%d C_n=%.5f s_n=%.5f k_n=%.5f D(C_{n-1})=%.6f D/(k s^2)=%.4f\n",n,C,s,k,at(f,Cp,Cp),at(f,Cp,Cp)/(k*s*s)); fflush(stdout); return C;};
  double Cp=0; Cp=report(0,g,Cp); vector<V> G; G.push_back(g);
  bool full=(nmax<0); int nn=full?-nmax:nmax;
  for(int n=1;n<=nn;n++){ V prev=g; V f=g;
    for(int outer=0;outer<OUT;outer++){ if(full)prev=f; // full: iterate directly to g
      vector<V> X(M+1); for(int m=0;m<=M;m++){double q=m?kap*Q*qg[m]:0; X[m]=f; V b=base(q); if(m>0){for(int j=1;j<=N;j++){A(X[m],j,j)=max(A(X[m],j,j),q);} for(int i=0;i<=N;i++){A(X[m],i,N)=max(A(X[m],i,N),A(b,i,N));A(X[m],N,i)=A(X[m],i,N);} hull(X[m],1e-8);} }
      double ch=0; V fn=f;
      for(int i=1;i<N;i++)for(int j=1;j<N;j++){ double best=A(f,i,j); // move along second index
        for(int k=1;k<=j&&j+k<=N;k++){double y=A(prev,i,j-k); if(y<=0)continue; double w; int m=loc(y/Q,w); double x=(1-w)*A(X[m],i,j+k)+w*A(X[m+1],i,j+k); best=max(best,.5*y+.5*x);}
        for(int k=1;k<=N-j&&j-k>=0;k++){double y=A(prev,i,j+k); if(y<=0)break; double w; int m=loc(y/Q,w); double x=(1-w)*A(X[m],i,j-k)+w*A(X[m+1],i,j-k); best=max(best,.5*y+.5*x);}
        if(best>A(fn,i,j)+1e-13){A(fn,i,j)=best;} }
      for(int i=0;i<=N;i++)for(int j=0;j<i;j++){double m=max(A(fn,i,j),A(fn,j,i));A(fn,i,j)=A(fn,j,i)=m;}
      hull(fn,1e-9); for(size_t s=0;s<fn.size();s++)ch=max(ch,fn[s]-f[s]); f=fn; if(ch<2e-7)break; }
    g=f; Cp=report(n,g,Cp); if(full&&n>=1)break; char nm[40]; sprintf(nm,"g%d.bin",n); FILE*o2=fopen(nm,"wb"); fwrite(g.data(),8,g.size(),o2); fclose(o2);}
  FILE*o=fopen("g.bin","wb"); fwrite(g.data(),8,g.size(),o); fclose(o);
}
