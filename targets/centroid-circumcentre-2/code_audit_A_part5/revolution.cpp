// Curated by Paata Ivanisvili
// Numerical attack on Theorem 11 of constructor_A_part5.md (N121): bodies of revolution K={(x,z): |z|<=r(x)} in R^d, r concave and piecewise linear, axis v=e_1, K in the unit ball, contact points with 0 in their convex hull.
// ratio = |g-o| 2 gamma_d (d+1)/((d-1) w(K)) = 2G/V(K); Theorem 11: ratio < 1 for d>=20; the needles give the limit 1.  Second value: the largest ratio among bodies with G>1.
#include <cstdio>
#include <cmath>
#include <vector>
#include <algorithm>
#include <random>
using namespace std; typedef double D; const D PI=acos(-1.0); mt19937_64 R(7); D U(D a,D b){return uniform_real_distribution<D>(a,b)(R);} D Nn(){return normal_distribution<D>(0,1)(R);}
struct P{D x,r;};
D gx[64],gw[64]; void gauss(int n){for(int i=0;i<n;i++){D x=cos(PI*(i+.75)/(n+.5)),pp=1; for(int k=0;k<100;k++){D p1=1,p2=0; for(int j=0;j<n;j++){D p3=p2;p2=p1;p1=((2*j+1)*x*p2-j*p3)/(j+1);} pp=n*(x*p1-p2)/(x*x-1); D dx=p1/pp; x-=dx; if(fabs(dx)<1e-15)break;} gx[i]=(x+1)/2; gw[i]=1/((1-x*x)*pp*pp);}}
bool eval(int d,vector<P> p,D&G,D&V){ // upper hull of the points (x,r), r>=0
  sort(p.begin(),p.end(),[](P a,P b){return a.x<b.x||(a.x==b.x&&a.r<b.r);}); vector<P> h; for(auto&q:p){while(h.size()>=2){P a=h[h.size()-2],b=h.back(); if((b.x-a.x)*(q.r-a.r)-(b.r-a.r)*(q.x-a.x)>=0) h.pop_back(); else break;} h.push_back(q);} 
  D rm=0; for(auto&q:h) rm=max(rm,q.r); if(rm<=0) return false; /* r is divided by its maximum: no underflow of r^{d-1} */ D m0=0,m1=0; for(size_t i=0;i+1<h.size();i++){D L=h[i+1].x-h[i].x; if(L<=0) continue; for(int k=0;k<40;k++){D x=h[i].x+L*gx[k],r=(h[i].r+(h[i+1].r-h[i].r)*gx[k])/rm; D w=gw[k]*L*pow(r,d-1); m0+=w; m1+=w*x;}} if(!(m0>0)) return false; G=m1/m0*(d+1)/(d-1);
  // V = (2/gamma) int h dsigma: angle a from the axis, density sin^{d-2}a; gamma = int |cos a| sin^{d-2} / int sin^{d-2}
  D num=0,ga=0; int S=24; for(int s=0;s<S;s++)for(int k=0;k<40;k++){D a=PI*(s+gx[k])/S,w=gw[k]*pow(sin(a),d-2),c=cos(a),t=sin(a),hh=-9; for(auto&q:h) hh=max(hh,q.x*c+q.r*t); num+=w*hh; ga+=w*fabs(c);} V=2*num/ga; return true;}
int main(){gauss(40); for(int d:{2,3,4,5,8,12,16,20,25,30,45,60}){D top=-9,top1=-9; for(int st=0;st<40;st++){int n=1+(int)U(0,5),type=st%2; vector<D> q(2*n+2); D sc=pow(10,-U(0,1.5)); q[0]=U(0,1.5); q[1]=U(0,1.5); for(int i=0;i<n;i++){q[2+2*i]=U(-1,1); q[3+2*i]=U(0,1)*sc;} D cur=-9,sg=.3; auto f=[&](const vector<D>&q,D&G){vector<P> p; if(type==0){p.push_back({-1,0});p.push_back({1,0});} else {D a=min(fabs(q[0]),PI/2),b=min(fabs(q[1]),PI/2); p.push_back({-sin(a),cos(a)}); p.push_back({sin(b),cos(b)});} for(int i=0;i<n;i++){D x=q[2+2*i],r=fabs(q[3+2*i]),m=hypot(x,r); if(m>1){x/=m;r/=m;} p.push_back({x,r});} D V; if(!eval(d,p,G,V)) return -9.; return 2*G/V;};
     for(int it=0;it<2500;it++){auto q2=q; D s=sg*(R()%2?1:.1); for(size_t i=0;i<q2.size();i++) if(R()%2) q2[i]+=s*Nn()*((i>=2&&i%2)?sc:1); D G; D v=f(q2,G); if(v>-5&&G>1) top1=max(top1,v); if(v>cur){cur=v;q=q2;sg=min(sg*1.3,.5);} else sg=max(sg*.99,1e-5);} top=max(top,cur);} printf("d=%2d: largest ratio %.6f; largest ratio with G>1: %.5f%s\n",d,top,top1,top>1+1e-9&&d>=20?"  VIOLATION":""); fflush(stdout);} }
