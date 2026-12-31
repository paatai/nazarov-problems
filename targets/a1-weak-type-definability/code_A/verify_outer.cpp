// Curated by Paata Ivanisvili
// Independent check (S) of an outer supersolution F >= h_full given on a logarithmic grid (output format of code_P/outfull.cpp): only the definitions are used.
// Level functions G_p are computed here from scratch: biconcave hull on ALL nodes of max(F, axis values p(1-u), p(1-v)); p = X_r X_j is always a grid level p = 2^{-k/Q}.
// Checks: (a) F symmetric, concave in rows and columns at the nodes; (b) for all nodes u = X_r (r<=n), v+ = X_j, v- = X_l or 0: g = F(u,(v+ + v-)/2)-F(u,v+)/2-G_p(u,v-)/2 >= 0;
// (c) real u between two nodes: sqrt(g_i)+sqrt(g_{i+1}) >= 2 sqrt(m) or min >= m, m = [G_{p_i}(i+1)+G_{p_{i+1}}(i)-G_{p_i}(i)-G_{p_{i+1}}(i+1)]_+/8.   (Real v+, v-: separately concave, nodes suffice.)
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <vector>
#include <algorithm>
#include <omp.h>
using namespace std; typedef double D; static int Q,M,n,J0,J1,NT,N1,N; static vector<D> X,gam,F; static vector<int> pos,at;
static D psi(D u,D v){return u*v*(-(1-u)*log2(v)-log2(u));}
static inline D& f(int i,int j){return F[(size_t)i*N+j];}
struct Hull{ vector<D> G; vector<int> s; vector<D> old; int sweeps=0; D p; // value at x=0 of row i: p(1-X_i)
  D row(int i){ D*y=&G[(size_t)i*N]; D ax=p*(1-X[i]); int m=0; auto px=[&](int a){return a==N?0.0:X[a];}; auto py=[&](int a){return a==N?ax:y[a];}; for(int a=0;a<=N;a++){ while(m>=2){int q=s[m-2],r=s[m-1]; if((py(r)-py(q))*(px(q)-px(a))<=(py(a)-py(q))*(px(q)-px(r)))m--; else break;} s[m++]=a; }
    D ch=0; for(int q=0;q+1<m;q++){int a=s[q],b=s[q+1]; if(b==a+1)continue; D sl=(py(b)-py(a))/(px(a)-px(b)); for(int c=a+1;c<b;c++){D z=py(a)+sl*(px(a)-X[c]); if(z>y[c]){ch=max(ch,(z-y[c])/z);y[c]=z;}}} return ch; }
  void make(D pp){ p=pp; G=F; s.resize(N+2); vector<char> dirty(N,1); for(sweeps=0;sweeps<3000;sweeps++){ D ch=0; bool any=false; for(int i=0;i<N;i++)if(dirty[i]){ dirty[i]=0; any=true; D*y=&G[(size_t)i*N]; old.assign(y,y+N); D c=row(i); ch=max(ch,c); if(c>1e-15)for(int j=0;j<N;j++)if(y[j]>old[j]){D&z=G[(size_t)j*N+i]; if(y[j]>z){z=y[j]; if(j!=i)dirty[j]=1;}} } if(!any||ch<1e-14)break; } }
  D g(int i,int l)const{return l==N?p*(1-X[i]):G[(size_t)i*N+l];} };
