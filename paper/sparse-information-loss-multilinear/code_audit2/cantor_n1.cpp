// Curated by Paata Ivanisvili
// audit 2: n=1, m=2, complete weights of Sections 8.3 (ex=c) and 8.4 (ex=d) on all nodes, peaks and exterior.
// Norm L^r(w)xL^r(w)->L^p(w), r=2p, of the separated part S of (8.4), estimated from below by alternating maximization.
// ker 0: R^(1), z1/|z|^3 (odd);  ker 1: |z1|/|z|^3 (even, no cancellation).  Also the sparse form for the test function of the paper.
#include <cstdio>
#include <cmath>
#include <vector>
#include <cstdlib>
#include <algorithm>
#include <omp.h>
using namespace std; typedef vector<double> V;
int main(int argc,char**argv){
 char ex=argv[1][0]; double p=atof(argv[2]); int J=atoi(argv[3]),L=atoi(argv[4]),ker=atoi(argv[5]),q=argc>6?atoi(argv[6]):2,its=argc>7?atoi(argv[7]):12;
 double r=2*p,rp=r/(r-1),pp=p/(p-1),lam=pow(2,-L),JL=J*L; double s=max(2.0,pp),chi=pow(J,1/s),target=ex=='c'?pow(chi,-rp):pow(J,-p/2);
 int i0=5; while(pow(2,4-i0)>target)i0++; double del=pow(2,4-i0);
 V x,dx,w,sg; vector<int> nd,par; vector<double> f0; // f0: test function
 auto newnode=[&](int pa){par.push_back(pa);return (int)par.size()-1;};
 auto add=[&](double c,double a,double b,int node,double om,double G,double t){ // cell c+[a,b]
   double W=(ex=='c')?om*pow(G,-(r-1)):pow(om,-(r-1))*G, S=pow(W,-1/(r-1)); x.push_back(c+(a+b)/2);dx.push_back(fabs(b-a));w.push_back(W);sg.push_back(S);nd.push_back(node);f0.push_back(t);};
 int root=newnode(-1);
 struct W_{int k;double c;int node;}; vector<W_> st={{0,0.0,root}};
 for(int e=0;e<4;e++)for(int h=0;h<q;h++)for(int sgn=-1;sgn<=1;sgn+=2){double a=.5*pow(2,e+(double)h/q),b=.5*pow(2,e+(double)(h+1)/q);add(0,sgn*a,sgn*b,e==0?root:-5,1/JL,1,0);}
 double peakS=0; while(!st.empty()){ W_ I=st.back();st.pop_back(); int k=I.k; double lk=pow(lam,k),pk=pow(2,-k);
  if(k==J){ for(int h=0;h<2*q;h++)add(I.c,lk*(-.5+h/(2.*q)),lk*(-.5+(h+1)/(2.*q)),I.node,2*pk/(.5*lk),1,ex=='d'?1:0); continue; }
  auto om=[&](double d){double u=1/(JL*d);if(k==J-1)u=max(u,.5*lam*lk/(d*d));return pk*u;};
  bool pks=k<=J-2;
  for(int sgn=-1;sgn<=1;sgn+=2){ for(int h=0;h<q;h++){double a=.375+.125*h/q,b=.375+.125*(h+1)/q,m=(a+b)/2;add(I.c,sgn*a*lk,sgn*b*lk,I.node,om((m-.25)*lk),1,ex=='d'?1:0);}
   double lo=pks?1./16:0; for(int h=0;h<q;h++){double a=lo+(.125-lo)*h/q,b=lo+(.125-lo)*(h+1)/q,m=(a+b)/2;add(I.c,sgn*a*lk,sgn*b*lk,I.node,om((.25-m)*lk),1,ex=='d'?1:0);} }
  if(pks){int pa=I.node; double ps=0; size_t first=x.size(); for(int i=4;i<=i0;i++){int nn=newnode(pa);pa=nn; double R=pow(2,-i);
    for(int sgn=-1;sgn<=1;sgn+=2) if(i<i0){for(int h=0;h<q;h++){double a=R*(.5+.5*h/q),b=R*(.5+.5*(h+1)/q),m=(a+b)/2,G=pow(max(16*m,del),-2);add(I.c,sgn*a*lk,sgn*b*lk,nn,om((.25-m)*lk),G,-1);}}
      else add(I.c,0,sgn*R*lk,nn,om(.25*lk),pow(del,-2),-1); }
   for(size_t u=first;u<x.size();u++)ps+=sg[u]*dx[u]; for(size_t u=first;u<x.size();u++)f0[u]=ex=='c'?pow(pk/(J*ps),1/r):1; if(k==0)peakS=ps; }
  for(int v=-1;v<=1;v+=2){double c=I.c+.25*v*lk;int pa=I.node;for(int i=3;i<=L;i++){int nn=newnode(pa);pa=nn;double R=pow(2,-i);
    for(int sgn=-1;sgn<=1;sgn+=2)for(int h=0;h<q;h++){double a=R*(.5+.5*h/q),b=R*(.5+.5*(h+1)/q),m=(a+b)/2;add(c,sgn*a*lk,sgn*b*lk,nn,om(m*lk),1,ex=='d'?1:0);}}
    st.push_back({k+1,c,newnode(pa)});} }
 int n=x.size(); vector<char> nr_(n*(size_t)n,0); for(int i=0;i<n;i++)for(int a=0;a<n;a++){int u=nd[i],v=nd[a];if(u==v||(u>=0&&v>=0&&(par[u]==v||par[v]==u)))nr_[i*(size_t)n+a]=1;}
 auto norm=[&](const V&f,double e){double S=0;for(int i=0;i<n;i++)S+=pow(fabs(f[i]),e)*w[i]*dx[i];return pow(S,1/e);};
 // K(x_i-y_a,x_i-y_b) summed against G (slot b) with the local triples removed; slot 1 is a, slot 2 is b
 auto ev=[&](int mode,const V&A,const V&B,V&O){ // mode0: O[x]=sum K f1(A) f2(B); mode1: O[a]=sum_x h(A) f2(B); mode2: O[b]=sum_x h(A) f1(B)
  #pragma omp parallel for schedule(dynamic,8)
  for(int o=0;o<n;o++){double S=0;for(int u=0;u<n;u++){double c=A[u];if(c==0)continue;double t=0;
    for(int v=0;v<n;v++){int i,a,b;if(mode==0){i=o;a=u;b=v;}else if(mode==1){i=u;a=o;b=v;}else{i=u;a=v;b=o;} double z1=x[i]-x[a],z2=x[i]-x[b],R2=z1*z1+z2*z2+1e-300,K=(ker?fabs(z1):z1)/(R2*sqrt(R2)); t+=(nr_[i*(size_t)n+a]&nr_[i*(size_t)n+b])?0.0:K*B[v];}
    S+=t*c;}O[o]=S;}};
 double best=0;for(int sd=0;sd<2;sd++){srand(sd+1);V f(n),g(n),T(n),H(n),A(n),B(n);for(int i=0;i<n;i++){double t=f0[i]>0?f0[i]:0.05;f[i]=sg[i]*t*(sd?(.3+rand()/(double)RAND_MAX):1);g[i]=f[i];}
  auto nz=[&](V&f){double N=norm(f,r);for(auto&t:f)t/=N;};nz(f);nz(g);double val=0,old=0;
  for(int it=0;it<its;it++){for(int i=0;i<n;i++){A[i]=f[i]*dx[i];B[i]=g[i]*dx[i];}ev(0,A,B,T);val=norm(T,p);for(int i=0;i<n;i++)H[i]=(T[i]>0?1:-1)*pow(fabs(T[i]),p-1)*w[i]*dx[i];
   ev(1,H,B,T);for(int i=0;i<n;i++)f[i]=(T[i]>0?1:-1)*pow(fabs(T[i]),rp-1)*sg[i];nz(f);for(int i=0;i<n;i++)A[i]=f[i]*dx[i];ev(2,H,A,T);for(int i=0;i<n;i++)g[i]=(T[i]>0?1:-1)*pow(fabs(T[i]),rp-1)*sg[i];nz(g);
   if(fabs(val-old)<1e-3*val)break;old=val;}
  best=max(best,val);}
 double pr=ex=='c'?J*pow(L,1/p)*chi:JL*JL,pA=ex=='c'?pr*chi:pr*sqrt(J)*pow(L,-1/p);
 printf("ex %c p %.2f J %d L %d ker %d cells %4d i0 %d  norm %10.4g  norm/N_* %8.4f  norm/A_* %8.4f\n",ex,p,J,L,ker,n,i0,best,best/pr,best/pA);fflush(stdout);
}
