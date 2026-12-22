// Curated by Paata Ivanisvili
// Numerical attack on the plane case of constructor_A_part4.md (N121): Theorems 7, 8 and 9 for d=2.  Local search over convex polygons in the unit disc whose contact points have 0 in their convex hull (so o=0, R=1).
// Maximized: <c(dK),u>/w, <g,u>/w, <s,u>/w, <i,u>/w (u=(0,1), w the width in the direction u), |s|, |s|/diam.  Claimed suprema: 1/2, 1/2, 1/2, 1/2 (attained), 1/pi, 1/(2 pi).
#include <cstdio>
#include <cmath>
#include <vector>
#include <algorithm>
#include <random>
using namespace std; typedef double D; const D PI=acos(-1.0); mt19937_64 R(5); D U(D a,D b){return uniform_real_distribution<D>(a,b)(R);} D Nn(){return normal_distribution<D>(0,1)(R);}
struct P{D x,y;}; typedef vector<P> V;
V hull(V a){sort(a.begin(),a.end(),[](P p,P q){return p.x<q.x||(p.x==q.x&&p.y<q.y);}); int n=a.size(),k=0; V h(2*n); auto cr=[](P o,P a,P b){return (a.x-o.x)*(b.y-o.y)-(a.y-o.y)*(b.x-o.x);}; for(int i=0;i<n;i++){while(k>=2&&cr(h[k-2],h[k-1],a[i])<=1e-15)k--; h[k++]=a[i];} for(int i=n-2,t=k+1;i>=0;i--){while(k>=t&&cr(h[k-2],h[k-1],a[i])<=1e-15)k--; h[k++]=a[i];} h.resize(max(k-1,0)); return h;}
D inrad(const V&h,D&iy){ // largest disc: LP by nested ternary search in y and exact interval in x is replaced by iterating the max-min of distances (concave)
  int n=h.size(); vector<D> nx(n),ny(n),c(n); for(int i=0;i<n;i++){P a=h[i],b=h[(i+1)%n]; D l=hypot(b.x-a.x,b.y-a.y); nx[i]=(b.y-a.y)/l; ny[i]=-(b.x-a.x)/l; c[i]=nx[i]*a.x+ny[i]*a.y;}
  D best=-1; // candidates: centres determined by three edges (n small)
  for(int i=0;i<n;i++)for(int j=i+1;j<n;j++)for(int k=j+1;k<n;k++){ // nx x+ny y+r=c
    D a1=nx[i]-nx[k],b1=ny[i]-ny[k],e1=c[i]-c[k],a2=nx[j]-nx[k],b2=ny[j]-ny[k],e2=c[j]-c[k],det=a1*b2-a2*b1; if(fabs(det)<1e-12) continue; D x=(e1*b2-e2*b1)/det,y=(a1*e2-a2*e1)/det,r=c[k]-nx[k]*x-ny[k]*y; if(r<=0) continue; bool ok=true; for(int m=0;m<n&&ok;m++) if(nx[m]*x+ny[m]*y+r>c[m]+1e-15) ok=false; if(ok&&r>best){best=r;iy=y;}}
  return best;}
D val(int f,const V&pts){V h=hull(pts); int n=h.size(); if(n<3) return -9; D A=0,gy=0,L=0,cy=0,sx=0,sy=0,mx=-9,mn=9,dia=0; for(int i=0;i<n;i++){P a=h[i],b=h[(i+1)%n],p=h[(i+n-1)%n]; D cr=a.x*b.y-a.y*b.x; A+=cr/2; gy+=cr*(a.y+b.y)/6; D l=hypot(b.x-a.x,b.y-a.y); L+=l; cy+=l*(a.y+b.y)/2; D t=atan2(b.y-a.y,b.x-a.x)-atan2(a.y-p.y,a.x-p.x); while(t<0)t+=2*PI; while(t>=2*PI)t-=2*PI; sx+=a.x*t/(2*PI); sy+=a.y*t/(2*PI); mx=max(mx,a.y); mn=min(mn,a.y); for(auto&q:h) dia=max(dia,hypot(a.x-q.x,a.y-q.y));}
  if(A<1e-7) return -9; D w=mx-mn; switch(f){case 0:return cy/L/w; case 1:return gy/A/w; case 2:return sy/w; case 3:{D iy=0; D r=inrad(h,iy); return r>0?iy/w:-9;} case 4:return hypot(sx,sy); default:return hypot(sx,sy)/dia;}}
int main(){const char*nm[6]={"<c(dK),u>/w","<g,u>/w","<s,u>/w","<i,u>/w","|s|/R","|s|/diam"}; D cl[6]={.5,.5,.5,.5,1/PI,.5/PI};
 for(int f=0;f<6;f++){D top=-9; V arg; for(int st=0;st<60;st++){int nc=2+(int)U(0,2),m=1+(int)U(0,f>=4?14:6); vector<D> an(nc); V q(m); D sc=pow(10,-U(0,f<4?3:0.5)); 
   auto build=[&](const vector<D>&an,const V&q,V&p){p.clear(); if(nc==2){p.push_back({cos(an[0]),sin(an[0])}); p.push_back({-cos(an[0]),-sin(an[0])});} else {D a=an[0],b=an[1]; D c=a+PI+(b-a)*(0.5+0.5*tanh(an[2])); for(D t:{a,b,c}) p.push_back({cos(t),sin(t)});} for(auto&z:q){D r=hypot(z.x,z.y); p.push_back(r>1?P{z.x/r,z.y/r}:z);} };
   an[0]=U(-1,1)*sc; if(nc==3){an[1]=PI+U(-1,1)*sc; an[2]=Nn();} for(auto&z:q){z.x=U(-1,1); z.y=U(-.5,1)*sc*2;} V p; D cur=-9; D sg=.3; for(int it=0;it<20000;it++){auto a2=an; auto q2=q; D s=sg*(R()%3?1:.1); if(R()%2) a2[R()%nc]+=s*Nn()*sc; for(auto&z:q2) if(R()%2){z.x+=s*Nn(); z.y+=s*Nn()*sc;} if(nc==3){D g=remainder(a2[1]-a2[0],2*PI); if(g<=0) g+=2*PI; if(g>PI) continue; a2[1]=a2[0]+g;} build(a2,q2,p); D v=val(f,p); if(v>cur){cur=v;an=a2;q=q2;sg=min(sg*1.3,.5);} else sg=max(sg*.997,1e-5);} if(cur>top){top=cur; build(an,q,p); arg=hull(p);}}
   printf("%-12s largest value found %.12f, claimed supremum %.9f%s   (polygon with %zu vertices)\n",nm[f],top,cl[f],top>cl[f]+1e-11?"  VIOLATION":"",arg.size()); fflush(stdout);} }