static D Fmid(int i,D v){ int a=min(NT-1,max(0,(int)floor(-log2(v)*Q+1e-9))); int m=at[a]; while(m>0&&X[m]<v)m--; while(m+1<N&&X[m+1]>=v)m++; if(m+1>=N)return f(i,N-1)*v/X[N-1]; D t=(X[m]-v)/(X[m]-X[m+1]); return (1-t)*f(i,m)+t*f(i,m+1); }
int main(int c,char**v){ FILE*h=fopen(v[1],"rb"); int hd[6]; size_t z=fread(hd,4,6,h); Q=hd[0];M=hd[1];n=hd[2];J0=hd[3];J1=hd[4];NT=hd[5]; X.resize(NT);gam.resize(NT); z+=fread(X.data(),8,NT,h)+fread(gam.data(),8,NT,h); vector<D> rest; {D b; while(fread(&b,8,1,h)==1)rest.push_back(b);} fclose(h); int S1=rest.size()/(n+1); N1=S1-1; int cut=c>2?atoi(v[2]):0; N=N1+1-cut; printf("Q %d M %d n %d (u_n=%g) columns %d (v_min=%g), used %d\n",Q,M,n,X[n],S1,X[N1],N);
  pos.resize(NT); for(int i=0;i<NT;i++)pos[i]=(int)lround(-log2(X[i])*Q); at.assign(pos[NT-1]+2,0); {int m=0; for(int a=0;a<(int)at.size();a++){while(m+1<NT&&pos[m+1]<=a)m++;at[a]=m;}} vector<int> idx(pos[NT-1]+1,-1); for(int i=0;i<NT;i++)idx[pos[i]]=i;
  F.assign((size_t)N*N,0); D asym=0; for(int i=0;i<=n;i++)for(int j=0;j<N;j++){f(i,j)=rest[(size_t)i*S1+j]; if(j<=n)asym=max(asym,fabs(rest[(size_t)i*S1+j]-rest[(size_t)j*S1+i])); if(j>n)f(j,i)=f(i,j);} for(int i=n+1;i<N;i++)for(int j=n+1;j<N;j++)f(i,j)=min(psi(X[i],X[j]),psi(X[j],X[i]))*(1+1e-3);
  long bad=0; for(int i=0;i<=n;i++)for(int j=1;j<N;j++){ D nx=j+1<N?f(i,j+1):0,xn=j+1<N?X[j+1]:0,s1=(f(i,j-1)-f(i,j))/(X[j-1]-X[j]),s2=(f(i,j)-nx)/(X[j]-xn); if(s1>s2*(1+1e-12)+1e-12)bad++; } printf("asymmetry %.1e; concavity violations of F at the nodes: %ld\n",asym,bad);
  int Kmax=c>3?atoi(v[3]):2*M*Q; Kmax=min(Kmax,pos[N-1]-4*Q); int T=omp_get_max_threads(); long nb=0,nc=0,tot=0; D wg=0,wc=0; int wi[4]={0,0,0,0},ci[4]={0,0,0,0}; D mingap=1e9;
#pragma omp parallel
  { int id=omp_get_thread_num(); vector<Hull> ring(5); vector<int> rk(5,-1); int step=4; (void)T;
#pragma omp for schedule(dynamic,1)
    for(int blk=0;blk<=Kmax/16;blk++){ for(auto&q:rk)q=-1; int k0=blk*16; for(int k=max(0,k0-step);k<k0+16&&k<=Kmax;k++){ bool used=false; for(int r=0;r<=n&&pos[r]<=k;r++)if(k-pos[r]<(int)idx.size()&&idx[k-pos[r]]>=0){used=true;break;} int sl=k%5; rk[sl]=-1; if(!used)continue; ring[sl].make(exp2(-(D)k/Q)); rk[sl]=k; if(k<k0)continue; const Hull&H=ring[sl];
        for(int r=0;r<=n&&pos[r]<=k;r++){ int jj=k-pos[r]; if(jj>=(int)idx.size()||idx[jj]<0)continue; int j=idx[jj]; if(j>=N)continue; D u=X[r],vp=X[j]; const Hull*Hb=nullptr; int i=r-1; if(i>=0){int kb=pos[i]+pos[j]; if(kb>=0&&rk[kb%5]==kb)Hb=&ring[kb%5];}
          for(int l=j;l<=N;l++){ D vm=l==N?0:X[l],mid=.5*(vp+vm),g=Fmid(r,mid)-.5*f(r,j)-.5*H.g(r,l),sc=u*vp; 
#pragma omp atomic
            tot++;
            if(l==j){ if(g<-1e-11*sc){
#pragma omp critical
                { nb++; if(g/sc<wg){wg=g/sc;wi[0]=k;wi[1]=r;wi[2]=j;wi[3]=l;} } } continue; }
            if(g<-1e-11*sc){
#pragma omp critical
              { nb++; if(g/sc<wg){wg=g/sc;wi[0]=k;wi[1]=r;wi[2]=j;wi[3]=l;} } }
            if(Hb){ D gb=Fmid(i,mid)-.5*f(i,j)-.5*Hb->g(i,l),m=max(0.,Hb->g(r,l)+H.g(i,l)-Hb->g(i,l)-H.g(r,l))/8; D a=max(g,0.),b=max(gb,0.); if(!(min(a,b)>=m-1e-11*sc||sqrt(a)+sqrt(b)>=2*sqrt(m)-1e-6*sqrt(sc))){
#pragma omp critical
                { nc++; D d=(min(a,b)-m)/sc; if(d<wc){wc=d;ci[0]=k;ci[1]=r;ci[2]=j;ci[3]=l;} } } } } } } }
  }
  printf("levels p = 2^-(k/Q), k <= %d; triples tested %ld\n(b) node inequality: %ld violations, worst g/(u v+) = %.3e at p=%.4g u=%.4g v+=%.4g v-=%.4g\n",Kmax,tot,nb,wg,exp2(-(D)wi[0]/Q),X[wi[1]],X[wi[2]],wi[3]==N?0:X[wi[3]]);
  printf("(c) between two nodes in u: %ld violations, worst (min g - m)/(u v+) = %.3e at p=%.4g u=%.4g v+=%.4g v-=%.4g\n",nc,wc,exp2(-(D)ci[0]/Q),X[ci[1]],X[ci[2]],ci[3]==N?0:X[ci[3]]); }
