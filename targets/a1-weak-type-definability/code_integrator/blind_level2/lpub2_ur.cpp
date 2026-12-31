// Curated by Paata Ivanisvili
// Upper bound for P[pi](theta) by a supersolution of (LP). Input: nodal values of a lattice majorant.
// file: M n lev V ; then for i=1..N: Zb[i][k]=Z(u_i,v_k)/v_k, k=0..M, v_k=2^-lev(1/2+k/(2M)); u-lattice x_1..x_N as below
// pi_t(x)=Z(t,v)/v-A(t)log2(1/v), Z affine in t on cells plus bump*l(1-l)du^2*L_V(v)  (bump=0/1)
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <vector>
#include <algorithm>
using namespace std; typedef vector<double> Vd;
int M,n,lev,N,bump; double VV; Vd x; vector<Vd> Zb; Vd Lb,lv;
static inline double A(double t){return t*(1-t);}
double LV(double v){ if(v>=VV) return 0; double m=1; double s=0; while(v<VV/2){ s+=m*v; v*=2; m*=0.5; } return s+m*(VV-v); }
int Nc; Vd ca,cb; vector<Vd> za,zb2,bp;
int main(int c,char**a){ FILE*f=fopen(a[1],"r"); double th=log2(atof(a[2])); double hr=atof(a[3]); int mr=atoi(a[4]); double marC=c>5?atof(a[5]):100;
  // file: M lev Ncells ; cells from the right (t=1) to the left: ua ub, za[0..M], zb[0..M], bump[0..M] (values of Z/v)
  if(fscanf(f,"%d %d %d",&M,&lev,&Nc)!=3) return 1; ca.resize(Nc); cb.resize(Nc); za.assign(Nc,Vd(M+1)); zb2=za; bp=za;
  for(int q=0;q<Nc;q++){ if(fscanf(f,"%lf %lf",&ca[q],&cb[q])!=2) return 1; for(auto*p:{&za[q],&zb2[q],&bp[q]}) for(int k=0;k<=M;k++) if(fscanf(f,"%lf",&(*p)[k])!=1) return 1; } fclose(f);
  n=(int)ceil(-log2(ca[Nc-1])-1e-9);
  // eta nodes: eta = v_k 2^(theta+m): fractional position k=0..M-1, m from mlo..mhi
  int mlo=-2*n-4+lev, mhi=lev+24; int NE=(mhi-mlo)*M; Vd eta(NE+1),J(NE+1),LE(NE+1); for(int m=mlo;m<mhi;m++) for(int k=0;k<M;k++){ int e=(m-mlo)*M+k; eta[e]=ldexp(0.5+k/(2.0*M),-lev)*pow(2.0,th+m); LE[e]=th+m; } eta[NE]=eta[NE-M]*2; LE[NE]=LE[NE-M]+1;
  int Lr=3*n+4,Ur=(c>6?atoi(a[6]):10); int R=(Lr+Ur)*mr+1; Vd rho(R+1),K(R+1,0.0),K1,s0(R+1),s1(R+1); rho[0]=0; for(int k=1;k<=R;k++) rho[k]=pow(2.0,(double)(k-1)/mr-Lr);
  auto Kr=[&](const Vd&K,double r){ if(r<=0) return K[0]; if(r>=rho[R]) return K[R]; if(r<rho[1]) return K[0]+(K[1]-K[0])*r/rho[1]; int k=1+(int)floor((log2(r)+Lr)*mr); if(k<1)k=1; if(k>R-1)k=R-1; while(k>1&&rho[k]>r)k--; while(k<R-1&&rho[k+1]<r)k++; return K[k]+(K[k+1]-K[k])*(r-rho[k])/(rho[k+1]-rho[k]); };
  int cell; double la,du; Vd zt(M+1);
  auto Hnode=[&](double t,int e){ int k=e%M; return eta[e]*(zt[k]-A(t)*LE[e]); };
  vector<double> hx,hy; double worstconv=0;
  auto rates=[&](double t,const Vd&K,Vd&s){ double At=A(t); for(int k=0;k<=M;k++) zt[k]=za[cell][k]*(1-la)+zb2[cell][k]*la+la*(1-la)*du*du*bp[cell][k];
    double eL=t*t/4; int i0=lower_bound(eta.begin(),eta.end(),eL)-eta.begin();
    for(int e=NE;e>=i0;e--){ if(e+M>NE){ double S=0,m=0.5,ee=eta[e]; for(;;){ double r=t*(2*ee-t*t/2); if(r>=rho[R]){ S+=2*m*K[R]; break;} S+=m*Kr(K,r); m*=0.5; ee*=2; } J[e]=Hnode(t,e)-At*t*t/2+t*S; } else { double r=t*(2*eta[e]-t*t/2); J[e]=0.5*J[e+M]+0.5*(r*(1-t)+t*Kr(K,r)); } }
    // left end: H is affine between nodes
    double Hl; { double p=log2(eL)-th; int m=(int)floor(p+lev+1e-15); double w=eL/pow(2.0,th+m)*ldexp(1.0,lev); /* w in [1,2)->shift */ while(w>=1){ w/=2; m++; } while(w<0.5){ w*=2; m--; } double q=(w-0.5)*2*M; int k=(int)floor(q); if(k>M-1)k=M-1; double fr=q-k; double v0=ldexp(0.5+k/(2.0*M),-lev),v1=ldexp(0.5+(k+1)/(2.0*M),-lev); double g=pow(2.0,th+m); Hl=(1-fr)*g*v0*(zt[k]-At*(th+m))+fr*g*v1*(zt[k+1]-At*(th+m)); }
    double S=0,m=0.5,ee=eL; for(;;){ double r=t*(2*ee-t*t/2); if(r>=rho[R]){ S+=2*m*K[R]; break;} S+=m*Kr(K,r); m*=0.5; ee*=2; } double Jl=Hl-At*t*t/2+t*S;
    hx.clear(); hy.clear(); auto push=[&](double X,double Y){ while(hx.size()>=2){ size_t q=hx.size(); if((hy[q-1]-hy[q-2])*(X-hx[q-2])<=(Y-hy[q-2])*(hx[q-1]-hx[q-2])){hx.pop_back();hy.pop_back();} else break; } hx.push_back(X); hy.push_back(Y); };
    push(eL,Jl); for(int e=i0;e<=NE;e++) push(eta[e],J[e]);
    size_t p=0; for(int k=0;k<=R;k++){ double cr=rho[k]*(1-t)+t*K[k]; while(p+1<hx.size() && (hy[p+1]-cr)*hx[p]>=(hy[p]-cr)*hx[p+1]) p++; s[k]=(hy[p]-cr)/hx[p]; } };
  double t=1; cell=0; du=cb[0]-ca[0]; la=1; rates(1.0,K,s0); double tot=0,mtot=0; int steps=0; double tmin=ca[Nc-1]; Vd sg0=s0,sg1; double maxneg=0;
  for(cell=0;cell<Nc;cell++){ double ub=cb[cell],ua=ca[cell]; du=ub-ua; if(cell>0){ la=1; rates(ub,K,s0); for(int k=0;k<=R;k++) sg0[k]=max(sg0[k],s0[k]); } int p=(int)ceil(log(ub/ua)/hr); double h=(ub-ua)/p; for(int q=0;q<p;q++){ double t0=ub-q*h,t1=(q==p-1)?ua:ub-(q+1)*h; double hh=t0-t1; double mar=hh*hh/8*marC/t1*(2+log2(1/t1))+1e-12; la=(t1-ua)/du; sg1=sg0; double prev=0; for(int it=0;it<4;it++){ K1=K; for(int k=0;k<=R;k++) K1[k]+=hh/2*(sg0[k]+sg1[k]); rates(t1,K1,s1); prev=0; for(int k=0;k<=R;k++){ double nw=s1[k]+mar; prev=max(prev,fabs(nw-sg1[k])); sg1[k]=nw; } } 
      // final: sg1 raised by Lipschitz bound for the last change
      double ex=8/t1*hh*prev; for(int k=0;k<=R;k++) sg1[k]+=2*ex; for(int k=0;k<=R;k++) K[k]+=hh/2*(sg0[k]+sg1[k]); sg0=sg1; mtot+=hh*(mar+2*ex); steps++; 
      if(steps%50==0) for(int k=2;k<R;k++){ double d=(K[k+1]-K[k])/(rho[k+1]-rho[k])-(K[k]-K[k-1])/(rho[k]-rho[k-1]); double w=-d*(rho[k+1]-rho[k-1])/4; if(w>worstconv)worstconv=w; } } }
  double tail=6*tmin*tmin*(1+1.5*log2(1/tmin)+0.75/log(2.0));
  printf("theta %.6f steps %d  6K_0(x1)=%.8f  tail<=%.2e  P<=%.8f  (margins 6*%.2e, worst nonconvexity %.2e)\n",th,steps,6*K[0],tail,6*K[0]+tail,mtot,worstconv);
}
