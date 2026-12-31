// Curated by Paata Ivanisvili
// Inner problem at v ~ delta (second order), formal limit problem of LOG_common.md with the TRUE outer function (file of outer.cpp).
// K_rho(1)=0, -dK_rho/dt = k_rho(t) = sup_eta [f(t,eta)-c_rho(t)]/eta, c_rho = rho(1-t)+t K_rho(t), f = eta*S, S(eta) = S(2 eta)+c_{rho(eta)}/(2 eta), rho(eta)=t(2eta-t^2/2) >= 0,
// S(eta) ~ -t(1-t)log2(eta)+pi_t(theta-log2 eta) for large eta. P(theta)=6 K_0(0).   ./inner h.bin m nphase [mode]   mode 1: outer function with nodes 2^-n only (pi=0 at the nodes)
#include <bits/stdc++.h>
using namespace std; typedef double D; int n,M; vector<D> x; vector<float> dummy; vector<D> h; int No;
int main(int ac,char**av){ FILE*f=fopen(av[1],"rb"); size_t r=fread(&n,4,1,f)+fread(&M,4,1,f); x.resize(n); h.resize((size_t)n*n); r+=fread(x.data(),8,n,f)+fread(h.data(),8,h.size(),f); fclose(f); No=(n-2)/M; int m=atoi(av[2]),nph=atoi(av[3]),mode=ac>4?atoi(av[4]):0; const int E0=-22,E1=24; int ne=(E1-E0)*m+1; vector<D> eta(ne),le(ne); for(int i=0;i<ne;i++){le[i]=E0+(D)i/m; eta[i]=exp2(le[i]);} // eta grid; the same numbers are used as rho grid
 // table of pi_u(tau) for all grid u: tau=log2(1/x) in [0,1]: values at lattice points of octave 2 from below
 auto pival=[&](int iu,D tau)->D{ D A=x[iu]*(1-x[iu]); tau-=floor(tau); D X=exp2(-tau); /* in (1/2,1] */ if(mode==1)return A*((1-X)/X-log2(1/X)); D s=(X-.5)*2*M; int k=min(M-1,(int)s); D w=s-k; int j=1+M+k; D v=ldexp(X,-(No-2)); return ((1-w)*h[(size_t)iu*n+j]+w*h[(size_t)iu*n+j+1])/v-A*(tau+No-2); };
 vector<D> P(nph); for(int ip=0;ip<nph;ip++){ D th=(D)ip/nph; vector<D> K(ne,0.),K1(ne),kk(ne),k2(ne),S(ne),fe(ne); D K0=0; vector<int> st(ne); vector<D> tt,Kt;
   auto rhs=[&](D t,int iu,D wu,const vector<D>&K,D K0,vector<D>&k,D&k0){ const D A=t*(1-t); // pi interpolated between u-grid lines iu and iu+1
     auto pit=[&](D tau){ return (1-wu)*pival(iu,tau)/(x[iu]*(1-x[iu])+1e-300)*A+(wu>0?wu*pival(iu+1,tau)/(x[iu+1]*(1-x[iu+1])+1e-300)*A:0); };
     auto cr=[&](D rho)->D{ if(rho<=0)return t*K0; D l=(log2(rho)-E0)*m; D kv; if(l<=0){kv=K0+(K[0]-K0)*rho/eta[0];} else { int i=min(ne-2,(int)l); D w=min(1.,l-i); kv=(1-w)*K[i]+w*K[i+1]; } return rho*(1-t)+t*kv; };
     int i0=ne; for(int i=ne-1;i>=0;i--){ D e=eta[i]; if(i>ne-1-m){S[i]=-A*le[i]+pit(th-le[i]);} else { D rho=t*(2*e-t*t/2); if(rho<0)break; S[i]=S[i+m]+cr(rho)/(2*e); } fe[i]=e*S[i]; i0=i; }
     int q=0; for(int i=i0;i<ne;i++){ while(q>=2){int a=st[q-2],b=st[q-1]; if((fe[b]-fe[a])*(eta[i]-eta[a])<=(fe[i]-fe[a])*(eta[b]-eta[a]))q--; else break;} st[q++]=i; }
     int s=0; auto best=[&](D c){ while(s+1<q&&(fe[st[s+1]]-c)/eta[st[s+1]]>=(fe[st[s]]-c)/eta[st[s]])s++; return (fe[st[s]]-c)/eta[st[s]]; }; k0=best(t*K0); for(int i=0;i<ne;i++)k[i]=best(eta[i]*(1-t)+t*K[i]); };
   D t=1; int iu=n-1; // t runs down through the u grid lines; Heun steps
   for(int j=n-2;j>=1;j--){ D t1=x[j],dt=t-t1,k0,k02; if(j==n-2){ rhs(t1,j,0,K,K0,kk,k0); for(int i=0;i<ne;i++)K[i]+=.5*dt*kk[i]; K0+=.5*dt*k0; } else { rhs(t,j+1,0,K,K0,kk,k0); for(int i=0;i<ne;i++)K1[i]=K[i]+dt*kk[i]; D K01=K0+dt*k0; rhs(t1,j,0,K1,K01,k2,k02); for(int i=0;i<ne;i++)K[i]+=.5*dt*(kk[i]+k2[i]); K0+=.5*dt*(k0+k02); } t=t1; if(t<ldexp(1.,-No+4))break; if(ip==0&&(fabs(t-.5)<1e-9||fabs(t-.25)<1e-9||fabs(t-.125)<1e-9||fabs(t-1./32)<1e-9))printf("  theta=0: K_0(%.4f)=%.7f\n",t,K0); }
   P[ip]=6*K0; printf("theta=%.4f  P=%.7f  (t down to %.5f)\n",th,P[ip],t); fflush(stdout); }
 D mn=1e9,mx=-1e9,a1=0,b1=0,av0=0; for(int i=0;i<nph;i++){mn=min(mn,P[i]);mx=max(mx,P[i]);av0+=P[i]/nph; a1+=2*P[i]*cos(2*M_PI*i/nph)/nph; b1+=2*P[i]*sin(2*M_PI*i/nph)/nph;} printf("M=%d m=%d: mean %.6f, max-min %.3e, first Fourier amplitude %.3e phase %.3f\n",M,m,av0,mx-mn,hypot(a1,b1),atan2(b1,a1)/(2*M_PI)); }
