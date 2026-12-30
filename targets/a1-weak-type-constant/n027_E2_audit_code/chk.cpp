// Curated by Paata Ivanisvili
// Independent checker for the finite certificate (K0)-(K6) of constructor_E.md, written from the text (Sections 2-4).
// (K6): R = g(z)-g(z+)/2-Phi(z-;g(z+)/Q)/2 >= 0.  Phi is convex, piecewise affine in q, so R = min_k R_k, R_k polynomial in t of degree <= 4
// on each interval where z stays in one cell; sign by Bernstein coefficients and bisection. Contact (3.4) for cells/edges and at t=0,1.
// Arithmetic: 113-bit; with -DBALL midpoint-radius arithmetic. All inequalities are required with the margin MG=1e-22; the largest radius in a comparison is printed.
// g++ -O2 -DBALL -o chk chk.cpp -lquadmath ;  ./chk data.bin delta0 sh      (without -DBALL: faster, no radii)
#include <quadmath.h>
#include <bits/stdc++.h>
using namespace std;
#ifdef BALL   // midpoint-radius arithmetic; maxr = largest radius sum that enters any comparison. If maxr < MG, all tests with the margin MG are rigorous.
struct R{ __float128 m; double r; R():m(0),r(0){} R(__float128 v):m(v),r(0){} R(double v):m(v),r(0){} R(int v):m(v),r(0){} R(long v):m(v),r(0){} R(__float128 v,double e):m(v),r(e*(1+1e-14)+1e-300){} explicit operator double()const{return (double)m;} };
static double maxr=0; const double UU=1.0e-34; inline double ab(const R&a){return fabs((double)a.m);}
inline R operator+(const R&a,const R&b){__float128 m=a.m+b.m;return R(m,a.r+b.r+fabs((double)m)*UU);} inline R operator-(const R&a,const R&b){__float128 m=a.m-b.m;return R(m,a.r+b.r+fabs((double)m)*UU);} inline R operator-(const R&a){R c=a;c.m=-c.m;return c;}
inline R operator*(const R&a,const R&b){__float128 m=a.m*b.m;return R(m,ab(a)*b.r+ab(b)*a.r+a.r*b.r+fabs((double)m)*UU);} inline R operator/(const R&a,const R&b){__float128 m=a.m/b.m;double d=ab(b)*(1-1e-15)-b.r; if(!(d>0)){puts("division by a ball around 0");exit(2);} return R(m,(a.r+fabs((double)m)*b.r)/d+fabs((double)m)*UU);}
inline R&operator+=(R&a,const R&b){return a=a+b;} inline R&operator-=(R&a,const R&b){return a=a-b;} inline R&operator*=(R&a,const R&b){return a=a*b;} inline R&operator/=(R&a,const R&b){return a=a/b;}
inline void rec_(const R&a,const R&b){double e=a.r+b.r;if(e>maxr)maxr=e;}
inline bool operator<(const R&a,const R&b){rec_(a,b);return a.m<b.m;} inline bool operator>(const R&a,const R&b){rec_(a,b);return a.m>b.m;} inline bool operator<=(const R&a,const R&b){rec_(a,b);return a.m<=b.m;} inline bool operator>=(const R&a,const R&b){rec_(a,b);return a.m>=b.m;} inline bool operator==(const R&a,const R&b){return a.m==b.m;} inline bool operator!=(const R&a,const R&b){return a.m!=b.m;}
inline __float128 logq(const R&a){return ::logq(a.m);}   // the computed number is the definition of xi
#else
typedef __float128 R; static double maxr=-1;
#endif
const R MG=1e-22Q,TT=1e-27Q; static double maxr2=0; inline void note(const R&a){
#ifdef BALL
 if(a.r>maxr2)maxr2=a.r;
#endif
}  // TT: tolerance for choosing cells; note(): radii of the abscissas used there (must be < TT)
int N,L,n; double Qd; R Q,B,eta,eps,del; vector<R> x,h,p,pQ; vector<long> X; vector<R> A; vector<int> kp,kC; vector<vector<R>> Y;
inline R& P(int k,int i,int j){return A[((size_t)k*(n+1)+i)*(n+1)+j];} inline int& K(int i,int j){return kp[(size_t)i*(n+1)+j];}
long bad=0,nneg=0,npair=0,ncont=0,npoly=0,nsub=0,nout=0,ncout=0; int maxdep=0; R minpos=1e9Q; double D(R v){return (double)v;}
long lim=getenv("FAILS")?atol(getenv("FAILS")):40; void fail(const string&s){ if(bad++<lim) cout<<"FAIL "<<s<<endl; }
// lower convex hull of (p_k,y_k), k0<=k<L; slopes strictly increasing with a margin; exact definition: linear interpolation between the chosen vertices
void hull(vector<R>&y,int k0){ vector<int> st; for(int k=k0;k<L;k++){ while(st.size()>=2){int a=st[st.size()-2],b=st.back(); if((y[b]-y[a])*(p[k]-p[b])>=(y[k]-y[b])*(p[b]-p[a])-MG) st.pop_back(); else break;} st.push_back(k);} 
  for(size_t q=0;q+1<st.size();q++) for(int a=st[q],b=st[q+1],k=a+1;k<b;k++) y[k]=y[a]+(y[b]-y[a])*(p[k]-p[a])/(p[b]-p[a]); }
