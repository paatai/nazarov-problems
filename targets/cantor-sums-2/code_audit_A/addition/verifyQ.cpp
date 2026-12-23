// Curated by Paata Ivanisvili
// Rigorous check of the return property for ONE set L and ALL pairs (a,b) of a closed rectangle Q (hostile audit A, targets/cantor-sums-2).
// Input file: Ns Nx X0 HX; the integers S_0<...<S_Ns (row boundaries are S_i/2^30); the number of deleted cells and their list (i,j).
// Column boundaries: X_j=(X0+j)/2^HX.  L = union of the closed cells [S_i,S_{i+1}]x[X_j,X_{j+1}] that are not deleted (coordinates s, x=(t+s)/(1+s)).
// For every cell of L and every (a,b) in Q the program finds digits w_0..w_{m-1}, e_0..e_{n-1}, m+n>=1, such that the point (s',x') of the pair of pieces
//   u+a^m C_a,  s(v+b^n C_b)+t,   u=(1-a) sum w_i a^i, v=(1-b) sum e_i b^i,       s'=s b^n/a^m,   x'=(x(1+s)-s v'-u)/(a^m+s b^n), v'=(1-b) sum (1-e_i) b^i,
// lies in L.  Candidates are found in floating point; they are ACCEPTED only by accept(), which works with integers (fixed point 2^-56) rounded outwards.
// Cells are quartered and Q is quartered when necessary.
// usage: verifyQ file a_lo a_hi b_lo b_hi denominator      (integers: a in [a_lo,a_hi]/denominator etc.)
#include <cstdio>
#include <cstdlib>
#include <cstdint>
#include <cmath>
#include <vector>
#include <memory>
#include <algorithm>
#include <string>
using namespace std;
typedef long long i64; typedef __int128 i128; typedef unsigned long long u64;
static const int SH=56; static const i64 ONE=1LL<<SH;
static i64 fl(i128 p){ return (i64)(p>>SH); }                       // floor(p/2^56), p>=0 or negative (arithmetic shift = floor)
static i64 ce(i128 p){ return -(i64)((-p)>>SH); }                   // ceil
static i64 dfl(i64 p,i64 q){ i128 z=(i128)p<<SH; return (i64)(z/q); }                 // floor(p/q), p>=0,q>0
static i64 dce(i64 p,i64 q){ i128 z=(i128)p<<SH; return (i64)((z+q-1)/q); }           // ceil(p/q), p>=0,q>0
static int Ns,Nx,X0,HX,W; static vector<i64> S; static vector<u64> bits; static vector<double> Sd; static double x0d,hxd;
static bool isdel(int i,int j){ return bits[(size_t)i*W+(j>>6)]>>(j&63)&1; }
static bool clean(int i1,int i2,int j1,int j2){ if(i1<0||j1<0||i2>Ns||j2>Nx||i1>=i2||j1>=j2) return false; int w1=j1>>6,w2=(j2-1)>>6; u64 m1=~0ull<<(j1&63),m2=~0ull>>(63-((j2-1)&63));
  for(int i=i1;i<i2;i++){ const u64*r=&bits[(size_t)i*W]; if(w1==w2){ if(r[w1]&m1&m2) return false; continue; } if(r[w1]&m1) return false; for(int k=w1+1;k<w2;k++) if(r[k]) return false; if(r[w2]&m2) return false; } return true; }
static const int M=26;
struct Par{ i64 a1,a2,b1,b2; i64 pal[M],pah[M],pbl[M],pbh[M],tal[M],tah[M],tbl[M],tbh[M]; double A1,A2,B1,B2,dpal[M],dpah[M],dpbl[M],dpbh[M],dtal[M],dtah[M],dtbl[M],dtbh[M]; unique_ptr<Par> ch[4]; };
static long long npar=0;
static void fill(i64 c1,i64 c2,i64*pl,i64*ph,i64*tl,i64*th){ pl[0]=ph[0]=ONE; for(int i=1;i<M;i++){ pl[i]=fl((i128)pl[i-1]*c1); ph[i]=ce((i128)ph[i-1]*c2); }
  tl[0]=ONE-c2; th[0]=ONE-c1; for(int i=1;i<M;i++){ tl[i]=fl((i128)pl[i]*(ONE-c1)); th[i]=ce((i128)ph[i]*(ONE-c2)); } }   // (1-c)c^i is increasing in c<1/2 for i>=1
