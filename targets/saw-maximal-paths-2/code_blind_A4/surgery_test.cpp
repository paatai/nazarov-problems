// Curated by Paata Ivanisvili
// Exhaustive test of Statement K1 on small boxes (evidence only).
// Random open/closed sites in a W x H box, random link set L (1-3 pairs, x=x' allowed). All open fillings of L are enumerated. If the longest one r is
// unique, all places (tau,i,j,U) with connected U, #U <= S, are searched by brute force from the definition (a),(b). Then one place, or two places whose
// sets (U, neighbours of U, segment) are disjoint, are chosen at random, the surgery is done, all open fillings are enumerated again, and the set of the
// longest ones is compared with the prediction (all combinations of the longest paths of (b)).
// usage: surgery_test W H S density seconds seed
#include <cstdio>
#include <cstdlib>
#include <vector>
#include <set>
#include <algorithm>
#include <random>
#include <ctime>
#include <cstdint>
using namespace std; typedef uint64_t u64; typedef vector<vector<int>> Fill;
int W,H,n; u64 nb[64]; mt19937_64 g;
struct Enum{ u64 open; vector<pair<int,int>> L; u64 ends; int best; vector<Fill> all; long cnt; bool over; Fill cur;
  void rec(size_t k,u64 used,int size){ if(over) return; if(k==L.size()){ if(++cnt>400000){over=true;return;} if(size>best){best=size;all.clear();} if(size==best) all.push_back(cur); return; }
    cur.push_back({L[k].first}); walk(k,used|1ull<<L[k].first,size+1); cur.pop_back(); }
  void walk(size_t k,u64 used,int size){ if(over) return; int x=cur.back().back(); if(x==L[k].second){ auto keep=cur; rec(k+1,used,size); cur=keep; return; }
    u64 c=nb[x]&open&~used&~(ends&~(1ull<<L[k].second)); while(c){ int y=__builtin_ctzll(c); c&=c-1; cur.back().push_back(y); walk(k,used|1ull<<y,size+1); cur.back().pop_back(); } }
  void run(u64 o,const vector<pair<int,int>>&l){ open=o;L=l;ends=0;for(auto&p:L)ends|=1ull<<p.first|1ull<<p.second; best=-1;all.clear();cnt=0;over=false;cur.clear();rec(0,0,0);} };