void load(const char*fn,double d0,int sh){ FILE*f=fopen(fn,"rb"); if(!f)exit(1); size_t r=fread(&N,4,1,f)+fread(&L,4,1,f)+fread(&n,4,1,f)+fread(&Qd,8,1,f); vector<double> xx(N+1),pp(L); r+=fread(xx.data(),8,N+1,f)+fread(pp.data(),8,L,f);
  vector<vector<double>> F(L,vector<double>((size_t)(N+1)*(N+1))); for(auto&a:F) r+=fread(a.data(),8,a.size(),f); fclose(f); Q=Qd; eta=ldexpq(1,-sh); eps=ldexpq(8,-sh); del=(R)d0+eps;
  for(double v:xx){ x.push_back(v); long a=llround(v*256); if((double)a!=v*256) fail("grid"); X.push_back(a);} for(double v:pp){p.push_back(v);pQ.push_back(Q*(R)v);} B=x[n];
  if(x[0]!=0||p[0]!=0||p[L-1]!=1||eps>del) fail("header"); for(int i=0;i<N;i++){h.push_back(x[i+1]-x[i]); if(h[i]<=0)fail("grid order");} for(int k=0;k+1<L;k++) if(p[k+1]<=p[k]) fail("p order");
  A.assign((size_t)L*(n+1)*(n+1),0); kp.assign((size_t)(n+1)*(n+1),L-1); vector<R> lg(n+1); for(int i=0;i<=n;i++) lg[i]=logq(1+x[i]);
  for(int i=0;i<=n;i++) for(int j=i;j<=n;j++){ if(i==0){ for(int k=0;k<L;k++) P(k,0,j)=P(k,j,0)=Q-x[j]/2-eps; continue; }
    vector<R> d(L); R g=F[0][(size_t)i*(N+1)+j]; for(int k=0;k<L;k++) d[k]=(R)F[k][(size_t)i*(N+1)+j]+pQ[k]-g; int kc=0; while(kc+1<L&&d[kc+1]<1e-13Q)kc++; for(int k=0;k<=kc;k++)d[k]=0; for(int k=kc+1;k<L;k++) if(d[k]<=0) fail("raw order");
    hull(d,kc); K(i,j)=K(j,i)=kc; R s=g+eta*(lg[i]+lg[j])-eps; for(int k=0;k<L;k++) P(k,i,j)=P(k,j,i)=s+d[k]; } }
