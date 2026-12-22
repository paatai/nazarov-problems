// Curated by Paata Ivanisvili
// Evidence only: number of deficient sites x >= 0 of L_m without a chain in a maximal family of disjoint chains (Lemma 3, restricted to x >= 0). Usage: chains_orthant d m
#include <bits/stdc++.h>
using namespace std; typedef unsigned long long U; int d,m; 
struct S{ array<signed char,8> a; };
static inline U key(const S&s){ U k=0; for(int i=0;i<d;i++) k=k*64+(U)s.a[i]; return k; }
vector<S> V; unordered_map<U,int> id;
int topi(const S&s){int b=0; for(int i=1;i<d;i++) if(s.a[i]>s.a[b]) b=i; return b;}
int lev(const S&s){int i=topi(s),r=1000; for(int k=0;k<d;k++) if(k!=i) r=min(r,(int)s.a[i]-s.a[k]-(k<i)); return r;}
void gen(int p,int left,S&s){ if(p==d-1){ s.a[p]=left; if(lev(s)<=5) V.push_back(s); return;} for(int v=0;v<=left;v++){ s.a[p]=v; gen(p+1,left-v,s);} }
int main(int c,char**v){ d=atoi(v[1]); m=atoi(v[2]); S s; s.a.fill(0); gen(0,m,s); int n=V.size(); id.reserve(2*n); vector<signed char> L(n); vector<int> D; for(int i=0;i<n;i++){ id[key(V[i])]=i; L[i]=lev(V[i]); if(L[i]==0) D.push_back(i); }
 auto mv=[&](int x,vector<int>&o){ o.clear(); if(L[x]>3) return; S t=V[x]; int i=topi(t); for(int k=0;k<d;k++) if(k!=i&&t.a[k]>0){ S u=t; u.a[i]++; u.a[k]--; o.push_back(id.at(key(u))); } };
 vector<int> nx(n,-1),pv(n,-1); vector<int> st0(n,0),st1(n,0); vector<int> p0(n),p1(n); int T=0; long bad=0; vector<int> o;
 for(int s0:D){ T++; deque<pair<int,int>> q; q.push_back({s0,1}); st1[s0]=T; p1[s0]=-1; int end=-1;
  while(!q.empty()&&end<0){ auto [x,b]=q.front(); q.pop_front(); if(b){ mv(x,o); for(int y:o) if(nx[x]!=y&&st0[y]!=T){ st0[y]=T; p0[y]=2*x+1; q.push_back({y,0}); } if(pv[x]>=0&&st0[x]!=T){ st0[x]=T; p0[x]=2*x+1; q.push_back({x,0}); } }
   else { if(pv[x]<0){ if(L[x]>=4){ end=x; break;} if(st1[x]!=T){ st1[x]=T; p1[x]=2*x; q.push_back({x,1}); } } else { int p=pv[x]; if(st1[p]!=T){ st1[p]=T; p1[p]=2*x; q.push_back({p,1}); } } } }
  if(end<0){ bad++; continue; }
  vector<pair<int,int>> path; int cur=2*end; while(cur>=0){ path.push_back({cur/2,cur%2}); cur= (cur%2)? p1[cur/2]:p0[cur/2]; } reverse(path.begin(),path.end());
  vector<pair<int,int>> A,R; for(size_t i=0;i+1<path.size();i++){ auto a=path[i],b=path[i+1]; if(a.second==1&&b.second==0&&a.first!=b.first) A.push_back({a.first,b.first}); if(a.second==0&&b.second==1&&a.first!=b.first) R.push_back({b.first,a.first}); }
  for(auto&e:R){ nx[e.first]=-1; pv[e.second]=-1; } for(auto&e:A){ nx[e.first]=e.second; pv[e.second]=e.first; } }
 printf("orthant x>=0: d=%d m=%d sites with lev<=5: %d deficient %zu without chain %ld\n",d,m,n,D.size(),bad); }
