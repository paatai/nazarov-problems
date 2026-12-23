// Hostile audit A of trace-reconstruction-order (N203): brute-force test of Sections 4.4-4.6 on two-scale words (b = 2), k = 3.
// Words: P_j plus-words, motif of length L with signs sigma, P_j plus-words.  The lemmas need only: the motif has at least 4*D0 letters
// of plus-words on both sides inside its word, and m0 >= 2S.  (In the text P_j = K S_{j-1}; here P_1, P_2 are free, so that all
// configurations a_1 < a_2 < a_3 can be enumerated.)
// Checked for random (s_1,s_2,s_3), every h <= 3, every nonempty T, every a with positive weight, every odd chosen term, every singleton:
//  (1) type rule (Lemma 4.6); (2) every odd term has a singleton (Lemma 4.7); (3) D_h(T) = 2 * sum of odd terms (4.2);
//  (4) T-points of the active child lie in one cluster; 0 is not in C outside B (Lemma 4.9);
//  (mode 1: the same with the additional condition that the trace has a given length)
//  (5) shift lemma 4.10 for every admissible shift e; (6) |class sum| <= ||sigma||_1 C(L-2,s-1) * sum_i C(s,i) ||D^i nu_m1||_1 N(s-i) (Lemma 4.11).
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <vector>
#include <map>
#include <random>
#include <cassert>
using namespace std;
typedef vector<double> V;
int L,P1,P2,S1,S2,n,s0; vector<int> sg; double p,q;
int sigma(int c){return (c>=0&&c<L)?sg[c]:0;} int chi(int c){return abs(sigma(c));}
vector<V> nu;                                     // nu[m][l], l = 0..n+1
static double binom(int a,int b){double r=1; for(int i=1;i<=b;i++) r=r*(a-b+i)/i; return r;}
int c2(int a){return a/S1-P2;} int c1(int a){return a%S1-P1;}
int letter(int a,int tau){ if(a>=S2) return 0; int t=1-chi(c2(a))+sigma(c2(a))*tau; int v=chi(c1(a))-sigma(c1(a))*t; return v/2; }
vector<int> build(int j,int t){ if(j==0) return vector<int>(1,t==1?0:1); vector<int> r; int P=j==1?P1:P2; vector<int> pl=build(j-1,1),mi=build(j-1,-1);
  for(int i=0;i<P;i++) r.insert(r.end(),pl.begin(),pl.end());
  for(int c=0;c<L;c++){ int ty=sg[c]==0?1:t*sg[c]; auto&w=ty==1?pl:mi; r.insert(r.end(),w.begin(),w.end()); }
  for(int i=0;i<P;i++) r.insert(r.end(),pl.begin(),pl.end()); return r; }
double norm1(int m,int S,int i){                   // || Delta_S^i nu_m ||_1 on a long range
  static map<int,V> cache; if(!cache.count(m)||(int)cache[m].size()<6*n){ V v(6*n,0.0); double lg=0; for(int l=m;l<6*n;l++){ v[l]=exp(lgamma(l)-lgamma(m)-lgamma(l-m+1)+m*log(p)+(l-m)*log(q)); } cache[m]=v; }
  const V&v=cache[m]; double r=0; for(int z=-i*S;z<6*n-i*S;z++){ double d=0; for(int t=0;t<=i;t++){ int w=z+t*S; if(w>=0) d+=((i-t)%2?-1:1)*binom(i,t)*v[w]; } r+=fabs(d);} return r; }
