// Curated by Paata Ivanisvili
// Independent program (S): lower bounds for h_full on the grid 0, 2^-q(1/2+i/2M), 1. Start from 0; every operation is admissible, result rounded down (factor 1-2^-50 per operation).
// Operations: chords in rows and columns; symmetry; doubling jump; general jump with the light child making ONE horizontal chord from (0,v-) (dead, value p(1-v-)) to (u',v-), and also ONE vertical chord from (u,0) (value p(1-u)) to (u,v').
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <vector>
#include <algorithm>
using namespace std; typedef double D; static const D DN=1-0x1p-50; int M,No,n; vector<D> x; vector<D> h;
#define H(i,j) h[(size_t)(i)*n+(j)]
static D chords(int i){ // concave hull of row i
  static vector<int> s; s.resize(n); D*r=&H(i,0); int m=0; for(int j=0;j<n;j++){ while(m>=2&&(r[s[m-1]]-r[s[m-2]])*(x[j]-x[s[m-1]])<=(r[j]-r[s[m-1]])*(x[s[m-1]]-x[s[m-2]]))m--; s[m++]=j; } D ch=0; for(int q=0;q+1<m;q++)for(int a=s[q],b=s[q+1],j=a+1;j<b;j++){ D w=(x[j]-x[a])/(x[b]-x[a]),v=((1-w)*r[a]+w*r[b])*DN; if(v>r[j]){ch=max(ch,v-r[j]);r[j]=v;} } return ch; }
int main(int c,char**a){ M=atoi(a[1]);No=atoi(a[2]); int og=atoi(a[4]); x.push_back(0); for(int q=No-1;q>=0;q--)for(int i=0;i<M;i++)x.push_back(ldexp((D)(M+i)/(2*M),-q)); x.push_back(1); n=x.size(); h.assign((size_t)n*n,0.); vector<D> old;
  // index of a grid point (exact dyadic numbers)
  auto idx=[&](D v){ int k=int(lower_bound(x.begin(),x.end(),v)-x.begin()); return (k<n&&x[k]==v)?k:-1; };
  for(int it=0;it<3000;it++){ D ch=0;
    for(int i=1;i<n-1;i++){ D u=x[i],A=u*(1-u); for(int j=n-1-M;j>=1;j--){ D v=(.5*H(i,j+M)+A*x[j])*DN; if(v>H(i,j)){ch=max(ch,v-H(i,j));H(i,j)=v;} } ch=max(ch,chords(i)); }
    for(int i=1;i<n;i++)for(int j=1;j<i;j++){ D m=max(H(i,j),H(j,i)); H(i,j)=H(j,i)=m; }
    if(it%3==2||ch<1e-9){ old=h; D cg=0; for(int jp=n-1;jp>n-1-og*M;jp--)for(int j=jp-1;j>=1;j--){ D vm=2*x[j]-x[jp]; if(vm<=0)break; int r=idx(vm); if(r<0)continue; D vp=x[jp]; const D*R=&old[(size_t)r*n]; int kb=n-1; // R[i]=h(x_i,v-)
        for(int i=n-2;i>=1&&x[i]>1./(1<<(og+1));i--){ D u=x[i],p=u*vp,L=p*(1-vm); D best=R[i]; // tangent from (0,L): maximize (R[k]-L)/x[k] over k>=i ; monotone pointer from the left is replaced by a local search
          static int kk; if(i==n-2)kk=n-2; { int k=max(kk,i); auto f=[&](int k){return (R[k]-L)/x[k];}; while(k>i&&f(k-1)>=f(k))k--; while(k<n-2&&f(k+1)>f(k))k++; kk=k; D w=u/x[k]; best=max(best,(1-w)*L+w*R[k]); }
          D v=.5*(old[(size_t)i*n+jp]+best)*DN; if(v>H(i,j)){cg=max(cg,v-H(i,j));H(i,j)=v;} } }
      for(int i=1;i<n;i++)for(int j=1;j<i;j++){ D m=max(H(i,j),H(j,i)); H(i,j)=H(j,i)=m; } if(it%30==2)printf("it %d ch %.2e cg %.2e\n",it,ch,cg),fflush(stdout); if(ch<1e-11&&cg<1e-11)break; } }
  FILE*f=fopen(a[3],"wb"); fwrite(&n,4,1,f); fwrite(&M,4,1,f); fwrite(x.data(),8,n,f); fwrite(h.data(),8,(size_t)n*n,f); fclose(f); printf("h(1/2,1/2)=%.12f h(.75,.75)=%.12f\n",H(idx(.5),idx(.5)),H(idx(.75),idx(.75))); }
