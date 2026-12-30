// Curated by Paata Ivanisvili
// top function g(a,b)=U(a,b,Q), d=1, multipliers +-1, uniform grid (lower type: jumps between grid points only), levels X_k = W_{p_k}+p_k Q
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <vector>
#include <algorithm>
using namespace std; int n,K; double Q,B,h; typedef vector<double> V;
#define A(M,i,j) M[(size_t)(i)*(n+1)+(j)]
static double hull(double*v,int inc,int*st){ int m=0; for(int t=0;t<=n;t++){ double vt=v[(size_t)t*inc]; while(m>=2){int b=st[m-1],a=st[m-2]; double va=v[(size_t)a*inc],vb=v[(size_t)b*inc]; if((vb-va)*(t-a)<=(vt-va)*(b-a)) m--; else break;} st[m++]=t;} double ch=0; for(int r=0;r+1<m;r++){int a=st[r],b=st[r+1]; double va=v[(size_t)a*inc],s=(v[(size_t)b*inc]-va)/(b-a); for(int t=a+1;t<b;t++){double y=va+s*(t-a); double&q=v[(size_t)t*inc]; if(y>q){ch=max(ch,y-q);q=y;}}} return ch; }
static double lowX(vector<V>&X,int k,double w,int i,int j){ double a=A(X[k],i,j),b=A(X[k+1],i,j); double r=a; if(k>=1) r=max(r,a+w*(a-A(X[k-1],i,j))); if(k+2<=K) r=max(r,b-(1-w)*(A(X[k+2],i,j)-b)); return min(r,(1-w)*a+w*b); }
int main(int argc,char**argv){ Q=atof(argv[1]); n=atoi(argv[2]); B=atof(argv[3]); K=atoi(argv[4]); int it=atoi(argv[5]); h=B/n; size_t N2=(size_t)(n+1)*(n+1);
  V g(N2); vector<V> X(K+1,V(N2)); auto pk=[&](int k){double t=(double)k/K; return t;};
  auto base=[&](double a,double b){ if(a>b)swap(a,b); if(a<=0) return Q-b/2; double v=(1-a/b)*(Q-b/2); return b<=2*Q? Q*(1-a/(2*Q))*(1-b/(2*Q)):v; };
  for(int i=0;i<=n;i++)for(int j=0;j<=n;j++){ double a=i*h,b=j*h; A(g,i,j)=base(a,b); for(int k=0;k<=K;k++) A(X[k],i,j)= (i==0||j==0)? Q-fabs(a-b)/2 : (i==j? max(pk(k)*(Q-1),base(a,b)):-1e9); }
  for(int s=0;s<it;s++){ double c1=0;
#pragma omp parallel for schedule(dynamic,1)
    for(int k=0;k<=K;k++){ vector<int> st(n+2); V&M=X[k]; for(size_t q=0;q<N2;q++) if(g[q]>M[q])M[q]=g[q]; for(int r=0;r<40;r++){ double c=0; for(int i=0;i<=n;i++)c=max(c,hull(&A(M,i,0),1,st.data())); for(int j=0;j<=n;j++)c=max(c,hull(&A(M,0,j),n+1,st.data())); if(c<1e-12)break; } }
    V N=g;
#pragma omp parallel for schedule(dynamic,1)
    for(int i=1;i<=n;i++) for(int jp=0;jp<=n;jp++){ double gp=A(g,i,jp); if(gp<=0) continue; double z=gp/Q*K; int k=min((int)floor(z),K-1); double w=z-k; if(w<0)w=0; for(int jm=(jp&1);jm<=n;jm+=2){ int j=(jp+jm)/2; double v=0.5*(gp+lowX(X,k,w,i,jm)); if(v>A(N,i,j))A(N,i,j)=v; } }
    for(int i=0;i<=n;i++)for(int j=0;j<=i;j++){ double v=max(A(N,i,j),A(N,j,i)); c1=max(c1,v-A(g,i,j)); A(g,i,j)=A(g,j,i)=v; }
    vector<int> st(n+2); for(int r=0;r<4;r++){for(int i=0;i<=n;i++)hull(&A(g,i,0),1,st.data());for(int j=0;j<=n;j++)hull(&A(g,0,j),n+1,st.data());}
    if(c1<1e-10){printf("converged %d\n",s);break;} if(s==it-1)printf("change %.2e\n",c1); }
  int cz=0; for(int i=1;i<=n;i++) if(A(g,i,i)>1e-9) cz=i; printf("last diag positive %.4f ; D there %.3e\n",cz*h,A(g,cz,cz));
  
  // chains: start at (a,b0) with b0 = last essential b-jump; follow the heavy child
  auto lev=[&](double p,int&k,double&w){double z=p*K;k=min((int)floor(z),K-1);w=z-k;};
  auto B2=[&](int i){ int last=0; for(int j=i+1;j<n;j++){ double gg=A(g,i,j); double afb=2*gg-A(g,i,j-1)-A(g,i,j+1); if(afb>1e-7*(h*h/0.0025)){ double best=-1e9; for(int jp=0;jp<j;jp++){int jm=2*j-jp; if(jm>n)continue; double gp=A(g,i,jp); if(gp<=0)continue; int k;double w;lev(gp/Q,k,w); best=max(best,0.5*(gp+lowX(X,k,w,i,jm)));} if(best>gg-1e-9) last=j; } } return last; };
  vector<int> b2(n+1,0); for(int i=1;i<n*6/10;i++) b2[i]=B2(i);
  for(double a0: {0.5,1.0,1.5,2.0,2.5,3.0,3.5,4.0,4.4}){ int i=(int)round(a0/h); int j=b2[i]; printf("start a=%.2f b0=%.3f\n",a0,j*h); int I=i,J=j; for(int st=0;st<9;st++){ // state (I,J), I<J : best jump over both directions
      double gg=A(g,I,J),best=-1e9;int bp=0,dir=0; for(int jp=0;jp<=n;jp++){ if(jp!=J){int jm=2*J-jp; if(jm>=0&&jm<=n){double gp=A(g,I,jp); if(gp>0){int k;double w;lev(gp/Q,k,w); double v=0.5*(gp+lowX(X,k,w,I,jm)); if(v>best+1e-12&&abs(jp-J)>2){best=v;bp=jp;dir=0;}}}} if(jp!=I){int im=2*I-jp; if(im>=0&&im<=n){double gp=A(g,jp,J); if(gp>0){int k;double w;lev(gp/Q,k,w); double v=0.5*(gp+lowX(X,k,w,im,J)); if(v>best+1e-12&&abs(jp-I)>2){best=v;bp=jp;dir=1;}}}} }
      double pp=(dir==0?A(g,I,bp):A(g,bp,J))/Q; int li=dir==0?I:2*I-bp, lj=dir==0?2*J-bp:J; // light child (li,lj); chord along the smaller coordinate towards the diagonal: contact alpha
      int sm=min(li,lj),lg=max(li,lj); // contact alpha on line {second=lg}: maximize slope from (alpha,g) to (lg, p(Q-1))
      int al=0; double bs=1e18; for(int q=0;q<=sm;q++){ double sl=(pp*(Q-1)-A(g,q,lg))/((lg-q)*h); if(sl<bs-1e-12){bs=sl;al=q;} } double chord=pp*(Q-1)-bs*(lg-sm)*h; int k;double w;lev(pp,k,w); double xv=(1-w)*A(X[k],li,lj)+w*A(X[k+1],li,lj);
      printf("   (%.3f,%.3f) g %.4f gap %.1e %s heavy %.3f p %.3f | light (%.3f,%.3f) contact alpha %.3f, B2(alpha) %.3f %s ; X-chord %.1e\n",I*h,J*h,gg,gg-best,dir==0?"b-jump":"a-jump",bp*h,pp,li*h,lj*h,al*h,al>0?b2[al]*h:0.0, al==0?"AXIS":(lg>=b2[al]?"zone b":"JUMP ZONE"),xv-chord);
      if(best<gg-1e-6*5) {printf("   (not a jump point)\n");break;} if(bp==0)break; if(dir==0)J=bp; else I=bp; if(I>J)swap(I,J); if(I==J){printf("   diagonal\n");break;} } }
}
