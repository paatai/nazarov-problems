// Curated by Paata Ivanisvili
// Independent check (S) of the certified LOWER value of the limit problem (constructor_E.md, Section 3, condition (5.1)), other method than certlow.cpp:
// lines al_k+be_k rho, quadratic in t on every step [t1,t0] (slope linear between the ends); the inequality "slope <= right side" is checked a posteriori at both ends, minus (D^2/8)*(bound of the convexity of the right side).
// usage: low_lp h.bin b R linesPerOctave cs tend      top octave e=24, the term -A log2 b is omitted (final shift -log2 b as in constructor_E.md 5.4)
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <vector>
#include <algorithm>
using namespace std; typedef double D;
int n,M,R,No,N,K,Em; const int ET=24; vector<D> x,h,eta; D b;
struct L{vector<D> a,b;}; // values of the lines at a time t
static D EPT; static vector<int> kj,J; static int no; static D hu,hl; static int iu;
static D H(int i,int q){ return h[(size_t)i*n+1+(No-no)*M+q*(M/R)]*(1-1e-12); }
static void evalS(D t,const L&g,vector<D>&S,int j0){ D A=t*(1-t),w=(t-hl)/(hu-hl); for(int q=0;q<R;q++){ D v=ldexp(1+(D)q/R,-no); S[N-R+q]=((1-w)*H(iu-1,q)+w*H(iu,q))/v-(ET+no)*A-EPT; }
  for(int j=N-R-1;j>=j0;j--){ D e2=2*eta[j],rho=e2*t-t*t*t/2; int k=kj[j]; S[j]=S[j+R]+(rho*(1-t+t*g.b[k])+t*g.a[k])/e2; } }
