// Curated by Paata Ivanisvili
// Exploration only (floating point, no proof). Fast version of robust_words_1d.py for screening many pairs.
// Input lines (stdin): theta1 theta2 SA SB   (a = 1/theta1 = g^-SA with g = theta1^(1/SA), b' = g^-SB close to 1/theta2).
// For each pair and each class k/of the largest eps-robust family of x-intervals for words of length <= N is approximated
// (window of scales s in [1.15 b, 2.2/a], quick rejection when the total length drops below KILL*R).
//   g++ -O3 -o screen_words screen_words.cpp ;  ./screen_words eps N of mu maxrounds KILL < pairs.txt
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <vector>
#include <algorithm>
#include <chrono>
using namespace std;
typedef pair<double,double> I; typedef vector<I> V;
static double MU;
static void clean(V&v){ sort(v.begin(),v.end()); size_t k=0; double lo=0,hi=-1;
  for(auto&p:v){ if(p.second<=p.first) continue; if(hi<lo||p.first>hi){ if(hi>lo&&hi-lo>MU) v[k++]=I(lo,hi); lo=p.first;hi=p.second; } else hi=max(hi,p.second); }
  if(hi>lo&&hi-lo>MU) v[k++]=I(lo,hi); v.resize(k); }
struct Sys{ double A,B; int SA,SB,R; vector<double> s;
  void pre(const vector<V>&W,vector<V>&U){ U.assign(R,V()); for(int i=0;i<R;i++){ V&o=U[i]; double d=1+s[i];
      if(i+SA<R) for(auto&p:W[i+SA]) for(int u=0;u<2;u++){ double c=u?(1-A):0; o.push_back(I(max(0.0,(p.first*(A+s[i])+c)/d),min(1.0,(p.second*(A+s[i])+c)/d))); }
      if(i-SB>=0) for(auto&p:W[i-SB]) for(int w=0;w<2;w++){ double c=w?(1-B)*s[i]:0; o.push_back(I(max(0.0,(p.first*(1+B*s[i])+c)/d),min(1.0,(p.second*(1+B*s[i])+c)/d))); }
      clean(o); } } };
int main(int argc,char**argv){
  double eps=atof(argv[1]); int N=atoi(argv[2]),of=atoi(argv[3]); MU=atof(argv[4]); int maxr=atoi(argv[5]); double KILL=atof(argv[6]);
  double t1,t2; int SA,SB;
  while(scanf("%lf %lf %d %d",&t1,&t2,&SA,&SB)==4){
    auto T0=chrono::steady_clock::now(); double g=pow(t1,1.0/SA); Sys S; S.SA=SA;S.SB=SB;S.A=1/t1;S.B=pow(g,-SB);
    double lo=1.15*S.B,hi=2.2/S.A; int il=(int)floor(log(lo)/log(g)),ih=(int)ceil(log(hi)/log(g)); S.R=ih-il+1;
    printf("pair %.6f %.6f (SA %d SB %d, 1/tauprod %.5f, R %d):",t1,t2,SA,SB,(t1-2)*(t2-2),S.R); int ok=0;
    for(int k=0;k<of;k++){ S.s.resize(S.R); for(int i=0;i<S.R;i++) S.s[i]=pow(g,il+i+k/(double)of);
      vector<V> J(S.R,V(1,I(0,1))),E,W,U; double old=S.R,m=0; int r; const char*st="open";
      for(r=1;r<=maxr;r++){ E.assign(S.R,V()); for(int i=0;i<S.R;i++) for(auto&p:J[i]) if(p.second-p.first>2*eps) E[i].push_back(I(p.first+eps,p.second-eps));
        W=E; for(int n=1;n<N;n++){ S.pre(W,U); for(int i=0;i<S.R;i++){ U[i].insert(U[i].end(),E[i].begin(),E[i].end()); clean(U[i]); } W.swap(U); }
        S.pre(W,J); m=0; for(auto&v:J) for(auto&p:v) m+=p.second-p.first;
        if(m<KILL*S.R){ st="dead"; break; } if(old-m<1e-5*S.R){ st="STABLE"; ok++; break; } old=m; }
      printf(" [%d/%d %s r%d m %.3f]",k,of,st,r,m/S.R); fflush(stdout); if(st[0]=='d') break; }
    double el=chrono::duration<double>(chrono::steady_clock::now()-T0).count(); printf(" %s %.1fs\n",ok==of?"<== ALL CLASSES":"",el); fflush(stdout); }
}
