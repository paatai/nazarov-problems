// Curated by Paata Ivanisvili
// Own simulation of the complete rule (both phases) with the thresholds of the paper on a random d-regular graph (configuration model).
// Output: density of I, average degree of F, fraction of F uncoloured at some times, conflicts, longest chain, final check of the colouring.
#include <cstdio>
#include <cstdlib>
#include <vector>
#include <random>
#include <algorithm>
#include <cmath>
using namespace std;
int main(int c,char**a){ int d=atoi(a[1]),q=atoi(a[2]); long N=atol(a[3]); unsigned seed=atoi(a[4]); FILE*f=fopen(a[5],"r"); char buf[1000]; long p0=ftell(f); if(fgetc(f)=='#') fgets(buf,1000,f); else fseek(f,p0,0); int J; fscanf(f,"%d",&J); vector<double> th(J+1),al(J+1); for(int n=1;n<=J;n++){int x; fscanf(f,"%d",&x); th[n]=x/1000.0;} fclose(f); f=fopen(a[6],"r"); for(int n=1;n<=J;n++) fscanf(f,"%lf",&al[n]); fclose(f); double maxdev=0;
 mt19937_64 g(seed); uniform_real_distribution<double> U(0,1); vector<int> st(N*d); for(long i=0;i<N*d;i++) st[i]=i/d; shuffle(st.begin(),st.end(),g);
 vector<int> adj(N*d,-1),deg(N,0); for(long i=0;i+1<N*d;i+=2){int u=st[i],v=st[i+1]; adj[(long)u*d+deg[u]++]=v; adj[(long)v*d+deg[v]++]=u;} vector<int>().swap(st);
 vector<char> av(N,1),act(N),inI(N,0),gone(N,0);
 for(int n=1;n<=J;n++){ { vector<double> l(d+1,0); double s=0; for(long v=0;v<N;v++) if(av[v]){int i=0; for(int k=0;k<d;k++) i+=av[adj[v*d+k]]; l[i]+=i; s+=i;} double lo=1,hi=d+1; for(int it=0;it<60;it++){double c=(lo+hi)/2,A=0; for(int i=1;i<=d;i++) A+=l[i]/s*min(1.0,max(0.0,c-i)); if(A<al[n]) lo=c; else hi=c;} maxdev=max(maxdev,fabs(lo-th[n])); th[n]=lo; } for(long v=0;v<N;v++){act[v]=0; if(av[v]){int i=0; for(int k=0;k<d;k++) i+=av[adj[v*d+k]]; if(U(g)<min(1.0,max(0.0,th[n]-i))) act[v]=1;}}
  fill(gone.begin(),gone.end(),0); for(long v=0;v<N;v++) if(act[v]){gone[v]=1; bool ok=true; for(int k=0;k<d;k++) if(act[adj[v*d+k]]) ok=false; if(ok){inI[v]=1; for(int k=0;k<d;k++) gone[adj[v*d+k]]=1;}} for(long v=0;v<N;v++) if(gone[v]) av[v]=0; }
 long nI=0,eF=0; vector<double> T(N,2); vector<int> F; for(long v=0;v<N;v++){ if(inI[v]){nI++;continue;} int D=0; for(int k=0;k<d;k++) D+=!inI[adj[v*d+k]]; eF+=D; double r=max(1,3*D-2); T[v]=1-pow(1-U(g),1/r); F.push_back(v);}
 printf("(adapted thresholds, largest change %.4f) d=%d q=%d N=%ld: density of I %.5f, average degree of F %.4f\n",maxdev,d,q,N,(double)nI/N,(double)eF/F.size());
 sort(F.begin(),F.end(),[&](int x,int y){return T[x]<T[y];}); vector<unsigned char> col(N,0),mask(N,0); long conf=0,left=F.size(); long longest=0; double marks[]={0.01,0.0139,0.02,0.05,0.3}; int mi=0; unsigned full=(1u<<q)-1; vector<int> stack;
 for(int v0:F){ while(mi<5&&T[v0]>marks[mi]){printf("  uncoloured fraction of F at t=%.4f: %.5f\n",marks[mi],(double)left/F.size()); mi++;} if(col[v0]) continue; long chain=0; stack.assign(1,v0); bool first=true;
  while(!stack.empty()){ int v=stack.back(); stack.pop_back(); if(col[v]) continue; unsigned fr=full&~mask[v]; if(!fr){conf++; col[v]=99; left--; continue;} int k=__builtin_popcount(fr); int pick=first?(int)(g()%k):0; first=false; int cc=0; for(int b=0;b<q;b++) if(fr>>b&1){ if(pick==0){cc=b;break;} pick--; } col[v]=cc+1; left--; chain++;
   for(int l=0;l<d;l++){int w=adj[(long)v*d+l]; if(inI[w]||col[w]) continue; mask[w]|=1u<<cc; if(__builtin_popcount(full&~mask[w])<=1) stack.push_back(w);} } longest=max(longest,chain); }
 long bad=0; for(long v=0;v<N;v++) for(int k=0;k<d;k++){int w=adj[v*d+k]; if(w>v){ if(inI[v]&&inI[w]) bad++; if(!inI[v]&&!inI[w]&&col[v]==col[w]&&col[v]!=99) bad++; }}
 printf("  conflicts %ld, longest chain %ld, monochromatic edges %ld\n",conf,longest,bad);
}
