// Curated by Paata Ivanisvili : certified UPPER function for the outer problem (constructor_P.md, Section 3).
// Grid: x_i = 2^{-k}(1-r/(2R)), i = kR+r (doubling = shift by R). Rows i = 0..M R (u >= 2^{-M}), columns j = 0..(Mp+1)R.
// In u between two nodes (cell c = [u_{c+1},u_c], step D): F = bilinear + d(u) L_c(v), d(u) = (u_c-u)(u-u_{c+1}), L_c(v) = V l(v/V), V = v_start(c) a node, l(x) = 0 (x>=1), l = 1-x (1/2<=x<=1), l(x) = l(2x)/2+x (x<=1/2).
// Source u(1-u)+D^2/4 at nodes v > V/2, exact source u(1-u) at nodes v <= V/2. Corner square [0,2^{-M}]^2: Psi_min+0.21/R^2 uv. Exact check in integers, unit 2^{-60}.
// Usage: outup R M Mp out.bin   (writes doubles W[i][r] = F(u_i,v)/v rounded up, v = x_{Mp R - r}, r = 0..R, i = 0..M R)
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <vector>
#include <algorithm>
using namespace std; typedef long long L; typedef __int128 LL;
int R,M,Mp; vector<double> X,F; long W1; 
#define A(i,j) F[(i)*W1+(j)]
static double hull(double*p,long s,int n,bool zero,vector<double>&v,vector<int>&st){int m=0;double ch=0;auto x=[&](int i){return i>n?0.0:X[i];};auto y=[&](int i){return i>n?0.0:v[i];};int e=zero?n+1:n;
 for(int i=0;i<=e;i++){if(i<=n)v[i]=p[i*s];while(m>=2){int a=st[m-2],b=st[m-1];if((y(b)-y(a))*(x(a)-x(i))<=(y(i)-y(a))*(x(a)-x(b)))m--;else break;}st[m++]=i;}
 for(int q=0;q+1<m;q++){int a=st[q],b=st[q+1];for(int i=a+1;i<b;i++){double z=y(a)+(y(b)-y(a))*(x(a)-x(i))/(x(a)-x(b));double d=z-v[i];if(d>0){if(d>ch*v[i])ch=d/v[i];p[i*s]=z;}}}return ch;}
