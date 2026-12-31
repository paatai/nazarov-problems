// Curated by Paata Ivanisvili
// common routines: graded lattice, level functions (least biconcave majorants), pair conditions
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <cmath>
#include <vector>
#include <algorithm>
#include <ctime>
using namespace std; typedef vector<double> Vd; typedef vector<int> Vi;
static const double SS=1.0/256, CH=2.85;
static double A_(double t){return t*(1-t);}
static double thf(double t){ return t>0? t*(log2(1/t)-CH):0; }
struct Lat{ int n,Q,qt,M,M1; Vd x; Vi dbl,hlf; int iS,i2S;
  void make(int Q_,int qt_,int M_,int M1_){ Q=Q_;qt=qt_;M=M_;M1=M1_; x.clear(); x.push_back(0); for(int q=Q-1;q>=0;q--){ int m=q<qt?M1:M; for(int i=0;i<m;i++) x.push_back(ldexp(0.5+i/(2.0*m),-q)); } x.push_back(1); n=x.size(); dbl.assign(n,-1); hlf.assign(n,-1); for(int i=1;i<n;i++){ int k=find(2*x[i]); if(k>=0){dbl[i]=k;hlf[k]=i;} } iS=find(SS); i2S=find(2*SS); }
  int find(double v)const{ int k=lower_bound(x.begin(),x.end(),v)-x.begin(); return (k<(int)x.size()&&x[k]==v)?k:-1; }
  int floorn(double v)const{ int k=upper_bound(x.begin(),x.end(),v)-x.begin()-1; return min(k,n-2); } };
struct Dat{ int n; Vd x,F; Vd g; };
static bool readbin(const char*fn,Dat&D){ FILE*f=fopen(fn,"rb"); if(!f) return false; int h[2]; if(fread(h,4,2,f)!=2) return false; D.n=h[0]; D.x.resize(D.n); D.F.resize((size_t)D.n*D.n); size_t a=fread(D.x.data(),8,D.n,f), b=fread(D.F.data(),8,(size_t)D.n*D.n,f); fclose(f); return a==(size_t)D.n&&b==(size_t)D.n*D.n; }
static void gammaof(const Vd&x,Vd&g,Vd&e,bool zero1){ int n=x.size(); g.assign(n,0); e.assign(n,0); int iS=lower_bound(x.begin(),x.end(),SS)-x.begin(), i2=lower_bound(x.begin(),x.end(),2*SS)-x.begin(); for(int i=1;i<n;i++){ if(x[i]<=SS) g[i]=x[i]; else { double D=x[i]-x[i-1]; if(i<n-1) D=max(D,x[i+1]-x[i]); double ee=(1+1e-4)*D*D/4; if(zero1){ if(i==n-1) ee=0; if(i==n-2){ double d=1-x[i]; ee=max(ee,(1+1e-4)*d*d); } } g[i]=A_(x[i])+ee; } } double g2=g[i2]; for(int i=iS+1;i<i2;i++) g[i]=SS+(g2-SS)*(x[i]-SS)/SS; for(int i=0;i<n;i++) e[i]=g[i]-A_(x[i]); }
// ---- level functions
struct Lev{ double p; int i0,m; Vd W; int sweeps; double viol; };
struct HullWS{ Vi st; Vd sl; };
static HullWS ws;
static inline double rowhull(const double*x,const double*idx,double*f,int m){ int*st=ws.st.data(); double*sl=ws.sl.data(); int s=0; st[0]=0; sl[0]=1e300; for(int i=1;i<m;i++){ int t=st[s]; double c=(t==i-1)?(f[i]-f[t])*idx[i]:(f[i]-f[t])/(x[i]-x[t]); while(s>0&&c>sl[s]){ s--; t=st[s]; c=(f[i]-f[t])/(x[i]-x[t]); } s++; st[s]=i; sl[s]=c; }
  if(s==m-1) return 0; double mx=0; for(int k=1;k<=s;k++){ int a=st[k-1],b=st[k]; if(b==a+1) continue; double c=sl[k],fa=f[a],xa=x[a]; for(int i=a+1;i<b;i++){ double v=fa+c*(x[i]-xa); double d=v-f[i]; if(d>2e-15*(v<0?-v:v)){ f[i]=v; if(d>mx) mx=d; } } } return mx; }
