// Curated by Paata Ivanisvili
// Hostile audit 2 of N027 (b).  Own value iteration for the class d in the ORIGINAL variables (a,b,s), s=w/m in [1,Q]
// (no reduction to W_p, no formula (2.4)).  Everything is a lower bound: only splittings are used, with linear interpolation
// between grid values (allowed because U is jointly concave in (b,s) for fixed a); up to rounding the result is <= U^(d).
//   U(z,s) >= sum of the splitting inequality of Lemma 1(a):
//   * segments with fixed m (from the top s=Q, from the bottom s=1, horizontal in s, vertical in z), any probabilities,
//   * jumps from (z,Q) to w+>Q (probability w=2^-d; m+=w+/Q; also to points with a negative coordinate) and w-<Q (probability 1-w).
// Prints [ab/4-h(a,b)]/(kappa a^2), h=g-Q+(a+b)/2, to be compared with q_d(b) of Theorem 9 (the theorem says: limit = q_d(b)).
// g++ -O3 -march=native -fopenmp -o vi3 value_iteration_3d.cpp ; usage: vi3 d Q amin ratio sratio B iterations [jumps=1]
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <vector>
#include <algorithm>
#include <omp.h>
using namespace std;
typedef double D;
static int n,K; static vector<D> z,S; static D Q; static vector<D> U; // U[(i*n+j)*K+k], first index a (fixed line), second index b
static inline D& u(int i,int j,int k){return U[((size_t)i*n+j)*K+k];}
static inline D edge(D a,D b,D s){return s-fabs(a-b)/2;} // min(a,b)<=0
static void hullz(D*v,const vector<D>&x,int m,int inc){ static thread_local vector<int> st; st.assign(m,0); int c=0; for(int t=0;t<m;t++){D vt=v[(size_t)t*inc]; while(c>=2){int t1=st[c-1],t0=st[c-2]; D v0=v[(size_t)t0*inc],v1=v[(size_t)t1*inc]; if((v1-v0)*(x[t]-x[t0])<=(vt-v0)*(x[t1]-x[t0]))c--; else break;} st[c++]=t;}
  for(int r=0;r+1<c;r++){int t0=st[r],t1=st[r+1]; D v0=v[(size_t)t0*inc],sl=(v[(size_t)t1*inc]-v0)/(x[t1]-x[t0]); for(int t=t0+1;t<t1;t++){D y=v0+sl*(x[t]-x[t0]); D&p=v[(size_t)t*inc]; if(y>p)p=y;}}}
