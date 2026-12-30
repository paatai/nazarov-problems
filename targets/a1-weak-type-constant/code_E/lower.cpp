// Curated by Paata Ivanisvili
// Rigorous LOWER bounds for U(a,b,s), d=1, eps=+-1, by finite dyadic trees. Exact integer arithmetic, every rounding is downwards.
// Lattice: a=i*h, b=j*h, h=hn/hd; weights s_k=1+k*(Q-1)/K; all splittings are exact halvings between lattice points.
// Q=Qn/Qd. Values are integers in units 2^-SH. Proved statement: value(c,c,Q)>0 implies C(Q)>c.
#include <bits/stdc++.h>
using namespace std; typedef long long ll; typedef __int128 LL; const int SH=46; const ll ONE=1LL<<SH;
static ll fl(LL a,LL b){ LL q=a/b; if((a%b!=0)&&((a<0)!=(b<0)))q--; return (ll)q; } // floor(a/b)
int main(int c,char**v){ ll Qn=atoll(v[1]),Qd=atoll(v[2]),hn=atoll(v[3]),hd=atoll(v[4]); int N=atoi(v[5]),K=atoi(v[6]),T=atoi(v[7]); int n=N+1;
 // s_k = (Qd*K + k*(Qn-Qd))/(Qd*K)
 ll D=Qd*K; vector<ll> sn(K+1); for(int k=0;k<=K;k++)sn[k]=Qd*K+k*(Qn-Qd); auto S=[&](int k){return fl((LL)sn[k]*ONE,D);};
 auto Xv=[&](ll d){ return -fl(-(LL)llabs(d)*hn*ONE,2*hd); }; // |x| = |i-j|h/2 rounded up
 const ll ETA=1LL<<(SH-40); // loss in the finite trees for min(a,b)<=0
 vector<vector<ll>> V(K+1,vector<ll>(n*n)); auto at=[&](int k,int i,int j)->ll&{return V[k][i*n+j];};
 auto base=[&](int k,ll i,ll j){ return min(i,j)<=0?S(k)-Xv(i-j)-ETA:-Xv(i-j); };
 for(int k=0;k<=K;k++)for(int i=0;i<n;i++)for(int j=0;j<n;j++)at(k,i,j)=base(k,i,j);
 // jump at s=Q: s_-=s_k, s_+=2Q-s_k, factor s_+/Q = (2*Qn*K-sn[k]*... )/(Qn*K)
 vector<ll> f1(K+1); for(int k=0;k<=K;k++)f1[k]=2*Qn*K-sn[k]; ll fD=Qn*K; // s_+/Q=f1/fD
 int it; for(it=1;it<=T;it++){ ll ch=0; auto W=V; vector<ll> col(3*n+2);
  for(int j=1;j<n;j++){ // line b=j*h; index i from -N..2N ; outside the box use the base value
   auto val=[&](int k,int i)->ll{ return (i>=0&&i<=N)?W[k][j*n+i]:base(k,i,j); };
   vector<vector<ll>> L(K+1,vector<ll>(3*N+1)); for(int k=0;k<=K;k++)for(int i=-N;i<=2*N;i++)L[k][i+N]=val(k,i);
   for(int k=0;k<=K;k++)for(int k2=k;k2<=K;k2++){ if((k+k2)&1)continue; int km=(k+k2)/2; const ll*A=L[k].data(),*Bq=L[k2].data(); ll*o=&V[km][j*n];
     for(int i=1;i<n;i++){ ll best=o[i]; int R=min(i+N,2*N-i); for(int d=(k==k2?1:-R);d<=R;d++){ ll s=(A[i+N-d]+Bq[i+N+d])>>1; if(s>best)best=s; } if(best>o[i]){ch=max(ch,best-o[i]);o[i]=best;} } }
   ll*o=&V[K][j*n]; const ll*G=L[K].data(); for(int k=0;k<K;k++){ const ll*A=L[k].data(); vector<ll> JG(3*N+1); for(int i=0;i<=3*N;i++)JG[i]=G[i]>0?fl((LL)G[i]*f1[k],fD):LLONG_MIN/4;
     for(int i=1;i<n;i++){ ll best=o[i]; int R=min(i+N,2*N-i); for(int d=-R;d<=R;d++){ ll s=(JG[i+N+d]+A[i+N-d])>>1; if(s>best)best=s; } if(best>o[i]){ch=max(ch,best-o[i]);o[i]=best;} } } }
  for(int k=0;k<=K;k++)for(int i=0;i<n;i++)for(int j=0;j<i;j++){ll y=max(at(k,i,j),at(k,j,i));at(k,i,j)=at(k,j,i)=y;}
  if(it%20==0||it==T||ch<(1LL<<12)){ int last=0; for(int i=0;i<n&&at(K,i,i)>0;i++)last=i; printf("it %d change %.2e last c>0: %.5f (index %d) value %.3e;",it,(double)ch/ONE,(double)last*hn/hd,last,(double)at(K,last,last)/ONE); for(double z:{2.,3.,4.,4.4}){int i=(int)lround(z*hd/hn); if(i<n)printf(" U(%.3f)=%.5f",(double)i*hn/hd,(double)at(K,i,i)/ONE);} puts(""); fflush(stdout);} if(ch<(1LL<<12))break; } }
