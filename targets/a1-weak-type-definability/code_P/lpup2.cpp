// Curated by Paata Ivanisvili : certified UPPER bound for P(theta), theta = log2(b), b = bn/bd (constructor_P.md, Section 4).
// Usage: lpup2 file bn bd Rr sub   (file from outfull; Rr = rho-points per octave, sub = subdivisions of the t-cells)
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <vector>
#include <algorithm>
using namespace std; typedef double D; typedef vector<D> V; typedef vector<int> VI;
int R,M,Mp,Rr; D b; V X,W,js,ell; int nr;
const int JLO=-34,JHI=22,PLO=-48,PHI=20; int NN,KK; V eta,rho; int mlo; // active rho indices: 0, mlo..KK
static inline int seg(D r){ // index m with rho_m <= r < rho_{m+1}; 0 = segment [0,rho_mlo]; KK = beyond
  if(r<rho[mlo])return 0; if(r>=rho[KK])return KK; int e; D f=frexp(r,&e); e--; f*=2; int k=(int)((f-1)*Rr); if(k>=Rr)k=Rr-1; int m=1+(e-PLO)*Rr+k; while(m<KK&&rho[m+1]<=r)m++; while(m>mlo&&rho[m]>r)m--; return m; }
static inline int nx(int m){return m==0?mlo:m+1;}
static inline D Gf(const V&G,D r){int m=seg(r); if(m==KK)return G[KK]; int q=nx(m); D l=(r-rho[m])/(rho[q]-rho[m]); return G[m]+l*(G[q]-G[m]);}
struct End{D t,c; const D*w; V G,f,H,k; };
static vector<int> st;
static int NC,Mx; static V T,BT; static VI cel; static V Am,Bt,mrg;
int main(int ac,char**a){ b=atof(a[2])/atof(a[3]);D lb=log2(b);Rr=atoi(a[4]);int sub=atoi(a[5]); int hd[6];FILE*g=fopen(a[1],"rb");if(!g||fread(hd,4,6,g)!=6)return 1;int Q=hd[0],nrow=hd[2],J0=hd[3],J1=hd[4],NT=hd[5];M=hd[1];R=J1-J0;Mp=M+4;X.resize(NT);V gm(NT);size_t z=fread(X.data(),8,NT,g)+fread(gm.data(),8,NT,g);int S1=0;{long cur=ftell(g);fseek(g,0,2);long en=ftell(g);fseek(g,cur,0);S1=(int)((en-cur)/8/(nrow+1));} V row(S1);
  Am.resize((size_t)(nrow+1)*(R+1));Bt=Am;for(int i=0;i<=nrow;i++){z=fread(row.data(),8,S1,g);D c=X[i]*(1-X[i]),ep=gm[i]-c;D W2=row[J0]/X[J0];for(int r=0;r<=R;r++){D w=row[J1-r]/X[J1-r],be=(w-W2)/gm[i];Bt[(size_t)i*(R+1)+r]=max(be,0.0);Am[(size_t)i*(R+1)+r]=w-ep*be+1e-12;}} fclose(g);
  (void)Q; // periodic concave hull on every node row (gain c = u(1-u) per octave)
  V sr(R+1);for(int r=0;r<=R;r++)sr[r]=pow(2.0,(D)r/R);
  for(int i=0;i<=nrow;i++){D c=X[i]*(1-X[i]);D*w=&Am[(size_t)i*(R+1)];for(int it=0;it<50;it++){V s,y;for(int o=0;o<5;o++)for(int r=0;r<R;r++){D q=ldexp(sr[r],o);s.push_back(q);y.push_back(q*(w[r]-o*c));}
      st.clear();for(int n=0;n<(int)s.size();n++){while(st.size()>=2){int B=st.back(),A=st[st.size()-2];if((y[B]-y[A])*(s[n]-s[A])<=(y[n]-y[A])*(s[B]-s[A]))st.pop_back();else break;}st.push_back(n);}
      D ch=0;for(size_t p=0;p+1<st.size();p++)for(int n=st[p]+1;n<st[p+1];n++)if(n>=2*R&&n<3*R){D zz=y[st[p]]+(y[st[p+1]]-y[st[p]])*(s[n]-s[st[p]])/(s[st[p+1]]-s[st[p]]);D v=zz/s[n]+2*c;if(v>w[n-2*R]){ch=max(ch,v-w[n-2*R]);w[n-2*R]=v;}}if(ch<1e-15)break;}}
  mrg.assign(nrow,0);for(int i=0;i<nrow;i++){D dd=(X[i]-X[i+1]);D q0=X[i]*(1-X[i])/gm[i],q1=X[i+1]*(1-X[i+1])/gm[i+1],mx=0;if(i==0)q0=q1;for(int r=0;r<=R;r++){D b0=Bt[(size_t)i*(R+1)+r],b1=Bt[(size_t)(i+1)*(R+1)+r],n0=b0*gm[i],n1=b1*gm[i+1];mx=max(mx,dd*dd/4*fabs(b0-b1)+.5*fabs(q0-q1)*(fabs(n0-n1)+max(n0,n1)*fabs(gm[i]-gm[i+1])/min(gm[i],gm[i+1])));}if(i==0)mx+=dd*dd;mrg[i]=mx+1e-12;}
  for(int i=0;i<nrow;i++)for(int q=0;q<sub;q++){T.push_back(X[i]-(X[i]-X[i+1])*q/sub);cel.push_back(i);}T.push_back(X[nrow]);NC=T.size()-1;
  auto fillw=[&](D t,int c,V&w){w.resize(R);D s=(X[c]-t)/(X[c]-X[c+1]),d=(X[c]-t)*(t-X[c+1]);if(d<0)d=0;for(int r=0;r<R;r++)w[r]=(1-s)*Am[(size_t)c*(R+1)+r]+s*Am[(size_t)(c+1)*(R+1)+r]+d*Bt[(size_t)c*(R+1)+r]+mrg[c];};
  int nc=NC; V w0,w1; double maxm=0;for(D q:mrg)maxm=max(maxm,q);printf("rows %d, s-points %d, t-cells %d, largest interpolation margin %.2e\n",nrow,R,NC,maxm);
  NN=(JHI-JLO)*R;eta.resize(NN);for(int n=0;n<NN;n++)eta[n]=b*ldexp(sr[n%R],JLO+n/R);
  KK=(PHI-PLO)*Rr;rho.resize(KK+1);rho[0]=0;for(int m=1;m<=KK;m++)rho[m]=ldexp(1+(D)((m-1)%Rr)/Rr,PLO+(m-1)/Rr);
  mlo=1+(-10-PLO)*Rr; End E[2];for(auto&e:E){e.G.assign(KK+1,0);e.f.assign(NN,0);e.H=e.f;e.k.assign(KK+1,0);} V mu(NN,0),Y(KK+1,0),kp(KK+1,0),dk(KK+1,0),J(NN);D muE=0,muF=0,Xm=0; int n0=0;const D rd=2e-13; int redo=0; D slackmin=1e9;
  auto eval=[&](End&e){ D t=e.t,q=t*t*t*(1-t)/2; for(int n=n0;n<NN;n++)e.H[n]=eta[n]*(-e.c*(JLO+n/R+Mp)+e.w[n%R]); D Fs=t*Gf(e.G,t*(2*eta[NN-R]-t*t/2))-q+muF; D E0=t*e.G[0]+muE;
    static V g;g.resize(NN);for(int n=n0;n<NN;n++)g[n]=.5*(t*Gf(e.G,t*(2*eta[n]-t*t/2))-q)+mu[n];
    for(int sw=0;sw<60;sw++){ D ch=0; for(int n=NN-1;n>=n0;n--){D F2=n+R<NN?e.f[n+R]-e.H[n+R]:Fs; if(sw==0&&n+R<NN)F2=J[n+R]-e.H[n+R]; J[n]=e.H[n]+.5*F2+g[n]+rd*(1+eta[n]); if(n>=NN-R)J[n]=max(J[n],e.H[n]+Fs);}
      st.clear();auto x=[&](int i){return i<0?0.0:eta[i];};auto y=[&](int i){return i<0?E0:J[i];};st.push_back(-1);for(int n=n0;n<NN;n++){while(st.size()>=2){int B=st.back(),A=st[st.size()-2];if((y(B)-y(A))*(x(n)-x(A))<=(y(n)-y(A))*(x(B)-x(A)))st.pop_back();else break;}st.push_back(n);}
      // f = hull at the nodes >= n0 (the point (0,E0) only guarantees that the first segment extended to 0 is >= E0)
      for(size_t p=0;p+1<st.size();p++){int A=st[p],B=st[p+1];D sl=(y(B)-y(A))/(x(B)-x(A));for(int n=(A<0?n0:A);n<=B;n++){D z=n==B?y(B):n==A?y(A):y(A)+sl*(eta[n]-x(A));if(sw)ch=max(ch,fabs(z-e.f[n])/(1+eta[n]));e.f[n]=z;}} if(sw&&ch<1e-14)break; }
    size_t p=1;auto kv=[&](D c){while(p+1<st.size()&&(e.f[st[p+1]]-c)/eta[st[p+1]]>=(e.f[st[p]]-c)/eta[st[p]])p++;while(p>1&&(e.f[st[p-1]]-c)/eta[st[p-1]]>(e.f[st[p]]-c)/eta[st[p]])p--;return (e.f[st[p]]-c)/eta[st[p]];};
    for(int m=0;m<=KK;m=nx(m))e.k[m]=kv(rho[m]*(1-t)+t*e.G[m]-Y[m])+Xm+rd*(1+1/eta[n0]); };
  for(int m=mlo;m<=KK;m++)kp[m]=1; kp[0]=1;for(int m=0;m<=KK;m++)dk[m]=3;
  V sG(KK+1,1),sK(KK+1,1),um,uY; D umE,umF; double t_tot=0;
  for(int c=0;c<nc;c++){ D t0=T[c],t1=T[c+1],h=t0-t1,hh=h*h/8; E[0].t=t0;E[1].t=t1;fillw(t0,cel[c],w0);fillw(t1,cel[c],w1);E[0].w=w0.data();E[1].w=w1.data();for(int e=0;e<2;e++)E[e].c=E[e].t*(1-E[e].t); if(c>0)E[0].G=E[1].G;
    while(rho[mlo]>t1*t1*t1/256&&mlo>1){int nw=max(1,mlo-Rr);D g0=E[0].G[0],g1=E[0].G[mlo],r1=rho[mlo];for(int m=nw;m<mlo;m++){E[0].G[m]=g0+(g1-g0)*rho[m]/r1;kp[m]=max(kp[0],kp[mlo]);dk[m]=max(dk[0],dk[mlo]);sG[m]=sG[0];sK[m]=sK[0];}mlo=nw;}
    n0=0;while(eta[n0]<=t1*t1/4)n0++; D xm=0;for(int r=0;r<R;r++)xm=max(xm,Bt[(size_t)cel[c]*(R+1)+r]);Xm=2*hh*max(0.0,xm-Mp-(JLO+n0/R))*1.0000001;
    for(int tr=0;;tr++){ // margins from the current estimates (times 1.2), then a posteriori check
      auto marg=[&](D fac,V&mu_,V&Y_,D&mE,D&mF){mu_.assign(NN,0);Y_.assign(KK+1,0);for(int n=n0;n<NN;n++){D ra=t1*(2*eta[n]-t1*t1/2),rb=t0*(2*eta[n]-t0*t0/2);if(ra>rb)swap(ra,rb);int ma=seg(ra),mb=seg(rb);ma=ma<=mlo?0:ma-1;if(mb<KK)mb=nx(mb);D KP=0,DK=0,SG=0,SK=0;for(int m=ma;;m=nx(m)){KP=max(KP,kp[m]);DK=max(DK,dk[m]);SG=max(SG,sG[m]);SK=max(SK,sK[m]);if(m>=mb)break;}D rp=max(fabs(2*eta[n]-1.5*t0*t0),fabs(2*eta[n]-1.5*t1*t1));mu_[n]=fac*hh*.5*(2*KP+2*SG*rp+t0*DK+2*t0*SK*rp+3*t0);}
        for(int m=0;m<=KK;m=nx(m))Y_[m]=fac*hh*max(0.0,-2*min(E[0].k[m],E[1].k[m])+t0*dk[m]);mE=fac*hh*(2*max(E[0].k[0],E[1].k[0])+t0*dk[0]+1e-3);mF=fac*hh*(2*max(fabs(E[0].k[KK]),fabs(E[1].k[KK]))*1.5+t0*dk[KK]*1.5+20);};
      marg(1.2+.3*tr,mu,Y,muE,muF); eval(E[0]);V&G0=E[0].G;V&G1=E[1].G;for(int m=0;m<=KK;m=nx(m))G1[m]=G0[m]+h*E[0].k[m];
      for(int it=0;it<30;it++){V ko=E[1].k;eval(E[1]);D ch=0;for(int m=0;m<=KK;m=nx(m)){ch=max(ch,fabs(E[1].k[m]-ko[m]));G1[m]=G0[m]+.5*h*(E[0].k[m]+E[1].k[m]);}if(it&&ch<1e-12)break;}
      V k1=E[1].k;D ze=1e-10;for(int m=0;m<=KK;m=nx(m)){k1[m]+=ze;G1[m]=G0[m]+.5*h*(E[0].k[m]+k1[m]);} eval(E[1]);bool ok=true;for(int m=0;m<=KK;m=nx(m))if(E[1].k[m]>k1[m]){if(getenv("DBG"))printf("cell %d tr %d: k rises at m=%d rho %.3g by %.3e k %.5f\n",c,tr,m,rho[m],E[1].k[m]-k1[m],k1[m]);ok=false;break;} E[1].k=k1;
      for(int m=0;m<=KK;m=nx(m)){kp[m]=max(0.0,max(E[0].k[m],E[1].k[m]));dk[m]=fabs(E[0].k[m]-E[1].k[m])/h;} for(int m=0;m<KK;m=nx(m)){int q=nx(m);D dr=rho[q]-rho[m];sG[m]=max(fabs(G0[q]-G0[m]),fabs(G1[q]-G1[m]))/dr;sK[m]=max(fabs(E[0].k[q]-E[0].k[m]),fabs(E[1].k[q]-E[1].k[m]))/dr;} sG[KK]=sK[KK]=0;
      marg(1.0,um,uY,umE,umF);if(umE>muE||umF>muF){if(getenv("DBG"))printf("muE %.3e/%.3e muF %.3e/%.3e\n",umE,muE,umF,muF);ok=false;}for(int n=n0;n<NN&&ok;n++)if(um[n]>mu[n]){if(getenv("DBG"))printf("mu n %d eta %.4g: %.3e > %.3e\n",n,eta[n],um[n],mu[n]);ok=false;}for(int m=0;m<=KK&&ok;m=nx(m)){if(uY[m]>Y[m]){if(getenv("DBG"))printf("Y m %d rho %.4g: %.3e > %.3e\n",m,rho[m],uY[m],Y[m]);ok=false;}}
      if(ok)break; redo++; if(tr>12){printf("margin loop fails at cell %d\n",c);return 1;} }
    if(c+1==nc||floor(-log2(t1)+1e-9)>floor(-log2(t0)+1e-9)){printf("t=%.6g G0=%.9f k0=%.6f  n0 eta=%.4g mlo=%d redo=%d\n",t1,E[1].G[0],E[1].k[0],eta[n0],mlo,redo);fflush(stdout);} }
  D tau=T[nc],tail=tau*tau/2*(3*log2(1/tau)+0.9+3/(2*log(2.0)));
  printf("b=%.6f theta=%.6f  G0(tau)=%.10f tail %.2e  =>  P(theta) <= %.8f\n",b,lb,E[1].G[0],tail,6*(E[1].G[0]+tail)-lb+1e-10); }