static unique_ptr<Par> mk(i64 a1,i64 a2,i64 b1,i64 b2){ unique_ptr<Par> p(new Par); npar++; p->a1=a1;p->a2=a2;p->b1=b1;p->b2=b2; fill(a1,a2,p->pal,p->pah,p->tal,p->tah); fill(b1,b2,p->pbl,p->pbh,p->tbl,p->tbh); double f=1.0/ONE; p->A1=a1*f;p->A2=a2*f;p->B1=b1*f;p->B2=b2*f;
  for(int i=0;i<M;i++){ p->dpal[i]=p->pal[i]*f;p->dpah[i]=p->pah[i]*f;p->dpbl[i]=p->pbl[i]*f;p->dpbh[i]=p->pbh[i]*f;p->dtal[i]=p->tal[i]*f;p->dtah[i]=p->tah[i]*f;p->dtbl[i]=p->tbl[i]*f;p->dtbh[i]=p->tbh[i]*f; } return p; }
struct Box{ i64 s1,s2,x1,x2; }; struct Wd{ int m,n; unsigned w,e; };
static bool accept(const Box&B,const Par&P,const Wd&d){                       // the only decision used in the proof
  if(d.m+d.n<1||d.m>=M||d.n>=M) return false; i64 ul=0,uh=0,vl=0,vh=0; for(int i=0;i<d.m;i++) if(d.w>>i&1){ ul+=P.tal[i]; uh+=P.tah[i]; } for(int i=0;i<d.n;i++) if(!(d.e>>i&1)){ vl+=P.tbl[i]; vh+=P.tbh[i]; }
  i64 lo=INT64_MAX,hi=INT64_MIN; for(int c=0;c<2;c++){ i64 s=c?B.s2:B.s1; i64 p1=fl((i128)B.x1*(ONE+s))-ce((i128)s*vh)-uh, p2=ce((i128)B.x2*(ONE+s))-fl((i128)s*vl)-ul; i64 D1=P.pal[d.m]+fl((i128)s*P.pbl[d.n]),D2=P.pah[d.m]+ce((i128)s*P.pbh[d.n]);
    if(p1<=0||p2<=0||D1<=0) return false; if(p2>=D1) return false; lo=min(lo,dfl(p1,D2)); hi=max(hi,dce(p2,D1)); }
  i64 r1=dfl(fl((i128)B.s1*P.pbl[d.n]),P.pah[d.m]); i128 q=(i128)ce((i128)B.s2*P.pbh[d.n]); i128 z=((q<<SH)+P.pal[d.m]-1)/P.pal[d.m]; if(z>S[Ns]) return false; i64 r2=(i64)z; if(r1<S[0]) return false;
  int i1=(int)(upper_bound(S.begin(),S.end(),r1)-S.begin())-1, i2=(int)(lower_bound(S.begin(),S.end(),r2)-S.begin());                     // S[i1]<=r1, r2<=S[i2]
  i64 cell=1LL<<(SH-HX), o=(i64)X0*cell; if(lo<o||hi>o+(i64)Nx*cell) return false; int j1=(int)((lo-o)/cell), j2=(int)((hi-o+cell-1)/cell); return clean(i1,i2,j1,j2); }
