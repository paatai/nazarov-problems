// Curated by Paata Ivanisvili. N131, line E: elimination step (Q3) of LEVELS_ONLY_E.md. argv: M H table h mbar
#include <stdio.h>
#include <stdlib.h>
#include "lev3.h"
static double mu[5000],Ph[5000]; static int K; static double rho; static long nev=0,off=0,tot=0;
static double Phi(double m){ if(m<=0) return 0; int k=0; while(k<K&&mu[k]<m*(1-1e-12)) k++; if(mu[k]<m*(1-1e-12)) return 1e9; return Ph[k]; }
static double mid(double y2,double y1,double l,double r){ double L[3],G[2],w[4]; int n=0,i=0; double x=1-y1-y2; if(y2>1e-12&&l>1e-12){L[0]=y2;G[0]=l;n=1;i=1;} else x+=y2; L[n]=x; if(y1>1e-12&&r>1e-12){G[n]=r;L[n+1]=y1;n+=2;} else {L[n]=x+y1;n+=1;} if(n==1) return 1; lev(n,L,G,w); nev++; return w[i]; }
static double Vc(double m2,double m1,double l,double r){ double b=mid(m2,m1,l,r); double b0=b; tot++; if(b>=rho) return b; for(double y2=m2;y2<.95;y2+=.05){ for(double y1=m1;y1+y2<.96;y1+=.05){ double v=mid(y2,y1,l,r); if(v>b)b=v; if(r<=1e-12)break; } if(l<=1e-12)break; } if(b>b0+1e-9)off++; return b; }
static double supl(double mj,double mi,double ri){ double LM=8; if(Vc(mj,mi,LM,ri)>=rho-1e-4) return 1e9; if(Vc(mj,mi,0,ri)<rho-1e-4) return -1; double a=1e-9,b=LM; if(Vc(mj,mi,a,ri)<rho-1e-4) return a; for(int t=0;t<34;t++){ double c=sqrt(a*b); if(Vc(mj,mi,c,ri)>=rho-1e-4)a=c; else b=c; } return b; }
int main(int c,char**v){ double M=atof(v[1]),H=atof(v[2]); FILE*f=fopen(v[3],"r"); double lam; if(fscanf(f,"%d %lf",&K,&lam)!=2) return 1; for(int k=0;k<=K;k++) if(fscanf(f,"%lf %lf",mu+k,Ph+k)!=2) return 1; fclose(f); double h=atof(v[4]),mb=atof(v[5]); if(lam>M/H*(1+1e-7)){printf("table is for lambda=%.4f > M/H=%.4f: not allowed\n",lam,M/H);return 1;}
  rho=1/H; double D0=1/M-1; int N=(int)(mb/h+1e-9); static double lo[200],up[200],g[400]; for(int i=0;i<=N;i++){lo[i]=0;up[i]=1e9;} for(int s=0;s<=N;s++) g[s]=D0-Phi(s*h);
  printf("M=%.3f H=%.3f lambda=%.4f (table %.4f) D0=%.4f rho=%.4f\n",M,H,M/H,lam,D0,rho); int done=0;
  for(int it=0;it<10&&!done;it++){ double u2[200],l2[200]; for(int j=0;j<=N;j++){ u2[j]=up[j]; if(j>0) for(int i=(it==0?0:1);i<=N;i++){ if(i>0&&lo[i]<=0)continue; double s=supl(j*h,i*h,i>0?lo[i]:0); if(s<u2[j])u2[j]=s; if(it==0)break; } }
    for(int j=1;j<=N;j++) if(u2[j]>u2[j-1])u2[j]=u2[j-1];
    for(int j=0;j<=N;j++){ l2[j]=lo[j]; for(int i=0;i+j<=N;i++){ double z=g[i+j]-u2[i]; if(z>l2[j])l2[j]=z; } } for(int j=N-1;j>=0;j--) if(l2[j]<l2[j+1])l2[j]=l2[j+1];
    double ch=0; for(int j=0;j<=N;j++){ if(u2[j]<l2[j]){done=1;printf("  round %d: contradiction at m=%.3f: lower %.5f > upper %.5f\n",it,j*h,l2[j],u2[j]);break;} ch+=fabs(l2[j]-lo[j]); lo[j]=l2[j];up[j]=u2[j]; } if(!done&&ch<1e-7){printf("  no contradiction (stationary after %d rounds)\n",it);break;} }
  printf("  result: %s; evaluations %ld; maximum not at the corner in %ld of %ld cases\n",done?"PROVED":"open",nev,off,tot); return 0; }
