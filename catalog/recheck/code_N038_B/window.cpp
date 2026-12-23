// Window certificate (reader B): for each slope interval U computes certified bounds
//  rho  : growth of int f_b^{-Q} for the original digit law        (dual test, exponent Q+1)
//  sig  : growth of int (f^h_b)^r for the tilted law nu0^{1+q} nu1^{-q}, r=Q/q   (dual test, exponent r-1 on Lg/g)
//  th,th+: lower and upper pointwise growth of the auxiliary law nu0
// and M(U) = [1 + k0*(log rho + log sig + (Q+r)|log th|)]/Q, k0 = 1/(log(1/tau0) - 2 log(th+/th)).  Needed: M(U)<1.
#include "gh.h"
inline bool Rb(const G&g,const Law&L,const Sh&s,int Nx,V&R,int qnum,int qden){ R.assign(Nx,0); int Ng=g.Ng; if(Nx%(4*Ng)||Nx%qden) {printf("bad grid\n");exit(1);} if(g.full[2*Ng]!=0) exit(1); for(int k=0;k<Ng;k++) if(!(g.full[Ng+k]>0)) return false;
  V den(Nx); double h=1.0/Nx; int q=(Nx/qden)*qnum;
  { RDn r; for(int c=0;c<q;c++){ double xa=c*h,xb=(c+1)*h; volatile double t=0; for(int e=0;e<9;e++){ double lo=4*xa+s.a[e],hi=4*xb+s.b[e]; if(lo<=-1||hi>=1) continue; volatile double z=4*L.lo[e]*gmin(g,lo,hi); t=t+z; } den[c]=t; } }
  { RUp r; for(int c=0;c<q;c++){ double xa=c*h,xb=(c+1)*h; if(!(den[c]>0)) return false; volatile double z=max(g.at(xa),g.at(xb)); R[c]=z/den[c]; } }
  for(int c=q;c<Nx;c++){ double best=0; for(int w=0;w<2;w++){ int k=c+w; if(k==Nx){ RUp r; volatile double z=16*L.lo[0]; z=1.0/z; best=max(best,(double)z); continue; }
        double num,dn; { RUp r; num=g.at(k*h); } { RDn r; double y=4.0*(k*h)-3; volatile double z=4*L.lo[0]*g.at(y); dn=z; } if(!(dn>0)) return false; { RUp r; volatile double z=num/dn; best=max(best,(double)z);} } R[c]=best; } return true; }
// certified log of the growth rate: with a=b_m, T^n a <= K a  => rate <= K^{1/n}
inline double dualrate(const V&Mx,int kap,const Law&L,const Sh&s,int m,int n){ int Nx=Mx.size(); V P(Nx),b(Nx,1.0),A(2*Nx),bn(Nx),b0; double h=1.0/Nx; RUp r; for(int c=0;c<Nx;c++){ volatile double z=1; for(int i=0;i<kap;i++) z=z*Mx[c]; P[c]=z; }
  long sc=0; vector<int> ra(9*Nx),rb(9*Nx); for(int c=0;c<Nx;c++) for(int e=0;e<9;e++){ double lo=(c*h-s.b[e])/4,hi=((c+1)*h-s.a[e])/4; int a=(int)floor(lo*Nx),z=(int)ceil(hi*Nx)-1; if(a<-Nx||z>=Nx){printf("range\n");exit(1);} ra[9*c+e]=a+Nx; rb[9*c+e]=z+Nx; }
  for(int it=1;it<=m+n;it++){ for(int c=0;c<Nx;c++){ volatile double z=b[c]*P[c]; A[Nx+c]=z; A[Nx-1-c]=z; } double sup=0;
    for(int c=0;c<Nx;c++){ double t=0; for(int e=0;e<9;e++){ int a=ra[9*c+e],z=rb[9*c+e]; double q=A[a]; for(int k=a+1;k<=z;k++) q=max(q,A[k]); t+=L.hi[e]*q; } bn[c]=t; if(t>sup)sup=t; } b.swap(bn);
    if(it==m){ b0=b; sc=0; } if(sup>1e100){ for(int c=0;c<Nx;c++) b[c]=ldexp(b[c],-300); sc+=300; for(int c=0;c<Nx;c++) if(b[c]<1e-250) b[c]=1e-250; } if(it==m){ b0=b; sc=0; } }
  double K=0; for(int c=0;c<Nx;c++){ volatile double z=b[c]/b0[c]; K=max(K,(double)z);} return (log(K)+sc*M_LN2)/n+1e-10; }
