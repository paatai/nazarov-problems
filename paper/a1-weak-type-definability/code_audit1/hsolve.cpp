// Curated by Paata Ivanisvili
// Own crude computation of the first-order function h of (2.8) by value iteration from h=0 on a dyadic lattice (double precision, no error control; approximation, not a bound).
// usage: hsolve M octaves L pmin_exp outfile threads ; levels p=2^(-k/L), k=0..L*pmin_exp ; for smaller p only the jumps with v-=0
#include <bits/stdc++.h>
#include <omp.h>
using namespace std; typedef double D;
int main(int ac,char**av){ const int M=atoi(av[1]),Q=atoi(av[2]),L=atoi(av[3]),Pe=atoi(av[4]); omp_set_num_threads(atoi(av[6]));
  vector<D> x={0}; for(int q=Q-1;q>=0;q--)for(int r=M-1;r>=0;r--)x.push_back(ldexp(1-(D)r/(2*M),-q)); const int n=x.size(),K=L*Pe; vector<D> h((size_t)n*n,0.); auto H=[&](int i,int j)->D&{return h[(size_t)i*n+j];};
  auto hull=[&](D*r,int E,vector<int>&st)->D{ int m=0; D ch=0; for(int j=0;j<=E;j++){ while(m>=2){int a=st[m-2],b=st[m-1]; if((r[b]-r[a])*(x[j]-x[a])<=(r[j]-r[a])*(x[b]-x[a]))m--; else break;} st[m++]=j; } for(int q=0;q+1<m;q++){int a=st[q],b=st[q+1]; D s=(r[b]-r[a])/(x[b]-x[a]); for(int j=a+1;j<b;j++){D v=r[a]+s*(x[j]-x[a]); if(v>r[j]){ch=max(ch,(v-r[j])/x[j]);r[j]=v;}}} return ch; };
  auto sym=[&](vector<D>&g){ for(int i=1;i<n;i++)for(int j=1;j<i;j++){ D v=max(g[(size_t)i*n+j],g[(size_t)j*n+i]); g[(size_t)i*n+j]=g[(size_t)j*n+i]=v; } };
  auto close=[&](){ for(int it=0;it<2000;it++){ D ch=0;
#pragma omp parallel for reduction(max:ch) schedule(dynamic,8)
      for(int i=1;i<n-1;i++){ static thread_local vector<int> st; st.resize(n+2); D*r=&h[(size_t)i*n]; const D A=x[i]*(1-x[i]); for(int j=n-1-M;j>=1;j--){ D v=.5*r[j+M]+A*x[j]; if(v>r[j]){ch=max(ch,(v-r[j])/x[j]);r[j]=v;} } ch=max(ch,hull(r,n-1,st)); } sym(h); if(ch<1e-12)break; } };
  close(); vector<vector<D>> G(K+2); double t0=omp_get_wtime();
  for(int out=0;out<60;out++){
#pragma omp parallel for schedule(dynamic,1)
    for(int k=K+1;k>=0;k--){ const D p=exp2(-(D)k/L); vector<D>&g=G[k]; if(g.empty())g=h; else for(size_t a=0;a<h.size();a++)g[a]=max(g[a],h[a]); vector<int> E(n),st(n+2); for(int i=0;i<n;i++){ g[(size_t)i*n]=g[i]=p*(1-x[i]); E[i]=i==0?0:min(n-1,int(lower_bound(x.begin(),x.end(),4*p/x[i])-x.begin())+1); }
      for(int it=0;it<400;it++){ D ch=0; for(int i=1;i<n-1;i++){ D c=hull(&g[(size_t)i*n],E[i],st); ch=max(ch,c*x[i]/p); for(int j=1;j<=E[i];j++){ D&o=g[(size_t)j*n+i]; D v=g[(size_t)i*n+j]; if(v>o)o=v; else g[(size_t)i*n+j]=o; } } if(ch<1e-9)break; } }
    vector<D> h2=h; D ch=0;
#pragma omp parallel for reduction(max:ch) schedule(dynamic,4)
    for(int i=1;i<n-1;i++)for(int J=2;J<n;J++){ const D p=x[i]*x[J]; const D kk=-log2(p)*L; int k=(int)floor(kk); if(k>K)continue; if(k<0)k=0; const D pa=exp2(-(D)(k+1)/L),pb=exp2(-(D)k/L); D w=(p-pa)/(pb-pa); if(w>1)w=1; if(w<0)w=0; const D*ga=&G[k+1][(size_t)i*n],*gb=&G[k][(size_t)i*n]; int r=n-2; for(int j=J-1;j>=1;j--){ const D vm=2*x[j]-x[J]; if(vm<0)break; while(r>0&&x[r]>vm)r--; const D s=(vm-x[r])/(x[r+1]-x[r]); const D g=(1-w)*((1-s)*ga[r]+s*ga[r+1])+w*((1-s)*gb[r]+s*gb[r+1]),v=.5*(H(i,J)+g); D&t=h2[(size_t)i*n+j]; if(v>t){ch=max(ch,(v-t)/x[j]);t=v;} } }
    h.swap(h2); sym(h); close(); printf("round %d largest change/v %.2e  h(1/2,1/2)=%.9f h(1/2,1/2^8)/v-2=%.8f  %.0f s\n",out,ch,H(1+(Q-1)*M-1+0,1+(Q-1)*M-1+0),H((Q-1)*M,(Q-8)*M)/x[(Q-8)*M]-2,omp_get_wtime()-t0); fflush(stdout); if(ch<3e-9)break; }
  FILE*f=fopen(av[5],"wb"); fwrite(&n,4,1,f);fwrite(&M,4,1,f);fwrite(x.data(),8,n,f);fwrite(h.data(),8,h.size(),f);fclose(f); }
