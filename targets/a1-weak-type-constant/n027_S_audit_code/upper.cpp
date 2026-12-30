// Curated by Paata Ivanisvili
// N027, d = 1: UPPER bound for the first zero C_1 of the text's g_1 (heavy child value y = g_0(z+), g_0 explicit).
// A supersolution fh on [0,L]^2: bilinear on the cells for min(a,b) <= 2Q, and on [2Q,oo)^2 equal to the function F of Lemma 1.3
//   F = k(b*-a)(b*-b) (a,b <= b*),  T(b)(b-a)/(b-2Q) (b >= b*, a <= b),  T = trace on a = 2Q, T(b*) = 0.
// Xh_l >= X_{p_l}[min(g_1,fh)], bilinear on the cells, >= p_l(Q-1) at the nodes (j,j), (j,j+1).
// For b >= L: g_1(a,b) <= min(E, -(1/2)(1-cbar/b)(b-a)), cbar >= C_1 a priori (cbar <= 0 on the command line: only g_1, X_p <= E is used there); X_p <= min(E, g_1 + p(Q-1)).
// Jump condition at the vertices (a_i; b_+, b_-), with p rounded up to the largest y/Q on the adjacent cells.
// If the iteration converges with fh(2Q,b*) = 0 and all conditions hold, then C_1 <= b*.
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <vector>
#include <algorithm>
using namespace std;
typedef vector<double> V;
static double Q,L,h,cbar,bs; static int M,N,P,J;
static V f; static vector<V> X;
static inline double& F(int i,int j){return f[i*(N+1)+j];}
static inline double& G(int l,int i,int j){return X[l][i*(N+1)+j];}
static int st[100000];
static double hull(double*x,double*y,int n){ // least concave majorant on points 0..n
  int k=0; double ch=0;
  for(int i=0;i<=n;i++){ while(k>=2){int a=st[k-2],b=st[k-1]; if((y[b]-y[a])*(x[i]-x[a])<=(y[i]-y[a])*(x[b]-x[a]))k--; else break;} st[k++]=i; }
  for(int q=1;q<k;q++){int a=st[q-1],b=st[q]; for(int i=a+1;i<b;i++){double v=y[a]+(y[b]-y[a])*(x[i]-x[a])/(x[b]-x[a]); if(v>y[i]){ch=max(ch,v-y[i]);y[i]=v;}}}
  return ch; }
static double g0(int i,int j){double a=i*h,b=j*h; return (2*Q-a)*(2*Q-b)/(4*Q);}
static double R(double p,double a,double b){return -0.5*(1-cbar/b)*(b-a)+p*(Q-1)+h*h/8*cbar*a/(L*L*L);}
// node values whose bilinear interpolation is >= min(E,R_p), E = Q-(b-a)/2: near the kink take the maximum
static double RE(double p,double a,double b){if(cbar<=0)return Q-fabs(b-a)/2; double r=R(p,a,b),e=Q-fabs(b-a)/2; return fabs(e-r)<=h*cbar/L?max(e,r):min(e,r);}
static double Xat(double p,int i,int j){ // upper bound of X_p at node (i,j), i<=M
  if(j>N) return RE(p,i*h,j*h);
  double q=p*P; int l=min(P-1,(int)q); double t=q-l; double lo=l?G(l,i,j):F(i,j); return (1-t)*lo+t*G(l+1,i,j); }
static double delta(int j){ // cell [b_j,b_{j+1}], j>=J
  double x0=j*h-2*Q,x1=x0+h,T0=F(M,j),T1=F(M,j+1); double be=fabs(T0-(T1-T0)/h*x0); double s=1/sqrt(x0)-1/sqrt(x1); return be*s*s; }
static double jumps(bool set,bool half){ double ch=0; // half: also midpoints that are not grid points (second phase; there both neighbours are raised)
  for(int i=0;i<=M;i++)for(int jp=0;jp<=M;jp++){ double y=g0(i,jp); double yb=g0(max(i-1,0),max(jp-1,0)); double p=min(1.0,yb/Q);
    for(int jm=0;jm<=2*N-jp;jm++){ double v=0.5*y+0.5*Xat(p,i,jm); int s=jp+jm,m=s/2; if((s&1)&&!half)continue; double cur=(s&1)?0.5*(F(i,m)+F(i,m+1)):F(i,m);
      double d=v-cur; if(d>0){ ch=max(ch,d); if(set){ F(i,m)+=d; if(s&1)F(i,m+1)+=d; } } } }
  return ch; }
