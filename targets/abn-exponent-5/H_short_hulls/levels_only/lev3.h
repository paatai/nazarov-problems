// Curated by Paata Ivanisvili. Levels 2max u_T on the blocks of a union of n <= 4 intervals; period equations, graded Gauss-Legendre panels (small gaps allowed).
#include <math.h>
#include <string.h>
#define NB 4
static const double GX[10]={-0.9739065285171717,-0.8650633666889845,-0.6794095682990244,-0.4333953941292472,-0.1488743389816312,0.1488743389816312,0.4333953941292472,0.6794095682990244,0.8650633666889845,0.9739065285171717};
static const double GW[10]={0.0666713443086881,0.1494513491505806,0.2190863625159820,0.2692667193099963,0.2955242247147529,0.2955242247147529,0.2692667193099963,0.2190863625159820,0.1494513491505806,0.0666713443086881};
// panel ends in phi for block of length L with neighbour distances dl, dr (x = a+L sin^2 phi)
static int panels(double L,double dl,double dr,double*p){ int n=0; double h=M_PI/4; double sl=dl<1e8?.7*sqrt(dl/L):1,sr=dr<1e8?.7*sqrt(dr/L):1; double t[80]; int k=0; double z=h; while(z>sl&&k<60){t[k++]=z;z*=.5;} t[k++]=z; p[n++]=0; for(int i=k-1;i>=0;i--)p[n++]=t[i];
  k=0; z=h; while(z>sr&&k<60){t[k++]=z;z*=.5;} t[k++]=z; for(int i=1;i<k;i++)p[n++]=M_PI/2-t[i]; p[n++]=M_PI/2; return n; }
static void lev(int n,const double*L,const double*G,double*w){ // w[i] = 2 max u on block i
  double a[NB],b[NB],mid[NB]; double x0=0; for(int i=0;i<n;i++){a[i]=x0;x0+=L[i];b[i]=x0;if(i<n-1)x0+=G[i];mid[i]=.5*(a[i]+b[i]);}
  double A[NB][NB+1]; double pp[NB][140]; int np[NB];
  for(int i=0;i<n;i++){ double dl=i>0?G[i-1]:1e9,dr=i<n-1?G[i]:1e9; np[i]=panels(L[i],dl,dr,pp[i]); for(int j=0;j<=n;j++)A[i][j]=0;
    for(int q=0;q<np[i]-1;q++){ double c=.5*(pp[i][q]+pp[i][q+1]),h=.5*(pp[i][q+1]-pp[i][q]); for(int k=0;k<10;k++){ double ph=c+h*GX[k],s=sin(ph),co=cos(ph); double xl=L[i]*s*s,xr=L[i]*co*co; double R=1; double d[NB]; for(int j=0;j<n;j++){ if(j<i){ double e=a[i]-b[j]; R*=(xl+e)*(xl+e+L[j]); d[j]=xl+e+.5*L[j]; } else if(j>i){ double e=a[j]-b[i]; R*=(xr+e)*(xr+e+L[j]); d[j]=-(xr+e+.5*L[j]); } else d[j]=xl-.5*L[i]; }
        double W=2*GW[k]*h/sqrt(R); double full=1; for(int j=0;j<n;j++)full*=d[j]; A[i][n]-=W*full; for(int j=0;j<n;j++){ double z=1; for(int l=0;l<n;l++) if(l!=j) z*=d[l]; A[i][j]+=W*z; } } } }
  for(int i=0;i<n;i++){ double mx=0; for(int j=0;j<n;j++) if(fabs(A[i][j])>mx)mx=fabs(A[i][j]); for(int j=0;j<=n;j++)A[i][j]/=mx; }
  for(int i=0;i<n;i++){ int p=i; for(int r=i+1;r<n;r++) if(fabs(A[r][i])>fabs(A[p][i]))p=r; if(p!=i) for(int c=0;c<=n;c++){double t=A[i][c];A[i][c]=A[p][c];A[p][c]=t;} for(int r=0;r<n;r++) if(r!=i){ double f=A[r][i]/A[i][i]; for(int c=i;c<=n;c++) A[r][c]-=f*A[i][c]; } }
  double qq[NB]; for(int i=0;i<n;i++) qq[i]=A[i][n]/A[i][i];
  for(int i=0;i<n;i++){ double s=0,best=0; // running integral, maximum over panel ends, then refinement inside the panel of sign change
    for(int q=0;q<np[i]-1;q++){ double lo=pp[i][q],hi=pp[i][q+1]; 
      #define PV(ph,v) { double s_=sin(ph),c_=cos(ph); double xl=L[i]*s_*s_,xr=L[i]*c_*c_; double R=1,d[NB]; for(int j=0;j<n;j++){ if(j<i){ double e=a[i]-b[j]; R*=(xl+e)*(xl+e+L[j]); d[j]=xl+e+.5*L[j]; } else if(j>i){ double e=a[j]-b[i]; R*=(xr+e)*(xr+e+L[j]); d[j]=-(xr+e+.5*L[j]); } else d[j]=xl-.5*L[i]; } v=1; for(int j=0;j<n;j++)v*=d[j]; for(int j=0;j<n;j++){ double z=qq[j]; for(int l=0;l<n;l++) if(l!=j) z*=d[l]; v+=z; } v*=2/sqrt(R); }
      double v0,v1; PV(lo,v0); PV(hi,v1); double c=.5*(lo+hi),h=.5*(hi-lo),I=0; if(v0*v1<0){ double x=lo,y=hi; for(int t=0;t<50;t++){ double m=.5*(x+y),vm; PV(m,vm); if(vm*v0>0)x=m; else y=m; } double c2=.5*(lo+x),h2=.5*(x-lo),I2=0; for(int k=0;k<10;k++){double v; PV(c2+h2*GX[k],v); I2+=GW[k]*h2*v;} if(fabs(s+I2)>best)best=fabs(s+I2); }
      for(int k=0;k<10;k++){double v; PV(c+h*GX[k],v); I+=GW[k]*h*v;} s+=I; if(fabs(s)>best&&q<np[i]-2)best=fabs(s); }
    w[i]=2*best; } }