int main(int c,char**v){ FILE*f=fopen(v[1],"rb"); size_t z=fread(&n,4,1,f)+fread(&M,4,1,f); x.resize(n);h.resize((size_t)n*n); z+=fread(x.data(),8,n,f)+fread(h.data(),8,h.size(),f); fclose(f); No=(n-2)/M; b=atof(v[2]);R=atoi(v[3]);int Rp=atoi(v[4]);D cs=atof(v[5]),tend=atof(v[6]);
  Em=(int)floor(2*log2(tend))-3; N=(ET-Em+1)*R; eta.resize(N); for(int j=0;j<N;j++)eta[j]=b*ldexp(1+(D)(j%R)/R,Em+j/R); EPT=(0.25*log2(eta[N-R])+4)/eta[N-R];
  vector<D> rk={0}; for(int i=0;i<=(ET+34)*Rp;i++)rk.push_back(exp2(-34+(D)i/Rp)); K=rk.size(); L g; g.a.assign(K,0);g.b.assign(K,0); L g1=g; vector<D> S(N),S1(N),M2(N),a(K),bb(K),a1(K),b1(K); kj.assign(N,0); J.assign(K,0);
  D t=1; long st=0; D loss=0;
  for(iu=n-1;iu>=1;iu--){ hu=x[iu];hl=x[iu-1]; if(hl<tend*(1-1e-12))break; no=min(No,max(1,(int)ceil(-log2(hl)-1e-12)+2)); int ns=(int)ceil((hu-hl)/(cs*hl)); D De=(hu-hl)/ns;
    for(int is=0;is<ns;is++){ D t0=hu-is*De,t1=is==ns-1?hl:hu-(is+1)*De,d=t0-t1; int j0=int(lower_bound(eta.begin(),eta.end(),t0*t0/4*(1+1e-12))-eta.begin());
      // lines for the nodes (any choice is allowed): local search, now and then a full search
      for(int j=N-R-1;j>=j0;j--){ D rho=2*eta[j]*t0-t0*t0*t0/2; auto F=[&](int k){return g.a[k]+g.b[k]*rho;}; int k=kj[j]; if(st%50==0){ k=0; for(int q=1;q<K;q++)if(F(q)>F(k))k=q; } else { while(k+1<K&&F(k+1)>F(k))k++; while(k>0&&F(k-1)>F(k))k--; } kj[j]=k; }
      evalS(t0,g,S,j0);
      if(st%10==0||is==0) for(int k=0;k<K;k++){ D cc=rk[k]*(1-t0)+t0*(g.a[k]+g.b[k]*rk[k]); int q=max(J[k],j0); auto F=[&](int j){return S[j]-cc/eta[j];}; if(st%50==0||st<200){ q=j0; for(int j=j0;j<N;j++)if(F(j)>F(q))q=j; } else { for(int s=0;s<3*R;s++){ int o=q; for(int w=-R/2;w<=R/2;w++){int j=q+w; if(j>=j0&&j<N&&F(j)>F(o))o=j;} if(o==q)break; q=o; } } J[k]=q; }
      for(int k=0;k<K;k++){ if(J[k]<j0)J[k]=j0; D e=eta[J[k]]; a[k]=S[J[k]]-t0*g.a[k]/e; bb[k]=-(1-t0+t0*g.b[k])/e; }
      // slopes vary linearly from (af,bf) at t0 to (ag,bg) at t1 (lines quadratic in t)
      vector<D> af=a,bf=bb,ag=a,bg=bb; bool ok=false;
      for(int pass=0;pass<8&&!ok;pass++){ for(int k=0;k<K;k++){ g1.a[k]=g.a[k]+.5*d*(af[k]+ag[k]); g1.b[k]=g.b[k]+.5*d*(bf[k]+bg[k]); }
        evalS(t1,g1,S1,j0);
        for(int j=N-1;j>=j0;j--){ if(j>=N-R){M2[j]=2*(ET+no);continue;} int k=kj[j]; D e2=2*eta[j],Bd=max(fabs(bf[k]),fabs(bg[k])),B=fabs(g.b[k])+d*Bd,Bdd=fabs(bg[k]-bf[k])/d,Ad=max(fabs(af[k]),fabs(ag[k])),Add=fabs(ag[k]-af[k])/d; M2[j]=M2[j+R]+(3*t0*(1+t0*B)+2*max(e2,1.5*t0*t0)*(1+B+t0*Bd)+e2*t0*(2*Bd+t0*Bdd)+2*Ad+t0*Add)/e2; }
        ok=true; for(int k=0;k<K;k++){ D e=eta[J[k]]; a1[k]=S1[J[k]]-t1*g1.a[k]/e; b1[k]=-(1-t1+t1*g1.b[k])/e; D Ad=max(fabs(af[k]),fabs(ag[k])),Add=fabs(ag[k]-af[k])/d,Bd=max(fabs(bf[k]),fabs(bg[k])),Bdd=fabs(bg[k]-bf[k])/d; D m=d*d/8*(M2[J[k]]+(2*Ad+t0*Add)/e),mb=d*d/8*(2*Bd+t0*Bdd)/e; D w0=a[k]-m,w1=a1[k]-m,u0=bb[k]-mb,u1=b1[k]-mb; bool good=af[k]<=w0&&ag[k]<=w1&&bf[k]<=u0&&bg[k]<=u1; if(!good){ok=false; if(pass<7){ D q=1e-12+1e-9*m+d*d*d*10; af[k]=w0-q; ag[k]=w1-q-1e-2*fabs(ag[k]-w1)*(pass>1); bf[k]=u0-1e-12-1e-9*mb; bg[k]=u1-1e-12-1e-9*mb-1e-2*fabs(bg[k]-u1)*(pass>1); } } if(k==0&&ok)loss+=d*m; } }
      if(!ok){ printf("check failed at t=%g\n",t0); return 1; }
      for(int k=0;k<K;k++){ g.a[k]=g1.a[k]-1e-15*(1+fabs(g1.a[k])); g.b[k]=g1.b[k]-1e-15*(1+fabs(g1.b[k])); } st++; }
    t=hl; D lg=log2(t); if(fabs(lg-round(lg))<1e-12){ D m=*max_element(g.a.begin(),g.a.end()); printf("t=2^%d steps %ld G_0>=%.8f  6G_0-log2 b=%.7f  with the way to the corner (Lemma 3 of E): %.7f\n",(int)round(lg),st,m,6*m-log2(b),6*m-log2(b)-3*(fabs(m)+21)*t*t); fflush(stdout); } } }
