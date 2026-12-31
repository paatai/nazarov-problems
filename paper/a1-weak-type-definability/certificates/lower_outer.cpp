// Curated by Paata Ivanisvili
// lower_outer: lower bounds for the first-order function h (paper, Section 4.1). All operations are rounded DOWN.
// Lattice: x = 2^-q (1/2+i/2M), 0<=q<No, plus 0 and 1. Every stored number is the value of finitely many admissible operations:
//  (a) h >= 0, symmetric, concave in each variable (linear interpolation from below);
//  (b) the jump v = (v+ + v-)/2 at the abscissa u, level p = u v+: h(u,v) >= h(u,v+)/2 + h_p(u,v-)/2, where h_p >= h is biconcave, h_p(u',0) >= p(1-u'), h_p(0,v') >= p(1-v').
//  For h_p(u,v-) two kinds of chords are used: H: from (0,v-) to (u',v-), u' >= u;  VH: from (u,0) to (u,w), w >= v-, with the value at (u,w) of kind H.
//  v- is ANY number 2v-v+ >= 0 with v, v+ lattice points (h is interpolated in v at v-).
// Rounding: fesetround(FE_DOWNWARD); all summands and factors are >= 0, and differences are taken only between lattice coordinates (exact dyadic numbers) or in 1-x.
// Compile: g++ -O2 -march=native -frounding-math -ffp-contract=off -fopenmp -o lower_outer lower_outer.cpp
// Usage: ./lower_outer M No out.bin octaves threads kindVH ;   used: ./lower_outer 256 12 h256.bin 3 8 1
#include <bits/stdc++.h>
#include <cfenv>
#include <omp.h>
using namespace std; typedef double D;
int main(int ac,char**av){
  const int M=atoi(av[1]),No=atoi(av[2]),oct=atoi(av[4]),nt=atoi(av[5]),VH=atoi(av[6]); omp_set_num_threads(nt);
  vector<D> x={0}; for(int q=No-1;q>=0;q--)for(int i=0;i<M;i++)x.push_back(ldexp(0.5+0.5*i/M,-q)); x.push_back(1); const int n=x.size();
  vector<D> h((size_t)n*n,0.),h2; auto H=[&](int i,int j)->D&{return h[(size_t)i*n+j];};
#pragma omp parallel
  fesetround(FE_DOWNWARD);
  fesetround(FE_DOWNWARD);
  // concave majorant of lower bounds in a row; the values between the vertices are convex combinations, rounded down
  auto hull=[&](D*r,vector<int>&st)->D{ int m=0; D ch=0; for(int j=0;j<n;j++){ while(m>=2){ int a=st[m-2],b=st[m-1]; if((r[b]-r[a])*(x[j]-x[a])<=(r[j]-r[a])*(x[b]-x[a]))m--; else break; } st[m++]=j; }
    for(int q=0;q+1<m;q++){ int a=st[q],b=st[q+1]; const D L=x[b]-x[a]; for(int j=a+1;j<b;j++){ const D v=((x[b]-x[j])*r[a]+(x[j]-x[a])*r[b])/L; if(v>r[j]){ch=max(ch,v-r[j]);r[j]=v;} } } return ch; };
  auto close=[&](){ for(int it=0;it<3000;it++){ D ch=0;
#pragma omp parallel for schedule(static) reduction(max:ch)
      for(int i=1;i<n-1;i++){ static thread_local vector<int> st; st.resize(n+1); D*r=&h[(size_t)i*n]; const D A=x[i]*(1-x[i]); for(int j=n-2;j>=1;j--)if(j+M<=n-1){ const D v=.5*r[j+M]+A*x[j]; if(v>r[j]){ch=max(ch,v-r[j]);r[j]=v;} } ch=max(ch,hull(r,st)); }
#pragma omp parallel for schedule(dynamic,8)
      for(int I=1;I<n;I+=32)for(int J=1;J<=I;J+=32)for(int i=I;i<min(n,I+32);i++)for(int j=J;j<min(i,J+32);j++){ const D v=max(H(i,j),H(j,i)); H(i,j)=H(j,i)=v; }
      if(ch<1e-13)break; } };
  double t0=omp_get_wtime(); close(); printf("n=%d doubling jumps closed, h(1/2,1/2)>=%.12f  %.0f s\n",n,H(1+(No-1)*M,1+(No-1)*M),omp_get_wtime()-t0); fflush(stdout);
  const int jlo=max(1,n-1-oct*M),ilo=max(1,n-1-(oct+1)*M);
  for(int out=0;out<400;out++){ h2=h; D ch=0;
#pragma omp parallel for schedule(dynamic,1) reduction(max:ch)
    for(int j=n-2;j>=jlo;j--){ static thread_local vector<D> R,K; R.resize(n);K.resize(n); // target height v=x_j
      for(int jp=j+1;jp<n;jp++){ const D vp=x[jp],vm=2*x[j]-vp; if(vm<0)break; if(vm==0)continue; int r=int(upper_bound(x.begin(),x.end(),vm)-x.begin())-1; const D w1=(vm-x[r])/(x[r+1]-x[r]),w0=(x[r+1]-vm)/(x[r+1]-x[r]); const D*a=&h[(size_t)r*n],*b=&h[(size_t)(r+1)*n]; for(int k=ilo;k<n;k++)R[k]=w0*a[k]+w1*b[k]; // h(x_k,vm), by symmetry the rows r, r+1
        int k=ilo; const D q1=1-vm; for(int i=ilo;i<n-1;i++){ const D u=x[i],p=u*vp,L0=p*q1; if(k<i)k=i; while(k+1<n-1&&(R[k+1]-L0)*x[k]>=(R[k]-L0)*x[k+1])k++; D T=R[i]; if(k>i){ const D c=((x[k]-u)*L0+u*R[k])/x[k]; if(c>T)T=c; } const D v=.5*(H(i,jp)+T); D&t=h2[(size_t)i*n+j]; if(v>t){ch=max(ch,v-t);t=v;} } } }
    if(VH){ // kind VH: at (u,w) value of kind H, then the vertical chord from (u,0), value p(1-u)
#pragma omp parallel for schedule(dynamic,4) reduction(max:ch)
      for(int i=ilo;i<n-1;i++){ static thread_local vector<D> T; T.resize(n); const D u=x[i]; for(int jp=jlo+1;jp<n;jp++){ const D vp=x[jp],p=u*vp,P0=p*(1-u); // T[w] = kind H value on lattice heights w <= vp
          const int c0=max(1,jp-4*M); for(int c=c0;c<=jp;c++){ const D*Rr=&h[(size_t)c*n]; const D L0=p*(1-x[c]); D bst=Rr[i]; const int st=max(1,M/32); for(int k=i+1;k<n-1;k+=st){ const D cc=((x[k]-u)*L0+u*Rr[k])/x[k]; if(cc>bst)bst=cc; } T[c]=bst; }
          int bw=c0; for(int c=c0;c<=jp;c++)if((T[c]-P0)*x[bw]>(T[bw]-P0)*x[c])bw=c; // best slope from (u,0)
          for(int j=jp-1;j>=jlo;j--){ const D vm=2*x[j]-vp; if(vm<0)break; if(vm>=x[bw])continue; const D c=((x[bw]-vm)*P0+vm*T[bw])/x[bw],v=.5*(H(i,jp)+c); D&t=h2[(size_t)i*n+j]; if(v>t){ch=max(ch,v-t);t=v;} } } } }
    h.swap(h2); 
#pragma omp parallel for schedule(dynamic,8)
    for(int i=1;i<n;i++)for(int j=1;j<i;j++){ const D v=max(H(i,j),H(j,i)); H(i,j)=H(j,i)=v; }
    close(); if(out<4||out%10==0||ch<1e-11)printf("round %d largest change %.3e  h(1/2,1/2)>=%.12f  %.0f s\n",out,ch,H(1+(No-1)*M,1+(No-1)*M),omp_get_wtime()-t0); fflush(stdout); if(ch<1e-11)break; }
#pragma omp parallel
  { if(fegetround()!=FE_DOWNWARD)abort(); }
  FILE*f=fopen(av[3],"wb"); fwrite(&n,4,1,f);fwrite(&M,4,1,f);fwrite(x.data(),8,n,f);fwrite(h.data(),8,h.size(),f);fclose(f); }