double PhiF(int a,int c){ int N=n-1-a; if(N<=0) return 1; double r=0; for(int j=0;j<=c-1&&j<=N;j++) r+=exp(lgamma(N+1)-lgamma(j+1)-lgamma(N-j+1)+j*log(p)+(N-j)*log(q)); return min(r,1.0); }
double binpmf(int N,int r){ if(r<0||r>N||N<0) return 0; return exp(lgamma(N+1)-lgamma(r+1)-lgamma(N-r+1)+r*log(p)+(N-r)*log(q)); }
// largest |Delta_S^i| of w -> P(Bin(n-1-w,p)=r), as long as all places stay in the word U_2 (w+iS < S2)
double normLen(int r,int S,int i){ double m=0; for(int z=0;z+i*S<S2;z++){ double d=0; for(int t=0;t<=i;t++) d+=((i-t)%2?-1:1)*binom(i,t)*binpmf(n-1-z-t*S,r); m=max(m,fabs(d)); } return m; }
double worstlen=0;
double normInf(int c,int S,int i){ double r=0; for(int z=-i*S-5;z<n+5;z++){ double d=0; for(int t=0;t<=i;t++) d+=((i-t)%2?-1:1)*binom(i,t)*PhiF(z+t*S,c); r=max(r,fabs(d)); } return r; }
struct Term{ int nb; vector<int> blk; vector<int> sgn; vector<int> opt; };   // blk[i]: block number of i-th T-point; sgn: signed?; opt per block
int main(int argc,char**argv){
  mt19937 rng(17); long nconf=0,nshift=0,nclass=0,nterm=0,nsingle=0; double worst=0,worstid=0; int cfgs=0;
  for(int cfg=0;cfg<4;cfg++){
    if(cfg==0){L=2;sg={1,-1};s0=1;P1=8;P2=4;p=.6;} if(cfg==1){L=4;sg={1,-1,-1,1};s0=2;P1=8;P2=4;p=.7;}
    if(cfg==2){L=3;sg={1,0,-1};s0=1;P1=8;P2=4;p=.5;} if(cfg==3){L=4;sg={-1,1,1,-1};s0=2;P1=12;P2=4;p=.8;}
    q=1-p; S1=2*P1+L; S2=(2*P2+L)*S1; n=S2+15+(cfg==0?S2:0); cfgs++;
    vector<int> X=build(2,1),Y=build(2,-1); assert((int)X.size()==S2); for(int a=0;a<S2;a++) assert(X[a]==letter(a,1)&&Y[a]==letter(a,-1)); X.resize(n,0); Y.resize(n,0);
    nu.assign(n+1,V(n+2,0.0)); for(int m=1;m<=n;m++) for(int l=m;l<=n+1;l++) nu[m][l]=exp(lgamma(l)-lgamma(m)-lgamma(l-m+1)+m*log(p)+(l-m)*log(q));
    int SS[3]={0,1,S1}, PP[3]={0,P1,P2}; int trials=argc>1?atoi(argv[1]):6;
    for(int tr=0;tr<trials;tr++){
      const int k=3; int s[5]; s[0]=0; int mid=(int)(p*(S2/2)); int kind=tr%6; auto U=[&](int a,int b){return a+(int)(rng()%(unsigned)(b-a+1));};
      s[1]=max(1,mid+U(-30,10)); if(kind==0){s[2]=s[1]+U(1,2);s[3]=s[2]+U(40,60);} else if(kind==1){s[2]=s[1]+U(40,55);s[3]=s[2]+U(1,3);} else if(kind==2){s[2]=s[1]+1;s[3]=s[2]+1;}
      else if(kind==3){s[2]=s[1]+U(38,50);s[3]=s[2]+U(38,50);} else if(kind==4){s[1]=U(1,30);s[2]=mid+U(-10,10);s[3]=(int)(p*n)+U(-6,6);} else {s[2]=s[1]+U(3,20);s[3]=(int)(p*n)+U(-6,10);}
      if(s[3]>n) s[3]=n;
      for(int mode=0;mode<2;mode++) for(int h=1;h<=k;h++){      // mode 1: the length M of the trace is fixed (Section 8 of the report)
        int cgap=h<k?s[h+1]-s[h]:0; V Phi(n,1.0); bool tail=(mode==0&&h<k); if(tail) for(int a=0;a<n;a++) Phi[a]=PhiF(a,cgap);
        int len=max(s[h],(int)(p*n)+U(-12,12)); if(mode==1) for(int a=0;a<n;a++) Phi[a]=binpmf(n-1-a,len-s[h]);
        for(int Tm=1;Tm<(1<<h);Tm++){
          vector<int> T; for(int i=1;i<=h;i++) if(Tm>>(i-1)&1) T.push_back(i); int t=T.size();
          double direct=0; map<vector<int>,double> termsum; map<vector<int>,double> csum; map<vector<int>,vector<int>> cinfo;
          double viaTerms=0;
          int a[5]; a[0]=-1;
          auto weight=[&](int*aa)->double{ double w=1; for(int i=1;i<=h;i++){ int d=aa[i]-aa[i-1]; int m=s[i]-s[i-1]; if(d<m||d>n+1) return 0; w*=nu[m][d]; } if(aa[h]>n-1) return 0; if(tail||mode==1) w*=Phi[aa[h]]; return w; };
          int a1,a2,a3;
          for(a1=0;a1<n;a1++) for(a2=(h>=2?a1+1:0);a2<(h>=2?n:1);a2++) for(a3=(h>=3?a2+1:0);a3<(h>=3?n:1);a3++){
            a[1]=a1;a[2]=a2;a[3]=a3; double w=weight(a); if(w<1e-300) continue; bool in=true; for(int i:T) if(a[i]>=S2) in=false; if(!in) continue; nconf++;
            int px=1,py=1; for(int i:T){px*=X[a[i]];py*=Y[a[i]];} direct+=w*(px-py);
            // quick exit: the terms contain chi or sigma only for signed/active choices; enumerate all of them
            vector<int> blk(t); int nb=0; for(int i=0;i<t;i++){ if(i==0||a[T[i]]/S1!=a[T[i-1]]/S1) nb++; blk[i]=nb-1; }
            for(int sm=0;sm<(1<<t);sm++){                       // signed points
              double M=1; vector<int> par(nb,0),cnt(nb,0); for(int i=0;i<t;i++){ int c=c1(a[T[i]]); if(sm>>i&1){M*=-sigma(c)/2.0;par[blk[i]]^=1;} else M*=chi(c)/2.0; cnt[blk[i]]++; }
              int no=1; for(int J=0;J<nb;J++) no*=par[J]?3:1;
              for(int o=0;o<no;o++){ int oo=o; vector<int> opt(nb,0); int sgcount=0,act=0,ab=-1; double M2=M; for(int J=0;J<nb;J++) if(par[J]){opt[J]=oo%3;oo/=3; int first=0; while(blk[first]!=J) first++; int c=c2(a[T[first]]); if(opt[J]==1){M2*=-chi(c);act++;ab=J;} if(opt[J]==2){M2*=sigma(c);sgcount++;act++;ab=J;} }
                if(sgcount%2==0) continue; viaTerms+=2*w*M2; nterm++;
                // singletons
                bool have=false;
                for(int J=0;J<=nb;J++){ int j,first,last; if(J<nb){ if(!(par[J]&&cnt[J]==1)) continue; j=1; first=0; while(blk[first]!=J) first++; last=first; assert(sm>>first&1);} else { if(act!=1) continue; j=2; assert(opt[ab]==2); first=0; while(blk[first]!=ab) first++; last=first; while(last+1<t&&blk[last+1]==ab) last++; }
                  have=true; nsingle++;
                  int S=SS[j]; double D0=PP[j]*S/4.0; int m0=2*S; if(m0<2*s0) m0=2*s0;
                  int i0=T[first],i1=T[last]; for(int i=i0;i<i1;i++) assert(s[i+1]-s[i]<m0);
                  int top=tail?h+1:h; while(i0-1>=0&&s[i0]-s[i0-1]<m0) i0--; while(i1+1<=top&&s[i1+1]-s[i1]<m0) i1++;
                  int cV=j==1?c1(a[T[first]]):c2(a[T[first]]); if(cV<0||cV>=L) continue;
                  int hi=min(i1,h); double span=a[hi]-a[i0]; if(span>D0) continue;            // B
                  assert(i0!=0); if(i1==h+1) continue;                                          // virtual end
                  auto Xi=[&](int*aa)->double{ double r=1; for(int i=0;i<t;i++){ int c=c1(aa[T[i]]); if(sm>>i&1) r*=(j==1&&i==first)?-0.5:-sigma(c)/2.0; else r*=chi(c)/2.0; } for(int JJ=0;JJ<nb;JJ++) if(par[JJ]){ int f=0; while(blk[f]!=JJ) f++; int c=c2(aa[T[f]]); if(opt[JJ]==1) r*=-chi(c); if(opt[JJ]==2) r*=(j==2&&JJ==ab)?1.0:sigma(c);} return r; };
                  double xi=Xi(a); int nz=0;
                  for(int e=-cV;e<L-cV;e++){ int ae[5]; for(int i=0;i<=h;i++) ae[i]=a[i]; for(int i=i0;i<=i1;i++) ae[i]+=e*S; double we=weight(ae); if(we<=0) continue; nshift++; nz++;
                    for(int i:T) assert(ae[i]>=0&&ae[i]<S2); for(int i=1;i<t;i++) assert((ae[T[i]]/S1==ae[T[i-1]]/S1)==(blk[i]==blk[i-1]));
                    int ce=j==1?c1(ae[T[first]]):c2(ae[T[first]]); assert(ce==cV+e); assert(fabs(Xi(ae)-xi)<1e-15); }
                  vector<int> key={nb}; for(int i=0;i<t;i++) key.push_back(blk[i]); key.push_back(sm); key.push_back(o); key.push_back(J);
                  csum[key]+=w*sigma(cV)*xi; if(!cinfo.count(key)) cinfo[key]={j,i0,i1};
                }
                assert(have);
              } } }
          worstid=max(worstid,fabs(direct-viaTerms)); assert(fabs(direct-viaTerms)<1e-10);
          double sn=0; for(int c:sg) sn+=abs(c);
          for(auto&kv:csum){ auto ci=cinfo[kv.first]; int j=ci[0],i0=ci[1],i1=ci[2],S=SS[j]; int m1=s[i0]-s[i0-1]; double bd=0; for(int i=0;i<=s0;i++){ double A=norm1(m1,S,i),B; if(i1<h) B=norm1(s[i1+1]-s[i1],S,s0-i); else if(tail) B=normInf(s[h+1]-s[h],S,s0-i); else if(mode==1){ B=normLen(len-s[h],S,s0-i); double C1=sqrt(M_PI*(p*p+4*q)/(8*q)); int d=s0-i; if(d>0) worstlen=max(worstlen,B/pow(4*C1*S*sqrt(d/(double)n),d)); } else B=(i==s0)?1:0; bd+=binom(s0,i)*A*B; }
            bd*=sn*binom(L-2,s0-1); nclass++; double r=fabs(kv.second)/bd; worst=max(worst,r); assert(r<=1+1e-9); }
        } } } }
  printf("%d word pairs, no violation\nconfigurations with positive weight: %ld; odd chosen terms: %ld; singletons tested: %ld; shifts tested: %ld; class sums: %ld\n",cfgs,nconf,nterm,nsingle,nshift,nclass);
  printf("length known: largest i-th difference of the binomial factor / (4 C_p S sqrt(i/n))^i = %.3f\n",worstlen);
  printf("largest |D_h(T) - 2*sum of odd terms| = %.2e; largest |class sum| / bound of Lemma 4.11 = %.3f\n",worstid,worst); }
