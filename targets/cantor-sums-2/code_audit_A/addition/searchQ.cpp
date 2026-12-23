// Curated by Paata Ivanisvili
// Search (floating point, not part of any proof) for ONE set L with the return property for all (a,b) of a rectangle
// Q = [a0-da,a0+da] x [b0-db,b0+db].  Dyadic grid: X_j = X0/2^HX + j/2^HX (0<=j<=Nx), S_i integer multiples of 2^-30.
// The deletion process is run at sample parameters (a grid K x K over Q, each with a small tolerance), starting from the common list of
// deleted cells, until no sample needs a new deletion.
// usage: searchQ a0 b0 da db Ns HX extra maxsteps maxdepth K tolfactor outfile maxfrac tmax [S0 SN]
#include <cstdio>
#include <cstdlib>
#include <cstdint>
#include <cmath>
#include <vector>
#include <algorithm>
#include <chrono>
using namespace std;
typedef unsigned long long u64;
static double a1,a2,b1,b2,x0,hx; static int Ns,Nx,W,MAXS,MAXD; static vector<double> S; static vector<long long> SI; static vector<u64> bits; static double lS0,dl;
static inline bool isdel(int i,int j){ return bits[(size_t)i*W+(j>>6)]>>(j&63)&1; }
static bool clean(int i1,int i2,int j1,int j2){ if(i1<0||j1<0||i2>Ns||j2>Nx) return false; int w1=j1>>6,w2=(j2-1)>>6; u64 m1=~0ull<<(j1&63), m2=~0ull>>(63-((j2-1)&63));
  for(int i=i1;i<i2;i++){ const u64*r=&bits[(size_t)i*W]; if(w1==w2){ if(r[w1]&m1&m2) return false; } else { if(r[w1]&m1) return false; for(int k=w1+1;k<w2;k++) if(r[k]) return false; if(r[w2]&m2) return false; } } return true; }
struct Rec{ int i,j,sz; int d,p,q; int I1,I2,J1,J2; };
static double pa1[64],pa2[64],pb1[64],pb2[64];
struct St{ int m,n; unsigned w,e; double u1,u2,v1,v2; };
static inline int srow(double s){ if(s<S[0]) return -1; if(s>S[Ns]) return Ns+1; int i=(int)((log(s)-lS0)/dl); if(i<0)i=0; if(i>Ns)i=Ns; while(i>0&&S[i]>s) i--; while(i<Ns&&S[i+1]<=s) i++; return i; }
static bool cover(double s1,double s2,double x1,double x2,int maxs,Rec&R){
  static vector<St> L,N; L.clear(); L.push_back({0,0,0u,0u,0,0,0,0}); const double eps=1e-11;
  for(int k=1;k<=maxs;k++){ N.clear();
    for(auto&q:L){ double smax=s2*pb2[q.n]/pa1[q.m], smin=s1*pb1[q.n]/pa2[q.m];
      if(smax/a1<=S[Ns]) for(int d=0;d<2;d++){ St r=q; if(d){ r.w|=1u<<q.m; if(q.m==0){ r.u1+=1-a2; r.u2+=1-a1; } else { r.u1+=(1-a1)*pa1[q.m]; r.u2+=(1-a2)*pa2[q.m]; } } r.m++; N.push_back(r); }
      if(smin*b1>=S[0]) for(int d=0;d<2;d++){ St r=q; if(!d){ if(q.n==0){ r.v1+=1-b2; r.v2+=1-b1; } else { r.v1+=(1-b1)*pb1[q.n]; r.v2+=(1-b2)*pb2[q.n]; } } else r.e|=1u<<q.n; r.n++; 
          bool dup=false; for(auto&z:N) if(z.m==r.m&&z.n==r.n&&z.w==r.w&&z.e==r.e){dup=true;break;} if(!dup) N.push_back(r); } }
    L.clear();   // here v1,v2 bound the COMPLEMENTARY sum (1-b) sum (1-e_i) b^i, so that P = x(1+s) - s v' - u
    for(auto&r:N){ double lo=1e9,hi=-1e9; double A1=pa1[r.m],A2=pa2[r.m],B1=pb1[r.n],B2=pb2[r.n];
      for(int c=0;c<2;c++){ double s=c?s2:s1; double D1=A1+s*B1,D2=A2+s*B2; double P1=x1*(1+s)-s*r.v2-r.u2, P2=x2*(1+s)-s*r.v1-r.u1;
        double l=P1>=0?P1/D2:P1/D1, h=P2>=0?P2/D1:P2/D2; if(l<lo)lo=l; if(h>hi)hi=h; }
      if(lo< -1e-9||hi>1+1e-9||hi-lo>Nx*hx) continue; L.push_back(r);
      if(lo>=x0+eps&&hi<=x0+Nx*hx-eps){ double sa=s1*B1/A2,sb=s2*B2/A1; if(sa*(1-eps)<S[0]||sb*(1+eps)>S[Ns]) continue;
        int I1=srow(sa*(1-eps)),I2=srow(sb*(1+eps))+1; if(I2>Ns) I2=Ns; int J1=(int)floor((lo-x0)/hx-1e-7),J2=(int)ceil((hi-x0)/hx+1e-7); if(J1<0||J2>Nx) continue;
        if(clean(I1,I2,J1,J2)){ R.I1=I1;R.I2=I2;R.J1=J1;R.J2=J2; return true; } } }
    if(L.empty()||L.size()>4000) return false; }
  return false; }
