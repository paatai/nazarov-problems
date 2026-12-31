// Curated by Paata Ivanisvili
// Own crude solution of the limit problem (2.14) for the datum S(t,v), v in the lowest octave of a lattice function h (file format of lower_outer/hsolve). S is interpolated linearly in t, the terms with A(t) are exact.
// usage: lph h.bin b Rrho stepsPerCell [octave n: v=2^-n(1+q/M)]
#include <bits/stdc++.h>
using namespace std; typedef double D;
int main(int ac,char**av){ int n,M; FILE*f=fopen(av[1],"rb"); if(!f||fread(&n,4,1,f)!=1||fread(&M,4,1,f)!=1)return 1; vector<D> x(n),h((size_t)n*n); if(fread(x.data(),8,n,f)!=(size_t)n||fread(h.data(),8,h.size(),f)!=h.size())return 1; fclose(f);
  const D b=atof(av[2]),lb=log2(b); const int Rr=atoi(av[3]),ns=atoi(av[4]); const int Q=(n-1)/M; int nn=ac>5?atoi(av[5]):Q-1; const int R=M; vector<int> iv(R); for(int r=0;r<R;r++){ D v=ldexp(1+(D)r/R,-nn); iv[r]=int(lower_bound(x.begin(),x.end(),v*(1-1e-12))-x.begin()); if(fabs(x[iv[r]]-v)>1e-12*v){puts("v");return 1;} }
  const int E0=-30,E1=36,N=(E1-E0)*R; vector<D> eta(N); for(int j=0;j<N;j++)eta[j]=b*ldexp(1+(D)(j%R)/R,E0+j/R); const int P0=-40,P1=24,K=(P1-P0)*Rr+1; vector<D> rho(K+1); rho[0]=0; for(int i=1;i<=K;i++)rho[i]=ldexp(1+(D)((i-1)%Rr)/Rr,P0+(i-1)/Rr);
  vector<D> G(K+1,0.),J(N),Ho(R),sl(R),sh(R); vector<int> hs(N); D tl=0,thh=1;
  auto Gat=[&](const vector<D>&g,D r)->D{ if(r<=0)return g[0]; if(r>=rho[K])return g[K]; if(r<rho[1])return g[0]+(g[1]-g[0])*r/rho[1]; int e; D X=2*frexp(r,&e);e--; int i=1+(e-P0)*Rr+min(Rr-1,(int)((X-1)*Rr)); D w=(r-rho[i])/(rho[i+1]-rho[i]); return g[i]+w*(g[i+1]-g[i]); };
  auto S=[&](int i,int r)->D{ D v=x[iv[r]]; return i==0?0:h[(size_t)i*n+iv[r]]/v+x[i]*(1-x[i])*log2(v); };
  auto rhs=[&](D t,const vector<D>&g,vector<D>&k){ const D At=t*(1-t),w=(t-tl)/(thh-tl); for(int r=0;r<R;r++)Ho[r]=(1-w)*sl[r]+w*sh[r]; // S(t,v), log2(1/v)=nn-log2(1+r/R); phase: theta-log2 eta = -e-log2(1+r/R)
    int j0=int(lower_bound(eta.begin(),eta.end(),t*t/4*(1-1e-14))-eta.begin()); if(j0<1)j0=1; for(int j=N-1;j>=j0;j--){ D r=t*(2*eta[j]-t*t/2),cr=max(r,0.)*(1-t)+t*Gat(g,r); if(j>=N-R)J[j]=eta[j]*(Ho[j%R]-At*log2(eta[j]))+t*g[K]-At*t*t/2; else J[j]=(J[j+R]+cr)/2; }
    int s=0; for(int j=j0;j<N;j++){ while(s>=2){int a=hs[s-2],d=hs[s-1]; if((J[d]-J[a])*(eta[j]-eta[a])<=(J[j]-J[a])*(eta[d]-eta[a]))s--; else break;} hs[s++]=j; } int p=0; for(int i=0;i<=K;i++){ D c=rho[i]*(1-t)+t*g[i]; auto val=[&](int q){return (J[hs[q]]-c)/eta[hs[q]];}; while(p+1<s&&val(p+1)>=val(p))p++; while(p>0&&val(p-1)>val(p))p--; k[i]=val(p); } };
  vector<D> k1(K+1),k2(K+1),k3(K+1),k4(K+1),g(K+1); auto rk=[&](D a,D c){ D d=a-c; rhs(a,G,k1); for(int i=0;i<=K;i++)g[i]=G[i]+d/2*k1[i]; rhs(a-d/2,g,k2); for(int i=0;i<=K;i++)g[i]=G[i]+d/2*k2[i]; rhs(a-d/2,g,k3); for(int i=0;i<=K;i++)g[i]=G[i]+d*k3[i]; rhs(c,g,k4); for(int i=0;i<=K;i++)G[i]+=d/6*(k1[i]+2*k2[i]+2*k3[i]+k4[i]); };
  for(int i=n-1;i>=2;i--){ thh=x[i];tl=x[i-1]; for(int r=0;r<R;r++){sh[r]=S(i,r);sl[r]=S(i-1,r);} int q=max(1,(int)ceil(ns*(thh-tl)/(thh/64))); for(int z=0;z<q;z++)rk(thh-(thh-tl)*z/q,z==q-1?tl:thh-(thh-tl)*(z+1)/q); }
  printf("%s b=%g Rrho=%d n=%d: P = 6 K_0(%.2e) = %.7f\n",av[1],b,Rr,nn,x[1],6*G[0]); }
