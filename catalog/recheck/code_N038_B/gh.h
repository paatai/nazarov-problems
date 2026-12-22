// growth constants of a law by iteration of interval operators on step functions (cells c=[c/Nx,(c+1)/Nx], even functions)
#pragma once
#include "cert.h"
// lower iterate. val[c] lower bound on cell c (c<Nx-1); on the last cell the function is >= sl*(1-|x|). One step.
// index ranges for y in [4xa+s.a, 4xb+s.b]; contributions vanish unless the whole range lies in (-1,1)
struct Rng{int a,b;bool ok;};
inline void lowstep(const V&f,double sl,V&g,double&sl2,const Law&L,const Sh&s){ int Nx=f.size(); double h=1.0/Nx; static V F; F.resize(2*Nx); for(int c=0;c<Nx;c++){F[Nx+c]=f[c];F[Nx-1-c]=f[c];} // f[Nx-1] must be 0 here
  RDn r; for(int c=0;c<Nx;c++){ double xa=c*h,xb=(c+1)*h,t=0; for(int e=0;e<9;e++){ double lo=4*xa+s.a[e],hi=4*xb+s.b[e]; if(lo<=-1||hi>=1) continue; int a=(int)floor(lo*Nx)+Nx,b=(int)ceil(hi*Nx)-1+Nx; double m=F[a]; for(int k=a+1;k<=b;k++) m=min(m,F[k]); t+=4*L.lo[e]*m; } g[c]=t; }
  double m=min(f[Nx-2],min(f[Nx-3],f[Nx-4])); double A=16*L.lo[0]*sl, B=4*L.lo[0]*m*Nx; sl2=min(A,B); g[Nx-1]=0; }
inline void upstep(const V&f,V&g,const Law&L,const Sh&s){ int Nx=f.size(); double h=1.0/Nx; static V F; F.resize(2*Nx); for(int c=0;c<Nx;c++){F[Nx+c]=f[c];F[Nx-1-c]=f[c];}
  RUp r; for(int c=0;c<Nx;c++){ double xa=c*h,xb=(c+1)*h,t=0; for(int e=0;e<9;e++){ double lo=4*xa+s.a[e],hi=4*xb+s.b[e]; if(lo>=1||hi<=-1) continue; int a=max(0,(int)floor(lo*Nx)+Nx),b=min(2*Nx-1,(int)ceil(hi*Nx)-1+Nx); double m=F[a]; for(int k=a+1;k<=b;k++) m=max(m,F[k]); t+=4*L.hi[e]*m; } g[c]=t; } }
// returns K_-=min ratio after n further steps, K_+ = max ratio
inline void growth(const Law&L,const Sh&s,int Nx,int m,int n,double&Km,double&Kp){ V f(Nx),g(Nx); double h=1.0/Nx,sl=2,sl2; for(int c=0;c<Nx;c++) f[c]=min(1.0,2*(1-(c+1)*h)); f[Nx-1]=0;
  for(int i=0;i<m;i++){ lowstep(f,sl,g,sl2,L,s); f.swap(g); sl=sl2; } V f0=f; double s0=sl; for(int i=0;i<n;i++){ lowstep(f,sl,g,sl2,L,s); f.swap(g); sl=sl2; }
  { RDn r; Km=sl/s0; for(int c=0;c<Nx-1;c++){ if(!(f0[c]>0)){Km=0;break;} volatile double z=f[c]/f0[c]; Km=min(Km,(double)z);} }
  for(int c=0;c<Nx;c++) f[c]=1; for(int i=0;i<m;i++){ upstep(f,g,L,s); f.swap(g);} f0=f; for(int i=0;i<n;i++){ upstep(f,g,L,s); f.swap(g);} 
  { RUp r; Kp=0; for(int c=0;c<Nx;c++){ if(!(f0[c]>0)){Kp=1e300;break;} volatile double z=f[c]/f0[c]; Kp=max(Kp,(double)z);} } }
