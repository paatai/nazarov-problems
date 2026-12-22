// Curated by Paata Ivanisvili
// Statement 1: exclusion of all configurations of three contact points (report, Section 5).  Boxes (s1,s2,s3,D12,D23), D31 = 2 pi - D12 - D23.
// Rounding: the planar table is computed with iv.h.  Everything else uses machine numbers of size <= 10 in at most a few hundred operations per
// quantity, so every rounding error in a compared quantity is below 1e-10 (see the report, end of Section 5); all decisions are made with the safety distance SL = 1e-9.
#include "iv.h"
#include <cstring>
#include <cstdint>
#include <unordered_map>
#include <ctime>
using namespace std; const double PI=3.14159265358979323846, SL=1e-9;
static double C3L,C3H;
// ---------- planar table: PB[ix][ib] >= sup_Q <c_Q,(sin b,cos b)> for x in cell ix, b in cell ib (chord [-1,1], disc s^2+r^2<=1+2xr)
const int NX=880,NB=270; const double XM=2.2; static double PB[NX][NB];
double M2(double x){double R=sqrt(1+x*x),q=fabs(x)+R; return 1.001*(R*q*q*(fabs(x)+2*R)/4+0.5*((2*R*R+2*q*R)*(2*q+1)/12+4*q*R*R/6+q*q*R/6));} // bound for |R''|, |L''| (report, Section 3)
double supJ(double x,double b,double C){ I v=isin(b),w=icos(b),X(x),R=isqrt(I(1)+X*X); double pp=PI/2+atan(x); int n=(int)ceil(pp/0.02); double d=pp/n; static const double g3=0.7745966692414834;
  auto dS=[&](double p){I c=icos(p),s=isin(p),ru=X+R*c,hu=v*R*s+w*ru; return R*(R+X*c)*ru*(hu*I(0.25)-I(C)/I(3));}; I h=I(dn(d),up(d)); vector<I> S(2*n+1),r(2*n+1),H(2*n+1);
  for(int i=0;i<=2*n;i++){double p=(i-n)*d; r[i]=pos(X+R*icos(p)); if(i==0||i==2*n) r[i]=I(0,1e-12); H[i]=v*R*isin(p)+w*r[i];}
  S[n]=I(0); for(int i=0;i<n;i++){for(int sg=-1;sg<=1;sg+=2){double m=sg*(i+0.5)*d; I a=(dS(m-0.5*d*g3)+dS(m+0.5*d*g3))*I(5)/I(18)+dS(m)*I(4)/I(9); if(sg>0) S[n+i+1]=S[n+i]+a*h+I(-1e-12,1e-12); else S[n-i-1]=S[n-i]-a*h+I(-1e-12,1e-12);}}
  double mr=-1e9,ml=-1e9; for(int i=0;i<=2*n;i++){ bool ok=false; for(int j=max(0,i-1);j<=min(2*n,i+1);j++) if(H[j].hi>=C) ok=true; if(!ok) continue; I r2=sq(r[i])*I(0.5); mr=max(mr,(S[i]+r2*((I(2)*H[i]+v)/I(12)-I(C)/I(3))).hi); ml=max(ml,(r2*((I(2)*H[i]-v)/I(12)-I(C)/I(3))-S[i]).hi);}
  if(mr<-1e8) return -1; return up(up(mr+ml)+2*M2(x)*d*d/8*1.000001);}
void table(){ for(int ix=0;ix<NX;ix++)for(int ib=0;ib<NB;ib++){ double x1=-XM+2*XM*(ix+1)/NX, bw=PI/2/NB, bc=(ib+0.5)*bw, b1=min(PI/2,(ib+1)*bw); double Rm=x1>0?x1+sqrt(1+x1*x1):1; double dh=0.5*bw*Rm*1.0001; double v1=sin(b1),w0=cos(ib*bw);
    double top=max(sqrt(1+x1*x1)+max(x1*w0,x1*cos(b1)),1.0); if(x1<0) top=1.0; double mr=(3*top-sin(ib*bw))/4+SL; // Minkowski-Radon in the section
    double lo=max(0.2,v1+0.02+dh), hi=mr; if(lo<hi&&supJ(x1,bc,hi-dh)<0){ if(supJ(x1,bc,lo-dh)<0) hi=lo; else for(int k=0;k<9;k++){double m=0.5*(lo+hi); if(supJ(x1,bc,m-dh)<0) hi=m; else lo=m;}} PB[ix][ib]=hi+SL; }}
