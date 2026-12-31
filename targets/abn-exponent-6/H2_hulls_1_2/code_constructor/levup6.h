// Curated by Paata Ivanisvili. N131, line E: UPPER BOUNDS for levels 2max u_T on the blocks of a union T of n <= 6 intervals, with an a posteriori error bound.
// Method. For any real polynomial P = prod(x-c_j)+sum q_j prod_{l!=j}(x-c_l) (monic) let h = Re int P/sqrt(prod (z-a_j)(z-b_j)) dz: harmonic in the half-plane, dh/dn = 0 on T,
// constant on the components of R\T with the values 0, r_1, r_1+r_2, ..., r_j = int over block j. u_T-h is bounded and harmonic, dn = 0 on T, so |u_T-h| <= max |r_1+...+r_j| (maximum principle).
// Hence level_i <= 2 max_x |int_{a_i}^x| + 4 sum|r_j|. q_j is computed approximately (linear system); the r_j are integrated again.
// Quadrature: x = a+L sin^2(phi), panels graded towards a neighbour at distance d (first panel <= .7 sqrt(d/L), then doubling), 10 point Gauss-Legendre.
// In each panel the integrand is analytic in the Bernstein ellipse with rho = 5 and there at most 40 times the bound A below, so the relative quadrature error is < 40*(64/15)*5^-20/(1-1/25) < 2e-12;
// (n <= 3; for n = 4, 5 the factor 40 is replaced by 1000 and ERR = 1e-10). Rounding errors: < 300 operations of positive terms per node, < 1e-13 relative to A. Both are covered by ERR*A_j, A_j = int (|prod|+sum|q||prod|)/sqrt|R|, ERR = 4e-12.
#ifndef LEVUP_H
#define LEVUP_H
#include <math.h>
#include <string.h>
#define NB 6
#define ERR (s.n<=3?4e-12:1e-10)
static const double GX[10]={-0.9739065285171717,-0.8650633666889845,-0.6794095682990244,-0.4333953941292472,-0.1488743389816312,0.1488743389816312,0.4333953941292472,0.6794095682990244,0.8650633666889845,0.9739065285171717};
static const double GW[10]={0.0666713443086881,0.1494513491505806,0.2190863625159820,0.2692667193099963,0.2955242247147529,0.2955242247147529,0.2692667193099963,0.2190863625159820,0.1494513491505806,0.0666713443086881};
static long NEV=0;
static int panels(double L,double dl,double dr,double*p){ int n=0; double h=M_PI/4; double sl=dl<1e8?.7*sqrt(dl/L):1,sr=dr<1e8?.7*sqrt(dr/L):1; double t[80]; int k=0; double z=h; while(z>sl&&k<70){t[k++]=z;z*=.5;} t[k++]=z; p[n++]=0; for(int i=k-1;i>=0;i--)p[n++]=t[i];
  k=0; z=h; while(z>sr&&k<70){t[k++]=z;z*=.5;} t[k++]=z; for(int i=1;i<k;i++)p[n++]=M_PI/2-t[i]; p[n++]=M_PI/2; return n; }
typedef struct {int n; double L[NB],G[NB],q[NB];} Set;
static void node(const Set*s,int i,double ph,double*v,double*abv){ double sn=sin(ph),co=cos(ph); double xl=s->L[i]*sn*sn,xr=s->L[i]*co*co,R=1,d[NB]; double e=0; d[i]=xl-.5*s->L[i];
  for(int j=i-1;j>=0;j--){ e+=s->G[j]; R*=(xl+e)*(xl+e+s->L[j]); d[j]=xl+e+.5*s->L[j]; e+=s->L[j]; } e=0; for(int j=i+1;j<s->n;j++){ e+=s->G[j-1]; R*=(xr+e)*(xr+e+s->L[j]); d[j]=-(xr+e+.5*s->L[j]); e+=s->L[j]; }
  double p=1; for(int j=0;j<s->n;j++)p*=d[j]; double a=fabs(p); for(int j=0;j<s->n;j++){ double z=s->q[j]; for(int l=0;l<s->n;l++) if(l!=j) z*=d[l]; p+=z; a+=fabs(z); } double w=2/sqrt(R); *v=p*w; *abv=a*w; }