int main(int c,char**v){ int which=atoi(v[1]); double ua=atof(v[2]),ub=atof(v[3]); int l0=atoi(v[4]),lmax=atoi(v[5]),lxoff=atoi(v[6]); int verbose=atoi(v[7]);
  // which=1: near t=1, no lag, Q=4,q=1,r=4 ; which=2: near t=3/4, lagged pairs, Q=3,q=1,r=3
  int lag=which==2; int Q=which==1?4:3,r=Q; Law O,A,T; setlaw(O,1,4,1,16,1,8,1,16); if(!lag){ setlaw(A,1,12,1,12,1,8,1,8); setlaw(T,1,36,1,9,1,8,1,4);} else { setlaw(A,1,12,1,8,1,8,1,12); setlaw(T,1,36,1,4,1,8,1,9);} 
  double lt=log(24.0/11.0)-1e-12; // tau0=4*(4/64+2/64+3/144)=11/24
  struct It{double a,b;int l;}; vector<It> all,st; { double x=ua,w=ldexp(1.0,-l0); while(x<ub){ double y=min(ub,x+w); all.push_back({x,y,l0}); x=y; } } long ok=0,bad=0,cnt=0; double worst=0,cov=0; vector<It> fail; double wr=0,ws=0,wt=0,wp=0;
  for(size_t q=0;q<all.size();q++){ st.push_back(all[q]); while(!st.empty()){ It I=st.back(); st.pop_back(); cnt++; double uc=(I.a+I.b)/2; int lx=min(I.l+lxoff,17); int Nx=1<<lx; Sh so=shifts(I.a,I.b,0),sg; double pc; if(!lag){sg=so;pc=uc;} else { double wa,wb; { RDn r; wa=(3-I.b)/(1+I.b);} { RUp r; wb=(3-I.a)/(1+I.a);} double S=ldexp(1.0,30); wa=(floor(wa*S)-1)/S; wb=(ceil(wb*S)+1)/S; sg=shifts(wa,wb,1); pc=(wa+wb)/2; }
      double Km,Kp; growth(A,sg,Nx,20,30,Km,Kp); double a=Km>0?-log(Km)/30+1e-10:9,b=log(Kp)/30+1e-10; if(a<0)a=0; if(b<0)b=0;
      double lr=9,lsg=9; for(int k=2;k<=4;k++){ int lg=min(12,lx-2); int Ng=1<<lg; V f(Ng+1),g; for(int i=0;i<=Ng;i++) f[i]=1-(double)i/Ng; for(int i=0;i<k;i++){ iter(f,g,Ng,O,uc,0,false); f.swap(g);} G gg; gg.set(f); V R; if(Rb(gg,O,so,Nx,R,3,4)) lr=min(lr,dualrate(R,Q+1,O,so,40,20)); }
      for(int k=2;k<=4;k++){ int lg=min(12,lx-2); int Ng=1<<lg; V f(Ng+1,1.0),g; for(int i=0;i<k;i++){ iter(f,g,Ng,T,pc,lag,true); f.swap(g);} G gg; gg.set(f); V R; if(Sbar(gg,T,sg,Nx,R)) lsg=min(lsg,dualrate(R,r-1,T,sg,40,20)); }
      double k0=1/(lt-2*(a+b)); double M=(k0>0)?(1+k0*(lr+lsg+(Q+r)*a))/Q:9; M+=1e-9; bool good=M<0.998&&k0>0;
      if(verbose||(!good&&I.l>=lmax)) printf("%s [%.12f,%.12f] log rho %.5f log sig %.5f |log th| %.5f log th+ %.5f k0 %.4f M %.5f\n",good?"ok":"--",I.a,I.b,lr,lsg,a,b,k0,M); fflush(stdout);
      if(good){ ok++; cov+=I.b-I.a; worst=max(worst,M); wr=max(wr,lr);ws=max(ws,lsg);wt=max(wt,a);wp=max(wp,b); } else if(I.l<lmax){ st.push_back({uc,I.b,I.l+1}); st.push_back({I.a,uc,I.l+1}); } else { bad++; fail.push_back(I);} } }
  printf("window %d [%.12g,%.12g]: covered %.12f of %.12f by %ld intervals, failed %ld, tests %ld; worst M %.5f, max log rho %.5f, log sig %.5f, |log th| %.5f, log th+ %.5f\n",which,ua,ub,cov,ub-ua,ok,bad,cnt,worst,wr,ws,wt,wp); }
