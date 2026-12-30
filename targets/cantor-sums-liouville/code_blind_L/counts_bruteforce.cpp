// Curated by Paata Ivanisvili
// Method 2: all 2^{(p+q)n} digit words are listed (no removal of duplicates on the way), exact integer coordinates, sort, count different vectors.
#include <cstdio>
#include <vector>
#include <array>
#include <algorithm>
#include <cstdint>
using namespace std; typedef array<int64_t,3> V;
static void run(const char*nm,int p,int q,vector<int64_t> mon,int n,long claim){
  int D=mon.size(),E=p*q*n; vector<V> P(E+1); V v={1,0,0}; P[0]=v;
  for(int m=1;m<=E;m++){int64_t t=v[D-1]; V w={0,0,0}; for(int i=D-1;i>0;i--)w[i]=v[i-1]; for(int i=0;i<D;i++)w[i]-=t*mon[i]; v=w; P[m]=v;}
  vector<V> gen; for(int k=0;k<n;k++){int e=E-p*q*k; auto d=[&](int x,int y){V w; for(int i=0;i<3;i++)w[i]=P[x][i]-P[y][i]; return w;};
    for(int i=0;i<q;i++)gen.push_back(d(e-p*i,e-p*(i+1))); for(int i=0;i<p;i++)gen.push_back(d(e-q*i,e-q*(i+1)));}
  size_t B=gen.size(); vector<V> all; all.reserve((size_t)1<<B); all.push_back({0,0,0});
  for(auto&g:gen){size_t s=all.size(); for(size_t i=0;i<s;i++){V w; for(int j=0;j<3;j++)w[j]=all[i][j]+g[j]; all.push_back(w);}}
  sort(all.begin(),all.end()); long c=unique(all.begin(),all.end())-all.begin();
  printf("%s words 2^%zu, different values N_%d = %ld, claimed %ld : %s\n",nm,B,n,c,claim,c==claim?"equal":"DIFFERENT"); }
int main(){ run("(i)  ",1,2,{1,-3},4,2145); run("(ii) ",1,2,{-1,-1,-2},6,71873); run("(iii)",3,4,{-1,0,-1},3,832499); run("(iv) ",2,5,{-1,-1},2,12249); }