static chrono::steady_clock::time_point T0; static double el(){return chrono::duration<double>(chrono::steady_clock::now()-T0).count();} static double tmax; static long long ndel=0; static double maxfrac;
static void setpar(double A0,double B0,double DA,double DB){ a1=A0-DA;a2=A0+DA;b1=B0-DB;b2=B0+DB; pa1[0]=pa2[0]=pb1[0]=pb2[0]=1; for(int i=1;i<64;i++){pa1[i]=pa1[i-1]*a1;pa2[i]=pa2[i-1]*a2;pb1[i]=pb1[i-1]*b1;pb2[i]=pb2[i-1]*b2;} }
static long long process(size_t&nrec,int&passes){ vector<Rec> recs,todo,keep; int B=64; long long start=ndel; for(int i=0;i<Ns;i+=B) for(int j=0;j<Nx;j+=B){ Rec r={}; r.i=i;r.j=j;r.sz=B; todo.push_back(r); } passes=0;
  while(true){ passes++;
    while(!todo.empty()){ Rec r=todo.back(); todo.pop_back();
      if(r.d==0&&r.sz>1){ int i2=min(r.i+r.sz,Ns),j2=min(r.j+r.sz,Nx); if(r.i>=Ns||r.j>=Nx) continue; bool cl=clean(r.i,i2,r.j,j2); bool full=(r.i+r.sz<=Ns&&r.j+r.sz<=Nx);
        if(cl&&full&&r.sz<=32&&cover(S[r.i],S[i2],x0+hx*r.j,x0+hx*j2,12,r)){ recs.push_back(r); continue; }
        int g=r.sz/2; for(int p=0;p<2;p++)for(int q=0;q<2;q++){ Rec z={}; z.i=r.i+p*g;z.j=r.j+q*g;z.sz=g; todo.push_back(z);} continue; }
      if(isdel(r.i,r.j)) continue;
      double sa=S[r.i],sb=S[r.i+1],xa=x0+hx*r.j; double f=1.0/(1<<r.d); double s1=sa+(sb-sa)*f*r.p,s2=sa+(sb-sa)*f*(r.p+1),y1=xa+hx*f*r.q,y2=xa+hx*f*(r.q+1);
      if(cover(s1,s2,y1,y2,MAXS,r)){ recs.push_back(r); continue; }
      if(r.d<MAXD){ for(int p=0;p<2;p++)for(int q=0;q<2;q++){ Rec z={}; z.i=r.i;z.j=r.j;z.sz=1;z.d=r.d+1;z.p=2*r.p+p;z.q=2*r.q+q; todo.push_back(z);} continue; }
      bits[(size_t)r.i*W+(r.j>>6)]|=1ull<<(r.j&63); ndel++; }
    keep.clear(); for(auto&r:recs){ if(r.sz==1&&isdel(r.i,r.j)) continue; if(clean(r.I1,r.I2,r.J1,r.J2)) keep.push_back(r); else todo.push_back(r); } recs.swap(keep);
    if(todo.empty()) break; if(ndel>maxfrac*Ns*(double)Nx||el()>tmax) return -1; }
  nrec=recs.size(); return ndel-start; }
