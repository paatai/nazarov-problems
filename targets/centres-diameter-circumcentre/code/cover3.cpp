// Curated by Paata Ivanisvili
// Covering of the shapes of contact triangles (d=4).  Shape: A in [pi/3,pi/2], eta in [0,3A-pi], p1=u(eta), p2=u(pi-A), p3=u(-(pi-A)), u(t)=(cos t,sin t).
// Cell: A in pi*[a0,a1], eta in pi*[e0,e1] (rational numbers over 3*2^k).  Inner triangle Q in conv(P) for all P of the cell; V_3(Q;nu) bounded at nodes; cones of nodes: |w|<T, T=c4*sin(pi a0).
#include "sos.hpp"
#include <string>
#include <functional>
#include <chrono>
typedef std::array<double,4> V4; typedef std::array<double,2> V2;
const double PI=M_PI,C4=0.68964; double AL0=.1; FILE*fo; bool store=false; long nsdp=0,ncell=0,nnode=0; double tsdp=0;
struct Lin{double a,b,c;};  // a x+b y<=c
static bool lp(const vector<Lin>&L,V2 d,V2&q){ double best=-1e9;bool ok=false; int n=L.size(); auto feas=[&](double x,double y){for(auto&l:L)if(l.a*x+l.b*y>l.c+1e-12)return false;return true;};
  // vertices of the polygon: walk by brute force over pairs, constraints sorted by relevance
  for(int i=0;i<n;i++)for(int j=0;j<i;j++){double D=L[i].a*L[j].b-L[i].b*L[j].a;if(std::abs(D)<1e-9)continue;double x=(L[i].c*L[j].b-L[i].b*L[j].c)/D,y=(L[i].a*L[j].c-L[i].c*L[j].a)/D;double v=x*d[0]+y*d[1];if(v>best&&x*x+y*y<=1.0001&&feas(x,y)){best=v;q={x,y};ok=true;}}
  return ok; }
struct Cell{long a0,a1,e0,e1;int k;}; // units pi/(3*2^k)... all over DEN=6*2^12
const double DEN=6*4096.0;
static bool inner(double a0,double a1,double e0,double e1,V2 Q[3]){ int g=5; vector<Lin> L; double dl=std::max(a1-a0,e1-e0),sl=1e-7+dl*dl/(8.0*(g-1)*(g-1))*1.5;
  for(int i=0;i<g;i++)for(int j=0;j<g;j++){ if(i%(g-1)&&j%(g-1))continue; double A=a0+(a1-a0)*i/(g-1),e=e0+(e1-e0)*j/(g-1); double A3=(PI-A-e)/2,A2=(PI-A+e)/2,m2=(PI-A+e)/2,m3=(e-PI+A)/2; L.push_back({-1,0,std::cos(A)-sl}); L.push_back({std::cos(m2),std::sin(m2),std::cos(A3)-sl}); L.push_back({std::cos(m3),std::sin(m3),std::cos(A2)-sl}); }
  double ac=(a0+a1)/2,ec=(e0+e1)/2; return lp(L,{std::cos(ec),std::sin(ec)},Q[0])&&lp(L,{-std::cos(ac),std::sin(ac)},Q[1])&&lp(L,{-std::cos(ac),-std::sin(ac)},Q[2]); }
