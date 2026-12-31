// Curated by Paata Ivanisvili
// N027 definability, audit: DIRECT solution of the recursion (R) near v ~ delta, finite Lam, variables
//   Y_rho(u,t) = (x_{rho delta}(u,delta t)-u delta t)/(kappa delta), Y = Y_0 (limit delta -> 0 with Lam fixed; uv is bilinear):
//  concave in u in [0,1] and in t; Y_rho(1,t) = 0; Y_rho(0,t) = rho (t >= 0), rho-Lam nu^2 (t = -nu < 0);
//  jumps on vertical lines Y(u,t) >= [Y(u,t+)+Y_{u t+}(u,t-)]/2 (t- also < 0, any size) and on horizontal lines;
//  outer datum for t >= 2^E: Y = Lam g1+Lam A t+H_u(t), H_u(t) = t A(u)[-log2 t+amp cos(2 pi(theta-log2 t))].
// Log-lattice u = 2^{-i/R}, t = 2^{j/R}, levels rho = 2^{m/R}: every jump from a node z+ has an exact level, no interpolation in rho.
// Only valid inequalities are used (values between nodes by concavity), so the result is a LOWER bound for the solution with this datum.
// Output: 6K_rho(u) = 6[Y_rho(u,-u^2/2)-Lam F*(u,u^2/2)-rho(1-u)]/u for u = 1/2, 1/4, 1/8, 1/16, to be compared with (LP).
// usage: ./inner2 Lam R E amp theta umin_octaves lowest_level_octave
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <vector>
#include <algorithm>
using namespace std; typedef vector<double> V;
static double Lam,amp,theta; static int R,E,O,LL; static V U,T; static int nu,nt,jz;
static int st_[100000]; static const double TOL=2e-8;
static double hull(const double*x,double*y,int n){int k=0;double ch=0;for(int i=0;i<=n;i++){while(k>=2){int a=st_[k-2],b=st_[k-1];if((y[b]-y[a])*(x[i]-x[a])<=(y[i]-y[a])*(x[b]-x[a]))k--;else break;}st_[k++]=i;}
  for(int q=1;q<k;q++){int a=st_[q-1],b=st_[q];if(b==a+1)continue;double s=(y[b]-y[a])/(x[b]-x[a]);for(int i=a+1;i<b;i++){double w=y[a]+s*(x[i]-x[a]);if(w>y[i]){ch=max(ch,w-y[i]);y[i]=w;}}}return ch;}
