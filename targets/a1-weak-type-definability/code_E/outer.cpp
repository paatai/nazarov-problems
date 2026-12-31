// Curated by Paata Ivanisvili
// Outer problem (first order in kappa): least symmetric h on [0,1]^2, h=0 on the boundary, concave in u and in v, h(u,v)>=h(u,2v)/2+uv(1-u).
// Grid: 0 and 2^-n(1/2+i/(2M)), n<No, i<M, and 1: invariant under doubling, so the jumps are exact. Values are lower bounds (lattice strategies).
// ./outer M No out.bin : writes n, x[], h[][]
#include <bits/stdc++.h>
using namespace std; typedef double D; int main(int ac,char**av){ int M=atoi(av[1]),No=atoi(av[2]); vector<D> x={0}; for(int n=No-1;n>=0;n--)for(int i=0;i<M;i++)x.push_back(ldexp(0.5+0.5*i/M,-n)); x.push_back(1); int n=x.size(); vector<D> h((size_t)n*n,0.); auto H=[&](int i,int j)->D&{return h[(size_t)i*n+j];}; vector<int> st(n); double t0=clock(); int it=0; for(;it<4000;it++){ double ch=0;
   for(int i=1;i<n-1;i++){ D*r=&h[(size_t)i*n]; D u=x[i]; for(int j=n-2;j>=1;j--){ int k=j+M; if(k<=n-1){ D v=.5*r[k]+u*x[j]*(1-u); if(v>r[j]){ch=max(ch,v-r[j]);r[j]=v;} } }
     int m=0; for(int j=0;j<n;j++){ while(m>=2){int a=st[m-2],b=st[m-1]; if((r[b]-r[a])*(x[j]-x[a])<=(r[j]-r[a])*(x[b]-x[a]))m--; else break;} st[m++]=j; } for(int q=0;q+1<m;q++){int a=st[q],b=st[q+1]; if(b==a+1)continue; D s=(r[b]-r[a])/(x[b]-x[a]); for(int j=a+1;j<b;j++){D v=r[a]+s*(x[j]-x[a]); if(v>r[j]){ch=max(ch,v-r[j]);r[j]=v;}}} }
   const int B=64; for(int I=1;I<n;I+=B)for(int J=1;J<=I;J+=B)for(int i=I;i<min(n,I+B);i++)for(int j=J;j<min(i,J+B);j++){D v=max(H(i,j),H(j,i));H(i,j)=H(j,i)=v;} if(ch<1e-14)break; }
 printf("n=%d it=%d t=%.1f\n",n,it,(clock()-t0)/CLOCKS_PER_SEC); FILE*f=fopen(av[3],"wb"); fwrite(&n,4,1,f); fwrite(&M,4,1,f); fwrite(x.data(),8,n,f); fwrite(h.data(),8,(size_t)n*n,f); fclose(f);
 // pi_u(tau) on the lowest octaves
 printf("  u    pi_u(tau) for v=2^-n*x, x=1,15/16,...,9/16; last column: change against the octave above\n"); for(D u:{.02,.05,.1,.15,.2,.25,.3,.35,.4,.45,.5,.55,.6,.625,.65,.7,.8,.9}){ int i=lower_bound(x.begin(),x.end(),u-1e-12)-x.begin(); D A=x[i]*(1-x[i]); printf("%.4f",x[i]); D dm=0; for(int k=0;k<8;k++){ int j=1+2*M-k*M/8; D p=H(i,j)/x[j]-A*log2(1/x[j]); int j2=j+M; D p2=H(i,j2)/x[j2]-A*log2(1/x[j2]); dm=max(dm,fabs(p-p2)); printf(" %9.6f",p/A); } printf("  | %.1e\n",dm); } }