struct LevCtx{ const Lat*L; const double*H; int n; Vd xc,idx; vector<char> dirty; int mode=0; };
static const double K0C=1/0.69314718055994530942-0.52876637294489761;
static double thp(double t,double p){ return t>=p*0.69314718055994530942? thf(t) : p+t*(log2(1/p)-K0C-CH); }
static double symm(double*W,int m,vector<char>&dirty,double thr){ const int B=48; double mx=0; for(int a=0;a<m;a+=B) for(int b=a;b<m;b+=B){ int ae=min(m,a+B),be=min(m,b+B); for(int i=a;i<ae;i++){ double*wi=W+(size_t)i*m; for(int j=max(b,i+1);j<be;j++){ double u=wi[j],v=W[(size_t)j*m+i]; if(u>v){ if(u-v>thr) dirty[j]=1; if(u-v>mx)mx=u-v; W[(size_t)j*m+i]=u; } else if(v>u){ if(v-u>thr) dirty[i]=1; if(v-u>mx)mx=v-u; wi[j]=v; } } } } return mx; }
// least majorant, start: W (already >= obstacles or not), tolerances relative to p
static void levsolve(LevCtx&C,Lev&V,double tol,int maxs){ const Lat&L=*C.L; int i0=V.i0,m=V.m; C.xc.resize(m); C.idx.assign(m,0); C.xc[0]=0; for(int c=1;c<m;c++) C.xc[c]=L.x[i0+c-1]; for(int c=1;c<m;c++) C.idx[c]=1/(C.xc[c]-C.xc[c-1]); if((int)ws.st.size()<m+5){ ws.st.resize(m+5); ws.sl.resize(m+5);} C.dirty.assign(m,1); double*W=V.W.data(); double p=V.p; for(int c=0;c<m;c++){ double b= C.mode==0? p*(1-C.xc[c]) : (C.xc[c]<=SS? p : p*(1-C.xc[c])/(1-SS)); if(W[c]<b) W[c]=b; if(W[(size_t)c*m]<b) W[(size_t)c*m]=b; } for(int c=1;c<m;c++){ const double*h=C.H+(size_t)(i0+c-1)*C.n+i0; double*w=W+(size_t)c*m+1; for(int k=0;k<m-1;k++) if(w[k]<h[k]) w[k]=h[k]; }
  if(C.mode==1) for(int c=1;c<m&&C.xc[c]<=SS;c++) for(int k=1;k<m&&C.xc[k]<=SS;k++){ double v=thp(C.xc[c]*C.xc[k],p); if(W[(size_t)c*m+k]<v) W[(size_t)c*m+k]=v; }
  double thr=tol*p; int it=0; for(;it<maxs;it++){ double ch=0; for(int c=0;c<m;c++) if(C.dirty[c]){ C.dirty[c]=0; double d=rowhull(C.xc.data(),C.idx.data(),W+(size_t)c*m,m); if(d>ch) ch=d; } double c2=symm(W,m,C.dirty,thr*0.1); if(max(ch,c2)<thr) break; } V.sweeps=it; }
static void levinit(const Lat&L,Lev&V,double p){ V.p=p; int k=(int)floor(log2(p)+1e-12)-3; int i0=L.find(ldexp(1.0,k)); if(i0<0) i0=1; V.i0=i0; V.m=L.n-i0+1; V.W.assign((size_t)V.m*V.m,0.0); }
// extrapolated start from two levels a (nearer), b (farther): value a+(a-b)*(p-pa)/(pa-pb) on common nodes
static void levguess(Lev&V,const Lev&a,const Lev*b,double relax){ int m=V.m; for(int c=0;c<m;c++){ int ca= c==0?0:V.i0+c-1-a.i0+1; for(int k=0;k<m;k++){ int ka=k==0?0:V.i0+k-1-a.i0+1; if(ca<0||ka<0||(c>0&&ca<1)||(k>0&&ka<1)) continue; double w=a.W[(size_t)ca*a.m+ka]; if(b){ int cb= c==0?0:V.i0+c-1-b->i0+1, kb=k==0?0:V.i0+k-1-b->i0+1; if((c==0||cb>=1)&&(k==0||kb>=1)) w+=relax*(w-b->W[(size_t)cb*b->m+kb])*(V.p-a.p)/(a.p-b->p); else w=0; } V.W[(size_t)c*m+k]=w; } } }