// ---------- edges
const int NS0=44,ND0=60; const int NC=10; static double CG[NC+1]; const int NPSI=64; static double px[NC][NPSI+1],py[NC][NPSI+1],pg[NC][2][NPSI+1]; static double EPS_PSI[NC],GI[NC][2];
void grids(){ double g[NC+1]={0.4874,0.501,0.515,0.530,0.545,0.560,0.573,0.582,0.589,0.594,0.59709}; for(int m=0;m<=NC;m++)CG[m]=g[m]; for(int m=0;m<NC;m++){double pm=acos(CG[m])+1e-9; double d=pm/NPSI; EPS_PSI[m]=1.45*d*d/8+1e-11; for(int i=0;i<=NPSI;i++){double p=i*d; px[m][i]=sin(p);py[m][i]=cos(p); for(int e=0;e<2;e++){double c=CG[m+e]; pg[m][e][i]=px[m][i]*px[m][i]/8-(c/3)*(1-py[m][i]);}} for(int e=0;e<2;e++){double et=4*CG[m+e]/3; GI[m][e]=et<1?(1-et)*(1-et)/8:0;}}}
struct Ph{float a,b,e1,e2;}; // sums at the two ends of the c-interval; lower bounds of int rho_b^2 and int rho_b^2 (4c-2z_b) over b below the cone of angle arccos c
Ph phi(double s0,double s1,double t0,double t1,double D0,double D1,int m,int NXI){ // edge with heights in [s0,s1],[t0,t1]
  double rmin=sqrt(max(0.0,1-max(s0*s0,s1*s1))), rmax=(s0<=0&&s1>=0)?1:sqrt(1-min(s0*s0,s1*s1)); double umin=sqrt(max(0.0,1-max(t0*t0,t1*t1))), umax=(t0<=0&&t1>=0)?1:sqrt(1-min(t0*t0,t1*t1));
  double sD=max(0.0,sin(D1)); double out[2]={0,0},e1=0,e2=0; double cl=CG[m];
  for(int k=0;k<NXI;k++){ double x0=(double)k/NXI,x1=(double)(k+1)/NXI; auto smax=[&](double a,double b){ if(a>b)swap(a,b); return (a<=PI/2&&b>=PI/2)?1.0:max(sin(a),sin(b));};
    double n1=smax((1-x0)*D1,(1-x1)*D1), n2=smax(x0*D1,x1*D1); double rb=0; if(rmin>1e-6&&umin>1e-6) rb=max(0.0,sD/(n1/rmin+n2/umin)-1e-12); 
    double qmax=1e18,qmin=0; { double a=sin(x0*D0),b=sin(x0*D1); if(x0>0&&a>1e-12&&b>1e-12&&rmin>1e-9) qmax=max(sin((1-x0)*D0)/a,sin((1-x0)*D1)/b)*umax/rmin; double a2=sin(x1*D0),b2=sin(x1*D1); if(x1<1&&a2>1e-12&&b2>1e-12) qmin=max(0.0,min(sin((1-x1)*D0)/a2,sin((1-x1)*D1)/b2)*umin/rmax);} 
    if(D1>PI-1e-9&&x1<1){ double a2=sin(x1*D0); qmin=a2>1e-12?max(0.0,min(sin((1-x1)*D0)/a2,1.0)*umin/rmax):0; if(x0>0){double a=sin(x0*D0); if(a>1e-12&&rmin>1e-9) qmax=max(sin((1-x0)*D0)/a,1.0)*umax/rmin; }}
    double l0=1/(1+qmax*(1+1e-12)),l1=1/(1+qmin*(1-1e-12)); double zb=max((1-l0)*s1+l0*t1,(1-l1)*s1+l1*t1)+1e-12;
    double f[2]; bool ok=(2*zb+1<=4*cl); 
    if(ok){ const double*X=px[m],*Y=py[m]; double bx=-1; double z0=cl; for(int e=0;e<2;e++){ double c=CG[m+e]; double co=2*zb+z0-4*c; double best=co<0?rb*rb*z0*co/24:1e9; const double*G=pg[m][e]; double c3=c/3,mb=-1,bb=-1e9;
          for(int i=0;i<=NPSI;i++){ double A=0.5*(Y[i]*rb-X[i]*zb); double B=(zb*rb+X[i]*Y[i]+(zb+Y[i])*(rb+X[i]))/12-c3*(rb+X[i]); double T=(A>0?A:0)*B; double v=G[i]+T; bb=v>bb?v:bb; mb=B>mb?B:mb;} bx=max(bx,mb); best=max(best,bb+EPS_PSI[m]);
          double et=4*c/3; if(zb>cl*sqrt(rb*rb+zb*zb)-1e-9) best+=0.0012; // kink of max(A,0)B for psi in [arccos(4c/3), arccos c]: |G0'| step <= 0.0675*0.0168
          if(zb>0){double cc=zb/sqrt(rb*rb+zb*zb); if(cc>et) best+=GI[m][e]-((1-cc*cc)/8-c3*(1-cc));} f[e]=best;}
      if(bx>-5e-3) ok=false; } // then B<=0 also between the grid points: |B'|<=0.45, half step <= 0.0084
    if(!ok||f[0]+f[1]>GI[m][0]+GI[m][1]){f[0]=GI[m][0];f[1]=GI[m][1];}
    for(int e=0;e<2;e++){double v=f[e]+1e-11; out[e]+=v*(v>0?D1:D0)*(x1-x0);}
    if(zb<=cl*sqrt(rb*rb+zb*zb)-1e-9){e1+=rb*rb*D0*(x1-x0); e2+=rb*rb*(4*cl-2*zb)*D0*(x1-x0);} }
  return Ph{(float)(out[0]+2e-7),(float)(out[1]+2e-7),(float)max(0.0,e1-2e-7),(float)max(0.0,e2-2e-7)}; }
