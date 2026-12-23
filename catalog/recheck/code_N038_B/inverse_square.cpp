// Test T1 (reader B): dual test for int f_b^{-q}, original digit law. For each interval U certified rate K^{1/n} (T^n a<=K a, a=b_m). kap=q+1.
#include "cert.h"
inline double dualrate(const V&Mx,int kap,const Law&L,const Sh&s,int m,int n,double target){ int Nx=Mx.size(); V P(Nx),b(Nx,1.0),A(2*Nx),bn(Nx),b0; double h=1.0/Nx; RUp r; for(int c=0;c<Nx;c++){ volatile double z=1; for(int i=0;i<kap;i++) z=z*Mx[c]; P[c]=z; }
  static vector<int> ra,rb; ra.resize(9*Nx); rb.resize(9*Nx); for(int c=0;c<Nx;c++) for(int e=0;e<9;e++){ double lo=(c*h-s.b[e])/4,hi=((c+1)*h-s.a[e])/4; int a=(int)floor(lo*Nx),z=(int)ceil(hi*Nx)-1; if(a<-Nx||z>=Nx){printf("range\n");exit(1);} ra[9*c+e]=a+Nx; rb[9*c+e]=z+Nx; }
  double best=9; for(int it=1;it<=m+n;it++){ for(int c=0;c<Nx;c++){ volatile double z=b[c]*P[c]; A[Nx+c]=z; A[Nx-1-c]=z; }
    for(int c=0;c<Nx;c++){ double t=0; for(int e=0;e<9;e++){ int a=ra[9*c+e],z=rb[9*c+e]; double q=A[a]; for(int k=a+1;k<=z;k++) q=max(q,A[k]); t+=L.hi[e]*q; } bn[c]=t; } b.swap(bn);
    if(it%n==0){ if(it>n){ double K=0; for(int c=0;c<Nx;c++){ volatile double z=b[c]/b0[c]; K=max(K,(double)z);} double rt=log(K)/n+1e-10; best=min(best,rt); if(best<=target) return best; } else { double S=0; for(int c=0;c<Nx;c++) S=max(S,b[c]); double rt=log(S)/n+1e-10; best=min(best,rt); if(best<=target) return best; } b0=b; } } return best; }
int main(int c,char**v){ double ua=atof(v[1]),ub=atof(v[2]); int l0=atoi(v[3]); double lam=atof(v[4]); int kap=atoi(v[5]); int lmax=atoi(v[6]); int off=atoi(v[7]); int verbose=c>8?atoi(v[8]):0; double target=log(lam)-1e-9;
  Law O; setlaw(O,1,4,1,16,1,8,1,16);
  struct It{double a,b;int l;}; vector<It> st,fail,all; long cnt=0,okc=0; double cov=0,worst=0; vector<long> hist(40,0);
  double w0=ldexp(1.0,-l0); { double x=ua; while(x<ub){ double y=min(ub,x+w0); all.push_back({x,y,l0}); x=y; } }
  for(size_t q=0;q<all.size();q++){ st.push_back(all[q]); while(!st.empty()){ It I=st.back(); st.pop_back(); double uc=(I.a+I.b)/2; Sh s=shifts(I.a,I.b,0); bool ok=false; double rate=9;
      int lx=min(max(I.l+off,10),17); int ks[3]; int nk; if(uc<1.44){ks[0]=3;ks[1]=4;nk=2;} else {ks[0]=4;ks[1]=5;ks[2]=3;nk=3;} int kk=0;
      for(int a=0;a<nk&&!ok;a++){ int k0=ks[a]; int lg=min(k0==3?10:k0==4?11:12,lx-2); int Ng=1<<lg,Nx=1<<lx; if((1<<lg)<(1<<(2*k0))) continue; V f(Ng+1),g; for(int k=0;k<=Ng;k++) f[k]=1-(double)k/Ng; for(int k=0;k<k0;k++){ iter(f,g,Ng,O,uc,0,false); f.swap(g);} 
        G gg; gg.set(f); V R; double r2=9; if(Rbar(gg,O,s,Nx,R)) r2=dualrate(R,kap,O,s,40,10,target); ok=r2<=target; cnt++; if(r2<rate){rate=r2;kk=k0;} }
      if(ok){ cov+=I.b-I.a; hist[I.l]++; okc++; worst=max(worst,rate); if(verbose>1) printf("ok %.17g %.17g l=%d k=%d rate %.5f\n",I.a,I.b,I.l,kk,exp(rate)); }
      else if(I.l<lmax){ st.push_back({uc,I.b,I.l+1}); st.push_back({I.a,uc,I.l+1}); }
      else { fail.push_back(I); if(verbose) printf("FAIL [%.12f,%.12f] best rate %.4f (k=%d)\n",I.a,I.b,exp(rate),kk); } }
    fprintf(stderr,"%zu/%zu cnt %ld\n",q,all.size(),cnt); fflush(stdout); }
  double fw=0; for(auto&I:fail) fw+=I.b-I.a; printf("[%.12g,%.12g] lam=%g kap=%d: verified length %.12f of %.12f by %ld intervals, failed %zu (length %.3e), tests %ld, worst certified rate %.5f; widths:",ua,ub,lam,kap,cov,ub-ua,okc,fail.size(),fw,cnt,exp(worst)); for(int l=0;l<40;l++) if(hist[l]) printf(" 2^-%d:%ld",l,hist[l]); printf("\n");
}
