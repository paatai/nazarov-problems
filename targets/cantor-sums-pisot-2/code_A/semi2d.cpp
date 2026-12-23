// Curated by Paata Ivanisvili
// Exploration only (floating point, no proof). Semi-two-dimensional recurrence test for the true pair (a,b) = (1/theta1, 1/theta2):
// rows s_k = s_lo * q^k (q = step), x-direction with exact intervals. An a-move sends row k to k + ln(1/a)/ln q, a b-move to
// k - ln(1/b)/ln q (real numbers, rounded; the fractional parts are carried along each word so that errors do not add up).
// J_k <- { x : some word of length 1..N maps x into E_j }, where E_j = intersection over the rows |l-j| <= NB of (J_l shrunk by eps).
//   g++ -O3 -o semi2d semi2d.cpp ;  ./semi2d theta1 theta2 s_lo s_hi rows_per_unit_log eps N NB maxrounds [killfrac]
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <vector>
#include <algorithm>
#include <chrono>
using namespace std;
typedef pair<double,double> I; typedef vector<I> V;
static const double MU=1e-7;
static void clean(V&v){ sort(v.begin(),v.end()); size_t k=0; double lo=0,hi=-1;
  for(auto&p:v){ if(p.second<=p.first) continue; if(hi<lo||p.first>hi){ if(hi>lo&&hi-lo>MU) v[k++]=I(lo,hi); lo=p.first;hi=p.second; } else hi=max(hi,p.second); }
  if(hi>lo&&hi-lo>MU) v[k++]=I(lo,hi); v.resize(k); }
static void inter(const V&a,const V&b,V&o){ o.clear(); size_t i=0,j=0; while(i<a.size()&&j<b.size()){ double l=max(a[i].first,b[j].first),h=min(a[i].second,b[j].second); if(h>l) o.push_back(I(l,h)); if(a[i].second<b[j].second) i++; else j++; } }
int main(int argc,char**argv){
  double t1=atof(argv[1]),t2=atof(argv[2]),slo=atof(argv[3]),shi=atof(argv[4]),dens=atof(argv[5]),eps=atof(argv[6]); int N=atoi(argv[7]),NB=atoi(argv[8]),maxr=atoi(argv[9]); double kill=argc>10?atof(argv[10]):0.02;
  double A=1/t1,B=1/t2,lq=1/dens; int R=(int)ceil(log(shi/slo)/lq); vector<double> s(R); for(int k=0;k<R;k++) s[k]=slo*exp((k+0.5)*lq);
  double da=log(t1)*dens,db=log(t2)*dens; // shifts in rows
  // state along a word: row k plus fractional offset f in [-0.5,0.5): real position k+f. We use a grid of offsets by carrying f exactly per (k, word) -> approximate by rounding at landing.
  // For simplicity the word composition is done level by level on rows, storing for each level the sets in terms of the real position offset class; offsets are multiples of the fractional parts,
  // so instead we evaluate images exactly in s (true s of the starting row times a^-m b^n) and choose the landing row by rounding. This is done by a backward pass per (m,n)-count:
  // V[n_b] = set for words with exactly n_b b-moves so far; the real row after m a-moves and n b-moves is k + m*da - n*db.
  // Backward: W_{m,n}(k) = points at row k which map into E after exactly m a-moves and n b-moves in some order (orders share the real landing position).
  int Mmax=N,Nmax=N;
  printf("rows %d (step %.3e), shifts %.3f, %.3f, eps %.1e, N %d, NB %d\n",R,lq,da,db,eps,N,NB);
  vector<V> J(R,V(1,I(0,1))); double old=R; auto T0=chrono::steady_clock::now();
  for(int r=1;r<=maxr;r++){
    vector<V> E(R); { vector<V> er(R); for(int k=0;k<R;k++) for(auto&p:J[k]) if(p.second-p.first>2*eps) er[k].push_back(I(p.first+eps,p.second-eps));
      for(int k=0;k<R;k++){ V c=er[k],o; for(int l=-NB;l<=NB;l++){ if(l==0) continue; if(k+l<0||k+l>=R){ c.clear(); break; } inter(c,er[k+l],o); c.swap(o); } E[k]=c; } }
    // W[(m,n)] : rows -> set of x at the ROW'S OWN s such that a word with m a-moves and n b-moves (any order, staying in the window) lands in E at row round(k+m*da-n*db).
    // Recursion on the FIRST move: W_{m,n}(k) = pre_a(W_{m-1,n}(k+da)) U pre_b(W_{m,n-1}(k-db)), where W_{m-1,n} must be evaluated at the REAL position k+da.
    // We store W on the rows but index by the total displacement: position of the first-level set is k+da (real). To avoid interpolation in s, the recursion is over the landing row j:
    // define X_{m,n}(k) with k the real START row; intermediate positions k+m'da-n'db are real numbers, and maps use the exact s = s_k * a^-m' b^n'.
    // So recursion: X_{m,n}(k) = union over first move of pre-image at exact s of X'_{m-1,n}(s_k/a) ..., which needs sets at non-grid s. Instead process each start row k separately:
    vector<V> nJ(R);
    for(int k=0;k<R;k++){
      // sets D[m][n] = subset of x-line at real position (m,n) (s = s_k a^-m b^n) from which a continuation lands in E with <= N-(m+n) more moves
      vector<V> cur((N+1)*(N+1)); V tmp;
      for(int L=N;L>=0;L--) for(int m=0;m<=L;m++){ int n=L-m; double sm=s[k]*exp(m*log(t1)-n*log(t2)); if(sm<slo||sm>shi) continue;
        V o; if(L>0){ int j=(int)lround(k+m*da-n*db); if(j>=0&&j<R) o=E[j]; }
        if(L<N){ // first move from this position
          double s2=sm*t1; if(s2<=shi){ const V&w=cur[(m+1)*(N+1)+n]; for(auto&p:w) for(int u=0;u<2;u++){ double c=u?1-A:0; o.push_back(I(max(0.0,(p.first*(A+sm)+c)/(1+sm)),min(1.0,(p.second*(A+sm)+c)/(1+sm)))); } }
          s2=sm*B; if(s2>=slo){ const V&w=cur[m*(N+1)+n+1]; for(auto&p:w) for(int u=0;u<2;u++){ double c=u?(1-B)*sm:0; o.push_back(I(max(0.0,(p.first*(1+B*sm)+c)/(1+sm)),min(1.0,(p.second*(1+B*sm)+c)/(1+sm)))); } }
        }
        clean(o); cur[m*(N+1)+n].swap(o); }
      nJ[k].swap(cur[0]); }
    J.swap(nJ); double m=0; int dead=0; size_t comps=0; for(auto&v:J){ double q=0; for(auto&p:v) q+=p.second-p.first; m+=q; if(q<0.02) dead++; comps+=v.size(); }
    printf("round %d: measure %.4f, dead rows %d, components %zu, %.0fs\n",r,m/R,dead,comps,chrono::duration<double>(chrono::steady_clock::now()-T0).count()); fflush(stdout);
    auto show=[&](){ if(getenv("SHOW")){ double S0=atof(getenv("SHOW")); int k=(int)floor(log(S0/slo)/lq); for(int l=k-1;l<=k+1;l++) if(l>=0&&l<R){ printf("  s=%.6f:",s[l]); for(auto&p:J[l]) printf(" [%.6f,%.6f]",p.first,p.second); printf("\n"); } } };
    if(m<kill*R){ printf("DEAD\n"); return 1; } if(old-m<1e-6*R){ printf("STABLE\n"); show(); return 0; } old=m; }
  printf("not converged\n"); return 2; }