struct Lev{int ns,nd; double dd; vector<double> sv; // heights sv[i] = -cos(pi i/ns), so the cells are uniform in the polar angle
   vector<signed char> fl; vector<float> dl; vector<Ph> ph[NC];}; static Lev LV[8]; const int LMAX=6;
inline size_t id(const Lev&L,int i,int j,int k){ if(i<j)swap(i,j); return ((size_t)i*(i+1)/2+j)*L.nd+k; }
int flags(double s0,double s1,double t0,double t1,double D0,double D1,float&dlow,int NF){ // bit 1: excluded by Statement 2 (tau=0.2) or by the chord criterion; bit 2: |p+q|<=0.2|p-q| on the whole cell
  int nr=0;
  double c0=cos(D0),c1=cos(D1); double r0=sqrt(max(0.0,1-max(s0*s0,s1*s1))), r1=(s0<=0&&s1>=0)?1:sqrt(1-min(s0*s0,s1*s1)), u0=sqrt(max(0.0,1-max(t0*t0,t1*t1))), u1=(t0<=0&&t1>=0)?1:sqrt(1-min(t0*t0,t1*t1));
  double pmin=min(min(s0*t0,s0*t1),min(s1*t0,s1*t1)),pmax=max(max(s0*t0,s0*t1),max(s1*t0,s1*t1)); double gh=pmax+(c0>0?r1*u1*c0:r0*u0*c0), gl=pmin+(c1>0?r0*u0*c1:r1*u1*c1); gh=min(1.0,gh+1e-12); gl=max(-1.0,gl-1e-12); dlow=(float)(sqrt(max(0.0,2-2*gh))-1e-6);
  if(gh<-0.9230770){ nr=2; // |p+q|<=0.2|p-q| ; hypothesis q_v<=<p,q>p_v or p_v<=<p,q>q_v on the whole cell
    double a=max(max(gl*s0,gl*s1),max(gh*s0,gh*s1)), amin=min(min(gl*s0,gl*s1),min(gh*s0,gh*s1)), bmin=min(min(gl*t0,gl*t1),min(gh*t0,gh*t1)); (void)a; if(t1<=amin-SL||s1<=bmin-SL||(s1<=0&&t1<=0)) return 3; } // the last case: q_v<=0<=<p,q>p_v
  double h0=sqrt(max(0.0,(1+gl)/2)),h1=sqrt(max(0.0,(1+gh)/2)),l0=sqrt(max(0.0,(1-gh)/2)),l1=sqrt(max(0.0,(1-gl)/2)); if(l0<0.3) return nr; bool tiny=h0<1e-3; if(h1/l0>XM) return nr; double m0=(s0+t0)/2,m1=min((s1+t1)/2,h1); double e1=max(fabs(s0-t1),fabs(s1-t0))/2/l0; if(e1>0.9) return nr; double e0=max(0.0,max(s0-t1,t0-s1)/2/l1);
  double vm0=m0>=0?m0/h1:m0/h0, vm1=m1>=0?m1/h0:m1/h1; if(tiny){vm0=-1;vm1=1;} vm0=max(-1.0,vm0); vm1=min(1.0,vm1); double Amax=sqrt(max(0.0,1-e0*e0))+1e-12; double vmm=(vm0<=0&&vm1>=0)?0:min(fabs(vm0),fabs(vm1)); double vt1=sqrt(max(0.0,1-e0*e0-vmm*vmm)); 
  for(int f=0;f<NF;f++){ double a=PI*f/NF,b=PI*(f+1)/NF; double cx=cos(a),cn=cos(b); double sx=(a<=PI/2&&b>=PI/2)?1:max(sin(a),sin(b)); double A=max(max(vm0*cx,vm0*cn),max(vm1*cx,vm1*cn))+vt1*sx; A=min(Amax,max(0.0,A)); double cmn=cn; double x=cmn>=0?-h0*cmn/l1:-h1*cmn/l0; x+=1e-9; int ix=(int)floor((x+XM)/(2*XM)*NX); if(ix<0)ix=0; if(ix>=NX) return nr;
    double ap=sqrt(e1*e1+A*A), be=atan2(e1,A); int ib=min(NB-1,(int)(be/(PI/2)*NB)); double P=max(PB[ix][ib],ib+1<NB&&be/(PI/2)*NB-ib>1-1e-9?PB[ix][ib+1]:0.0); if(!(m1+l1*ap*P<C3L*l0-SL)) return nr; }
  return nr|1;}
