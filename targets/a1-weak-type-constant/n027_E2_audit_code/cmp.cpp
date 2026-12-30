// Curated by Paata Ivanisvili
// Upper function of constructor E minus the anchor values G_i of constructor F. sample_nomain.cpp = sample.cpp with its main() renamed.
#include "sample_nomain.cpp"
int main(int c,char**v){ load(v[1],atof(v[2]),atoi(v[3])); basic(); Bq=B;Qq=Q;epq=eps; for(int i=0;i<=n;i++)xs[i]=x[i]; for(int k=0;k<L;k++){pk[k]=p[k]; for(int i=0;i<=n;i++)for(int j=0;j<=n;j++)PH[k][i][j]=P(k,i,j); for(int j=0;j<n;j++)CC[k][j]=Y[k][j]-P(k,j,j+1);}
 ifstream f(v[4]); double t,b,G; T lo=9,hi=-9; int m=0,neg=0; while(f>>t>>b>>G){ T up=Ph(0,t,b)+(T)del*Qq,d=up-G; m++; if(d<0)neg++; lo=min(lo,d); hi=max(hi,d);} printf("%s: %d anchors, upper function minus G_i: min %.3Le max %.3Le, negative %d\n",v[1],m,lo,hi,neg); }