int main(int c,char**v){ double a0=atof(v[1]),b0=atof(v[2]),da=atof(v[3]),db=atof(v[4]); Ns=atoi(v[5]); int HX=atoi(v[6]); double extra=atof(v[7]); MAXS=atoi(v[8]);MAXD=atoi(v[9]); int K=atoi(v[10]); double tf=atof(v[11]); const char*out=v[12]; maxfrac=atof(v[13]); tmax=atof(v[14]); T0=chrono::steady_clock::now();
  int X0=(int)lround(0.34*(1<<HX)); Nx=(1<<HX)-2*X0; x0=X0/(double)(1<<HX); hx=1.0/(1<<HX); W=(Nx+63)/64; bits.assign((size_t)Ns*W,0);
  auto prod=[](double a,double b){return a*b/((1-2*a)*(1-2*b));}; double pmin=prod(a0-da,b0-db),pmax=prod(a0+da,b0+db);
  double u=1-2*(a0-da),u2=1-2*(a0+da),V=1/(1-2*(b0-db)),V2=1/(1-2*(b0+db)),w=max(-log(pmin),0.0); double S0=u2*exp(-w-extra),SN=V2*exp(w+extra); (void)u;(void)V; if(c>16){ S0=atof(v[15]); SN=atof(v[16]); }
  printf("Q: a in [%.8f,%.8f], b in [%.8f,%.8f]; thickness product in [%.6f,%.6f]; log b/log a in [%.6f,%.6f]; s from %.6f to %.6f (ratio %.4f, 1/a up to %.4f)\n",a0-da,a0+da,b0-db,b0+db,pmin,pmax,log(b0+db)/log(a0-da),log(b0-db)/log(a0+da),S0,SN,SN/S0,1/(a0-da));
  SI.resize(Ns+1); S.resize(Ns+1); for(int i=0;i<=Ns;i++){ SI[i]=llround(S0*pow(SN/S0,(double)i/Ns)*(1<<30)); S[i]=SI[i]/(double)(1<<30);} lS0=log(S[0]); dl=log(S[Ns]/S[0])/Ns;
  bool ok=true; int round=0; size_t nr=0; int ps=0; double ta=da/K*tf, tb=db/K*tf; 
  while(ok){ round++; long long nw=0; size_t mx=0; for(int i=0;i<K&&ok;i++)for(int j=0;j<K&&ok;j++){ double A=a0-da+2*da*(K==1?0.5:(double)i/(K-1)),B=b0-db+2*db*(K==1?0.5:(double)j/(K-1)); setpar(A,B,ta,tb); long long z=process(nr,ps); if(z<0){ok=false;break;} nw+=z; mx=max(mx,nr); }
    printf("round %d: new deletions %lld, total %lld (%.4f %%), boxes up to %zu, last passes %d, %.1f s\n",round,nw,ndel,100.0*ndel/((double)Ns*Nx),mx,ps,el()); fflush(stdout); if(nw==0) break; }
  int minrow=Nx; for(int i=0;i<Ns;i++){ int k=0; for(int j=0;j<Nx;j++) k+=!isdel(i,j); minrow=min(minrow,k);} 
  printf("%s: %lld of %lld cells, smallest row %d of %d\n",ok&&minrow>0?"SUCCESS":"FAIL",(long long)Ns*Nx-ndel,(long long)Ns*Nx,minrow,Nx);
  if(ok&&minrow>0){ FILE*f=fopen(out,"w"); fprintf(f,"%d %d %d %d\n",Ns,Nx,X0,HX); for(auto z:SI) fprintf(f,"%lld ",z); fprintf(f,"\n%lld\n",ndel); for(int i=0;i<Ns;i++)for(int j=0;j<Nx;j++) if(isdel(i,j)) fprintf(f,"%d %d\n",i,j); fclose(f);} return 0; }
