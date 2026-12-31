// Curated by Paata Ivanisvili : independent test of the certified outer function of upper_certificate_P.md at REAL points (not lattice points).
// Reads the file of outT.cpp, evaluates F(u,v) = bilinear(B)+d_c(u)L_c(v) from its definition, takes random log-spaced grids that are not related to the lattice,
// computes lower approximations G <= (least biconcave function >= F with corner value p) by hulls on this grid, and tests F(u,(v+ +v-)/2) >= F(u,v+)/2+G(u,v-)/2, p = u v+,
// and the concavity of F on random lines. A correct certificate gives no negative value beyond rounding. Usage: ./testreal file trials K seed
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <vector>
#include <random>
#include <algorithm>
using namespace std; typedef double D; typedef vector<D> V;
int Q,M,n,NT,S1,cx; V X,B; vector<int> js; 
int cell(D u){int lo=0,hi=NT-1;while(hi-lo>1){int m=(lo+hi)/2;if(X[m]>=u)lo=m;else hi=m;}return lo;}
D l(D x){if(x>=1)return 0;D w=1,s=0;while(x<.5){s+=w*x;x*=2;w/=2;}return s+w*(1-x);} // l(x)=x+l(2x)/2
D node(int i,int j){if(i>j)swap(i,j);return i<=n&&j<S1?B[(size_t)i*S1+j]:NAN;}
D F(D u,D v){if(u<v)swap(u,v);if(v<=0||u>=1)return 0;int i=cell(u),j=cell(v);if(i>=n)return NAN;D a=(X[i]-u)/(X[i]-X[i+1]),b=(X[j]-v)/(X[j]-X[j+1]);
  D z=(1-a)*((1-b)*node(i,j)+b*node(i,j+1))+a*((1-b)*node(i+1,j)+b*node(i+1,j+1)); if(i<cx){D Vc=X[js[i]];z+=(X[i]-u)*(u-X[i+1])*Vc*l(v/Vc);}return z;}
int main(int c,char**a){FILE*f=fopen(a[1],"rb");int h[8];if(fread(h,4,8,f)!=8)return 1;Q=h[0];M=h[1];n=h[2];NT=h[5];S1=h[6];cx=h[7];X.resize(NT);V g(NT);B.resize((size_t)(n+1)*S1);size_t z=fread(X.data(),8,NT,f)+fread(g.data(),8,NT,f)+fread(B.data(),8,B.size(),f);
  V t((size_t)cx*(h[4]-h[3]+1)+3);z+=fread(t.data(),8,t.size(),f);js.resize(cx);z+=fread(js.data(),4,cx,f);fclose(f);
  int trials=atoi(a[2]),K=atoi(a[3]);mt19937_64 R(atoi(a[4]));uniform_real_distribution<D> U(0,1);
  long nc=0;D wc=1e9;for(long q=0;q<4000000;q++){D u=exp2(-U(R)*(M-1)),v0=exp2(-U(R)*(M+6)),s=exp2(-U(R)*20)*v0,v1=v0+s,v2=v0-s;if(v1>1)continue;D w=F(u,v0)-(F(u,v1)+F(u,v2))/2;if(w!=w)continue;w/=u*v0;nc++;wc=min(wc,w);}
  printf("concavity on %ld random segments: smallest (F(mid)-mean)/(uv) = %.3e\n",nc,wc);
  D eg=0;for(long q=0;q<4000000;q++){D u=exp2(-U(R)*8),v=u*exp2(-3.1-U(R)*14);D w=F(u,v/2)-F(u,v)/2-u*(1-u)*v/2;if(w!=w)continue;eg=max(eg,fabs(w)/(u*v));}
  printf("exact growth F(u,v/2) = F(u,v)/2+u(1-u)v/2 at 4000000 random real points u >= 2^-8, v <= 0.116u: largest error/(uv) = %.3e\n",eg);
  D worst=1e9,wr=1e9;long cnt=0;for(int tr=0;tr<trials;tr++){D ph=U(R)*.5;int m=(int)(U(R)*(2*(M-3))*K);D p=exp2(-(m+2*ph)/K);D half=.5*m/K;int lo=max(0,(int)((half-4)*K)),hi=(int)((half+5)*K);if(lo<0)lo=0;
    V x;x.push_back(lo==0?1:exp2(-(lo-1+ph)/K));int off=lo-1;for(int i=lo;i<=hi;i++)x.push_back(exp2(-(i+ph)/K));int N=x.size();V G((size_t)N*N);for(int i=0;i<N;i++)for(int j=0;j<N;j++){D w=F(x[i],x[j]);G[(size_t)i*N+j]=w==w?w:0;}V F0=G;
    vector<int> st(N+1);V r(N+1),xx(x);xx.push_back(0);for(int it=0;it<40;it++){D ch=0;for(int dir=0;dir<2;dir++)for(int i=0;i<N;i++){for(int j=0;j<N;j++)r[j]=dir?G[(size_t)j*N+i]:G[(size_t)i*N+j];r[N]=p*(1-x[i]);int s=0;for(int j=0;j<=N;j++){while(s>=2){int A=st[s-2],C=st[s-1];if((r[C]-r[A])*(xx[A]-xx[j])<=(r[j]-r[A])*(xx[A]-xx[C]))s--;else break;}st[s++]=j;}
          for(int q=0;q+1<s;q++){int A=st[q],C=st[q+1];for(int j=A+1;j<C;j++){D w=r[A]+(r[C]-r[A])*(xx[A]-xx[j])/(xx[A]-xx[C]);D&o=dir?G[(size_t)j*N+i]:G[(size_t)i*N+j];if(w>o){ch=max(ch,(w-o)/p);o=w;}}}}if(ch<1e-13)break;}
    for(int i=1;i<N;i++){int gi=off+i,gj=m-gi;int j=gj-off;if(j<1||j>=N)continue;D u=x[i],vp=x[j];D f1=F(u,vp);for(int q=0;q<=N;q++){D vm=q==N?0:x[q];D e=F(u,(vp+vm)/2);if(e!=e||f1!=f1)continue;D s=e-f1/2-(q==N?p*(1-u):G[(size_t)i*N+q])/2;cnt++;worst=min(worst,s/p);if(q<N&&vm<.95*vp)wr=min(wr,s/(u*vm));}}}
  printf("%ld jumps at real points: smallest slack/(u v+) = %.3e ; for v- < 0.95 v+ smallest slack/(u v-) = %.3e\n",cnt,worst,wr);}
