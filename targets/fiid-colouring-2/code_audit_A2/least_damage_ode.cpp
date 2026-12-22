// Curated by Paata Ivanisvili
// Deterministic companion of least_damage.cpp for ONE phase (floating point, not a proof).
// Types (L,u) of uncoloured vertices: L = number of free colours (2..k), u = number of uncoloured neighbours. z[L][u] = density.
// Given that both ends of an edge are uncoloured, the two sides are independent, the lists are uniformly random given L, and an
// uncoloured neighbour has the type (L,u) with probability e(L,u) = u z(L,u)/E, E = sum u z.
// Step: a small mass of the first non-empty type in the order "L smallest, then u largest" is coloured. If L <= Lmax, the colour is the
// one that is free at the smallest number of the uncoloured neighbours (ties at random), otherwise a uniformly random free colour.
// Expected number of neighbours with L_y=l that lose the colour:
//    A(l) = u e_l sum_t C(L,t) h_l(t) R_t,  h_l(t) = C(k-L,l-t)/C(k,l) (S_y cap S_x = a given set T with t elements),
//    R_t = P(the chosen colour is in T), computed from the law of the numbers of hits of the other u-1 neighbours.
// Forced vertices: a neighbour with l=2 that loses a colour is coloured with the other one; every uncoloured neighbour of a forced
// vertex loses the colour with probability l/k. Number of new forced vertices per exposed edge -> branching number
//    rho = (2/k) sum_u e(2,u)(u-1);  the total number of exposed edges is (first generation)/(1-rho).
// The rule works (heuristically) if rho < 1 until the uncoloured components are finite: comp = sum e(L,u)(u-1) < 1.
// usage: least_damage_ode d k Lmax step
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <vector>
#include <algorithm>
using namespace std; typedef vector<double> V;
static double C(int n,int r){ if(r<0||r>n) return 0; double x=1; for(int i=1;i<=r;i++) x=x*(n-r+i)/i; return x; }
int main(int c,char**v){ int d=atoi(v[1]),k=atoi(v[2]),Lmax=atoi(v[3]); double step=atof(v[4]);
  vector<V> z(k+1,V(d+1,0.0)); z[k][d]=1; double rhomax=0,trho=0,done=0; long steps=0; double phase2=0;
  // table of R_t is recomputed when the law of L_y has changed noticeably
  vector<vector<vector<double>>> Rtab(k+1); vector<V> eold(k+1,V(k+1,-1.0));
  auto hits=[&](int L,int n,const V&eL,V&R){ // law of the hit vector of n neighbours on the L colours of S_x; R[t], t=0..L
    int b=n+2; size_t S=1; for(int i=0;i<L;i++) S*=b; V D(S,0.0),D2; D[0]=1; vector<double> pat(L+1,0.0); for(int t=0;t<=L;t++) for(int l=2;l<=k;l++) pat[t]+=eL[l]*C(k-L,l-t)/C(k,l);
    vector<size_t> pw(L); pw[0]=1; for(int i=1;i<L;i++) pw[i]=pw[i-1]*b; vector<size_t> sh(1<<L,0); for(int T=0;T<(1<<L);T++) for(int i=0;i<L;i++) if(T>>i&1) sh[T]+=pw[i];
    for(int m=0;m<n;m++){ D2.assign(S,0.0); for(size_t s=0;s<S;s++) if(D[s]>1e-18) for(int T=0;T<(1<<L);T++) D2[s+sh[T]]+=D[s]*pat[__builtin_popcount(T)]; D.swap(D2); }
    R.assign(L+1,0.0); for(size_t s=0;s<S;s++) if(D[s]>1e-18){ int a[8]; size_t x=s; for(int i=0;i<L;i++){a[i]=x%b;x/=b;} for(int t=0;t<=L;t++){ int mn=1<<30,cnt=0,inT=0; for(int i=0;i<L;i++){ int y=a[i]+(i<t); if(y<mn){mn=y;cnt=0;inT=0;} if(y==mn){cnt++; inT+=i<t;} } R[t]+=D[s]*inT/cnt; } } };
  for(;;){ double E=0,comp=0,un=0; for(int L=2;L<=k;L++) for(int u=0;u<=d;u++){ E+=u*z[L][u]; un+=z[L][u]; } if(E<1e-9) break;
    V eL(k+1,0.0); for(int L=2;L<=k;L++) for(int u=1;u<=d;u++){ double e=u*z[L][u]/E; eL[L]+=e; comp+=e*(u-1); }
    double rho=0; for(int u=1;u<=d;u++) rho+=2.0/k*u*z[2][u]/E*(u-1);
    if(rho>rhomax){rhomax=rho;trho=1-un;} if(comp<1){ printf("d=%d k=%d Lmax=%d step=%.0e: largest branching number of the forced chains %.4f (at coloured fraction %.3f); uncoloured components finite from coloured fraction %.4f on; chosen vertices %.4f\n",d,k,Lmax,step,rhomax,trho,1-un,done); return 0; }
    if(rho>=1){ printf("d=%d k=%d Lmax=%d step=%.0e: FAILS, forced chains critical at coloured fraction %.4f, where comp = %.3f\n",d,k,Lmax,step,1-un,comp); return 0; }
    int Lx=-1,ux=-1; for(int L=2;L<=k&&Lx<0;L++) for(int u=d;u>=0;u--) if(z[L][u]>1e-13){Lx=L;ux=u;break;}
    double del=min(step,z[Lx][ux]); if(z[Lx][ux]-del<1e-13) del=z[Lx][ux]; V A(k+1,0.0);
    if(ux>0){ if(Lx>=2&&Lx<=Lmax){ auto&Rt=Rtab[Lx]; if(Rt.empty()) Rt.resize(d+1); double diff=0; for(int l=2;l<=k;l++) diff+=fabs(eold[Lx][l]-eL[l]); if(diff>(Lx==2?0:2e-3)){ for(auto&x:Rt)x.clear(); eold[Lx]=eL; } if(Rt[ux].empty()) hits(Lx,ux-1,eL,Rt[ux]);
          for(int l=2;l<=k;l++) for(int t=1;t<=Lx;t++) A[l]+=ux*eL[l]*C(Lx,t)*C(k-Lx,l-t)/C(k,l)*Rt[ux][t]; }
      else for(int l=2;l<=k;l++) A[l]=ux*eL[l]*l/k; }
    vector<V> nz=z; nz[Lx][ux]-=del; V f(d+1,0.0);
    for(int L=2;L<=k;L++) for(int u=1;u<=d;u++) if(z[L][u]>0){ double e=u*z[L][u]/E, h=eL[L]>0?A[L]*e/eL[L]:0; nz[L][u]-=del*ux*e; nz[L][u-1]+=del*(ux*e-h); if(L>2) nz[L-1][u-1]+=del*h; else f[u-1]+=del*h; }
    double F0=0; for(int j=0;j<=d;j++) F0+=j*f[j]; double X=F0/(1-rho);
    for(int L=2;L<=k;L++) for(int u=1;u<=d;u++) if(z[L][u]>0){ double e=u*z[L][u]/E; nz[L][u]-=X*e; nz[L][u-1]+=X*e*(1-(double)L/k); if(L>2) nz[L-1][u-1]+=X*e*L/k; }
    for(auto&r:nz) for(auto&x:r) if(x<0) x=0; z.swap(nz); done+=del; steps++; if(steps>50000000) break; }
  printf("d=%d k=%d Lmax=%d: finished, largest rho %.4f\n",d,k,Lmax,rhomax); }