struct Place{ int path,i,j; u64 U,sets; vector<vector<int>> longest; };
void lp(int x,int t,u64 U,vector<int>&c,int&best,vector<vector<int>>&out){ if(nb[x]>>t&1&&c.size()>0){ if((int)c.size()>best){best=c.size();out.clear();} if((int)c.size()==best) out.push_back(c); } u64 m=nb[x]&U; while(m){ int y=__builtin_ctzll(m); m&=m-1; c.push_back(y); lp(y,t,U&~(1ull<<y),c,best,out); c.pop_back(); } }
u64 N(u64 U){ u64 r=0; u64 m=U; while(m){int y=__builtin_ctzll(m);m&=m-1;r|=nb[y];} return r&~U; }
int main(int c,char**v){ W=atoi(v[1]);H=atoi(v[2]);int S=atoi(v[3]);double dens=atof(v[4]);double sec=atof(v[5]);g.seed(atoi(v[6])); n=W*H; auto U01=[&]{return uniform_real_distribution<double>(0,1)(g);};
  for(int x=0;x<n;x++){ nb[x]=0;int a=x%W,b=x/W; if(a)nb[x]|=1ull<<(x-1); if(a<W-1)nb[x]|=1ull<<(x+1); if(b)nb[x]|=1ull<<(x-W); if(b<H-1)nb[x]|=1ull<<(x+W);}
  long conf=0,uniq=0,withp=0,t1=0,t2=0,places=0,control=0,controlbad=0; clock_t t0=clock(); Enum E;
  while((clock()-t0)/(double)CLOCKS_PER_SEC<sec){ u64 o=0; for(int x=0;x<n;x++) if(U01()<dens) o|=1ull<<x; int k=1+g()%3; vector<int> os; for(int x=0;x<n;x++) if(o>>x&1) os.push_back(x); if(os.size()<8) continue; shuffle(os.begin(),os.end(),g); vector<pair<int,int>> L; size_t q=0; for(int i=0;i<k&&q+1<os.size();i++){ if(g()%6==0&&i) L.push_back({os[q],os[q]}),q++; else L.push_back({os[q],os[q+1]}),q+=2; }
    conf++; E.run(o,L); if(E.over||E.all.size()!=1) continue; uniq++; Fill r=E.all[0]; int rs=E.best; u64 V=0; for(auto&p:r) for(int x:p) V|=1ull<<x; if(rs<4) continue;
    // connected sets U of sites outside V with at most S sites
    u64 F=((n==64)?~0ull:((1ull<<n)-1))&~V; set<u64> cur,done; for(int x=0;x<n;x++) if(F>>x&1) cur.insert(1ull<<x); vector<u64> Us; for(int s=1;s<=S&&Us.size()<30000;s++){ set<u64> nx; for(u64 U:cur){ Us.push_back(U); u64 m=N(U)&F; while(m){int y=__builtin_ctzll(m);m&=m-1;nx.insert(U|1ull<<y);} } cur.swap(nx); }
    vector<Place> P; for(u64 U:Us){ u64 con=N(U)&V; if(__builtin_popcountll(con)<2) continue; for(size_t a=0;a<r.size();a++){ auto&t=r[a]; int lo=-1,hi=-1; u64 on=0; for(size_t i=0;i<t.size();i++){ on|=1ull<<t[i]; if(con>>t[i]&1){ if(lo<0)lo=i; hi=i; } } if(lo<0||lo==hi||(con&~on)) continue;
        Place p; p.path=a;p.i=lo;p.j=hi;p.U=U; int best=0; vector<int> cc; lp(t[lo],t[hi],U,cc,best,p.longest); if(best<hi-lo||p.longest.size()<2) continue; u64 seg=0; for(int i=lo;i<=hi;i++) seg|=1ull<<t[i]; p.sets=U|N(U)|seg; P.push_back(p); } }
    if(P.empty()) continue; withp++; places+=P.size();
    auto test=[&](vector<Place> Q){ u64 o2=o,UU=0; for(auto&p:Q) UU|=p.U; u64 cl=0; for(auto&p:Q){ auto&t=r[p.path]; for(int i=p.i+1;i<p.j;i++) cl|=1ull<<t[i]; cl|=N(p.U)&~(1ull<<t[p.i]|1ull<<t[p.j]); } o2=(o2|UU)&~cl;
      E.run(o2,L); if(E.over) return -1; set<Fill> got(E.all.begin(),E.all.end()),want; vector<Fill> w={r}; // replace from the last place on each path to the first one
      sort(Q.begin(),Q.end(),[](const Place&a,const Place&b){return a.i>b.i;}); for(auto&p:Q){ vector<Fill> w2; for(auto&f:w) for(auto&l:p.longest){ Fill f2=f; auto&t=f2[p.path]; vector<int> nt(t.begin(),t.begin()+p.i+1); nt.insert(nt.end(),l.begin(),l.end()); nt.insert(nt.end(),t.begin()+p.j,t.end()); t=nt; w2.push_back(f2);} w=w2; } for(auto&f:w) want.insert(f); return (int)(got==want); };
    for(int rep=0;rep<3;rep++){ Place p=P[g()%P.size()]; int z=test({p}); if(z<0) continue; if(!z){ printf("COUNTEREXAMPLE with one place\n"); return 1; } t1++; Place p2=P[g()%P.size()]; for(int tr=0;tr<200&&(p.sets&p2.sets);tr++) p2=P[g()%P.size()]; if(!(p.sets&p2.sets)){ z=test({p,p2}); if(z==0){ printf("COUNTEREXAMPLE with two places\n"); return 1; } if(z>0) t2++; } }
    // control: the same test when r is not required to be ... : the condition "at least j-i sites" is weakened to j-i-1 (equal length); then K1 must fail sometimes
    for(int rep=0;rep<40;rep++){ u64 U=Us[g()%Us.size()]; u64 con=N(U)&V; for(size_t a=0;a<r.size();a++){ auto&t=r[a]; int lo=-1,hi=-1;u64 on=0; for(size_t i=0;i<t.size();i++){ on|=1ull<<t[i]; if(con>>t[i]&1){if(lo<0)lo=i;hi=i;} } if(lo<0||lo==hi||(con&~on)) continue; Place p;p.path=a;p.i=lo;p.j=hi;p.U=U;int best=0;vector<int>cc;lp(t[lo],t[hi],U,cc,best,p.longest); if(best>=hi-lo||p.longest.empty()) continue; int z=test({p}); if(z>=0){control++; controlbad+=!z;} } } }
  printf("box %dx%d, #U<=%d, density %.2f: %ld configurations, %ld with a unique longest filling, %ld of them with places (%ld places); K1 correct in all %ld tests with one place and %ld tests with two places\n",W,H,S,dens,conf,uniq,withp,places,t1,t2);
  printf("   control, longest path in U shorter than required in (b): prediction false in %ld of %ld cases\n",controlbad,control); }
