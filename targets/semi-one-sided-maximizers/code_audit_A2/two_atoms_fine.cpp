// Curated by Paata Ivanisvili
// Two atoms of equal mass M/2 at e^{+-ib} (then |v| and |p_k| have the same value at both atoms).  Quadruple precision, fine grid in b and local refinement of every local maximum.
// (A) (m_k): |p_k|^2/G for k = 3..kmax;  (B) (S-min): |v|^2/Psi_n(|v|^2) for given heads K, n = 1, 2, 3.   usage: two_atoms_fine A kmax npts | two_atoms_fine B npts K1 K2 ... (K written as 2,3) | two_atoms_fine C npts K M1 M2 ...
#include <cstdio>
#include <cstdlib>
#include <cstring>
#include <cmath>
#include <vector>
#include <string>
#include <algorithm>
#include <quadmath.h>
typedef __float128 Q;
static void del(int N, Q M, Q b, std::vector<Q>&d){ std::vector<Q> c(N+1); Q cb=cosq(b), c0=1, c1=cb; c[0]=1; if(N) c[1]=cb; for(int q=2;q<=N;q++){ Q c2=2*cb*c1-c0; c[q]=c2; c0=c1; c1=c2; } d.assign(N+1,0); d[0]=1; for(int i=1;i<=N;i++){ Q s=0; for(int q=1;q<=i;q++) s+=q*c[q]*d[i-q]; d[i]=-2*M*s/i; } }
static Q val(const std::vector<Q>&a, int n, Q b){ Q x=0,y=0,cb=cosq(b),sb=sinq(b); for(int i=n-1;i>=0;i--){ Q u=x*cb-y*sb+a[i], w=x*sb+y*cb; x=u; y=w; } return x*x+y*y; }
static Q ma(int k, Q M, Q b){ std::vector<Q> d; del(k,M,b,d); Q G=0; for(int i=0;i<k;i++) G+=d[i]*d[i]; return val(d,k,b)/G; }
static Q E2(int n, Q t, bool sq){ Q e[4]={1,2*t,2*t+2*t*t,2*t+4*t*t+4*t*t*t/3}, s=0; for(int i=0;i<=n;i++) s+=sq?e[i]*e[i]:e[i]; return s; }
static Q sm(const std::vector<int>&K, Q M, Q b){ int N=K.back(), n=K.size(); std::vector<Q> d; del(N,M,b,d); Q A[3][4]; for(int a=0;a<n;a++){ for(int e=0;e<n;e++){ Q s=0; for(int i=1;i<=std::min(K[a],K[e]);i++) s+=d[K[a]-i]*d[K[e]-i]; A[a][e]=s; } A[a][n]=-d[K[a]]; } for(int a=0;a<n;a++) for(int e=a+1;e<n;e++){ Q f=A[e][a]/A[a][a]; for(int j=a;j<=n;j++) A[e][j]-=f*A[a][j]; } Q y[3]; for(int a=n-1;a>=0;a--){ Q s=A[a][n]; for(int e=a+1;e<n;e++) s-=A[a][e]*y[e]; y[a]=s/A[a][a]; }
  std::vector<Q> v(N+1,0); v[0]=1; for(int a=0;a<n;a++) for(int i=1;i<=K[a];i++) v[i]+=y[a]*d[K[a]-i]; Q c=0; for(Q t:v) c+=t*t; Q lo=0,hi=M; for(int z=0;z<100;z++){ Q m=(lo+hi)/2; (E2(n,m,true)<c?lo:hi)=m; } Q p=E2(n,hi,false); return val(v,N+1,b)/(p*p); }
template<class F> static void scan(const char*nm, F f, int np){ const Q pi=M_PIq; double bv=0,bM=0,bb=0; long viol=0; double fM=0; for(int im=0;im<=44;im++){ Q M=(Q)pow(10.0,-0.5+im*0.1); Q p0=0,p1=0; for(int i=1;i<np;i++){ Q b=pi*i/np, v=f(M,b); if(i>2&&p1>=p0&&p1>=v){ Q l=pi*(i-2)/np,r=b; for(int z=0;z<60;z++){ Q x=l+(r-l)*0.382Q,y=l+(r-l)*0.618Q; if(f(M,x)<f(M,y)) l=x; else r=y; } Q w=f(M,(l+r)/2); if(w>1+1e-9Q){ viol++; if(fM==0) fM=(double)M; } if((double)w>bv){ bv=(double)w; bM=(double)M; bb=(double)((l+r)/2/pi); } } p0=p1; p1=v; } }
  printf("%s: largest quotient %.9f at M = %.3f, b/pi = %.7f; local maxima > 1+1e-9: %ld%s", nm,bv,bM,bb,viol,viol?"":"\n"); if(viol) printf(" (smallest M of the grid: %.3f)\n",fM); fflush(stdout); }
int main(int c, char**a){ if(a[1][0]=='C'){ int np=atoi(a[2]); std::vector<int> K; for(char*p=strtok(a[3],",");p;p=strtok(0,",")) K.push_back(atoi(p)); for(int i=4;i<c;i++){ Q M=strtoflt128(a[i],0),best=0,bb=0; for(int j=1;j<np;j++){ Q b=M_PIq*j/np,v=sm(K,M,b); if(v>best){ best=v; bb=b; } } Q l=bb-M_PIq/np,r=bb+M_PIq/np; for(int z=0;z<70;z++){ Q x=l+(r-l)*0.382Q,y=l+(r-l)*0.618Q; if(sm(K,M,x)<sm(K,M,y)) l=x; else r=y; } printf("(S-min) M = %s: largest quotient %.8f at b/pi = %.8f\n",a[i],(double)sm(K,M,(l+r)/2),(double)((l+r)/2/M_PIq)); } return 0; } if(a[1][0]=='A'){ int km=atoi(a[2]), np=atoi(a[3]); for(int k=3;k<=km;k++){ char nm[40]; snprintf(nm,40,"(m_%d)",k); scan(nm,[&](Q M,Q b){return ma(k,M,b);},np); } } else { int np=atoi(a[2]); for(int i=3;i<c;i++){ std::vector<int> K; for(char*p=strtok(a[i],",");p;p=strtok(0,",")) K.push_back(atoi(p)); std::string nm="(S-min) K={"; for(int k:K) nm+=std::to_string(k)+(k==K.back()?"}":","); scan(nm.c_str(),[&](Q M,Q b){return sm(K,M,b);},np); } } }