typedef std::array<double,3> D3; 
struct NodeRes{double M;int n;};
struct Skip{double nx,ny,t3,tb;};   // cone {0<=nu_tau<=sqrt3 a, |b|<=a/10}, a=<nu_E,n>, b=<nu_E,n^perp>
struct Dirs{ vector<Skip> sk; vector<V4> R; int n; double T; std::map<D3,double> val; bool bad=false; int maxn; double worst=0; vector<std::array<D3,3>> leaves;
  double node(const D3&d){ auto it=val.find(d); if(it!=val.end())return it->second; double l=std::sqrt(d[0]*d[0]+d[1]*d[1]+d[2]*d[2]); Prob P;P.build(3,n,n,true,R,{d[0]/l,d[1]/l,d[2]/l,0}); auto t0=std::chrono::steady_clock::now(); Sol s=solve(P,n>3?2e-5:1e-5); tsdp+=std::chrono::duration<double>(std::chrono::steady_clock::now()-t0).count(); nsdp++; double M=s.pobj+std::abs(s.pobj-s.dobj)+200*s.perr; if(!s.ok&&!(s.perr<1e-5&&std::abs(s.pobj-s.dobj)<1e-3))M=9; M*=l; val[d]=M; bool in=false; for(auto&k:sk){double x=d[0]*k.nx+d[1]*k.ny,y=-d[0]*k.ny+d[1]*k.nx; if(d[2]<=k.t3*x+1e-12&&std::abs(y)<=k.tb*x+1e-12)in=true;} if(!in){worst=std::max(worst,M/l/T); if(M/l>T*.9998)bad=true;} return M; }
  bool skipped(const D3&a,const D3&b,const D3&c){ for(auto&k:sk){bool ok=true;for(auto d:{a,b,c}){double x=d[0]*k.nx+d[1]*k.ny,y=-d[0]*k.ny+d[1]*k.nx;if(!(d[2]<=k.t3*x&&std::abs(y)<=k.tb*x))ok=false;}if(ok)return true;}return false; }
  bool rec(D3 a,D3 b,D3 c,int dep){ if(skipped(a,b,c)){leaves.push_back({a,b,c});return true;} if(dep<4)for(auto&k:sk){ /* refine near the cone before any certificate is computed */ int in=0;for(auto d:{a,b,c}){double x=d[0]*k.nx+d[1]*k.ny,y=-d[0]*k.ny+d[1]*k.nx;if(d[2]<=k.t3*x+1e-12&&std::abs(y)<=k.tb*x+1e-12)in++;} if(in>0&&in<3){ return split(a,b,c,dep);} }
    double Ma=node(a);if(bad)return false;double Mb=node(b);if(bad)return false;double Mc=node(c);if(bad)return false; Eigen::Matrix3d N;N<<a[0],a[1],a[2],b[0],b[1],b[2],c[0],c[1],c[2]; Eigen::Vector3d w=N.partialPivLu().solve(Eigen::Vector3d(Ma,Mb,Mc)); if(w.norm()<T*(1-1e-7)){leaves.push_back({a,b,c});return true;} if(dep>18){bad=true;return false;} if((int)val.size()>maxn){bad=true;return false;}
    return split(a,b,c,dep); }
  bool split(D3 a,D3 b,D3 c,int dep){ auto ang=[](const D3&p,const D3&q){double pq=p[0]*q[0]+p[1]*q[1]+p[2]*q[2],pp=p[0]*p[0]+p[1]*p[1]+p[2]*p[2],qq=q[0]*q[0]+q[1]*q[1]+q[2]*q[2];return pq/std::sqrt(pp*qq);}; double x=ang(a,b),y=ang(b,c),z=ang(a,c); if(y<=x&&y<=z){std::swap(a,c);} else if(z<=x&&z<=y){std::swap(b,c);} D3 m={(a[0]+b[0])/2,(a[1]+b[1])/2,(a[2]+b[2])/2}; return rec(a,m,c,dep+1)&&rec(m,b,c,dep+1); } };
