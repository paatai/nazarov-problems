// Curated by Paata Ivanisvili
// paper audit 2, N121: search for counterexamples to the seven inequalities among hulls of 5 to 16 points; argument: seed. (These two lines were added at the merge.)
#include <bits/stdc++.h>
using namespace std; typedef double R; struct P{R x,y;};
static mt19937_64 rg; static R U(){return uniform_real_distribution<R>(0,1)(rg);} static R N(){return normal_distribution<R>()(rg);}
static vector<P> hull(vector<P> v){sort(v.begin(),v.end(),[](P a,P b){return a.x<b.x||(a.x==b.x&&a.y<b.y);});int n=v.size(),k=0;vector<P>h(2*n);auto cr=[](P o,P a,P b){return (a.x-o.x)*(b.y-o.y)-(a.y-o.y)*(b.x-o.x);};
 for(int i=0;i<n;i++){while(k>=2&&cr(h[k-2],h[k-1],v[i])<=0)k--;h[k++]=v[i];}for(int i=n-2,t=k+1;i>=0;i--){while(k>=t&&cr(h[k-2],h[k-1],v[i])<=0)k--;h[k++]=v[i];}h.resize(k-1);return h;}
struct Dat{P g,b,s,o;R r,d,w;};
static bool dat(const vector<P>&v,Dat&D){auto h=hull(v);int n=h.size();if(n<3)return false;R L=0,A=0;P b{0,0},g{0,0},s{0,0};vector<R>an(n);
 for(int i=0;i<n;i++){P a=h[i],c=h[(i+1)%n];R l=hypot(c.x-a.x,c.y-a.y),q=a.x*c.y-a.y*c.x;L+=l;b.x+=l*(a.x+c.x)/2;b.y+=l*(a.y+c.y)/2;A+=q/2;g.x+=(a.x+c.x)*q/6;g.y+=(a.y+c.y)*q/6;an[i]=atan2(c.y-a.y,c.x-a.x);}
 if(A<1e-9*L*L)return false;for(int i=0;i<n;i++){R e=an[i]-an[(i+n-1)%n];while(e<0)e+=2*M_PI;s.x+=h[i].x*e;s.y+=h[i].y*e;}
 D.b={b.x/L,b.y/L};D.g={g.x/A,g.y/A};D.s={s.x/2/M_PI,s.y/2/M_PI};D.w=L/M_PI;D.d=0;for(auto&a:h)for(auto&c:h)D.d=max(D.d,hypot(a.x-c.x,a.y-c.y));
 // minimal circle, incremental
 P c=h[0];R r=0;auto out=[&](P p){return hypot(p.x-c.x,p.y-c.y)>r*(1+1e-13)+1e-15;};
 for(int i=1;i<n;i++)if(out(h[i])){c=h[i];r=0;for(int j=0;j<i;j++)if(out(h[j])){c={(h[i].x+h[j].x)/2,(h[i].y+h[j].y)/2};r=hypot(h[i].x-h[j].x,h[i].y-h[j].y)/2;for(int k=0;k<j;k++)if(out(h[k])){R ax=h[j].x-h[i].x,ay=h[j].y-h[i].y,bx=h[k].x-h[i].x,by=h[k].y-h[i].y,d=2*(ax*by-ay*bx);if(fabs(d)<1e-18)continue;R aa=ax*ax+ay*ay,bb=bx*bx+by*by;P q{(by*aa-ay*bb)/d,(ax*bb-bx*aa)/d};c={h[i].x+q.x,h[i].y+q.y};r=hypot(q.x,q.y);}}}
 D.o=c;D.r=r;return true;}
static R ds(P a,P b){return hypot(a.x-b.x,a.y-b.y);}
static R val(int f,const vector<P>&v){Dat D;if(!dat(v,D))return 0;switch(f){case 0:return ds(D.g,D.o)/D.w;case 1:return ds(D.b,D.o)/D.w;case 2:return ds(D.b,D.o)/D.r;case 3:return ds(D.b,D.o)/D.d;case 4:return ds(D.s,D.b)/D.w;case 5:return ds(D.s,D.b)/D.d;default:return ds(D.s,D.b)/D.r;}}
int main(int c,char**a){rg.seed(atoi(a[1]));const char*nm[7]={"g-o/w","b-o/w","b-o/R","b-o/D","s-b/w","s-b/D","s-b/R"};R C[7]={.26349020013,.23788257400,.38900467694,.19450233847,.05790233890,.0405778812,.0811557624};
 for(int f=0;f<7;f++){R best=0;int bn=0;for(int rep=0;rep<8;rep++){int n=rep<4?5+rep:10+2*(rep-4);vector<P>v(n);R q=.1+.9*U();for(auto&p:v)p={N(),q*N()};R fv=val(f,v),st=.3;
  for(long it=0;it<60000;it++){auto w=v;if(U()<.8){int i=rg()%n;w[i].x+=st*N();w[i].y+=st*N();}else for(auto&p:w){p.x+=st*.3*N();p.y+=st*.3*N();}R fw=val(f,w);if(fw>fv){fv=fw;v=w;st*=1.3;}else st*=.99;if(st<1e-8)st=pow(10,-1-4*U());}
  if(fv>best){best=fv;bn=n;}}printf("%s best %.7f (n=%d) constant %.7f %s\n",nm[f],best,bn,C[f],best<=C[f]+1e-10?"ok":"ABOVE");fflush(stdout);}}