struct Pl{ R c[5]; Pl(){for(R&v:c)v=0;} };
inline Pl lin(R a,R b){Pl q;q.c[0]=a;q.c[1]=b-a;return q;}                         // value a at t=0, b at t=1
inline Pl mul(const Pl&a,const Pl&b){Pl q;for(int i=0;i<5;i++)for(int j=0;i+j<5;j++)q.c[i+j]+=a.c[i]*b.c[j];return q;}
inline Pl add(const Pl&a,const Pl&b,R s=1){Pl q;for(int i=0;i<5;i++)q.c[i]=a.c[i]+s*b.c[i];return q;}
inline R ev(const Pl&a,R t){return a.c[0]+t*(a.c[1]+t*(a.c[2]+t*(a.c[3]+t*a.c[4])));}
void bern(const Pl&a,R t0,R t1,R*o){ R d[5]; for(int i=0;i<5;i++)d[i]=a.c[i]; for(int i=0;i<4;i++)for(int k=3;k>=i;k--)d[k]+=t0*d[k+1]; R w=t1-t0,s=1; for(int i=0;i<5;i++){d[i]*=s;s*=w;} static const int C[5][5]={{1},{1,1},{1,2,1},{1,3,3,1},{1,4,6,4,1}}; for(int m=0;m<5;m++){o[m]=0;for(int i=0;i<=m;i++)o[m]+=d[i]*C[m][i]/C[4][i];} }
Pl diagv(int k,int j){ Pl q; R a=P(k,j,j),b=Y[k][j],c=P(k,j+1,j+1); q.c[0]=a;q.c[1]=b-2*a;q.c[2]=a-b+c; return q; }       // Phi_k(b,b)
Pl vert(int k,int j,int v){ return v>n?diagv(k,j):lin(P(k,v,j),P(k,v,j+1)); }                                                // v=n+1: diagonal point
// g on the strip j at z=(A0+S t, x_j+h_j t); cell i of a_z; up: a>=b in the diagonal cell
Pl gcell(int j,int i,R A0,R S,bool up){ Pl s; s.c[0]=(A0-x[i])/h[i]; s.c[1]=S/h[i]; Pl s1=add(lin(1,1),s,-1); if(i!=j) return add(mul(s1,lin(P(0,i,j),P(0,i,j+1))),mul(s,lin(P(0,i+1,j),P(0,i+1,j+1))));
  R Dj=P(0,j,j),O=P(0,j,j+1),E=P(0,j+1,j+1),C=Y[0][j]-O; if(!up) return add(mul(s1,lin(Dj,O)),mul(s,lin(C,E))); return add(mul(s1,lin(Dj,C)),mul(s,lin(O,E))); }
int kcell(int j,int i){ int m=min(min(K(i,j),K(i,j+1)),min(K(i+1,j),K(i+1,j+1))); return i==j?min(m,kC[j]):m; }
int cellof(long T2){ int i=0; while(i+1<n&&2*X[i+1]<=T2)i++; return i; }                                                      // T2=512 a_z: largest i<n with x_i<=a_z
int knode(long T2,int j){ int i=cellof(T2); if(2*X[i]==T2)return K(i,j); if(i+1==n&&2*X[n]==T2)return K(n,j); return min(K(i,j),K(i+1,j)); } // contact level of the point (a_z,x_j)
inline bool lev(int k,R G){ return pQ[k]>=G+MG; }
template<class FF> bool polys(const Pl&gz,const Pl&G,FF phi,R t0,R t1,R Gm,R GM,bool e0,bool e1){ int lo=int(upper_bound(pQ.begin(),pQ.end(),max(Gm,(R)0))-pQ.begin())-1,hi=int(lower_bound(pQ.begin(),pQ.end(),GM)-pQ.begin())-1; lo=max(0,min(lo,L-2)); hi=max(lo,min(hi,L-2));
  Pl base=add(gz,G,-0.5Q); for(int k=lo;k<=hi;k++){ npoly++; Pl a=phi(k),b=add(phi(k+1),a,-1),l; for(int i=0;i<5;i++)l.c[i]=G.c[i]/Q; l.c[0]-=p[k]; R dp=p[k+1]-p[k]; for(R&v:l.c)v/=dp; Pl r=add(base,add(a,mul(l,b)),-0.5Q); R o[5]; bern(r,t0,t1,o);
    if((e0&&o[0]<-MG)||(e1&&o[4]<-MG)) nneg++; if(e0&&o[0]<MG)o[0]=MG; if(e1&&o[4]<MG)o[4]=MG; for(int i=0;i<5;i++){ if(o[i]<MG)return false; } for(int i=0;i<5;i+=4) if(!(i==0?e0:e1)) minpos=min(minpos,o[i]); } return true; }
#include "chk2.h"
