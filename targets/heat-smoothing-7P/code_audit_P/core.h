// Curated by Paata Ivanisvili
// core: finite reversible chain, M_f(s)=log max_{u>=0} ||P_s(f (P_s u)^a)||/||u||^a ; global maximum by multistart BFGS; exact M', M'' by Schur complement
#pragma once
#include <cstdio>
#include <cmath>
#include <vector>
#include <random>
#include <algorithm>
#include <cstring>
#include <cstdlib>
#include <ctime>
using namespace std; typedef double D; 
#ifndef MX
#define MX 16
#endif
static mt19937_64 rng(1);
static D U01(){return uniform_real_distribution<D>(0,1)(rng);} static D N01(){return normal_distribution<D>(0,1)(rng);}
static void jac(int n,D A[MX][MX],D V[MX][MX],D w[MX]){for(int i=0;i<n;i++)for(int j=0;j<n;j++)V[i][j]=(i==j);
 for(int sw=0;sw<80;sw++){D off=0;for(int i=0;i<n;i++)for(int j=i+1;j<n;j++)off+=A[i][j]*A[i][j];if(off<1e-28)break;
 for(int p=0;p<n;p++)for(int q=p+1;q<n;q++){if(fabs(A[p][q])<1e-300)continue;D th=(A[q][q]-A[p][p])/(2*A[p][q]);D t=(th>=0?1:-1)/(fabs(th)+sqrt(th*th+1));D c=1/sqrt(t*t+1),s=t*c;
 for(int k=0;k<n;k++){D a=A[k][p],b=A[k][q];A[k][p]=c*a-s*b;A[k][q]=s*a+c*b;}for(int k=0;k<n;k++){D a=A[p][k],b=A[q][k];A[p][k]=c*a-s*b;A[q][k]=s*a+c*b;}for(int k=0;k<n;k++){D a=V[k][p],b=V[k][q];V[k][p]=c*a-s*b;V[k][q]=s*a+c*b;}}}
 for(int i=0;i<n;i++)w[i]=A[i][i];}