static void cell(long a0,long a1,long e0,long e1){ // units PI/DEN
  double A0=PI*a0/DEN,A1=PI*a1/DEN,E0=PI*e0/DEN,E1=PI*e1/DEN; if(E0>3*A1-PI+1e-12)return; if(A0+E0>PI-2*AL0)return; double dl=std::max(A1-A0,E1-E0); V2 Q[3]; bool ok=A1+E1<PI-.2*AL0&&inner(A0,A1,E0,E1,Q); 
  double lossA=0,lossE=0; {V2 q[3];double am=(A0+A1)/2,em=(E0+E1)/2; if(inner(A0,A1,em,em,q)){for(int k=0;k<3;k++)lossA+=.07*(1-std::hypot(q[k][0],q[k][1]));}else lossA=1; lossA+=1-std::sin(A0)/std::sin(am); if(inner(am,am,E0,E1,q)){for(int k=0;k<3;k++)lossE+=.07*(1-std::hypot(q[k][0],q[k][1]));}else lossE=1;}
  if(ok) for(int n=2;n<=4;n++){ double reg=std::hypot((A0+A1)/2-PI/3,(E0+E1)/2); if(n==4&&dl>.02+.15*reg)break; if(n==4&&reg>.25)break; Dirs D; D.R={{Q[0][0],Q[0][1],0,0},{Q[1][0],Q[1][1],0,0},{Q[2][0],Q[2][1],0,0}}; D.n=n; D.T=C4*std::sin(A0); D.maxn=n==2?150:n==3?300:400; double xi1=PI/2-A0; if(xi1<=.02)D.sk.push_back({1,0,1.7320508,.1}); double xi2=(A1-E0)/2; /* pi/2-A2=(A-eta)/2 */ if(xi2<=.02&&(a1-a0)+(e1-e0)<=250){double m3=((E0+E1)/2-PI+(A0+A1)/2)/2;D.sk.push_back({-std::cos(m3),-std::sin(m3),1.7,.09});} if(n>=2){ bool h=false; vector<D3> H={{0,0,1},{-1,0,0},{.5,.05,.88},{.5,-.05,.88},{0,1,0},{-.3,0,1}}; if(D.sk.empty())H.push_back({1,0,0}); else {H.push_back({1,.12,0});H.push_back({1,-.12,0});} for(auto&d:H){double m=D.node(d);if(D.bad){h=true;break;}} D.val.clear(); if(h){ if(n==2&&D.worst>1.03)n=4; continue;} }
      D3 t={0,0,1},x={1,0,0},y={0,1,0},mx={-1,0,0},my={0,-1,0}; bool r=D.rec(x,y,t,0)&&D.rec(y,mx,t,0)&&D.rec(mx,my,t,0)&&D.rec(my,x,t,0);
      if(r&&!D.bad){ ncell++; nnode+=D.val.size(); fprintf(fo,"cell %ld %ld %ld %ld deg %d nodes %d leaves %d worst %.5f Q %.17g %.17g %.17g %.17g %.17g %.17g\n",a0,a1,e0,e1,2*n,(int)D.val.size(),(int)D.leaves.size(),D.worst,Q[0][0],Q[0][1],Q[1][0],Q[1][1],Q[2][0],Q[2][1]); fflush(fo); return; } }
  if(a1-a0<2&&e1-e0<2){fprintf(fo,"FAIL %ld %ld %ld %ld\n",a0,a1,e0,e1);fflush(fo);return;} long am=(a0+a1)/2,em=(e0+e1)/2; bool sa=lossA>=lossE; if(!ok)sa=(a1-a0)>=(e1-e0); if(sa&&a1-a0<2)sa=false; if(!sa&&e1-e0<2)sa=true;
  if(sa){cell(a0,am,e0,e1);cell(am,a1,e0,e1);} else {cell(a0,a1,e0,em);cell(a0,a1,em,e1);} }
int main(int c,char**v){ AL0=atof(v[1]); long a0=atol(v[2]),a1=atol(v[3]),e0=atol(v[4]),e1=atol(v[5]); fo=stdout; auto t0=std::chrono::steady_clock::now(); cell(a0,a1,e0,e1); fprintf(fo,"# done cells %ld nodes %ld sdps %ld time %.0fs (sdp %.0fs)\n",ncell,nnode,nsdp,std::chrono::duration<double>(std::chrono::steady_clock::now()-t0).count(),tsdp); }
