// Curated by Paata Ivanisvili
// reads plantri ascii triangulations (stdin) with N=n+3 vertices; writes all marked 3-connected plane graphs with a marked triangular face such that
// the other n vertices have degree >= k (own code; format as types.cpp: 0->1 has the marked face on its left)
#include <bits/stdc++.h>
using namespace std; typedef vector<vector<int>> R; int N,n,k;
string code(const R&r,int u,int v,int d){vector<int> num(N,-1),ent(N),q;string s;num[u]=0;q.push_back(u);ent[u]=v;
  for(size_t i=0;i<q.size();i++){int x=q[i],m=r[x].size(),p=0;while(r[x][p]!=ent[x])p++;for(int t=0;t<m;t++){int y=r[x][((p+d*t)%m+m)%m];if(num[y]<0){num[y]=q.size();q.push_back(y);ent[y]=x;}s+=char('a'+num[y]);}s+='|';}return s;}
string canon(const R&r,int a,int b,int c){int o[3]={a,b,c};string best;for(int i=0;i<3;i++){string s=code(r,o[i],o[(i+1)%3],1);if(best.empty()||s<best)best=s;s=code(r,o[(i+1)%3],o[i],-1);if(s<best)best=s;}return best;}
R dec(const string&s){R r(1);for(char c:s)if(c=='|')r.push_back({});else r.back().push_back(c-'a');r.pop_back();return r;}
int prv(const R&r,int v,int u){int m=r[v].size(),i=0;while(r[v][i]!=u)i++;return r[v][(i+m-1)%m];}
bool c3(const R&r){vector<unsigned>a(N,0);for(int i=0;i<N;i++)for(int y:r[i])a[i]|=1u<<y;unsigned all=(1u<<N)-1;for(int i=0;i<N;i++)for(int j=i+1;j<N;j++){unsigned m=all&~(1u<<i)&~(1u<<j),s=m&-m,f=s;while(f){int x=__builtin_ctz(f);f&=f-1;unsigned w=a[x]&m&~s;s|=w;f|=w;}if(s!=m)return false;}return true;}
int main(int c,char**v){n=atoi(v[1]);k=atoi(v[2]);N=n+3;string line;long in=0;set<string> cur;
  while(getline(cin,line)){in++;size_t p=line.find(' ');R r(1);for(size_t i=p+1;i<line.size();i++)if(line[i]==',')r.push_back({});else r.back().push_back(line[i]-'a');assert((int)r.size()==N);
    vector<int> low;for(int i=0;i<N;i++)if((int)r[i].size()<k)low.push_back(i);if(low.size()>3)continue;
    for(int u=0;u<N;u++)for(int w:r[u]){int x=prv(r,w,u);if(u>w||u>x)continue;bool ok=true;for(int l:low)if(l!=u&&l!=w&&l!=x)ok=false;if(ok)cur.insert(canon(r,u,w,x));}}
  long tot=0;for(int e=3*N-6;!cur.empty();e--){fprintf(stderr," e%d:%zu",e,cur.size());tot+=cur.size();set<string> nx;for(auto&s:cur){puts(s.c_str());R r=dec(s);int w=prv(r,1,0);
      for(int a=0;a<N;a++)for(int b:r[a])if(a<b){bool oa=a==0||a==1||a==w,ob=b==0||b==1||b==w;if(oa&&ob)continue;if((int)r[a].size()<=(oa?3:max(3,k))||(int)r[b].size()<=(ob?3:max(3,k)))continue;
        R q=r;q[a].erase(find(q[a].begin(),q[a].end(),b));q[b].erase(find(q[b].begin(),q[b].end(),a));if(c3(q))nx.insert(canon(q,0,1,w));}}cur.swap(nx);}
  fprintf(stderr,"\ntriangulations read %ld, marked graphs %ld\n",in,tot);}