int main(int c,char**v){ Q=atof(v[1]);L=atof(v[2]);h=atof(v[3]);P=atoi(v[4]);cbar=atof(v[5]);bs=atof(v[6]); int maxit=c>7?atoi(v[7]):3000;
  M=lround(2*Q/h);N=lround(L/h);J=lround(bs/h);bs=J*h; f.assign((M+1)*(N+1),0); X.assign(P+1,V((N+1)*(N+1),-1e3));
  for(int i=0;i<=M;i++)for(int j=0;j<=N;j++){double a=i*h,b=j*h; F(i,j)= j<=M? g0(i,j) : (b-a)/b*(Q-b/2);}
  for(int i=0;i<=M;i++)F(i,N)=max(F(i,N),RE(0,i*h,L));
  for(int l=1;l<=P;l++){double T=double(l)/P*(Q-1); for(int j=0;j<=N;j++){ G(l,j,j)=T; if(j<N)G(l,j,j+1)=G(l,j+1,j)=T; }
    for(int i=0;i<=N;i++){double w=RE(double(l)/P,i*h,L); G(l,i,N)=max(G(l,i,N),w); G(l,N,i)=G(l,i,N); }
    for(int j=0;j<=N;j++){double w=Q-j*h/2; G(l,0,j)=max(G(l,0,j),w); G(l,j,0)=G(l,0,j);} }
  V x(N+2),y(N+2),xi(N+2); for(int j=0;j<=N+1;j++)x[j]=j*h;
  double K0=0; int it; double ch=0; bool fail=false; int phase=1;
  for(it=0;it<maxit;it++){ ch=0;
    for(int rep=0;rep<3;rep++){
      for(int i=0;i<=M;i++)ch=max(ch,hull(x.data(),&F(i,0),N));
      for(int i=0;i<=M;i++)for(int j=0;j<i;j++){double m=max(F(i,j),F(j,i));ch=max(ch,m-min(F(i,j),F(j,i)));F(i,j)=F(j,i)=m;}
      for(int j=M;j<J;j++)K0=max(K0,F(M,j)/(bs-j*h)); for(int j=M;j<J;j++){double w=K0*(bs-j*h);ch=max(ch,w-F(M,j));F(M,j)=max(F(M,j),w);} if(F(M,J)<0){ch=max(ch,-F(M,J));F(M,J)=0;}
      for(int i=0;i<=M;i++){double m=max(F(i,M),F(M,i));F(i,M)=F(M,i)=m;}
      for(int j=M+1;j<=N;j++){ for(int i=0;i<=M;i++){xi[i]=i*h;y[i]=F(i,j);} xi[M+1]=max(j,J)*h;y[M+1]=0; if(xi[M+1]<=xi[M])continue; ch=max(ch,hull(xi.data(),y.data(),M+1));
        if(j>=J){ double de=j>J?delta(j-1):0; if(j<N)de=max(de,delta(j)); double X0=j*h-2*Q; double w=(y[M-1]/h+de)/(1/h+1/X0); if(w>y[M]){ch=max(ch,w-y[M]);y[M]=w;} }
        for(int i=0;i<=M;i++)F(i,j)=y[i]; } }
    if(F(M,J)>1e-7){fail=true;break;}
    for(int l=1;l<=P;l++){ V&g=X[l]; if(l>1)for(size_t t=0;t<g.size();t++)g[t]=max(g[t],X[l-1][t]);
      for(int i=0;i<=M;i++)for(int j=0;j<=N;j++){ if(F(i,j)>G(l,i,j)){ch=max(ch,F(i,j)-G(l,i,j));G(l,i,j)=F(i,j);} if(G(l,i,j)>G(l,j,i))G(l,j,i)=G(l,i,j);}
      for(int rep=0;rep<2;rep++){ for(int i=0;i<=N;i++)ch=max(ch,hull(x.data(),&G(l,i,0),N));
        for(int i=0;i<=N;i++)for(int j=0;j<i;j++){double m=max(G(l,i,j),G(l,j,i));G(l,i,j)=G(l,j,i)=m;} } }
    ch=max(ch,jumps(true,phase==2));
    if(it%100==0){fprintf(stderr,"it %d change %.2e K0=%.6f fh(2Q,b*)=%.2e fh(3,3)=%.6f\n",it,ch,K0,F(M,J),F(lround(3/h),lround(3/h)));}
    if(phase==1&&ch<1e-9){phase=2;continue;} if(phase==2&&ch<1e-13)break; }
  printf("Q=%g L=%g h=%g P=%d cbar=%g b*=%g : %s, iterations %d, last change %.1e, fh(2Q,b*)=%.2e, K0=%.6f, fh(3,3)=%.6f\n",Q,L,h,P,cbar,bs,(fail||ch>1e-11)?"NOT PROVED":"C_1 <= b*",it,ch,F(M,J),K0,F(lround(3/h),lround(3/h)));
  // verification pass
  double e1=0,e2=0,e3=0,e4=0;
  for(int i=0;i<=M;i++)for(int j=1;j<N;j++)e1=max(e1,F(i,j-1)-2*F(i,j)+F(i,j+1));
  for(int j=M+1;j<=N;j++){ for(int i=1;i<M;i++)e1=max(e1,F(i-1,j)-2*F(i,j)+F(i+1,j)); double xv=max(j,J)*h-2*Q; double de=0; if(j>=J){de=j>J?delta(j-1):0;if(j<N)de=max(de,delta(j));} e2=max(e2,h*(-F(M,j)/xv+de)-(F(M,j)-F(M-1,j))); }
  for(int j=M;j<=J;j++)e2=max(e2,fabs(F(M,j)-K0*(bs-j*h)));
  for(int l=1;l<=P;l++){double T=double(l)/P*(Q-1); for(int i=0;i<=N;i++)for(int j=1;j<N;j++)e3=max(e3,G(l,i,j-1)-2*G(l,i,j)+G(l,i,j+1));
    for(int j=0;j<=N;j++){e3=max(e3,T-G(l,j,j)); if(j<N)e3=max(e3,T-G(l,j,j+1)); e3=max(e3,Q-j*h/2-G(l,0,j)); e3=max(e3,RE(double(l)/P,j*h,L)-G(l,j,N));}
    for(int i=0;i<=M;i++)for(int j=0;j<=N;j++)e3=max(e3,F(i,j)-G(l,i,j)); }
  for(int j=0;j<=N;j++)e1=max(e1,Q-j*h/2-F(0,j)); for(int i=0;i<=M;i++){e1=max(e1,Q-i*h/2-F(i,0));e1=max(e1,RE(0,i*h,L)-F(i,N));}
  printf("   at b = b*: slope in a at 2Q- is %.3e, needed %.3e\n",(F(M,J)-F(M-1,J))/h,delta(J));
  e4=jumps(false,true);
  printf("   largest violation: concavity/boundary %.1e, gluing at a=2Q %.1e, X-table %.1e, jumps %.1e\n",e1,e2,e3,e4);
}
