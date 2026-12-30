// Curated by Paata Ivanisvili
// Greedy (Leja) process on a finite set of candidate points; input: file with lines  leaf cluster x y ; output: order of the visits (candidate index, level).
#include <cstdio>
#include <cstdlib>
#include <vector>
#include <cmath>
#include <algorithm>
using namespace std;
int main(int argc,char**argv){
  int n=atoi(argv[1]), T=atoi(argv[2]), start=atoi(argv[3]);
  vector<double> x(n),y(n),L(n,0.0); 
  FILE*f=fopen(argv[4],"rb"); fread(x.data(),8,n,f); fread(y.data(),8,n,f); fclose(f);
  FILE*g=fopen(argv[5],"w"); int j=start;
  for(int t=0;t<T;t++){
    fprintf(g,"%d %.10f\n",j,L[j]);
    double a=x[j],b=y[j]; double*px=x.data(),*py=y.data(),*pl=L.data();
    #pragma omp simd
    for(int i=0;i<n;i++){ double u=px[i]-a,v=py[i]-b; pl[i]+=0.5*log(u*u+v*v+1e-300); }
    j=int(max_element(L.begin(),L.end())-L.begin());
  }
  fprintf(g,"%d %.10f\n",j,L[j]); fclose(g);
}