static inline int loc(const vector<D>&x,D t){int lo=0,hi=(int)x.size()-1; while(hi-lo>1){int md=(lo+hi)/2; if(x[md]<=t)lo=md; else hi=md;} return lo;}
int main(int argc,char**argv){
  int d=atoi(argv[1]); Q=atof(argv[2]); D amin=atof(argv[3]),ra=atof(argv[4]),rs=atof(argv[5]),B=atof(argv[6]); int its=atoi(argv[7]); int jumps=argc>8?atoi(argv[8]):1;
  D w=pow(2.,-d),kap=1-1/Q; vector<D> bs,qs;
  z.push_back(0); { D b=2; for(int nn=0;nn<9&&b>0.15;nn++){ z.push_back(b); z.push_back(b*(1-w/2)); if(nn>=1&&bs.size()<8){D q=b/16*(1+1./nn),q1=b*(1-w)/16*(1+1./(nn+1)); bs.push_back(b);qs.push_back(q);bs.push_back(b*(1-w/2));qs.push_back((q+q1)/2);} b*=1-w; } }
  for(D a=amin;a<0.2;a*=ra)z.push_back(a); for(D b=0.25;b<=2.001;b+=0.125)z.push_back(b); for(D b=2.25;b<=B+1e-9;b+=(b<3?0.25:0.5))z.push_back(b);
  if(getenv("DIAG")){ D lo,hi,st; sscanf(getenv("DIAG"),"%lf,%lf,%lf",&lo,&hi,&st); for(D b=lo;b<=hi+1e-9;b+=st)z.push_back(b); }  // extra nodes for the zero of g(b,b)
  sort(z.begin(),z.end()); { vector<D> y; for(D t:z) if(y.empty()||t-y.back()>1e-7) y.push_back(t); z=y; } n=z.size();
  S.push_back(Q); for(D e=amin*0.15/60;e<1;e*=rs)S.push_back(Q-(Q-1)*e); S.push_back(1); for(int t=1;t<12;t++)S.push_back(1+(Q-1)*t/12.); 
  if(getenv("EXACTS")){ for(D a:z)if(a>0&&a<0.2){D b=2; for(int nn=0;nn<6;nn++){D e=a*b/(4*(nn+1)); if(b>0.2)S.push_back(Q-(Q-1)*e); b*=1-w;}} }  // levels Q-(Q-1)ab_n/(4(n+1)) suggested by Theorem 9
  sort(S.begin(),S.end()); {vector<D> y; for(D t:S) if(y.empty()||t-y.back()>1e-10) y.push_back(t); S=y;} K=S.size();
  U.assign((size_t)n*n*K,0);
  for(int i=0;i<n;i++)for(int j=0;j<n;j++)for(int k=0;k<K;k++){D a=z[i],b=z[j],s=S[k]; u(i,j,k)=(i==0||j==0)?edge(a,b,s):-fabs(a-b)/2; }
  vector<D> nu(U); fprintf(stderr,"n %d K %d nodes %d\n",n,K,n*n*K);
  for(int it=0;it<its;it++){
    D ch=0; vector<D> old(U);
    #pragma omp parallel for schedule(dynamic)
    for(int i=1;i<n;i++){ // line a=z[i] fixed, b moves
      for(int k=0;k<K;k++)hullz(&u(i,0,k),z,n,K); for(int j=1;j<n;j++)hullz(&u(i,j,0),S,K,1);
      vector<D> cur(&u(i,0,0),&u(i,0,0)+(size_t)n*K);
      auto C=[&](int j,int k)->D&{return cur[(size_t)j*K+k];};
      auto interpS=[&](int j,D s)->D{int k=loc(S,s); D f=(s-S[k])/(S[k+1]-S[k]); return C(j,k)+f*(C(j,k+1)-C(j,k));};
      for(int j=1;j<n;j++)for(int k=0;k<K-1;k++){ // segments through (z_j,S_k): one end on the top or on the bottom, the other end on any grid line
        D best=C(j,k); for(int top=0;top<2;top++){int l=top?K-1:0; if(k==l)continue; for(int q=0;q<n;q++){ if(q==j)continue; for(int q2=0;q2<n;q2++){ if((z[q2]-z[j])*(z[j]-z[q])<=0)continue; D la=(z[j]-z[q])/(z[q2]-z[q]); D s2=(S[k]-(1-la)*S[l])/la; if(s2<1-1e-12||s2>Q+1e-12)continue; s2=min(max(s2,1.0),Q); D v=(1-la)*C(q,l)+la*interpS(q2,s2); if(v>best)best=v; }}}
        u(i,j,k)=max(u(i,j,k),best); }
      if(jumps) for(int j=1;j<n;j++){ D best=C(j,K-1); D a=z[i],b=z[j];
        for(int q=-6;q<n;q++){ D bp=q>=0?z[q]:q*0.05*a; D gp=q>=0?C(q,K-1):edge(a,bp,Q); D bm=(b-w*bp)/(1-w); if(bm>z[n-1]+1e-12)continue; int jm=bm>0?loc(z,bm):0; D f=bm>0?(bm-z[jm])/(z[jm+1]-z[jm]):0;
          for(int l=0;l<K;l++){ D wp=(Q-(1-w)*S[l])/w; D um=bm<=0?edge(a,bm,S[l]):C(jm,l)+f*(C(jm+1,l)-C(jm,l)); D v=w*(wp/Q)*gp+(1-w)*um; if(v>best)best=v; } }
        u(i,j,K-1)=max(u(i,j,K-1),best); }
    }
    // |eps|<=1: also jumps and segments in directions da*db<0 (option DIR=1, last iterations, lines a<=0.2);
    // bilinear interpolation in (a,b) of a separately concave function is again a lower bound.
    if(getenv("DIR")&&it>=its/2){ vector<D> V(U); auto val=[&](D a,D b,int l)->D{ if(a<=0||b<=0)return edge(a,b,S[l]); int ia=loc(z,a),ib=loc(z,b); D f=(a-z[ia])/(z[ia+1]-z[ia]),g=(b-z[ib])/(z[ib+1]-z[ib]); auto q=[&](int i,int j){return V[((size_t)i*n+j)*K+l];}; return (1-f)*((1-g)*q(ia,ib)+g*q(ia,ib+1))+f*((1-g)*q(ia+1,ib)+g*q(ia+1,ib+1)); };
      #pragma omp parallel for schedule(dynamic)
      for(int i=1;i<n;i++){ D a=z[i]; if(a>0.2)continue; for(int j=1;j<n;j++){ D b=z[j]; if(b<0.15||b>2.01)continue; D best=u(i,j,K-1);
          for(int q1=0;q1<14;q1++){ D ap=a*(1+0.03*q1*q1); for(int q2=-8;q2<n;q2++){ D bp=q2>=0?z[q2]:q2*0.12*a; if(bp>b)break; D am=(a-w*ap)/(1-w),bm=(b-w*bp)/(1-w); if(bm>=z[n-1])continue; D gp=val(ap,bp,K-1); if(gp<=0)continue;
            for(int l=0;l<K;l++){ D wp=(Q-(1-w)*S[l])/w; D v=w*(wp/Q)*gp+(1-w)*val(am,bm,l); if(v>best)best=v; } } }
          for(int k=0;k<K;k++){ D bb=k==K-1?best:u(i,j,k); for(int q1=1;q1<10;q1++)for(int q2=1;q2<10;q2++){ D da=a*0.025*q1*q1*0.5,db=min(b,z[n-1]-b)*0.012*q2*q2; if(da>a)continue; for(int sg=0;sg<2;sg++){ D v=sg?0.5*(val(a+da,b-db,k)+val(a-da,b+db,k)):0.5*(val(a+da,max(b-db,0.),k)+val(a-da,b+(b-max(b-db,0.)),k)); if(v>bb)bb=v; } } u(i,j,k)=max(u(i,j,k),bb); } } } }
    for(int i=0;i<n;i++)for(int j=0;j<i;j++)for(int k=0;k<K;k++){D v=max(u(i,j,k),u(j,i,k)); u(i,j,k)=u(j,i,k)=v;}
    for(size_t t=0;t<U.size();t++)ch=max(ch,U[t]-old[t]);
    if(it%20==19)fprintf(stderr,"it %d change %.2e\n",it+1,ch); if(ch<1e-13&&(!getenv("DIR")||it>its/2))break; }
  printf("d %d Q %g amin %g ratio %g sratio %g B %g n %d K %d jumps %d\n",d,Q,amin,ra,rs,B,n,K,jumps); printf("        b"); for(D b:bs)printf(" %8.5f",b); printf("\n   q_d(b)"); for(D q:qs)printf(" %8.5f",q); printf("\n");
  D next=0; for(int i=1;i<n&&z[i]<0.14;i++){ if(z[i]<next)continue; next=z[i]*1.35; printf("a=%7.5f",z[i]); for(D b:bs){int j=loc(z,b+1e-9); D h=u(i,j,K-1)-Q+(z[i]+z[j])/2; printf(" %8.5f",(z[i]*z[j]/4-h)/(kap*z[i]*z[i]));} printf("\n"); }
  if(getenv("PB")){ printf("points b in (b_1,2]: a*[ab/4-h]/(kappa a^2) (Theorem 9: the quotient tends to infinity)\n"); next=0; for(int i=1;i<n&&z[i]<0.14;i++){ if(z[i]<next)continue; next=z[i]*1.6; printf("a=%7.5f",z[i]); for(int j=0;j<n;j++)if(z[j]>2*(1-w)-1e-9&&z[j]<=2+1e-9){D h=u(i,j,K-1)-Q+(z[i]+z[j])/2; printf("  b=%.3f:%8.5f",z[j],(z[i]*z[j]/4-h)/(kap*z[i]));} printf("\n"); } }
  // diagonal: zero of g(b,b) (lower bound of C(Q)), only a rough value on this grid
  for(int j=1;j<n;j++)if(u(j,j,K-1)<=1e-9){printf("g(b,b): %.5f at %g, %.6f at %g, %.6f at %g; zero (lower bound of the constant) >= %g, extrapolated %.4f\n",u(j-2,j-2,K-1),z[j-2],u(j-1,j-1,K-1),z[j-1],u(j,j,K-1),z[j],z[j-1],z[j-1]+u(j-1,j-1,K-1)*(z[j-1]-z[j-2])/max(1e-300,u(j-2,j-2,K-1)-u(j-1,j-1,K-1)));break;}
  return 0; }
