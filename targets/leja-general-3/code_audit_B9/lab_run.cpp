// Curated by Paata Ivanisvili
// Rule of constructor_B9, Section 5, on the skeleton prepared by lab_setup.py.  usage: lab_run file tau mode seed   (mode 0 random, 1 lowest admissible, 2 outermost admissible)
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <vector>
#include <random>
using namespace std;
int main(int c,char**v){FILE*f=fopen(v[1],"r");double lt=log(atof(v[2]));int mode=atoi(v[3]);mt19937 R(atoi(v[4]));int G,ns,p;double med;if(fscanf(f,"%d %d %d %lf",&G,&ns,&p,&med)!=4)return 1;
 vector<double>x(G),y(G),L(G,0.),idx(G);vector<int>z(G),cp(ns),un;for(int i=0;i<G;i++){if(fscanf(f,"%lf %lf %d %lf",&x[i],&y[i],&z[i],&idx[i])!=4)return 1;if(z[i])un.push_back(i);}for(int&i:cp)if(fscanf(f,"%d",&i)!=1)return 1;
 vector<char>vis(ns,0);vector<int>nodes;int sec=0,N=un.size(),i0=-1;double b=1e9;for(int i:un){double r=hypot(x[i],y[i]);if(r<b){b=r;i0=i;}}double maxun=0,worst=0;int bad=0;
 while(sec<ns){double mx=-1e300;
  #pragma omp parallel for reduction(max:mx)
  for(int i=0;i<G;i++)if(L[i]>mx)mx=L[i];
  int im=-1;for(int i=0;i<G;i++)if(L[i]==mx){im=i;break;}
  int j=-1,pos=-1;if(mode==0){int cnt=0;for(int tries=0;tries<200&&un.size();tries++){int k=R()%un.size();if(L[un[k]]>=mx+lt){pos=k;break;}}if(pos<0)for(size_t k=0;k<un.size();k++)if(L[un[k]]>=mx+lt&&R()%(++cnt)==0)pos=k;}
  else{double bst=1e300;for(size_t k=0;k<un.size();k++){int i=un[k];if(L[i]>=mx+lt){double s=mode==1?L[i]:-idx[i]-1e-6*hypot(x[i],y[i]);if(s<bst){bst=s;pos=k;}}}}
  if(pos>=0){j=un[pos];un[pos]=un.back();un.pop_back();}
  else{double d=1e300;int k0=-1;for(int k=0;k<ns;k++){double r=hypot(x[im]-x[cp[k]],y[im]-y[cp[k]]);if(r<d){d=r;k0=k;}}
   double mi=1e9;for(int i:un)mi=min(mi,idx[i]);double loss=mx-L[cp[k0]];int lay=sec/p;bool ok=(k0/p==lay)&&!vis[k0]&&loss<=2.;if(!ok)bad++;worst=max(worst,loss);
   printf("second %2d t=%zu layer(expected %d) site layer %d no %d dist/|c| %.3f loss at c' %.2f level y_t %.2f unvisited %zu lowest index of unvisited %.2f %s\n",sec,nodes.size(),lay,k0/p,k0%p,d/hypot(x[cp[k0]],y[cp[k0]]),loss,-mx-(-med)*0,un.size(),un.size()?mi:99.,ok?"ok":"VIOLATION");
   if(!ok&&getenv("DBG")){printf("  max point z_0=(%.5f,%.5f) |z_0|=%.5f idx %.3f grid %d\n",x[im],y[im],hypot(x[im],y[im]),idx[im],im);for(int i:un)printf("  unvisited (%.5f,%.5f) idx %.3f grid %d log|w_t|-max %.2f\n",x[i],y[i],idx[i],i,L[i]-mx);for(int d=-14;d<=14;d++)if(im+d>=0&&im+d<G)printf("   grid %d z=(%.5f,%.5f) zero %d L-max %.2f\n",im+d,x[im+d],y[im+d],z[im+d],L[im+d]-mx);}if(vis[k0]){printf("site already visited - stop\n");return 0;}vis[k0]=1;j=cp[k0];sec++;
   if(sec==ns){double s=0;for(int i:nodes)if(i!=i0)s+=.5*log((x[i]-x[i0])*(x[i]-x[i0])+(y[i]-y[i0])*(y[i]-y[i0]));printf("END n=%zu log n=%.2f  log(||w_n||/|w_n'(x_k)|) at the zero next to 0 = %.2f, unvisited %zu, violations %d, largest loss at c' %.2f\n",nodes.size(),log(nodes.size()*1.),mx-s,un.size(),bad,worst);return 0;}}
  double X=x[j],Y=y[j];nodes.push_back(j);
  #pragma omp parallel for simd
  for(int i=0;i<G;i++){double a=x[i]-X,e=y[i]-Y;L[i]+=.5*log(a*a+e*e+1e-300);}
 }}