static long long nacc=0,nfind=0,nhint=0,nrej=0; static int maxm=0,maxn=0,maxd=0,maxq=0; static Wd hint[8]; static int nh=0,ph=0;
struct St{ Wd d; double u1,u2,v1,v2; };
static bool good(const Box&B,const Par&P,const Wd&d){ if(accept(B,P,d)){ nacc++; maxm=max(maxm,d.m); maxn=max(maxn,d.n); return true; } return false; }
static bool find(const Box&B,const Par&P,int maxs){ nfind++; for(int k=0;k<nh;k++) if(good(B,P,hint[k])){ nhint++; return true; }
  static vector<St> L,N; double f=1.0/ONE,s1=B.s1*f,s2=B.s2*f,x1=B.x1*f,x2=B.x2*f,xl=x0d,xr=x0d+Nx*hxd; L.clear(); L.push_back({{0,0,0,0},0,0,0,0});
  for(int k=1;k<=maxs;k++){ N.clear(); for(auto&q:L){ double sm=s2*P.dpbh[q.d.n]/P.dpal[q.d.m],sn=s1*P.dpbl[q.d.n]/P.dpah[q.d.m];
      if(q.d.m<M-1&&sm/P.A1<=Sd[Ns]) for(int c=0;c<2;c++){ St r=q; if(c){ r.d.w|=1u<<q.d.m; r.u1+=P.dtal[q.d.m]; r.u2+=P.dtah[q.d.m]; } r.d.m++; N.push_back(r); }
      if(q.d.n<M-1&&sn*P.B1>=Sd[0]) for(int c=0;c<2;c++){ St r=q; if(c) r.d.e|=1u<<q.d.n; else { r.v1+=P.dtbl[q.d.n]; r.v2+=P.dtbh[q.d.n]; } r.d.n++; bool dup=false; for(auto&z:N) if(z.d.m==r.d.m&&z.d.n==r.d.n&&z.d.w==r.d.w&&z.d.e==r.d.e){dup=true;break;} if(!dup) N.push_back(r); } }
    L.clear(); for(auto&r:N){ double lo=1e9,hi=-1e9,A1=P.dpal[r.d.m],A2=P.dpah[r.d.m],B1=P.dpbl[r.d.n],B2=P.dpbh[r.d.n]; for(int c=0;c<2;c++){ double s=c?s2:s1,D1=A1+s*B1,D2=A2+s*B2,P1=x1*(1+s)-s*r.v2-r.u2,P2=x2*(1+s)-s*r.v1-r.u1; double l=P1>=0?P1/D2:P1/D1,h=P2>=0?P2/D1:P2/D2; lo=min(lo,l); hi=max(hi,h); }
      if(lo<-1e-9||hi>1+1e-9||hi-lo>xr-xl) continue; L.push_back(r);
      if(lo>=xl&&hi<=xr){ if(good(B,P,r.d)){ hint[ph]=r.d; ph=(ph+1)%8; nh=min(nh+1,8); return true; } nrej++; } }
    if(L.empty()||L.size()>4000) return false; } return false; }
static const long long PARMAX=200000;   // cap on the number of stored parameter rectangles (memory: about 6 kB each); beyond it the program gives up
static bool cover(const Box&B,Par&P,int d,int q,int DM,int QM){ if(npar>PARMAX){ printf("NOT VERIFIED (more than %lld parameter rectangles needed)\n",PARMAX); exit(3); }
  maxd=max(maxd,d); maxq=max(maxq,q); if(find(B,P,24)) return true;
  double f=1.0/ONE; double s=B.s2*f; double pe=1.7*(P.A2-P.A1)+1.7*s*(P.B2-P.B1), be=(B.x2-B.x1)*f*(1+s)+0.3*(B.s2-B.s1)*f;
  bool sq=(pe>be&&q<QM)||d>=DM; if(sq){ if(q>=QM) return false; if(!P.ch[0]){ i64 am=P.a1+(P.a2-P.a1)/2,bm=P.b1+(P.b2-P.b1)/2; P.ch[0]=mk(P.a1,am,P.b1,bm);P.ch[1]=mk(am,P.a2,P.b1,bm);P.ch[2]=mk(P.a1,am,bm,P.b2);P.ch[3]=mk(am,P.a2,bm,P.b2); }
    for(int k=0;k<4;k++) if(!cover(B,*P.ch[k],d,q+1,DM,QM)) return false; return true; }
  if((B.s1+B.s2)&1||(B.x1+B.x2)&1) return false; i64 sm=(B.s1+B.s2)/2,xm=(B.x1+B.x2)/2; Box C[4]={{B.s1,sm,B.x1,xm},{sm,B.s2,B.x1,xm},{B.s1,sm,xm,B.x2},{sm,B.s2,xm,B.x2}}; for(int k=0;k<4;k++) if(!cover(C[k],P,d+1,q,DM,QM)) return false; return true; }
static vector<pair<int,int>> failed; static long long covered=0;
static void block(int i1,int i2,int j1,int j2,Par&P,int DM,int QM){ bool any=false; for(int i=i1;i<i2&&!any;i++) for(int j=j1;j<j2;j++) if(!isdel(i,j)){any=true;break;} if(!any) return; i64 cell=1LL<<(SH-HX); Box B={S[i1],S[i2],(X0+j1)*cell,(X0+j2)*cell};
  if(i2-i1==1&&j2-j1==1){ if(cover(B,P,0,0,DM,QM)) covered++; else failed.push_back({i1,j1}); return; }
  if(clean(i1,i2,j1,j2)&&find(B,P,12)){ covered+=(long long)(i2-i1)*(j2-j1); return; }
  int im=(i1+i2+1)/2,jm=(j1+j2+1)/2; int I[3]={i1,im,i2},J[3]={j1,jm,j2}; for(int p=0;p<2;p++)for(int q=0;q<2;q++) if(I[p]<I[p+1]&&J[q]<J[q+1]) block(I[p],I[p+1],J[q],J[q+1],P,DM,QM); }
