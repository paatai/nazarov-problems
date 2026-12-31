// Curated by Paata Ivanisvili
// Process on the thick labyrinth prepared by lab_thick_setup.py.  Rule: any unvisited zero with |w_t| >= tau*max is admissible (mode 0: random one, 1: the lowest one);
// if there is none, the next node is the EXACT maximum point over the grid on the boundary (a "second visit", tau=1 for these).
// Reported: site, side (outer/inner boundary of the arc), whether the site had a second node already (on either side).
// usage: lab_thick_run file tau mode seed
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <vector>
#include <random>
using namespace std;
int main(int c,char**v){FILE*f=fopen(v[1],"r");double lt=log(atof(v[2]));int mode=atoi(v[3]);mt19937 R(atoi(v[4]));int G,ns,p;double med;if(fscanf(f,"%d %d %d %lf",&G,&ns,&p,&med)!=4)return 1;
 vector<double>x(G),y(G),L(G,0.),idx(G),sx(ns),sy(ns);vector<int>z(G),un,vis(ns,0);for(int i=0;i<G;i++){if(fscanf(f,"%lf %lf %d %lf",&x[i],&y[i],&z[i],&idx[i])!=4)return 1;if(z[i])un.push_back(i);}for(int i=0;i<ns;i++)if(fscanf(f,"%lf %lf",&sx[i],&sy[i])!=2)return 1;
 long t=0;int sec=0,rep=0,layerbad=0,tipbad=0;double far=0;
 while(sec<ns+4){double mx=-1e300;
  #pragma omp simd reduction(max:mx)
  for(int i=0;i<G;i++)mx=L[i]>mx?L[i]:mx;
  int j=-1,pos=-1;
  if(mode==0){for(int tr=0;tr<200&&un.size();tr++){int k=R()%un.size();if(L[un[k]]>=mx+lt){pos=k;break;}}if(pos<0){int cnt=0;for(size_t k=0;k<un.size();k++)if(L[un[k]]>=mx+lt&&R()%(++cnt)==0)pos=k;}}
  else{double bst=1e300;for(size_t k=0;k<un.size();k++)if(L[un[k]]>=mx+lt&&L[un[k]]<bst){bst=L[un[k]];pos=k;}}
  if(pos>=0){j=un[pos];un[pos]=un.back();un.pop_back();}
  else{int im=0;for(int i=0;i<G;i++)if(L[i]==mx){im=i;break;}
   double d=1e300;int k0=0;for(int k=0;k<ns;k++){double q=hypot(x[im]-sx[k],y[im]-sy[k])/hypot(sx[k],sy[k]);if(q<d){d=q;k0=k;}}
   double mi=99;for(int i:un)mi=min(mi,idx[i]);int lay=min(sec/p,ns/p-1);
   printf("second visit %2d at t=%ld: layer %d (expected %d) site %d, %s side, distance %.4f|c|, second nodes at this site before: %d, unvisited zeros %zu, lowest index %.2f\n",sec,t,k0/p,lay,k0%p,hypot(x[im],y[im])>hypot(sx[k0],sy[k0])?"outer":"inner",d,vis[k0],un.size(),mi);
   if(sec<ns){if(vis[k0])rep++;if(k0/p!=lay)layerbad++;if(mi<lay+.75)tipbad++;far=max(far,d);}vis[k0]++;j=im;sec++;}
  double X=x[j],Y=y[j];t++;
  #pragma omp simd
  for(int i=0;i<G;i++){double a=x[i]-X,e=y[i]-Y;L[i]+=.5*log(a*a+e*e+1e-300);}}
 int one=0;for(int k=0;k<ns;k++)one+=vis[k]>=1;
 printf("SUMMARY first %d second visits: repeated sites %d, wrong layer %d, unvisited zeros with index < lambda+3/4 present %d, largest distance from a site %.4f|c|; sites visited %d of %d\n",ns,rep,layerbad,tipbad,far,one,ns);}
