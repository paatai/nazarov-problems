// Curated by Paata Ivanisvili
// Numerical exploration (floating point, no proof): d=1, eps=+-1. Level scheme: W_k(a,b), slopes p_k, g=W_0.
// type 0: splittings with grid midpoints only (lower type); type 1: also half-grid midpoints with linear interpolation (upper type).
#include <bits/stdc++.h>
using namespace std; typedef vector<double> V;
int main(int c,char**v){ double Q=atof(v[1]),h=atof(v[2]),B=atof(v[3]); int type=atoi(v[4]); double th=atof(v[5]),pmin=atof(v[6]); int maxit=c>7?atoi(v[7]):400;
 int N=(int)lround(B/h),n=N+1; V p={0}; for(double x=pmin;x<1-1e-12;x*=th)p.push_back(x); p.push_back(1); int L=p.size();
 vector<V> W(L,V(n*n)); auto X=[&](int i,int j){return fabs(i-j)*h/2;};
 for(int k=0;k<L;k++)for(int i=0;i<n;i++)for(int j=0;j<n;j++){double hi=max(i,j),lo=min(i,j),t=hi>0?lo/hi:0; W[k][i*n+j]=max(Q*(1-t-p[k]),(1-t-p[k]))-X(i,j); if(i==j)W[k][i*n+j]=max(W[k][i*n+j],-p[k]); if(lo==0)W[k][i*n+j]=Q*(1-p[k])-X(i,j);}
 vector<int> st(n); auto hull=[&](V&w)->double{ double ch=0; for(int j=1;j<n;j++){ double*f=&w[j*n]; int m=0; // line with fixed first index j, moving second index; symmetric function
   for(int i=0;i<n;i++){ while(m>=2){int a=st[m-2],b=st[m-1]; if((f[b]-f[a])*(i-a)<=(f[i]-f[a])*(b-a))m--; else break;} st[m++]=i;}
   for(int s=0;s+1<m;s++){int a=st[s],b=st[s+1]; double sl=(f[b]-f[a])/(b-a); for(int i=a+1;i<b;i++){double y=f[a]+sl*(i-a); if(y>f[i]+1e-15){ch=max(ch,y-f[i]); f[i]=y;}}} }
   for(int i=0;i<n;i++)for(int j=0;j<i;j++){double y=max(w[i*n+j],w[j*n+i]); w[i*n+j]=w[j*n+i]=y;} return ch;};
 V&g=W[0]; V phi(n); double T0=clock(); int it; double ch=1;
 for(it=0;it<maxit&&ch>1e-9;it++){ ch=0;
  for(int k=0;k<L;k++){ if(k)for(int i=0;i<n*n;i++)W[k][i]=max(W[k][i],g[i]-p[k]*Q); for(int s=0;s<60;s++){double e=hull(W[k]); if(k==0)ch=max(ch,e); if(e<1e-10)break;} }
  V add(n*n,0); for(int j=1;j<n;j++){ double*f=&g[j*n]; double best=-1; for(int i=0;i<n;i++)best=max(best,f[i]); if(best<=1e-12)continue;
   for(int ip=0;ip<n;ip++){ if(f[ip]<=0)continue; double q=f[ip]/Q; int k=upper_bound(p.begin(),p.end(),q)-p.begin()-1; if(k>=L-1)k=L-2; double tau=(q-p[k])/(p[k+1]-p[k]); const double*A=&W[k][j*n],*D=&W[k+1][j*n]; double c0=.5*f[ip]+.5*q*Q;
    for(int im=0;im<n;im++){ double val=c0+.5*((1-tau)*A[im]+tau*D[im]); int s=ip+im; if(!(s&1)){int m=s/2; double d=val-f[m]; if(d>0)add[j*n+m]=max(add[j*n+m],d);} else if(type){int m=s/2; double d=val-.5*(f[m]+f[m+1]); if(d>0){add[j*n+m]=max(add[j*n+m],d);add[j*n+m+1]=max(add[j*n+m+1],d);}} } } }
  for(int j=1;j<n;j++)for(int i=1;i<n;i++){double d=max(add[j*n+i],add[i*n+j]); if(d>0){g[j*n+i]+=d;} ch=max(ch,d);} for(int i=0;i<n;i++)for(int j=0;j<i;j++){double y=max(g[i*n+j],g[j*n+i]);g[i*n+j]=g[j*n+i]=y;} }
 double cz=0; for(int i=0;i<n;i++)if(g[i*n+i]>1e-7)cz=i*h; printf("Q=%.3f h=%.4f B=%.1f type=%d L=%d it=%d ch=%.1e  last c with g(c,c)>0: %.4f  time %.0fs\n",Q,h,B,type,L,it,ch,cz,(clock()-T0)/CLOCKS_PER_SEC);
 printf("   c: g(c,c)  "); for(double c0:{2.,3.,3.6,4.,4.2,4.4,4.5}){int i=lround(c0/h); if(i<n)printf(" %.1f:%.5f",c0,g[i*n+i]);} puts(""); }
