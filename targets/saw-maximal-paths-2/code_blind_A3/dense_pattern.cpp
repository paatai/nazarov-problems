// Dense pattern of Statement G' : box T={0..R-1}^2, R=4M, rings 0..5 open; D={6..R-7}^2 is cut into 2x2 cells; cavities of 4x4 cells (8x8 sites) on a grid of period 12 sites;
// Hamiltonian cycle around a spanning tree of the remaining cells; in every cavity one edge of the cycle is replaced by a detour through a 3x3 room.
// Checks: the open sites of D form one path r from e1=(6,R/2) to e2=(6,R/2+1); every room has exactly two open neighbours, at opposite corners; numbers.
#include <bits/stdc++.h>
using namespace std;
int main(int c,char**v){ int R=atoi(v[1]); long want=c>2?atol(v[2]):(1L<<60); assert(R%4==0); int n=(R-12)/2; auto cid=[&](int i,int j){return (long)i*n+j;};
  vector<char> cell(n*(long)n,1); vector<pair<int,int>> cav; // cavity: cells i0..i0+3, j0..j0+3
  for(int i=4;i+4+2<=n;i+=6) for(int j=4;j+4+2<=n;j+=6) if((long)cav.size()<want){ cav.push_back({i,j}); for(int a=0;a<4;a++)for(int b=0;b<4;b++)cell[cid(i+a,j+b)]=0; }
  auto id=[&](int x,int y){return (long)x*R+y;}; vector<char> open((long)R*R,0); for(int x=0;x<R;x++)for(int y=0;y<R;y++) if(x<6||y<6||x>R-7||y>R-7) open[id(x,y)]=1;
  vector<array<int,2>> nb((long)R*R,{-1,-1}); auto add=[&](long a,long b){ for(auto p:{make_pair(a,b),make_pair(b,a)}){ auto&q=nb[p.first]; if(q[0]<0)q[0]=p.second; else {assert(q[1]<0); q[1]=p.second;} } };
  auto del=[&](long a,long b){ for(auto p:{make_pair(a,b),make_pair(b,a)}){ auto&q=nb[p.first]; if(q[0]==p.second){q[0]=q[1];q[1]=-1;} else {assert(q[1]==p.second); q[1]=-1;} } };
  auto s=[&](int i,int j,int a,int b){return id(6+2*i+a,6+2*j+b);};
  for(int i=0;i<n;i++)for(int j=0;j<n;j++) if(cell[cid(i,j)]){ add(s(i,j,0,0),s(i,j,1,0)); add(s(i,j,1,0),s(i,j,1,1)); add(s(i,j,1,1),s(i,j,0,1)); add(s(i,j,0,1),s(i,j,0,0)); for(int a=0;a<2;a++)for(int b=0;b<2;b++)open[s(i,j,a,b)]=1; }
  vector<char> seen(n*(long)n,0); deque<pair<int,int>> Q; Q.push_back({0,0}); seen[0]=1; long cnt=0;
  while(!Q.empty()){ auto [i,j]=Q.front(); Q.pop_front(); cnt++; int di[4]={1,-1,0,0},dj[4]={0,0,1,-1}; for(int k=0;k<4;k++){ int a=i+di[k],b=j+dj[k]; if(a<0||b<0||a>=n||b>=n||!cell[cid(a,b)]||seen[cid(a,b)]) continue; seen[cid(a,b)]=1; Q.push_back({a,b});
      int x=i,y=j,X=a,Y=b; if(k==1||k==3){swap(x,X);swap(y,Y);} if(k<2){ del(s(x,y,1,0),s(x,y,1,1)); del(s(X,Y,0,0),s(X,Y,0,1)); add(s(x,y,1,0),s(X,Y,0,0)); add(s(x,y,1,1),s(X,Y,0,1)); } else { del(s(x,y,0,1),s(x,y,1,1)); del(s(X,Y,0,0),s(X,Y,1,0)); add(s(x,y,0,1),s(X,Y,0,0)); add(s(x,y,1,1),s(X,Y,1,0)); } } }
  long cells=0; for(char q:cell)cells+=q; assert(cnt==cells);
  vector<vector<long>> rooms; for(auto [i,j]:cav){ int X=6+2*i,Y=6+2*j,a=X+2; // cavity {X..X+7}x{Y..Y+7}; cell below: columns a,a+1
      long u=id(a,Y-1),w=id(a+1,Y-1); del(u,w); int P[][2]={{a,Y},{a,Y+1},{a-1,Y+1},{a-1,Y+2},{a-1,Y+3},{a,Y+3},{a+1,Y+3},{a+1,Y+4},{a,Y+4},{a-1,Y+4},{a-1,Y+5},{a,Y+5},{a+1,Y+5},{a+2,Y+5},{a+3,Y+5},{a+3,Y+4},{a+3,Y+3},{a+3,Y+2},{a+3,Y+1},{a+2,Y+1},{a+1,Y+1},{a+1,Y}};
      long prev=u; for(auto&p:P){ long q=id(p[0],p[1]); assert(p[0]>=X&&p[0]<=X+7&&p[1]>=Y&&p[1]<=Y+7&&!open[q]); open[q]=1; add(prev,q); prev=q; } add(prev,w); vector<long> B; for(int x=a-1;x<=a+1;x++)for(int y=Y+3;y<=Y+5;y++)B.push_back(id(x,y)); rooms.push_back(B); }
  long e1=id(6,R/2),e2=id(6,R/2+1); del(e1,e2); long len=1,prev=-1,cur=e1; while(cur!=e2){ long nx=nb[cur][0]==prev?nb[cur][1]:nb[cur][0]; assert(nx>=0&&open[nx]); int dx=abs((int)(nx/R)-(int)(cur/R)),dy=abs((int)(nx%R)-(int)(cur%R)); assert(dx+dy==1); prev=cur; cur=nx; len++; }
  long od=0,fr=0; for(int x=0;x<R;x++)for(int y=0;y<R;y++) if(open[id(x,y)]){ if(x<6||y<6||x>R-7||y>R-7)fr++; else od++; } assert(len==od);
  for(auto&B:rooms){ set<long> S(B.begin(),B.end()); vector<pair<long,long>> d; for(long q:B) for(long w:{q+1,q-1,q+R,q-R}) if(!S.count(w)&&open[w]) d.push_back({q,w}); assert(d.size()==2); long p=d[0].first,q=d[1].first; assert(abs((int)(p/R)-(int)(q/R))==2&&abs((int)(p%R)-(int)(q%R))==2); }
  printf("R=%d rooms=%zu frame=%ld |r|=%ld=open sites of D, |r|/R^2=%.4f, rooms>frame: %s\n",R,rooms.size(),fr,len,(double)len/R/R,(long)rooms.size()>fr?"yes":"no"); }
