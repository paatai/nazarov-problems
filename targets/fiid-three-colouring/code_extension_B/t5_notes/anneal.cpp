// Curated by Paata Ivanisvili
// Simulated annealing (heat bath, random sequential sweeps) for k-colourings of a random d-regular multigraph.
#include <cstdio>
#include <cstdlib>
#include <vector>
#include <random>
#include <algorithm>
#include <cmath>
using namespace std;
int main(int argc,char**argv){
  int d=atoi(argv[1]),k=atoi(argv[2]),n=atoi(argv[3]),T=atoi(argv[4]); double bmax=atof(argv[5]); mt19937_64 R(atoi(argv[6]));
  vector<int> h((size_t)n*d); for(size_t i=0;i<h.size();i++) h[i]=i/d; shuffle(h.begin(),h.end(),R);
  vector<int> A((size_t)n*d,-1), pos(n,0); long loops=0;
  for(size_t i=0;i+1<h.size();i+=2){int u=h[i],v=h[i+1]; if(u==v){loops++;continue;} A[(size_t)u*d+pos[u]++]=v; A[(size_t)v*d+pos[v]++]=u;}
  vector<int> c(n); for(auto&x:c) x=R()%k; uniform_real_distribution<double> U(0,1);
  vector<double> ex(d+1);
  auto energy=[&](){ long m=0; for(int v=0;v<n;v++) for(int j=0;j<pos[v];j++) if(c[v]==c[A[(size_t)v*d+j]]) m++; return m/2.0/n; };
  printf("d=%d k=%d n=%d T=%d bmax=%.1f: start %.5f",d,k,n,T,bmax,energy());
  for(int t=1;t<=T;t++){ double b=bmax*t/T; for(int i=0;i<=d;i++) ex[i]=exp(-b*i);
    for(int s=0;s<n;s++){ int v=R()%n; int cnt[8]={0}; for(int j=0;j<pos[v];j++) cnt[c[A[(size_t)v*d+j]]]++;
      double w=0; for(int x=0;x<k;x++) w+=ex[cnt[x]]; double r=U(R)*w; int x=0; while(x<k-1&&(r-=ex[cnt[x]])>=0) x++; c[v]=x; } }
  for(int t=0;t<20;t++) for(int s=0;s<n;s++){ int v=R()%n; int cnt[8]={0}; for(int j=0;j<pos[v];j++) cnt[c[A[(size_t)v*d+j]]]++;
      int best=0; for(int x=1;x<k;x++) if(cnt[x]<cnt[best]) best=x; if(cnt[best]<cnt[c[v]]) c[v]=best; }
  printf("  end %.6f monochromatic edges per vertex\n",energy());
}
