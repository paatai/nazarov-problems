// Curated by Paata Ivanisvili
// grid version of the recursion R2/R3 (d = 1, multipliers +-1, optionally also antidiagonal directions); the grid problem obeys the same algebra,
// so the inequalities of R2, R3 must hold up to rounding.
#include <cstdio>
#include <vector>
#include <cmath>
#include <algorithm>
#include <cstdlib>
using namespace std; typedef vector<double> F;
int n0,N; double del,Q; int diag;               // coordinates i*del, i=-n0..N-1-n0
inline double X(int i){return (i-n0)*del;}
#define ID(i,j) ((i)*N+(j))
static void env(vector<pair<double,double>>&p){  // concave envelope of (t,v) sorted by t, in place
  int m=p.size(); vector<int> h; for(int i=0;i<m;i++){ if(p[i].second<-1e8) continue;
    while(h.size()>=2){auto&a=p[h[h.size()-2]];auto&b=p[h.back()];
      if((b.second-a.second)*(p[i].first-a.first)<=(p[i].second-a.second)*(b.first-a.first)) h.pop_back(); else break;} h.push_back(i);}
  for(size_t k=0;k+1<h.size();k++){auto a=p[h[k]],b=p[h[k+1]]; for(int i=h[k];i<=h[k+1];i++){double v=a.second+(b.second-a.second)*(p[i].first-a.first)/(b.first-a.first); if(v>p[i].second)p[i].second=v;}}
}
static void hull(F&f){ for(int it=0;it<20000;it++){ double ch=0; vector<pair<double,double>> p;
    auto run=[&](vector<int>&id){p.clear(); for(size_t k=0;k<id.size();k++)p.push_back({(double)k,f[id[k]]}); env(p); for(size_t k=0;k<id.size();k++){ch=max(ch,min(1.0,p[k].second-f[id[k]]));f[id[k]]=max(f[id[k]],p[k].second);} };
    vector<int> id;
    for(int i=0;i<N;i++){id.clear();for(int j=0;j<N;j++)id.push_back(ID(i,j));run(id);}
    for(int j=0;j<N;j++){id.clear();for(int i=0;i<N;i++)id.push_back(ID(i,j));run(id);}
    if(diag) for(int s=0;s<=2*N-2;s++){id.clear();for(int i=max(0,s-N+1);i<=min(N-1,s);i++)id.push_back(ID(i,s-i));run(id);}
    if(ch<1e-13)break;} }
// returns W_k for k=0..n ; thr = threshold for W_j(P+)
static vector<F> rec(int K,int n,double thr){ double h=1.0/K; vector<F> W;
  for(int k=0;k<=n;k++){ double pk=1-k*h; F f(N*N,-1e9);
    for(int i=0;i<N;i++)for(int j=0;j<N;j++){double a=X(i),b=X(j); if(min(a,b)<=1e-12)f[ID(i,j)]=Q*(1-pk)-fabs(b-a)/2; else if(i==j)f[ID(i,j)]=-pk;}
    for(int l=0;l<k;l++){double c=((1-l*h)-pk)*Q; const F&g=W[l];
      for(int i=0;i<N;i++)for(int j=0;j<N;j++){ double best=-1e9;
        auto tr=[&](int di,int dj){ for(int t=-N;t<=N;t++){int i1=i+t*di,j1=j+t*dj,i2=i-t*di,j2=j-t*dj; if(i1<0||j1<0||i2<0||j2<0||i1>=N||j1>=N||i2>=N||j2>=N)continue;
            double gp=g[ID(i1,j1)]; if(gp>=thr-1e-12) best=max(best,0.5*(gp+g[ID(i2,j2)])); } };
        tr(1,0);tr(0,1); if(diag)tr(1,-1);
        if(best>-1e8) f[ID(i,j)]=max(f[ID(i,j)],c+best);} }
    hull(f); W.push_back(f);} return W; }
int main(int c,char**v){ Q=atof(v[1]); del=atof(v[2]); double A=atof(v[3]),L=atof(v[4]); int Kref=atoi(v[5]); diag=atoi(v[6]);
  n0=(int)round(A/del); N=n0+(int)round(L/del)+1; double Er=Q*(Q-1)/Kref;
  F ref=rec(Kref,Kref,-Q/Kref)[Kref]; // W^+_Kref: g in [ref-Er, ref]
  printf("Q=%g grid %d^2 del=%g Kref=%d Eref=%.4f diag=%d\n",Q,N,del,Kref,Er,diag);
  double cz=0; for(int i=n0;i<N;i++) if(ref[ID(i,i)]>1e-9) cz=X(i); printf(" last diagonal grid point with W+_ref>0: %.4f\n",cz);
  for(int K: {1,2,3,4,6,8,12}){ int n=K+(int)ceil(Q-1-1e-12); double E=Q*(Q-1)/K; auto Wm=rec(K,n,0.0); F Wp=rec(K,K,-Q/K)[K]; double pn=1-double(n)/K;
    double lo=1e9,hi=-1e9,lo2=1e9,hi2=-1e9; for(int q=0;q<N*N;q++){double d1=ref[q]-(Wm[n][q]+pn*Q),d2=Wp[q]-ref[q]; lo=min(lo,d1);hi=max(hi,d1);lo2=min(lo2,d2);hi2=max(hi2,d2);}
    double cK=0; for(int i=n0;i<N;i++){ if(Wm[n][ID(i,i)]+pn*Q>1e-9) cK=X(i); else break;}
    printf(" K=%2d n=%2d bound %.4f | ref-(W^h_n+p_nQ) in [%.4f,%.4f] | W^+_K-ref in [%.4f,%.4f] | C_K(grid) %.3f | %s\n",K,n,E,lo,hi,lo2,hi2,cK,
      (lo>=-1e-9 && hi<=E+Er+1e-9 && lo2>=-Er-1e-9 && hi2<=E+1e-9)?"ok":"VIOLATION"); }
}