long cN[8],cnt[8],cS[8],cF[8],cC[8],cI[8]; long nphi=0,nf0=0,FL=1000000; double worst=-9; long nfail=0;

struct HE{int fl=-1;float d=0;Ph p[NC];bool h[NC]={0};}; static unordered_map<uint64_t,HE> HM[8];
inline void edge(int L,int i,int j,int k,int&fl,float&d){ Lev&V=LV[L]; if(L>3){ if(i<j)swap(i,j); HE&e=HM[L][((uint64_t)i<<40)|((uint64_t)j<<20)|k]; if(e.fl<0){e.fl=flags(V.sv[i],V.sv[i+1],V.sv[j],V.sv[j+1],k*V.dd,min(PI,(k+1)*V.dd),e.d,192);} fl=e.fl;d=e.d;return;} size_t q=id(V,i,j,k); if(V.fl[q]<0){ if(i<j)swap(i,j); float dd; V.fl[q]=(signed char)flags(V.sv[i],V.sv[i+1],V.sv[j],V.sv[j+1],k*V.dd,min(PI,(k+1)*V.dd),dd,L<=1?48:192); V.dl[q]=dd;} fl=V.fl[q]; d=V.dl[q]; }
inline Ph&ephi(int L,int i,int j,int k,int m){ Lev&V=LV[L]; if(L>3){ if(i<j)swap(i,j); HE&e=HM[L][((uint64_t)i<<40)|((uint64_t)j<<20)|k]; if(!e.h[m]){e.p[m]=phi(V.sv[i],V.sv[i+1],V.sv[j],V.sv[j+1],k*V.dd,min(PI,(k+1)*V.dd),m,128); e.h[m]=true; nphi++;} return e.p[m];} if(V.ph[m].empty()) V.ph[m].assign(V.fl.size(),Ph{1e9f,1e9f,0,0}); Ph&p=V.ph[m][id(V,i,j,k)]; if(p.a>1e8f){ if(i<j)swap(i,j); p=phi(V.sv[i],V.sv[i+1],V.sv[j],V.sv[j+1],k*V.dd,min(PI,(k+1)*V.dd),m,L<=1?16:40); nphi++;} return p;}
bool Cexcl(double c,double t){return 16*c*c+2*(1+3*max(0.0,t))*c>8+SL;}
void check(int L,int i1,int i2,int i3,int k1,int k2,int k3){ Lev&V=LV[L]; cnt[L]++; int f1,f2,f3; float d1,d2,d3; edge(L,i1,i2,k1,f1,d1); if(f1&1){cF[L]++;return;} edge(L,i2,i3,k2,f2,d2); if(f2&1){cF[L]++;return;} edge(L,i3,i1,k3,f3,d3); if(f3&1){cF[L]++;return;}
  if((f1&2)+(f2&2)+(f3&2)>=4){cN[L]++;return;} // two nearly antipodal pairs with a common point: one of them satisfies the hypothesis of Statement 2
  double a1=V.sv[i1],a2=V.sv[i2],a3=V.sv[i3], b1=V.sv[i1+1],b2=V.sv[i2+1],b3=V.sv[i3+1]; double D=max(max((double)d1,(double)d2),max((double)d3,sqrt(8.0/3)-1e-9)); double c=C3L*D/2-1e-9; double t=-min(b1,min(b2,b3)); if(Cexcl(c,t)){cC[L]++;return;}
  if(min(a1,min(a2,a3))>SL){cI[L]++;return;}
  // the triangle must meet the axis at a height <= 0
  auto rr=[&](double a,double b,double&lo,double&hi){lo=sqrt(max(0.0,1-max(a*a,b*b)));hi=(a<=0&&b>=0)?1:sqrt(1-min(a*a,b*b));}; double l1,h1,l2,h2,l3,h3; rr(a1,b1,l1,h1);rr(a2,b2,l2,h2);rr(a3,b3,l3,h3); auto ss=[&](int k,double&lo,double&hi){double x=k*V.dd,y=min(PI,x+V.dd); lo=max(0.0,min(sin(x),sin(y))); hi=(x<=PI/2&&y>=PI/2)?1:max(sin(x),sin(y));}; double u1,w1,u2,w2,u3,w3; ss(k1,u1,w1);ss(k2,u2,w2);ss(k3,u3,w3);
  auto lowp=[&](double lo,double hi,double a){return a>=0?lo*a:hi*a;}; double low=lowp(l2*l3*u2,h2*h3*w2,a1)+lowp(l3*l1*u3,h3*h1*w3,a2)+lowp(l1*l2*u1,h1*h2*w1,a3); if(low>SL){cI[L]++;return;}
  { // flat triangles: the axis point lies on a segment from p_j to a point (rho',s') of the opposite side
    double A[3]={a1,a2,a3},Lr[3]={l1,l2,l3},Hr[3]={h1,h2,h3}; int kk[3]={k2,k3,k1}; for(int j=0;j<3;j++){int u=(j+1)%3,w=(j+2)%3; double sp=min(A[u],A[w]); double rl=min(Lr[u],Lr[w])*max(0.0,cos(min(PI,(kk[j]+1)*V.dd)/2)),rh=max(Hr[u],Hr[w]); double z=9; for(int x=0;x<4;x++){double r=(x&1)?Hr[j]:Lr[j],q=(x&2)?rh:rl; if(r+q<1e-9){z=-9;break;} z=min(z,(A[j]*q+sp*r)/(r+q));} if(z>SL){cI[L]++;return;} } }
  double upp=-(lowp(l2*l3*u2,h2*h3*w2,-b1)+lowp(l3*l1*u3,h3*h1*w3,-b2)+lowp(l1*l2*u1,h1*h2*w1,-b3)); double t0=upp<0?max(0.0,-upp/(h2*h3*w2+h3*h1*w3+h1*h2*w1+1e-12)-1e-9):0; // the axis meets the triangle at height <= -t0
  double best=1e9; for(int pass=0;pass<2;pass++){ if(pass==1){ // distance of o from the triangle, direction of the sum of the centres
        double s1=(a1+b1)/2,s2=(a2+b2)/2,s3=(a3+b3)/2; double r1=sqrt(max(0.0,1-s1*s1)),r2=sqrt(max(0.0,1-s2*s2)),r3=sqrt(max(0.0,1-s3*s3)); double al2=(k1+0.5)*V.dd, al3=-(k3+0.5)*V.dd; double P[3][3]={{r1,0,s1},{r2*cos(al2),r2*sin(al2),s2},{r3*cos(al3),r3*sin(al3),s3}}; double mv[3]={hypot((b1-a1)/2,max(h1-r1,r1-l1)),hypot((b2-a2)/2,max(h2-r2,r2-l2))+h2*V.dd/2,hypot((b3-a3)/2,max(h3-r3,r3-l3))+h3*V.dd/2}; double de=-9; double U[3]={P[0][0]+P[1][0]+P[2][0],P[0][1]+P[1][1]+P[2][1],P[0][2]+P[1][2]+P[2][2]}; for(int q=0;q<3;q++)U[q]/=3;
        for(int w=0;w<14;w++){ double lu=sqrt(U[0]*U[0]+U[1]*U[1]+U[2]*U[2]); if(lu<1e-3) break; double dm=9,dn2=9; int jb=0; for(int j=0;j<3;j++){double v=(P[j][0]*U[0]+P[j][1]*U[1]+P[j][2]*U[2]); dm=min(dm,v/lu-mv[j]); if(v<dn2){dn2=v;jb=j;}} de=max(de,dm); // any direction is allowed; steps of the minimum norm algorithm
          double E[3],ee=0,ue=0; for(int q=0;q<3;q++){E[q]=P[jb][q]-U[q];ee+=E[q]*E[q];ue+=U[q]*E[q];} double g=ee>0?min(1.0,max(0.0,-ue/ee)):0; for(int q=0;q<3;q++)U[q]+=g*E[q]; } if(de<=0) break; double D2=sqrt(2+2*de)-1e-9; if(D2<=D) break; D=D2; c=C3L*D/2-1e-9; if(Cexcl(c,t)){cC[L]++;return;} }
    c=max(c,CG[0]); int m=0; while(m<NC-1&&c>=CG[m+1]) m++; double q=min(1.0,(c-CG[m])/(CG[m+1]-CG[m])); Ph p1=ephi(L,i1,i2,k1,m),p2=ephi(L,i2,i3,k2,m),p3=ephi(L,i3,i1,k3,m); double Sa=(double)p1.a+p2.a+p3.a,Sb=(double)p1.b+p2.b+p3.b; double S=(1-q)*Sa+q*Sb+1e-6-(t0/24)*((double)p1.e2+p2.e2+p3.e2+t0*((double)p1.e1+p2.e1+p3.e1)); best=S; if(S<0){cS[L]++;return;} }
  { // for every vertex p_j one of the two pairs (p_j,q) satisfies q_v <= <p_j,q> (p_j)_v (Lemma 2); so if this fails for one pair, it holds for the other one
    auto hfail=[&](double p0,double p1,double q0,double q1,int k){ double x=k*V.dd,y=min(PI,x+V.dd); double lp,hp,lq,hq; rr(p0,p1,lp,hp); rr(q0,q1,lq,hq); double c0=cos(x),c1=cos(y); double pmin=min(min(p0*q0,p0*q1),min(p1*q0,p1*q1)),pmax=max(max(p0*q0,p0*q1),max(p1*q0,p1*q1)); double gh=min(1.0,pmax+(c0>0?hp*hq*c0:lp*lq*c0)+1e-12), gl=max(-1.0,pmin+(c1>0?lp*lq*c1:hp*hq*c1)-1e-12); return q0>max(max(gl*p0,gl*p1),max(gh*p0,gh*p1))+SL;};
    bool n1=f1&2,n2=f2&2,n3=f3&2; if((n3&&hfail(a1,b1,a2,b2,k1))||(n1&&hfail(a1,b1,a3,b3,k3))||(n2&&hfail(a2,b2,a1,b1,k1))||(n1&&hfail(a2,b2,a3,b3,k2))||(n2&&hfail(a3,b3,a1,b1,k3))||(n3&&hfail(a3,b3,a2,b2,k2))){cN[L]++;return;} }
  if(L==LMAX){ nfail++; if(nfail-nf0<=3) printf("FAIL level %d s=(%.4f,%.4f,%.4f) D=(%.4f,%.4f,%.4f)+%.4f c=%.4f S=%.4f\n",L,a1,a2,a3,k1*V.dd,k2*V.dd,k3*V.dd,V.dd,c,best); return; }
  for(int x=0;x<32;x++){ int j1=2*i1+(x&1),j2=2*i2+((x>>1)&1),j3=2*i3+((x>>2)&1),q1=2*k1+((x>>3)&1),q2=2*k2+((x>>4)&1); for(int e=1;e<=2;e++){int q3=2*LV[L+1].nd-q1-q2-e; if(q3>=0&&q3<LV[L+1].nd&&q3/2==k3) check(L+1,j1,j2,j3,q1,q2,q3);} if(nfail-nf0>60) return; } }