static double TOL1=4e-15,EPS=3e-8;static double psi(double u,double v){return u*v*((1-u)*-log2(v)-log2(u));}
int main(int c,char**a){R=atoi(a[1]);M=atoi(a[2]);Mp=atoi(a[3]);if(c>5)TOL1=atof(a[5]);if(c>6)EPS=atof(a[6]);int n=M*R,N=(Mp+1)*R;W1=N+1;X.resize(N+2);vector<double>e(N+2);
 auto xx=[&](int i){int k=i/R,r=i%R;return ldexp(1.0-(double)r/(2*R),-k);};for(int i=0;i<=N+1;i++)X[i]=xx(i);for(int i=1;i<=N;i++){double D=X[i-1]-X[i];e[i]=D*D/4;}for(int i=0;i<=N;i++)e[i]=min(X[i]*X[i]/4,1./16)/R/R; /* >= D^2/4 at both ends of every cell; the values at u = 1 and at v = 1 are free (>= 0) */
 F.assign((n+1L)*W1,0);for(int i=0;i<=n;i++)for(int j=0;j<=N;j++)if((i==n&&j>=n))A(i,j)=min(psi(X[i],X[j]),psi(X[j],X[i]))+.21/R/R*X[i]*X[j];
 vector<double>v(N+2);vector<int>st(N+3);double ch=1;int it=0; vector<int> js(n,N+R+1); vector<double> dc(n); for(int i=0;i<n;i++)dc[i]=(X[i]-X[i+1])*(X[i]-X[i+1])/4;
 auto ev=[&](int i,int j){return ((i>0&&j<js[i-1]+R)||(i<n&&j<js[i]+R))?e[i]:0.0;};
 vector<double> F0=F; for(int pass=0;pass<2;pass++){ if(pass==1){ const int nx=(M-3)*R; /* cells i >= nx (near the corner) keep the inflated source for ever */ for(int i=0;i<nx;i++){double best=-1;auto kk=[&](int j){double b=1e9;for(int q=(i==0?1:i);q<=i+1;q++){double k=(A(q,j)-A(q,j+1))/(X[j]-X[j+1])-(A(q,j-1)-A(q,j))/(X[j-1]-X[j]);b=min(b,k);}return b;}; if(i>0&&js[i-1]>=i+2*R&&(best=kk(js[i-1]))>=8*dc[i])js[i]=js[i-1]; else {best=-1;for(int j=i+2*R;j<=i+3*R+R/8;j++){double b=kk(j);if(b>best*1.5){best=b;js[i]=j;}}} if(best<(i==0?4:1)*dc[i])fprintf(stderr,"weak kink at cell %d: %.2e < %.2e\n",i,best,dc[i]);} F=F0; }
 double TOL=pass==0?1e-9:TOL1; vector<char> dr(n+1,1),dcol(N+1,1);long work=0;vector<double> old(W1); bool any=true;
 for(it=0;any&&it<200000;it++){any=false;
  for(int i=0;i<=n;i++)if(dr[i]){dr[i]=0;work++;any=true;double u=X[i];double*p=&A(i,0);for(int j=0;j<=N;j++)old[j]=p[j];
    for(int j=(i==0);j<=N;j++){double w=X[j];if(j>=R){double x=.5*p[j-R]+w*(u*(1-u)+ev(i,j));if(x>p[j])p[j]=x;}if(i>=R){double x=.5*A(i-R,j)+u*(w*(1-w)+e[j]);if(x>p[j])p[j]=x;}}
    hull(p,1,N,true,v,st);bool c=false;for(int j=0;j<=N;j++){if(p[j]>old[j]*(1+TOL)+1e-300){c=true;if(j<=n){if(A(j,i)<p[j]){A(j,i)=p[j];if(j!=i)dr[j]=1;}}else dcol[j]=1;}else p[j]=old[j];}
    if(c){dr[i]=1;if(i+R<=n)dr[i+R]=1;}}
  for(int j=n+1;j<=N;j++)if(dcol[j]){dcol[j]=0;work++;any=true;for(int i=0;i<=n;i++)old[i]=A(i,j);hull(&A(0,j),W1,n,false,v,st);bool c=false;for(int i=0;i<=n;i++){if(A(i,j)>old[i]*(1+TOL)+1e-300){c=true;dr[i]=1;if(i+R<=n)dr[i+R]=1;}else A(i,j)=old[i];}if(c)dcol[j]=1;}
  if(getenv("SHOW")&&it%50==0){int q=0;for(int i=0;i<=n;i++)q+=dr[i];int l=0;while(l<=n&&!dr[l])l++;fprintf(stderr,"pass %d it %d dirty rows %d (first %d)\n",pass,it,q,l);} }
 ch=TOL;fprintf(stderr,"pass %d: %d sweeps, work %ld rows\n",pass,it,work);}
 for(int i=0;i<=n;i++)for(int j=0;j<=min(i,n);j++){double z=max(A(i,j),A(j,i));A(i,j)=A(j,i)=z;}
 // strictly concave correction, integers
 const double eps=EPS;const double S=ldexp(1.0,100);vector<LL> I((n+1L)*W1);
 for(int i=0;i<=n;i++)for(int j=0;j<=N;j++)I[i*W1+j]=(LL)((A(i,j)+eps*(psi(X[i],X[j])+psi(X[j],X[i])+X[i]*X[j]))*S);
 #define B(i,j) I[(i)*W1+(j)]
 long bad=0;auto chk=[&](bool ok,int code,int i,int j){if(!ok){if(bad<10)fprintf(stderr,"violation %d at %d %d\n",code,i,j);bad++;}};
 auto xi=[&](int i){int k=i/R,r=i%R;return (LL)(2*R-r)<<(40-k);}; // X = xi/(2R 2^40)
 auto rat=[&](LL&a,LL&b){ if(a==b)a=b=1; else if(a==2*b){a=2;b=1;} else if(b==2*a){a=1;b=2;} else {fprintf(stderr,"ratio\n");exit(1);} };
 auto Lc=[&](int c,int j)->double{ int s=js[c]; if(j<=s)return 0; if(j<=s+R)return X[s]-X[j]; int q=(j-s)/R; double z=X[s]-X[j-q*R]; double y=X[j-q*R]; /* l(x)=l(2x)/2+x */ for(int p=0;p<q;p++){y/=2;z=z/2+y;} return z; };
 int J=Mp*R; // columns j<=J are used; ghost column J+1 by exact recursion
 auto Bg=[&](int i,int j)->LL{ if(j<=J)return B(i,j); double u=X[i]; return B(i,j-R)/2+(LL)(X[j]*u*(1-u)*S*(1+1e-15)); }; // upper estimate of the ghost value
 for(int i=0;i<=n;i++)for(int j=0;j<=J;j++){ chk(B(i,j)>=0,0,i,j);
   if(i<=n&&j<=n)chk(B(i,j)==B(j,i),1,i,j);
   if(j>=1){LL l=B(i,j-1)-B(i,j); LL sa=xi(j-1)-xi(j),sb=xi(j)-xi(j+1); rat(sa,sb); LL lf=B(i,j)-Bg(i,j+1)-(j+1>J?4:0); chk(l*sb<=lf*sa,2,i,j);} // concave in v
   if(i>=1&&i<n&&j>=i){LL sa=xi(i-1)-xi(i),sb=xi(i)-xi(i+1);rat(sa,sb);double Da=X[i-1]-X[i],Db=X[i]-X[i+1];LL cor=(LL)((Da*Lc(i-1,j)+Db*Lc(i,j))*S*(1+1e-14)); /* slopes: (B_{i-1}-B_i)/Da+Da L <= (B_i-B_{i+1})/Db-Db L */
      long double le=(long double)(B(i-1,j)-B(i,j))/Da,ri=(long double)(B(i,j)-B(i+1,j))/Db; if(cor==0)chk((LL)(B(i-1,j)-B(i,j))*sb<=(LL)(B(i,j)-B(i+1,j))*sa,3,i,j); else chk(le+cor+4<=ri,3,i,j);} // concave in u, v <= u and columns v < 2^-M
   if(i<(M-3)*R&&j==js[i]){double dd=dc[i];if(i==0)dd*=4;for(int q=(i==0?1:i);q<=i+1;q++){long double k=(long double)(B(q,j)-B(q,j+1))/(X[j]-X[j+1])-(long double)(B(q,j-1)-B(q,j))/(X[j-1]-X[j]);chk(k>=dd*S+4,7,q,j);}}
   double u=X[i],w=X[j]; if(j>=R)chk((LL)2*B(i,j)>=(LL)B(i,j-R)+(LL)(2*w*(u*(1-u)+ev(i,j))*S*(1+1e-15))+2,4,i,j);
   if(i>=R)chk((LL)2*B(i,j)>=(LL)B(i-R,j)+(LL)(2*u*(w*(1-w)+(j<=i?ev(j,i):e[j]))*S*(1+1e-15))+2+(j>i?(LL)(4*max(dc[i-1]*Lc(i-1-R>=0?i-1-R:0,j),i<n?dc[i]*Lc(i-R,j):0.0)*S):0),5,i,j);
   if(i==n&&j>=n)chk(B(i,j)>=(LL)((min(psi(u,w),psi(w,u))+.2/R/R*u*w)*S),6,i,j); }
 fprintf(stderr,"exact check: %ld violations\n",bad); if(getenv("SHOW")){int l=-1;for(int i=0;i<n;i++)if(js[i]!=l){fprintf(stderr,"cell %d u %.5f: V/u %.4f V 2^%d*%.4f\n",i,X[i],X[js[i]]/X[i],-(js[i]+R-1)/R,X[js[i]]*ldexp(1.0,(js[i]+R-1)/R));l=js[i];}}
 FILE*g=fopen(a[4],"wb");for(int i=0;i<=n;i++)for(int r=0;r<=R;r++){double z=(double)B(i,J-r)/S/X[J-r]*(1+1e-15);fwrite(&z,8,1,g);}{vector<double> q(n);for(int i=0;i<n;i++)q[i]=js[i];fwrite(q.data(),8,n,g);{vector<double> l((n)*(R+1L));for(int i=0;i<n;i++)for(int r=0;r<=R;r++)l[i*(R+1L)+r]=js[i]>N?0:Lc(i,J-r)/X[J-r]*(1+1e-14);fwrite(l.data(),8,l.size(),g);}}fclose(g);
 double t=0;for(int i=R;i<=n;i+=R)printf("u=2^-%d: W(v=2^-%d)-Mp u(1-u) = %.9f\n",i/R,Mp,(double)B(i,J)/S/X[J]-Mp*X[i]*(1-X[i]));return bad!=0;}
