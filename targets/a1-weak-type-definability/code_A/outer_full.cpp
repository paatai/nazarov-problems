// Curated by Paata Ivanisvili
// Full first-order outer problem: least symmetric h>=0 on [0,1]^2, concave in u and v, h(u,v)>=h(u,v+)/2+h_p(u,v-)/2, v=(v+ + v-)/2, v->=0, p=u v+,
// h_p = least biconcave function >= h with h_p(u,0)>=p(1-u), h_p(0,v)>=p(1-v).  Grid of E's outer.cpp (0, 2^-n(1/2+i/2M), 1). Lower values: v- interpolated linearly (concavity), p interpolated on a grid of NP levels.
// ./outer_full M No NP out_doubling.bin out_full.bin
#include <bits/stdc++.h>
#include <omp.h>
using namespace std; typedef double D; int M,No,n,NP; vector<D> x;
static D hullrow(D*r,long s,vector<D>&t,vector<int>&st){ int m=0; for(int j=0;j<n;j++){ t[j]=r[j*s]; while(m>=2){int a=st[m-2],b=st[m-1]; if((t[b]-t[a])*(x[j]-x[a])<=(t[j]-t[a])*(x[b]-x[a]))m--; else break;} st[m++]=j; } D ch=0; for(int q=0;q+1<m;q++){int a=st[q],b=st[q+1]; if(b==a+1)continue; D sl=(t[b]-t[a])/(x[b]-x[a]); for(int j=a+1;j<b;j++){D v=t[a]+sl*(x[j]-x[a]); if(v>t[j]){ch=max(ch,v-t[j]);r[j*s]=v;}}} return ch; }
static D symm(vector<D>&h){ D ch=0; const int B=64; for(int I=0;I<n;I+=B)for(int J=0;J<=I;J+=B)for(int i=I;i<min(n,I+B);i++)for(int j=J;j<min(i,J+B);j++){D a=h[(size_t)i*n+j],b=h[(size_t)j*n+i],v=max(a,b); h[(size_t)i*n+j]=h[(size_t)j*n+i]=v;} return ch; }
static void biconc(vector<D>&h,D tol){ vector<D> t(n); vector<int> st(n); for(int it=0;it<20000;it++){ D ch=0; for(int i=0;i<n;i++)ch=max(ch,hullrow(&h[(size_t)i*n],1,t,st)); symm(h); if(ch<tol)break; } }
static void doubling(vector<D>&h){ for(int it=0;it<20000;it++){ vector<D> dch(omp_get_max_threads(),0.); 
#pragma omp parallel
 { vector<D> t(n); vector<int> st(n); D ch=0;
#pragma omp for schedule(dynamic,8)
   for(int i=1;i<n-1;i++){ D*r=&h[(size_t)i*n]; D u=x[i]; for(int j=n-2;j>=1;j--){int k=j+M; if(k<=n-1){D v=.5*r[k]+u*x[j]*(1-u); if(v>r[j]){ch=max(ch,v-r[j]);r[j]=v;}}} ch=max(ch,hullrow(r,1,t,st)); } dch[omp_get_thread_num()]=ch; } symm(h); if(*max_element(dch.begin(),dch.end())<1e-14)break; } }
static void wr(const char*fn,const vector<D>&h){ FILE*f=fopen(fn,"wb"); fwrite(&n,4,1,f); fwrite(&M,4,1,f); fwrite(x.data(),8,n,f); fwrite(h.data(),8,h.size(),f); fclose(f); }
int main(int ac,char**av){ M=atoi(av[1]);No=atoi(av[2]);int Mp=atoi(av[3]),Np=ac>6?atoi(av[6]):2*No-3; NP=Mp*Np; vector<D> pl={0}; for(int q=Np-1;q>=0;q--)for(int i=0;i<Mp;i++)pl.push_back(ldexp(0.5+0.5*i/Mp,-q)); pl.push_back(1); NP=pl.size()-1; x={0}; for(int q=No-1;q>=0;q--)for(int i=0;i<M;i++)x.push_back(ldexp(0.5+0.5*i/M,-q)); x.push_back(1); n=x.size(); vector<D> h((size_t)n*n,0.); D t0=omp_get_wtime(); doubling(h); wr(av[4],h); vector<D> hd=h; printf("n=%d doubling done %.1f s\n",n,omp_get_wtime()-t0); fflush(stdout);
 vector<vector<D>> X(NP+1,h); 
 for(int out=0;out<60;out++){
#pragma omp parallel for schedule(dynamic,1)
   for(int k=1;k<=NP;k++){ D p=pl[k]; auto&Y=X[k]; for(size_t q=0;q<h.size();q++)Y[q]=max(Y[q],h[q]); for(int i=0;i<n;i++){Y[(size_t)i*n]=max(Y[(size_t)i*n],p*(1-x[i])); Y[i]=max(Y[i],p*(1-x[i]));} biconc(Y,1e-12); }
   X[0]=h; D mx=0; int wi=0,wj=0,wp=0; vector<D> h2=h;
#pragma omp parallel for schedule(dynamic,4)
   for(int i=1;i<n-1;i++){ D u=x[i]; for(int jp=2;jp<n;jp++){ D p=u*x[jp]; int k=int(upper_bound(pl.begin(),pl.end(),p)-pl.begin())-1; k=min(NP-1,k); D w=(p-pl[k])/(pl[k+1]-pl[k]); if(k==0)w=0; const D*A=&X[k][(size_t)i*n],*B=&X[k+1][(size_t)i*n]; int m=jp; for(int j=jp-1;j>=1;j--){ D vm=2*x[j]-x[jp]; if(vm<-1e-15)break; vm=max(vm,0.); while(m>0&&x[m]>vm)m--; D s=(vm-x[m])/(x[m+1]-x[m]); D a=(1-s)*A[m]+s*A[m+1],b=(1-s)*B[m]+s*B[m+1]; D val=.5*h[(size_t)i*n+jp]+.5*((1-w)*a+w*b); if(val>h2[(size_t)i*n+j]) h2[(size_t)i*n+j]=val; } } }
   D ch=0; for(int i=1;i<n-1;i++)for(int j=1;j<n-1;j++){D d=h2[(size_t)i*n+j]-h[(size_t)i*n+j]; if(d>ch){ch=d;wi=i;wj=j;}} h=h2; symm(h); doubling(h); for(size_t q=0;q<h.size();q++)mx=max(mx,h[q]-hd[q]);
   printf("outer it %d: change %.3e at u=%.4f v=%.4f; max(h_full-h_doubling)=%.3e  t=%.1f\n",out,ch,x[wi],x[wj],mx,omp_get_wtime()-t0); fflush(stdout); if(ch<1e-8)break; }
 wr(av[5],h);
 printf("rel. difference of pi_u: (h_full-h_dbl)/v, max over the octaves\n"); for(D u:{.1,.2,.3,.4,.5,.6,.65,.7,.75,.8,.825,.85,.875,.9,.95}){ int i=lower_bound(x.begin(),x.end(),u-1e-12)-x.begin(); printf("u=%.4f:",x[i]); for(int o=0;o<No-1;o++){ D d=0; for(int j=n-1-(o+1)*M;j<=n-1-o*M;j++)d=max(d,(h[(size_t)i*n+j]-hd[(size_t)i*n+j])/x[j]); printf(" %.2e",d);} printf("\n"); } }