static double A(double u){return u*(1-u);} static double g1(double u){return (u-u*u*u*u)/12;}
int main(int c,char**v){ Lam=atof(v[1]);R=atoi(v[2]);E=atoi(v[3]);amp=atof(v[4]);theta=atof(v[5]);O=atoi(v[6]);LL=atoi(v[7]);
  // optional argument 8: file with S_out(u,v) on the lattice u = 2^{-i/R}, v = 2^{-j/R} (full.cpp, mode 1); Lam*R must be an integer
  V S; int sn=0; if(c>8){FILE*f=fopen(v[8],"r");int r2;double l2;if(!f||fscanf(f,"%d %d %lf",&sn,&r2,&l2)!=3||r2!=R)return puts("file");S.resize((sn+1)*(sn+1));for(double&x:S)if(fscanf(f,"%lf",&x)!=1)return puts("file");}
  auto Sout=[&](int ii,double l){ if(S.empty())return 0.0; int j=(int)lround((Lam-l)*R); if(getenv("DEEP")){int deep=max(ii,0)+2*R; /* limit pi: a height far below u, same phase */ while(j<deep)j+=R;} while(j>sn)j-=R; return S[ii*(sn+1)+j]; };
  U.push_back(0); for(int i=O*R;i>=0;i--)U.push_back(pow(2,-double(i)/R)); nu=U.size()-1; // U[nu]=1, U[nu-i]=2^{-i/R}
  for(int i=nu;i>=1;i--)T.push_back(-U[i]*U[i]/2); for(double x:{0.53,0.56,0.6,0.65,0.7,0.8,0.9,1.0,1.25,1.5,2.0,3.0})T.push_back(-x); T.push_back(0);
  int jm=-(2*O+2)*R; for(int j=jm;j<=(E+1)*R;j++)T.push_back(pow(2,double(j)/R)); sort(T.begin(),T.end()); nt=T.size()-1; jz=lower_bound(T.begin(),T.end(),-1e-300)-T.begin(); // T[jz]=0, T[jz+1+j-jm]=2^{j/R}
  int W=nt+1; auto id=[&](int i,int j){return i*W+j;}; double top=pow(2,E)*(1-1e-9);
  V G((nu+1)*W,-1e300),Lo((nu+1)*W,-1e300);
  for(int i=0;i<=nu;i++)for(int j=0;j<=nt;j++)if(T[j]>=top){double u=U[i],t=T[j],l=log2(t);Lo[id(i,j)]=Lam*g1(u)+Lam*A(u)*t+t*A(u)*(-l+amp*cos(2*M_PI*(theta-l)))+(i>0?t*Sout(nu-i,l):0);}
  vector<int> own(nu+1,-1); for(int i=1;i<=nu;i++)own[i]=lower_bound(T.begin(),T.end(),-U[i]*U[i]/2-1e-300)-T.begin();
  V row(nu+1); long tot=0;
  // lattice version of F*: least biconcave lattice function with the values g1+A t (t >= 2^E), -nu^2 at u = 0, 0 at u = 1 (no jumps)
  V FL((nu+1)*W); for(int i=0;i<=nu;i++)for(int j=0;j<=nt;j++){double u=U[i],t=T[j];double b=(1-u)*(t>=0?0:-t*t);if(t>=top)b=max(b,g1(u)+A(u)*t);FL[id(i,j)]=i==nu?0:b;}
  for(int it=0;it<5000;it++){double ch=0;for(int i=nu-1;i>0;i--){ch=max(ch,hull(T.data(),&FL[id(i,0)],nt));int j=own[i];for(int a=0;a<=nu;a++)row[a]=FL[id(a,j)];if(hull(U.data(),row.data(),nu)>0)for(int a=0;a<=nu;a++)FL[id(a,j)]=row[a];}
    for(int j=0;j<=nt;j++){for(int a=0;a<=nu;a++)row[a]=FL[id(a,j)];double h=hull(U.data(),row.data(),nu);if(h>0){ch=max(ch,h);for(int a=0;a<=nu;a++)FL[id(a,j)]=row[a];}} if(ch<1e-13)break;} int mt=(E+1)*R,mb=LL*R; double rp=0; vector<double> outr={0,1,4,16};
  for(int m=mt;m>=mb-1;m--){ double r=m>=mb?pow(2,double(m)/R):0; bool last=m==mb-1;
    for(int i=0;i<=nu;i++){double u=U[i];for(int j=0;j<=nt;j++){ double t=T[j]; int q=id(i,j); double b=(1-u)*(t>=0?r:r-Lam*t*t); double w=max(b,Lo[q]); if(m<mt)w=max(w,G[q]-(rp-r)*(1-u)); G[q]=i==nu?0:w; }}
    int it; for(it=0;it<2000;it++){ double ch=0;
      for(int i=nu-1;i>=0;i--){ double*g=&G[id(i,0)];
        if(i>0){ ch=max(ch,hull(T.data(),g,nt)); int ii=nu-i,j=m+ii; // z+ = (2^{-ii/R},2^{j/R}), u t+ = 2^{m/R}
          if(!last&&j>=jm&&j<=(E+1)*R){ int jp=jz+1+j-jm; double yp=g[jp]; int s=0; for(int q=0;q<nt;q++){ double tm=2*T[q]-T[jp]; if(tm<T[0])continue; if(tm>T[nt])break; while(s<nt-1&&T[s+1]<tm)s++; double a=(tm-T[s])/(T[s+1]-T[s]); double w=0.5*(yp+(1-a)*g[s]+a*g[s+1]); if(w>Lo[id(i,q)])Lo[id(i,q)]=w; if(w>g[q]){ch=max(ch,w-g[q]);g[q]=w;} }
            hull(T.data(),g,nt); } }
        int j=i>0?own[i]:-1; if(j>=0){for(int a=0;a<=nu;a++)row[a]=G[id(a,j)];double h=hull(U.data(),row.data(),nu);if(h>0){ch=max(ch,h);for(int a=0;a<=nu;a++)G[id(a,j)]=row[a];}} }
      for(int j=0;j<=nt;j++){ for(int a=0;a<=nu;a++)row[a]=G[id(a,j)]; double h=hull(U.data(),row.data(),nu);
        if(!last&&j>jz){ int jj=jm+j-jz-1,ii=jj-m; if(ii>=0&&ii<nu){int ip=nu-ii;double yp=row[ip];int s=0;V r2=row;for(int q=0;q<nu;q++){double um=2*U[q]-U[ip];if(um<0)continue;if(um>1)break;while(s<nu-1&&U[s+1]<um)s++;double a=(um-U[s])/(U[s+1]-U[s]);double w=0.5*(yp+(1-a)*row[s]+a*row[s+1]);if(w>Lo[id(q,j)])Lo[id(q,j)]=w;if(w>r2[q]){h=max(h,w-r2[q]);r2[q]=w;}}row=r2;} }
        if(h>0){ch=max(ch,h);for(int a=0;a<=nu;a++)G[id(a,j)]=row[a];} }
      if(ch<TOL)break; }
    tot+=it+1; rp=r;
    // contact: nodes with u t >= r are final
    if(!last)for(int i=0;i<=nu;i++)for(int j=jz+1;j<=nt;j++)if(U[i]*T[j]>=r*(1-1e-12))Lo[id(i,j)]=max(Lo[id(i,j)],G[id(i,j)]);
    for(double x:outr)if((x>0&&fabs(r-x)<1e-9*x)||(x==0&&last)){ printf("Lam=%g R=%d E=%d amp=%g th=%g rho=%g: 6K(u) at u=1/2,1/4,1/8,1/16:",Lam,R,E,amp,theta,x);
      for(int q=1;q<=4&&q<=O;q++){int i=nu-q*R;double u=U[i];printf(" %.5f",6*(G[id(i,own[i])]-Lam*FL[id(i,own[i])]-x*(1-u))/u);} if(last){double b=-1e300,ub=0;for(int i=1;i<nu;i++){double p=6*(G[id(i,jz)]/U[i]-Lam/12);if(p>b){b=p;ub=U[i];}}printf("  P_eff=%.5f (u=%.4f) sweeps %ld",b,ub,tot);} printf("\n"); fflush(stdout);} }
}
