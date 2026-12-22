// Curated by Paata Ivanisvili
// Evidence only: exact number N_n of maximal self-avoiding paths with n sites from 0 in Z^3, i.i.d. weights 0/1 with P(1)=p.
//   g++ -O2 -o small_n3 small_n3.cpp ; ./small_n3 p nmax environments
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <random>
#include <vector>
#include <algorithm>
using namespace std; static const int S=27; static int w[S*S*S]; static char on[S*S*S]; static int n,best; static long cnt; static const int st[6]={1,-1,S,-S,S*S,-S*S};
static void go(int x,int k,int W){ if(W+(n-k)<best)return; if(k==n){if(W>best){best=W;cnt=1;}else if(W==best)cnt++;return;} for(int s:st){int y=x+s;if(!on[y]){on[y]=1;go(y,k+1,W+w[y]);on[y]=0;}} }
int main(int c,char**v){ double p=atof(v[1]);int N=atoi(v[2]),E=atoi(v[3]);mt19937_64 G(7);uniform_real_distribution<double>U(0,1); puts("Curated by Paata Ivanisvili"); printf("Z^3, P(w=1)=%.2f, %d environments\n",p,E); vector<vector<double>> L(N+1); int o=(S*S*S)/2; for(int e=0;e<E;e++){ for(int&a:w)a=U(G)<p; for(n=4;n<=N;n++){best=-1;cnt=0;on[o]=1;go(o,1,w[o]);on[o]=0;L[n].push_back(log2((double)cnt));} }
  for(int k=4;k<=N;k++){auto&a=L[k];sort(a.begin(),a.end());double m=0;for(double z:a)m+=z;printf(" n=%2d: mean of log2 N_n %.2f, smallest %.2f, 5%% quantile %.2f\n",k,m/a.size(),a[0],a[a.size()/20]);} }