// all vectors in symmetrized coordinates x~=sqrt(pi)x ; sp=sqrt(pi)
struct Prob{int n;D sp[MX];D V[MX][MX],lam[MX];D f[MX];D a;D M[MX][MX];D sig;
 void setP(D s){sig=s;for(int i=0;i<n;i++)for(int j=0;j<n;j++){D y=0;for(int k=0;k<n;k++)y+=V[i][k]*exp(-s*lam[k])*V[j][k];M[i][j]=y;}}
 void fromW(D W[MX][MX],const D*pi){for(int i=0;i<n;i++)sp[i]=sqrt(pi[i]);D A[MX][MX];for(int i=0;i<n;i++)for(int j=0;j<n;j++)A[i][j]=0;for(int i=0;i<n;i++)for(int j=0;j<n;j++)if(i!=j){A[i][i]+=W[i][j]/pi[i];A[i][j]=-W[i][j]/(sp[i]*sp[j]);}jac(n,A,V,lam);}
 void cube(int d){n=1<<d;for(int i=0;i<n;i++){sp[i]=1/sqrt((D)n);for(int k=0;k<n;k++){V[i][k]=(__builtin_popcount(i&k)&1?-1:1)/sqrt((D)n);lam[k]=__builtin_popcount(k);}}}
 D val(const D*w,D*g)const{D ut[MX],Pu[MX],G[MX],H[MX];D nn=0;for(int i=0;i<n;i++){ut[i]=w[i]*w[i];nn+=ut[i]*ut[i];}
  for(int i=0;i<n;i++){D x=0;for(int j=0;j<n;j++)x+=M[i][j]*ut[j];Pu[i]=max(x/sp[i],1e-300);G[i]=f[i]*pow(Pu[i],a)*sp[i];}
  D q=0;for(int i=0;i<n;i++){D x=0;for(int j=0;j<n;j++)x+=M[i][j]*G[j];H[i]=x;q+=x*x;}
  if(g){D c[MX];for(int i=0;i<n;i++){D x=0;for(int j=0;j<n;j++)x+=M[i][j]*H[j];c[i]=x*G[i]*a/(Pu[i]*sp[i]);}
   for(int j=0;j<n;j++){D x=0;for(int i=0;i<n;i++)x+=c[i]*M[i][j];g[j]=(x/q-a*ut[j]/nn)*2*w[j];}}
  return 0.5*log(q)-0.5*a*log(nn);}
 D maxi(D*w)const{static thread_local D H[MX][MX];for(int i=0;i<n;i++)for(int j=0;j<n;j++)H[i][j]=(i==j);D g[MX];D v=val(w,g);
  for(int it=0;it<500;it++){D d[MX];D gd=0,gg=0;for(int i=0;i<n;i++){d[i]=0;for(int j=0;j<n;j++)d[i]+=H[i][j]*g[j];gd+=d[i]*g[i];gg+=g[i]*g[i];}
   if(gg<1e-26)break;if(gd<=0){for(int i=0;i<n;i++)for(int j=0;j<n;j++)H[i][j]=(i==j);for(int i=0;i<n;i++)d[i]=g[i];gd=gg;}
   D t=1;D w2[MX],g2[MX],v2=0;bool ok=false;for(int k=0;k<40;k++){for(int i=0;i<n;i++)w2[i]=w[i]+t*d[i];v2=val(w2,g2);if(isfinite(v2)&&v2>=v+1e-4*t*gd){ok=true;break;}t*=0.5;}
   if(!ok)break;D s[MX],y[MX],sy=0;for(int i=0;i<n;i++){s[i]=w2[i]-w[i];y[i]=-(g2[i]-g[i]);sy+=s[i]*y[i];}D dv=v2-v;for(int i=0;i<n;i++){w[i]=w2[i];g[i]=g2[i];}v=v2;
   if(sy>1e-300){D Hy[MX],yHy=0;for(int i=0;i<n;i++){Hy[i]=0;for(int j=0;j<n;j++)Hy[i]+=H[i][j]*y[j];yHy+=y[i]*Hy[i];}for(int i=0;i<n;i++)for(int j=0;j<n;j++)H[i][j]+=(1+yHy/sy)*s[i]*s[j]/sy-(Hy[i]*s[j]+s[i]*Hy[j])/sy;}
   if(dv<1e-16&&gg<1e-18)break;}
  D m=0;for(int i=0;i<n;i++)m+=w[i]*w[i]*w[i]*w[i];m=pow(m,0.25);for(int i=0;i<n;i++)w[i]/=m;return v;}
 D glob(int starts,D*best,const vector<vector<D>>*extra=nullptr)const{D b=-1e99;auto tr=[&](D*w){D v=maxi(w);if(v>b){b=v;memcpy(best,w,sizeof(D)*n);}};
  D w[MX];for(int i=0;i<n;i++)w[i]=sqrt(sp[i]);tr(w);if(extra)for(auto&e:*extra){for(int i=0;i<n;i++)w[i]=e[i];tr(w);}
  for(int k=0;k<starts;k++){D q=U01();D br=U01()<.5?1:0.3;for(int i=0;i<n;i++)w[i]=sqrt(sp[i])*(br<1?sqrt(1+0.5*N01()*0.5*0+fabs(N01())):sqrt(fabs(N01())))*(U01()<0.5*q?.03:1);tr(w);}return b;}
 // derivatives at normalized maximizer w (u~=w^2). returns M'' ; M1=M'
 D second(const D*w,D&M1,int*nact=nullptr)const{D u[MX],U[MX],vv[MX],VV[MX],Up[MX],Vp[MX],Us[MX],Vs[MX];D nn=0;for(int i=0;i<n;i++){u[i]=w[i]*w[i];nn+=u[i]*u[i];}nn=sqrt(nn);for(int i=0;i<n;i++)u[i]/=nn;
  bool fr[MX];int na=0;for(int i=0;i<n;i++){fr[i]=u[i]>1e-9;if(!fr[i]){u[i]=0;na++;}}if(nact)*nact=na;
  D c1[MX];auto app=[&](const D*x,int o,D*y){for(int k=0;k<n;k++){D z=0;for(int i=0;i<n;i++)z+=V[i][k]*x[i];c1[k]=z*exp(-sig*lam[k])*(o==0?1:o==1?-lam[k]:lam[k]*lam[k]);}for(int i=0;i<n;i++){D z=0;for(int k=0;k<n;k++)z+=V[i][k]*c1[k];y[i]=z/sp[i];}}; // returns un-symmetrized function values
  app(u,0,U);app(u,1,Up);app(u,2,Us);D G[MX];for(int i=0;i<n;i++)G[i]=f[i]*pow(U[i],a)*sp[i];for(int i=0;i<n;i++){D z=0;for(int j=0;j<n;j++)z+=M[i][j]*G[j];vv[i]=z;}D q=0;for(int i=0;i<n;i++)q+=vv[i]*vv[i];q=sqrt(q);for(int i=0;i<n;i++)vv[i]/=q;D lamb=q;
  app(vv,0,VV);app(vv,1,Vp);app(vv,2,Vs);
  D pi[MX];for(int i=0;i<n;i++)pi[i]=sp[i]*sp[i];
  D A1[MX],A0[MX],A2[MX],A3[MX]; // A1=a f U^{a-1} V ; A0=f U^a ; A2=a(a-1) f U^{a-2} V ; A3=a f U^{a-1}
  for(int i=0;i<n;i++){D ua=pow(U[i],a);A0[i]=f[i]*ua;A3[i]=a*f[i]*ua/U[i];A1[i]=A3[i]*VV[i];A2[i]=(a-1)*A3[i]*VV[i]/U[i];}
  D Ps=0,Pss=0;for(int i=0;i<n;i++){Ps+=pi[i]*(A1[i]*Up[i]+A0[i]*Vp[i]);Pss+=pi[i]*(A1[i]*Us[i]+A0[i]*Vs[i]+2*A3[i]*Up[i]*Vp[i]+A2[i]*Up[i]*Up[i]);}
  Ps/=lamb;Pss/=lamb;M1=Ps;D Gss=Pss-Ps*Ps;
  // operators on symmetrized vectors: (P xi)(i)= sum_j M[i][j] xi_j / sp[i] ; P' similarly
  D Md[MX][MX];for(int i=0;i<n;i++)for(int j=0;j<n;j++){D y=0;for(int k=0;k<n;k++)y+=-lam[k]*V[i][k]*exp(-sig*lam[k])*V[j][k];Md[i][j]=y;}
  int m=2*n;vector<D>gs(m),HH(m*m);D gu[MX],gv[MX];
  for(int j=0;j<n;j++){D x=0,y=0,z=0,t=0;for(int i=0;i<n;i++){x+=sp[i]*(A1[i]*Md[i][j]+(A3[i]*Vp[i]+A2[i]*Up[i])*M[i][j]);y+=sp[i]*(A3[i]*Up[i]*M[i][j]+A0[i]*Md[i][j]);z+=sp[i]*A1[i]*M[i][j];t+=sp[i]*A0[i]*M[i][j];}gu[j]=z/lamb;gv[j]=t/lamb;gs[j]=x/lamb-Ps*gu[j];gs[n+j]=y/lamb-Ps*gv[j];}
  for(int j=0;j<n;j++)for(int k=0;k<n;k++){D uu=0,uv=0;for(int i=0;i<n;i++){uu+=A2[i]*M[i][j]*M[i][k];uv+=A3[i]*M[i][j]*M[i][k];}
   HH[j*m+k]=uu/lamb-gu[j]*gu[k]-a*((j==k)-2*u[j]*u[k])-u[j]*u[k];HH[j*m+n+k]=uv/lamb-gu[j]*gv[k];HH[(n+k)*m+j]=HH[j*m+n+k];HH[(n+j)*m+n+k]=-gv[j]*gv[k]-((j==k)-2*vv[j]*vv[k])-vv[j]*vv[k];}
  // restrict to free coordinates, solve (-H) x = gs by Cholesky
  vector<int>id;for(int j=0;j<n;j++)if(fr[j])id.push_back(j);for(int j=0;j<n;j++)id.push_back(n+j);int r=id.size();vector<D>L(r*r,0),x(r);
  for(int i=0;i<r;i++)for(int j=0;j<=i;j++){D z=-HH[id[i]*m+id[j]];for(int k=0;k<j;k++)z-=L[i*r+k]*L[j*r+k];if(i==j){if(z<=0)return NAN;L[i*r+i]=sqrt(z);}else L[i*r+j]=z/L[j*r+j];}
  D qf=0;for(int i=0;i<r;i++){D z=gs[id[i]];for(int k=0;k<i;k++)z-=L[i*r+k]*x[k];x[i]=z/L[i*r+i];qf+=x[i]*x[i];}
  return Gss+qf;}
};
