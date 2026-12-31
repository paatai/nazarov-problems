// Curated by Paata Ivanisvili
// N027 definability, audit: DIRECT solution of the recursion (R) on ALL scales -3 delta <= v <= 1 for a small kappa = delta/Lam, delta = 2^-Lam.
//   Y_rho = (x_{rho delta}-uv)/(kappa delta) on a common log-lattice for u and v (symmetric), levels p = products of nodes.
// mode 0: full problem; output T-Lam = sqrt(12 Lam max_u Y(u,0)/u)-Lam (terms O(delta) are neglected), P_eff = (T^2-Lam^2)/(2 Lam).
// mode 1: outer problem (function h of Section 2: only [0,1]^2, h_q(u,0) >= q(1-u)); prints S_out(u,v) = h/v-A log2(1/v) to a file.
// Only valid inequalities, so the results are lower bounds. usage: ./full mode Lam R extra_octaves outfile
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <vector>
#include <algorithm>
using namespace std; typedef vector<double> V;
static int st_[100000];
static double hull(const double*x,double*y,int n){int k=0;double ch=0;for(int i=0;i<=n;i++){while(k>=2){int a=st_[k-2],b=st_[k-1];if((y[b]-y[a])*(x[i]-x[a])<=(y[i]-y[a])*(x[b]-x[a]))k--;else break;}st_[k++]=i;}
  for(int q=1;q<k;q++){int a=st_[q-1],b=st_[q];if(b==a+1)continue;double s=(y[b]-y[a])/(x[b]-x[a]);for(int i=a+1;i<b;i++){double w=y[a]+s*(x[i]-x[a]);if(w>y[i]){ch=max(ch,(w-y[i])/(1+fabs(w)));y[i]=w;}}}return ch;}
