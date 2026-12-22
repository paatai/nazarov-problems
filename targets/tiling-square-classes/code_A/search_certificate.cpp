// Curated by Paata Ivanisvili
// meet in the middle using the mirror symmetry v -> C+2j-v (time reversal). usage: mim m R width depth J seed
#include <bits/stdc++.h>
using namespace std; typedef unsigned long long u64;
int m,k,R;
struct Node{ array<unsigned char,48> w; int par; short mv; float sc; u64 h; };
vector<vector<int>> from_,to_;
typedef array<unsigned char,48> Arr;
int main(int argc,char**argv){
  m=atoi(argv[1]);R=atoi(argv[2]); size_t Wd=atoi(argv[3]); int D=atoi(argv[4]); int J=atoi(argv[5]); int seed=atoi(argv[6]); k=(m-1)/2;
  mt19937_64 rng(seed); vector<vector<u64>> Z(R,vector<u64>(m)); for(auto&a:Z)for(auto&b:a)b=rng();
  from_.assign(4,vector<int>(k+1)); to_=from_;
  for(int i=0;i<=k;i++){ from_[0][i]=2*i; to_[0][i]=(i<k?2*i+2:2*k+1); from_[1][i]=(i==0?1:2*i); to_[1][i]=2*i+2; from_[2][i]=0; to_[2][i]=(i==0?1:2); from_[3][i]=(i<k?0:1); to_[3][i]=2; }
  uniform_real_distribution<float> U(0,1.0f);
  vector<Node> all[2]; map<vector<unsigned char>,int> dict[2]; // key: d-string (for run 0: d ; for run 1: 2-d)
  for(int run=0;run<2;run++){
    vector<Node>&A=all[run]; 
    auto score=[&](const Arr&w){ // run 0: zeros on top, twos at bottom ; run1: twos on top zeros at bottom
      float best=-1e9; vector<int> d(R); for(int i=0;i+1<R;i++) d[i]=(w[i+1]-w[i]+m)%m; int top=run==0?0:2, bot=2-top; 
      // best split
      int sufb=0; for(int i=0;i+1<R;i++) sufb+=(d[i]==bot); int pre=0; best=sufb; for(int i=0;i+1<R;i++){ pre+=(d[i]==top); sufb-=(d[i]==bot); int bal=min(i+1,R-2-i); best=max(best,(float)(pre+sufb)+0.15f*min(bal,R/3)); }
      return best; };
    auto clean=[&](const Arr&w,vector<unsigned char>&key){ vector<int> d(R); for(int i=0;i+1<R;i++) d[i]=(w[i+1]-w[i]+m)%m; int top=run==0?0:2, bot=2-top; int a=0; while(a<R-1&&d[a]==top) a++; int b=R-2; while(b>=0&&d[b]==bot) b--; if(b-a+1>J) return false; if(a<3||R-2-b<3) return false; key.resize(R-1); for(int i=0;i+1<R;i++) key[i]= run==0? d[i] : ((2-d[i])%m+m)%m; return true; };
    Node s; s.w.fill(0); s.h=0; for(int i=0;i<R;i++){ s.w[i]=(2*i+1)%m; s.h^=Z[i][s.w[i]]; } s.par=-1; s.mv=-1; s.sc=0; A.push_back(s); vector<int> beam={0}; unordered_set<u64> seen; seen.insert(s.h);
    for(int d=1;d<=D;d++){ vector<Node> nx; for(int b:beam){ const Node nb=A[b]; for(int p=0;p+k<R;p++) for(int ty=0;ty<4;ty++){ int a=((nb.w[p]-from_[ty][0])%m+m)%m; bool ok=true; for(int i=1;i<=k&&ok;i++) if(nb.w[p+i]!=(a+from_[ty][i])%m) ok=false; if(!ok) continue;
        Node t=nb; for(int i=0;i<=k;i++){ t.h^=Z[p+i][t.w[p+i]]; t.w[p+i]=(a+to_[ty][i])%m; t.h^=Z[p+i][t.w[p+i]]; } if(!seen.insert(t.h).second) continue; t.par=b; t.mv=p*4+ty; t.sc=score(t.w)+U(rng); nx.push_back(t); } }
      if(nx.empty()) break; if(nx.size()>Wd){ nth_element(nx.begin(),nx.begin()+Wd,nx.end(),[](const Node&a,const Node&b){return a.sc>b.sc;}); nx.resize(Wd);} beam.clear(); float best=0; vector<unsigned char> key; 
      for(auto&t:nx){ best=max(best,t.sc); int id=A.size(); beam.push_back(id); A.push_back(t); if(clean(t.w,key)){ if(!dict[run].count(key)) dict[run][key]=id; if(run==1){ auto it=dict[0].find(key); if(it!=dict[0].end()){ // match
              vector<int> mv1,mv2; int c=it->second; while(all[0][c].par>=0){ mv1.push_back(all[0][c].mv); c=all[0][c].par; } reverse(mv1.begin(),mv1.end()); c=id; while(A[c].par>=0){ mv2.push_back(A[c].mv); c=A[c].par; } // second half: mirrored, reversed. mirror of M1 (time reversed) etc.
              fprintf(stderr,"MATCH lengths %zu %zu\n",mv1.size(),mv2.size());
              // continue from state all[0][it->second] by undoing mirrored moves: state sequence u_t = C+2j - s_t
              Arr cur=all[0][it->second].w; vector<pair<int,int>> out; for(int x:mv1) out.push_back({x%4,x/4});
              Arr st=A[id].w; int C=((cur[0]+st[0]-2)%m+m)%m; int ci=id; while(A[ci].par>=0){ Arr prev=A[A[ci].par].w; Arr nxs; for(int j=0;j<R;j++) nxs[j]=((C+2*(j+1)-prev[j])%m+2*m)%m; // find the move cur->nxs
                  bool okk=false; for(int p=0;p+k<R&&!okk;p++) for(int ty=0;ty<4&&!okk;ty++){ int a=((cur[p]-from_[ty][0])%m+m)%m; bool ok=true; for(int i=1;i<=k&&ok;i++) if(cur[p+i]!=(a+from_[ty][i])%m) ok=false; if(!ok) continue; Arr t=cur; for(int i=0;i<=k;i++) t[p+i]=(a+to_[ty][i])%m; bool eq=true; for(int j=0;j<R;j++) if(t[j]!=nxs[j]) eq=false; if(eq){ out.push_back({ty,p}); cur=t; okk=true; } }
                  if(!okk){ fprintf(stderr,"mirror move failed\n"); return 2; } ci=A[ci].par; }
              printf("%d %d %d %zu\n",m,R,(int)cur[0],out.size()); for(auto&x:out) printf("%d %d\n",x.first+1,x.second+1); for(int j=0;j<R;j++) fprintf(stderr,"%d ",cur[j]); fprintf(stderr,"\n"); return 0; } } } }
      if(d%100==0) fprintf(stderr,"run %d depth %d best %.2f clean %zu total %zu\n",run,d,best,dict[run].size(),A.size()); if(A.size()>40000000) break; }
    fprintf(stderr,"run %d done, clean states %zu\n",run,dict[run].size());
  }
  fprintf(stderr,"no match\n"); return 1; }
