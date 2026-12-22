// simulated annealing: minimise E sqrt(w_A) over |A| = 2^{n-1} (swap moves), n=6..10, and E sqrt h_A - B_w(|A|) over all A (flip moves)
#include <cstdio>
#include <cmath>
#include <random>
#include <vector>
#include <cstdlib>
int main(int argc,char**argv){
  std::mt19937_64 g(20462); std::uniform_real_distribution<double> U(0,1);
  double sq[32]; for(int i=0;i<32;i++) sq[i]=std::sqrt((double)i);
  for(int n=6;n<=10;n++){
    int V=1<<n; double best=1e9, bestnontriv=1e9; int hits=0, runs= n<=8?40:12;
    for(int r=0;r<runs;r++){
      std::vector<char> A(V,0); 
      if(r%4==0){ for(int x=0;x<V;x++) A[x]=0; int k=0; while(k<V/2){int x=g()%V; if(!A[x]){A[x]=1;k++;}} }
      else if(r%4==1){ // majority like (weighted threshold), balanced by construction with odd weights
        std::vector<double> c(n); for(auto&z:c) z=U(g); for(int x=0;x<V;x++){double s=1e-9*(x&1?1:-1); for(int i=0;i<n;i++) s+=((x>>i)&1)?c[i]:-c[i]; A[x]=s>0;} }
      else if(r%4==2){ for(int x=0;x<V;x++){ int a=x&1,b=(x>>1)&1,c=(x>>2)&1; A[x]=a?b:c; } } // address function
      else { for(int x=0;x<V;x++){ int a=x&1,b=(x>>1)&1,c=(x>>2)&1; A[x]=(a+b+c)>=2; } }
      std::vector<int> in,out; for(int x=0;x<V;x++) (A[x]?in:out).push_back(x);
      if((int)in.size()!=V/2) continue;
      auto wt=[&](int x){int h=0; for(int i=0;i<n;i++) h+=A[x^(1<<i)]!=A[x]; return h;};
      double E=0; for(int x=0;x<V;x++) E+=sq[wt(x)];
      double T0= (r%4==0)?0.8:0.45; long steps= 3000000;
      auto local=[&](int x){double s=sq[wt(x)]; for(int i=0;i<n;i++) s+=sq[wt(x^(1<<i))]; return s;};
      double mnr=E;
      for(long t=0;t<steps;t++){ double T=T0*std::pow(0.02,(double)t/steps); int i=g()%in.size(), j=g()%out.size(); int x=in[i],y=out[j];
        double b=local(x); A[x]=0; double a=local(x); double d1=a-b; b=local(y); A[y]=1; a=local(y); double d=d1+a-b;
        if(d<=0||U(g)<std::exp(-d/T)){ E+=d; in[i]=y; out[j]=x; mnr=std::min(mnr,E);} else {A[x]=1;A[y]=0;} }
      E=0; for(int x=0;x<V;x++) E+=sq[wt(x)]; double v=std::min(E,mnr)/V; best=std::min(best,v); if(v<1+1e-9) hits++; else bestnontriv=std::min(bestnontriv,v);
    }
    printf("n=%d runs=%d  smallest E sqrt w_A found %.12f  (runs reaching 1: %d, best other local minimum %.6f)\n",n,runs,best,hits,bestnontriv); fflush(stdout);
  }
}