static double levup(int n,const double*L,const double*G,int want){ NEV++; Set s; s.n=n; for(int i=0;i<n;i++){s.L[i]=L[i];s.G[i]=i<n-1?G[i]:0;s.q[i]=0;} if(n==1) return L[0];
  double A[NB][NB+1]; double pp[NB][150]; int np[NB];
  for(int i=0;i<n;i++){ double dl=i>0?G[i-1]:1e9,dr=i<n-1?G[i]:1e9; np[i]=panels(L[i],dl,dr,pp[i]); for(int j=0;j<=n;j++)A[i][j]=0;
    for(int q=0;q<np[i]-1;q++){ double c=.5*(pp[i][q]+pp[i][q+1]),h=.5*(pp[i][q+1]-pp[i][q]); for(int k=0;k<10;k++){ double ph=c+h*GX[k]; double sn=sin(ph),co=cos(ph); double xl=L[i]*sn*sn,xr=L[i]*co*co,R=1,d[NB],e=0; d[i]=xl-.5*L[i]; for(int j=i-1;j>=0;j--){ e+=G[j]; R*=(xl+e)*(xl+e+L[j]); d[j]=xl+e+.5*L[j]; e+=L[j]; } e=0; for(int j=i+1;j<n;j++){ e+=G[j-1]; R*=(xr+e)*(xr+e+L[j]); d[j]=-(xr+e+.5*L[j]); e+=L[j]; }
        double W=2*GW[k]*h/sqrt(R),full=1; for(int j=0;j<n;j++)full*=d[j]; A[i][n]-=W*full; for(int j=0;j<n;j++){ double z=1; for(int l=0;l<n;l++) if(l!=j) z*=d[l]; A[i][j]+=W*z; } } } }
  for(int i=0;i<n;i++){ double mx=0; for(int j=0;j<n;j++) if(fabs(A[i][j])>mx)mx=fabs(A[i][j]); for(int j=0;j<=n;j++)A[i][j]/=mx; }
  for(int i=0;i<n;i++){ int p=i; for(int r=i+1;r<n;r++) if(fabs(A[r][i])>fabs(A[p][i]))p=r; if(p!=i) for(int c=0;c<=n;c++){double t=A[i][c];A[i][c]=A[p][c];A[p][c]=t;} for(int r=0;r<n;r++) if(r!=i){ double f=A[r][i]/A[i][i]; for(int c=i;c<=n;c++) A[r][c]-=f*A[i][c]; } }
  for(int i=0;i<n;i++) s.q[i]=A[i][n]/A[i][i];
  double err=0,best=0; for(int i=0;i<n;i++){ double S=0,AA=0; double run=0; for(int q=0;q<np[i]-1;q++){ double lo=pp[i][q],hi=pp[i][q+1],c=.5*(lo+hi),h=.5*(hi-lo),I=0,Ia=0; for(int k=0;k<10;k++){double v,a; node(&s,i,c+h*GX[k],&v,&a); I+=GW[k]*h*v; Ia+=GW[k]*h*a;}
        if(i==want){ double v0,v1,a; node(&s,i,lo,&v0,&a); node(&s,i,hi,&v1,&a); if(v0*v1<=0){ double x=lo,y=hi; for(int t=0;t<60;t++){ double m=.5*(x+y),vm; node(&s,i,m,&vm,&a); if(vm*v0>0)x=m; else y=m; } double c2=.5*(lo+x),h2=.5*(x-lo),I2=0; for(int k=0;k<10;k++){double v; node(&s,i,c2+h2*GX[k],&v,&a); I2+=GW[k]*h2*v;} if(fabs(run+I2)>best)best=fabs(run+I2); } if(fabs(run)>best)best=fabs(run); }
        run+=I; S+=I; AA+=Ia; } err+=fabs(S)+ERR*AA; }
  return 2*best+4*err; }
#endif
