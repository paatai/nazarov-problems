// Curated by Paata Ivanisvili
// Greedy with global damage minimisation: at each step sample K random uncoloured vertices and take the (vertex,colour)
// with the smallest predicted cascade: the forced cascade is simulated (up to depth D) and its size is the damage.
#include <cstdio>
#include <cstdlib>
#include <vector>
#include <random>
#include <algorithm>
#include <deque>
using namespace std;
int d,k,n; vector<vector<int>> A; vector<int> c,mask; int full;
vector<int> stampv; int stamp=0; vector<int> tc;
int cascade(int v,int x,int cap,int& bad){ // size of forced cascade if v gets colour x (tentative), bad = empty list created
  stamp++; vector<pair<int,int>> q; q.push_back({v,x}); stampv[v]=stamp; tc[v]=x; bad=0;
  vector<pair<int,int>> ex; // (vertex, removed colours mask) tentative
  static vector<int> tm; if((int)tm.size()<n) tm.assign(n,0); static vector<int> ts; if((int)ts.size()<n) ts.assign(n,0);
  for(size_t i=0;i<q.size();i++){ int u=q[i].first; for(int w:A[u]) if(c[w]<0&&stampv[w]!=stamp){ if(ts[w]!=stamp){ts[w]=stamp;tm[w]=0;}
        tm[w]|=1<<tc[u]; int L=full&~(mask[w]|tm[w]); int l=__builtin_popcount(L); if(l==1){stampv[w]=stamp;tc[w]=__builtin_ctz(L);q.push_back({w,tc[w]});} else if(l==0){bad++;}
        if((int)q.size()>cap) return cap+1; } }
  return q.size(); }
int main(int argc,char**argv){
  d=atoi(argv[1]);k=atoi(argv[2]);n=atoi(argv[3]);int K=atoi(argv[4]);int cap=atoi(argv[5]); mt19937_64 R(atoi(argv[6]));
  vector<int> h((size_t)n*d); for(size_t i=0;i<h.size();i++) h[i]=i/d; shuffle(h.begin(),h.end(),R);
  A.resize(n); for(size_t i=0;i+1<h.size();i+=2){A[h[i]].push_back(h[i+1]);A[h[i+1]].push_back(h[i]);}
  full=(1<<k)-1; c.assign(n,-1); mask.assign(n,0); stampv.assign(n,0); tc.assign(n,0);
  vector<int> unc(n); for(int i=0;i<n;i++) unc[i]=i; long conf=0,steps=0; double casc=0; long maxc=0;
  auto remove=[&](size_t i){ swap(unc[i],unc.back()); unc.pop_back(); };
  while(!unc.empty()){
    int bv=-1,bx=-1; long bs=1L<<60; size_t bi=0;
    for(int t=0;t<K;t++){ size_t i=R()%unc.size(); int v=unc[i]; if(c[v]>=0){ remove(i); if(unc.empty()) break; continue; }
      int L=full&~mask[v]; if(L==0){ bv=v;bx=-1;bs=-1;bi=i;break; }
      for(int x=0;x<k;x++) if(L>>x&1){ int bad; int s=cascade(v,x,cap,bad); long sc=(long)bad*100000+s*10+(R()%10); if(sc<bs){bs=sc;bv=v;bx=x;bi=i;} } }
    if(bv<0) continue;
    if(bx<0){ conf++; c[bv]=R()%k; for(int w:A[bv]) if(c[w]<0) mask[w]|=1<<c[bv]; continue; }
    deque<pair<int,int>> q; q.push_back({bv,bx}); c[bv]=bx; long sz=0;
    while(!q.empty()){ int u=q.front().first; q.pop_front(); sz++; for(int w:A[u]) if(c[w]<0){ mask[w]|=1<<c[u]; int L=full&~mask[w]; int l=__builtin_popcount(L);
        if(l==1){c[w]=__builtin_ctz(L);q.push_back({w,c[w]});} else if(l==0){conf++; c[w]=R()%k; q.push_back({w,c[w]});} } }
    steps++; casc+=sz; maxc=max(maxc,sz);
  }
  long mono=0; for(int v=0;v<n;v++) for(int w:A[v]) if(c[v]==c[w]) mono++;
  printf("d=%d k=%d n=%d K=%d cap=%d: conflicts %.5f n, monochromatic edges %.5f n, mean cascade %.3f, max %ld\n",d,k,n,K,cap,(double)conf/n,mono/2.0/n,casc/steps,maxc);
}