int main(int argc,char**argv){ C3L=c3().lo; C3H=c3().hi; clock_t t0=clock(); table(); grids(); printf("table done %.1f s; P(0,0)=%.4f P(x=0.1,b=0)=%.4f\n",(double)(clock()-t0)/CLOCKS_PER_SEC,PB[NX/2-1][0],PB[NX/2+19][0]); fflush(stdout);
  for(int L=0;L<=LMAX;L++){Lev&V=LV[L]; V.ns=NS0<<L;V.nd=ND0<<L;V.dd=PI/V.nd; V.sv.resize(V.ns+1); for(int i=0;i<=V.ns;i++) V.sv[i]=2*i==V.ns?0.0:(i==0?-1.0:(i==V.ns?1.0:-cos(PI*i/V.ns))); size_t n=((size_t)V.ns*(V.ns+1)/2)*V.nd; if(L<=3){V.fl.assign(n,-1);V.dl.assign(n,0);} }
  int lo=0,hi=NS0; for(int i1=hi-1;i1>=lo;i1--){ nf0=nfail; for(int i2=0;i2<=i1;i2++)for(int i3=0;i3<=i2;i3++){ if(nfail-nf0>60) break; for(int k1=0;k1<ND0;k1++)for(int k2=0;k2<ND0;k2++)for(int e=1;e<=2;e++){int k3=2*ND0-k1-k2-e; if(k3>=0&&k3<ND0) check(0,i1,i2,i3,k1,k2,k3);} } if(i1%4==0){printf("s1 cell %d done, %.0f s, fails %ld, boxes",i1,(double)(clock()-t0)/CLOCKS_PER_SEC,nfail); for(int L=0;L<=LMAX;L++)printf(" %ld",cnt[L]); printf("\n"); fflush(stdout);} }
  for(int L=0;L<=LMAX;L++) printf("level %d: boxes %ld; excluded by Statement 2 or chord %ld, by Lemma 2 and Statement 2 %ld, by depth %ld, axis condition %ld, sum<0 %ld\n",L,cnt[L],cF[L],cN[L],cC[L],cI[L],cS[L]); printf("edge integrals %ld, time %.0f s, boxes not excluded: %ld\n%s\n",nphi,(double)(clock()-t0)/CLOCKS_PER_SEC,nfail,nfail?"NOT COMPLETE":"ALL CONFIGURATIONS EXCLUDED"); }