static double A(double u){return u*(1-u);}
int main(int c,char**v){ int mode=atoi(v[1]);double Lam=atof(v[2]);int R=atoi(v[3]),X=atoi(v[4]);const char*fn=v[5]; double delta=pow(2,-Lam);
  int n=(int)lround((Lam+X)*R); // positive nodes 2^{-i/R}, i = 0..n
  V U; U.push_back(0); for(int i=n;i>=0;i--)U.push_back(pow(2,-double(i)/R)); int nu=U.size()-1; // U[nu-i] = 2^{-i/R}
  V N; if(mode==0){ for(double x:{0.53,0.56,0.6,0.65,0.7,0.8,0.9,1.0,1.25,1.5,2.0,3.0})N.push_back(-x); for(int i=0;i<=6*R;i++)N.push_back(-pow(2,-2.0*i/R)/2); sort(N.begin(),N.end()); }
  int nn=N.size(); V T; for(double x:N)T.push_back(x); for(double u:U)T.push_back(u/delta); int nt=T.size()-1,jz=nn; int W=nt+1; auto id=[&](int i,int j){return i*W+j;};
  V G((nu+1)*W,-1e300),Lo((nu+1)*W,-1e300),row(nu+1); double rp=0; long tot=0; int mb=(int)lround((Lam+(mode==0?14:2*X))*R); if(mode==1)mb=2*n;
  for(int m=0;m<=mb+1;m++){ bool last=m==mb+1; double p=last?0:pow(2,-double(m)/R),r=p/delta;
    for(int i=0;i<=nu;i++){double u=U[i];for(int j=0;j<=nt;j++){ double t=T[j],b; int q=id(i,j); if(j<jz){double w=-t*delta;b=(1-u)*(r-Lam*t*t)/(1+w);} else {double x=U[j-jz];b=max(0.0,max(r*(1-u)*(1-x),0.0));} double w=max(b,Lo[q]); if(m>0)w=max(w,G[q]-(rp-r)*(1-u)); if(i==nu||j==nt)w=0; G[q]=w; }}
    int it; for(it=0;it<3000;it++){ double ch=0;
      for(int i=nu-1;i>0;i--){ double*g=&G[id(i,0)]; ch=max(ch,hull(T.data(),g,nt)); int ii=nu-i,bb=m-ii;
        if(!last&&bb>=0&&bb<=n){ int jp=jz+nu-bb; double yp=g[jp]; int s=0; for(int q=0;q<nt;q++){ double tm=2*T[q]-T[jp]; if(tm<T[0])continue; if(tm>T[nt])break; while(s<nt-1&&T[s+1]<tm)s++; double a=(tm-T[s])/(T[s+1]-T[s]); double w=0.5*(yp+(1-a)*g[s]+a*g[s+1]); if(w>Lo[id(i,q)])Lo[id(i,q)]=w; if(w>g[q]){ch=max(ch,(w-g[q])/(1+fabs(w)));g[q]=w;} } hull(T.data(),g,nt); }
        for(int j=1;j<nu;j++){ double&a=G[id(i,jz+j)],&b=G[id(j,jz+i)]; if(a>b)b=a; else a=b; }
        if(mode==0&&ii<=6*R){ int j=lower_bound(T.begin(),T.begin()+jz,-U[i]*U[i]/2-1e-15)-T.begin(); for(int a=0;a<=nu;a++)row[a]=G[id(a,j)]; double h=hull(U.data(),row.data(),nu); if(h>0){ch=max(ch,h);for(int a=0;a<=nu;a++)G[id(a,j)]=row[a];} } }
      for(int j=0;j<=jz;j++){ for(int a=0;a<=nu;a++)row[a]=G[id(a,j)]; double h=hull(U.data(),row.data(),nu); if(h>0){ch=max(ch,h);for(int a=0;a<=nu;a++)G[id(a,j)]=row[a];} }
      for(int i=1;i<nu;i++)for(int j=1;j<i;j++){ double&a=G[id(i,jz+j)],&b=G[id(j,jz+i)]; if(a>b)b=a; else a=b; }
      if(ch<1e-9)break; }
    tot+=it+1; rp=r; if(!last)for(int i=0;i<=nu;i++)for(int j=jz+1;j<=nt;j++)if(U[i]*U[j-jz]>=p*(1-1e-12))Lo[id(i,j)]=max(Lo[id(i,j)],G[id(i,j)]); }
  if(mode==0){ // lattice F* on the same lattice (first-order problem), then 6K_0(u) at u = 1/2, 1/4, 1/8, 1/16
    V F((nu+1)*W); auto g1=[](double u){return (u-u*u*u*u)/12;}; for(int i=0;i<=nu;i++)for(int j=0;j<=nt;j++){double u=U[i],t=T[j];double b=(1-u)*(t>=0?0:-t*t);if(t>=64)b=max(b,g1(u)+A(u)*t);F[id(i,j)]=i==nu?0:b;}
    for(int it=0;it<5000;it++){double ch=0;for(int i=nu-1;i>0;i--)ch=max(ch,hull(T.data(),&F[id(i,0)],nt));for(int j=0;j<=nt;j++){for(int a=0;a<=nu;a++)row[a]=F[id(a,j)];double h=hull(U.data(),row.data(),nu);if(h>0){ch=max(ch,h);for(int a=0;a<=nu;a++)F[id(a,j)]=row[a];}}if(ch<1e-13)break;}
    printf("full: Lam=%g R=%d: 6K_0(u), u=1/2,1/4,1/8,1/16:",Lam,R); for(int q=1;q<=4;q++){int i=nu-q*R;int j=lower_bound(T.begin(),T.begin()+jz,-U[i]*U[i]/2-1e-15)-T.begin();printf(" %.5f",6*(G[id(i,j)]-Lam*F[id(i,j)])/U[i]);} printf("\n");
    double b=-1e300,ub=0; for(int i=1;i<nu;i++){if(U[i]<1.0/300)continue;double x=G[id(i,jz)]/U[i];if(x>b){b=x;ub=U[i];}} double Tt=sqrt(12*Lam*b); printf("full: Lam=%g R=%d: T-Lam=%.5f P_eff=%.5f (u=%.4f) sweeps %ld\n",Lam,R,Tt-Lam,(Tt*Tt-Lam*Lam)/(2*Lam),ub,tot); }
  FILE*f=fopen(fn,"w"); fprintf(f,"%d %d %g\n",n,R,Lam); for(int i=0;i<=n;i++)for(int j=0;j<=n;j++){double u=U[nu-i],x=U[nu-j]; fprintf(f,"%.12g\n",G[id(nu-i,jz+nu-j)]*delta/x-A(u)*log2(1/x));} fclose(f);
  if(mode==1){ printf("outer: R=%d octaves %g sweeps %ld; S_out(1/2,2^-k/2..):",R,Lam+X,tot); for(int k=2;k*R<=n;k+=2)printf(" %.5f",G[id(nu-R,jz+nu-k*R)]*delta/U[nu-k*R]-A(0.5)*k); printf("\n"); }
}
