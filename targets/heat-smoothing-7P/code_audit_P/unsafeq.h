// Curated by Paata Ivanisvili
#pragma once
static bool unsafeQ(const Prob&p,const D*w,D&mi){int n=p.n;D u[MX],U[MX],V[MX],v[MX];D nn=0;for(int i=0;i<n;i++){u[i]=w[i]*w[i];nn+=u[i]*u[i];}nn=sqrt(nn);bool act=false;for(int i=0;i<n;i++){u[i]/=nn;if(u[i]<1e-9)act=true;}
 for(int i=0;i<n;i++){D x=0;for(int j=0;j<n;j++)x+=p.M[i][j]*u[j];U[i]=x/p.sp[i];}D g[MX],q=0;for(int i=0;i<n;i++)g[i]=p.f[i]*pow(U[i],p.a)*p.sp[i];for(int i=0;i<n;i++){D x=0;for(int j=0;j<n;j++)x+=p.M[i][j]*g[j];v[i]=x;q+=x*x;}D lam=sqrt(q);for(int i=0;i<n;i++)v[i]/=lam;for(int i=0;i<n;i++){D x=0;for(int j=0;j<n;j++)x+=p.M[i][j]*v[j];V[i]=x/p.sp[i];}
 if(act){mi=-1;return true;}
 static thread_local D T[MX][MX],A[MX][MX],E[MX][MX],ev[MX];for(int i=0;i<n;i++)for(int j=0;j<n;j++){D x=0;for(int k=0;k<n;k++)x+=p.M[i][k]*p.f[k]*pow(U[k],p.a-1)*p.M[k][j];T[i][j]=x;}
 for(int i=0;i<n;i++)for(int j=0;j<n;j++){D x=0,y=0;for(int k=0;k<n;k++){x+=T[i][k]*T[k][j];y+=p.M[i][k]*p.f[k]*pow(U[k],p.a-2)*V[k]*p.M[k][j];}A[i][j]=(i==j)-p.a/(lam*lam)*x-(1-p.a)/lam*y;}
 // project out u : add large multiple
 for(int i=0;i<n;i++)for(int j=0;j<n;j++)A[i][j]+=u[i]*u[j]*(1+0.0);
 jac(n,A,E,ev);mi=1e9;for(int i=0;i<n;i++)mi=min(mi,ev[i]);return mi<0;}