int main(int c,char**v){ FILE*fh=fopen(v[1],"r"); if(!fh||fscanf(fh,"%d %d %d %d",&Ns,&Nx,&X0,&HX)!=4) return 1; S.resize(Ns+1); for(auto&z:S){ i64 q; if(fscanf(fh,"%lld",&q)!=1) return 1; z=q<<(SH-30); } for(int i=0;i<Ns;i++) if(S[i]>=S[i+1]) return 1; W=(Nx+63)/64; bits.assign((size_t)Ns*W,0); long long nd,cnt=0; if(fscanf(fh,"%lld",&nd)!=1) return 1; for(long long k=0;k<nd;k++){ int i,j; if(fscanf(fh,"%d %d",&i,&j)!=2||i<0||i>=Ns||j<0||j>=Nx||isdel(i,j)) return 1; bits[(size_t)i*W+(j>>6)]|=1ull<<(j&63); cnt++; } fclose(fh);
  if(X0<=0||2*X0+Nx!=(1<<HX)) return 1; Sd.resize(Ns+1); for(int i=0;i<=Ns;i++) Sd[i]=S[i]/(double)ONE; x0d=X0/(double)(1<<HX); hxd=1.0/(1<<HX);
  i64 al=atoll(v[2]),ah=atoll(v[3]),bl=atoll(v[4]),bh=atoll(v[5]),dn=atoll(v[6]); int part=c>7?atoi(v[7]):0,parts=c>8?atoi(v[8]):1; const char*ff=c>9?v[9]:nullptr;
  auto down=[&](i64 p){ return (i64)(((i128)p<<SH)/dn); }; auto up=[&](i64 p){ return (i64)((((i128)p<<SH)+dn-1)/dn); }; i64 a1=down(al),a2=up(ah),b1=down(bl),b2=up(bh); if(!(0<a1&&a1<a2&&2*a2<ONE&&0<b1&&b1<b2&&2*b2<ONE)) return 1;
  unique_ptr<Par> R=mk(a1,a2,b1,b2); int bi=0; for(int i=0;i<Ns;i+=32,bi++){ if(bi%parts!=part) continue; for(int j=0;j<Nx;j+=32) block(i,min(i+32,Ns),j,min(j+32,Nx),*R,9,14); if(bi%16==part&&c>7){ fprintf(stderr,"row block %d, words %lld, searches %lld, failed cells %zu\n",bi,nacc,nfind,failed.size()); } }
  long long want=0; int minrow=Nx; bool one=false; for(int i=0;i<Ns;i++){ int k=0; for(int j=0;j<Nx;j++) k+=!isdel(i,j); minrow=min(minrow,k); if((i/32)%parts==part) want+=k; if(S[i]<=ONE&&ONE<=S[i+1]) one=(k==Nx)||one; }
  printf("Q = [%lld,%lld]/%lld x [%lld,%lld]/%lld; grid %d x %d, deleted %lld; part %d of %d: cells of L %lld, covered %lld, failed %zu\n",al,ah,dn,bl,bh,dn,Ns,Nx,cnt,part,parts,want,covered,failed.size());
  printf("pairs (box, parameter rectangle) accepted: %lld; searches %lld (hints %lld); candidates rejected by accept(): %lld; digits at most %d of C_a, %d of C_b; quarterings of a cell <= %d, of Q <= %d; parameter rectangles %lld\n",nacc,nfind,nhint,nrej,maxm,maxn,maxd,maxq,npar);
  bool range=(i128)S[Ns]*a1>(i128)S[0]*ONE&&(i128)S[Ns]*b1>(i128)S[0]*ONE; printf("every row has a cell of L: %s (minimum %d); row with s=1 complete: %s; S_N/S_0 > max(1/a,1/b) on Q: %s; x from %.6f to %.6f, s from %.6f to %.6f\n",minrow>0?"yes":"NO",minrow,one?"yes":"no",range?"yes":"NO",x0d,1-x0d,Sd[0],Sd[Ns]);
  if(ff&&!failed.empty()){ FILE*g=fopen(ff,"w"); for(auto&z:failed) fprintf(g,"%d %d\n",z.first,z.second); fclose(g); }
  bool ok=covered==want&&failed.empty()&&minrow>0&&range&&one; printf(ok?"RETURN PROPERTY VERIFIED FOR ALL (a,b) IN Q\n":"NOT VERIFIED\n"); return ok?0:2; }
