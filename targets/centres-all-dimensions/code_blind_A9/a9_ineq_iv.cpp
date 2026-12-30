// Curated by Paata Ivanisvili
// Interval check of the inequalities (N1), (N2) for d=8,9. Usage: g++ -O2 -o a9_ineq_iv a9_ineq_iv.cpp ; ./a9_ineq_iv
// psi(t)=1+(R+ + R-)/2+O(t)-kap*E2(t)-(p/m) t h(t); on every cell p,c,v are found in floating point, then
// (i) the conditions on p,kap,eta and (ii) psi(t)+c t>=v for all t in [-m,1] and (iii) the final inequality are proved with intervals.
#include <cstdio>
#include <vector>
#include "iv.h"
using namespace std; typedef double D; static I o(1.),two(2.);
struct Par{ D rho,m,p,kap,eta,c,v; };
static D psid(D t,const Par&q){ D r=q.rho,Rp=sqrt(1+2*r*t+r*r),Rm=sqrt(max(0.,1-2*r*t+r*r)),y=r*q.eta,O; if(r==1){ D a=sqrt(max(0.,1-t)),b=sqrt(1+t),s2=sqrt(2.); O=.5*((1+t)*log((a+s2)/b)-(a>0?a*a*log((b+s2)/a):0)); } else O=.5*(log((1-t*r+Rm)/(1+t*r+Rp))+t*log((r+t+Rp)/(Rm+t-r)));
  D E2=.5*((1+r*t)/Rp+(Rm>0?(1-r*t)/Rm:0)),h=.5*(sqrt(1+2*y*t+y*y)+sqrt(max(0.,1-2*y*t+y*y)))-y; return 1+.5*(Rp+Rm)+O-q.kap*E2-q.p/q.m*t*h; }
static I x2log(I C,I x){ // enclosure of x^2 log(C/x), 0<=x, for x<=C e^{-1/2} (increasing there)
  if(x.b<0.5*C.a){ I hi=sqr(I(x.b))*logI(C/I(x.b)); I lo=x.a>0?sqr(I(x.a))*logI(I(C.a)/I(x.a)):I(0.); return I(max(0.,lo.a),hi.b); } return sqr(x)*logI(C/x); }
static I psiI(I t,const Par&q){ I r(q.rho),y=r*I(q.eta),Rp=sqrtI(o+two*r*t+r*r),O,E2,Rm; 
  if(q.rho==1){ I a=sqrtI(maxI(I(0.),o-t)),b=sqrtI(o+t),s2=sqrtI(two); Rm=s2*a; O=I(.5)*((o+t)*logI((a+s2)/b)-x2log(b+s2,a)); E2=I(.5)*(b/s2+a/s2); }
  else { Rm=sqrtI(sqr(o-r)+two*r*(o-t)); O=I(.5)*(logI((o-t*r+Rm)/(o+t*r+Rp))+t*logI((r+t+Rp)/(Rm+t-r))); E2=I(.5)*((o+r*t)/Rp+(o-r*t)/Rm); }
  I h=I(.5)*(sqrtI(o+two*y*t+y*y)+sqrtI(sqr(y-o)+two*y*(o-t)))-y; return o+I(.5)*(Rp+Rm)+O-I(q.kap)*E2-I(q.p)/I(q.m)*t*h; }
static long nev=0; static bool prove(const Par&q,D lo,D hi,int dep){ nev++; I t(lo,hi); I f=psiI(t,q)+I(q.c)*t; if(f.a>=q.v) return true; if(dep>40) return false; D m=.5*(lo+hi); return prove(q,lo,m,dep+1)&&prove(q,m,hi,dep+1); }
static void fit(Par&q){ Par b=q; b.v=-9; for(int i=0;i<=18;i++){ Par r=q; r.p=.1*i*q.m; r.kap=.5*pow(sqrt(1+r.p)-1,2)*(1+1e-12)+1e-15; if(r.p>(2-r.kap)*q.m*(1-1e-9)) continue; r.eta=1+(r.p>0?max(0.,(pow(r.p-r.kap,2)/4-r.kap)/r.p):0)+1e-12; vector<D> P,T; for(int j=0;j<=240;j++){ D t=-q.m+(1+q.m)*j/240.; T.push_back(t); P.push_back(psid(t,r)); } for(int j=0;j<=80;j++){ D t=1-0.02*pow(1e-5,j/80.); T.push_back(t); P.push_back(psid(t,r)); }
    auto val=[&](D c){ D w=9; for(size_t j=0;j<T.size();j++) w=min(w,P[j]+c*T[j]); return w; }; D l=-1,h=2; for(int k=0;k<60;k++){ D a=l+(h-l)/3,e=h-(h-l)/3; if(val(a)<val(e)) l=a; else h=e; } r.c=.5*(l+h); r.v=val(r.c); if(r.v>b.v) b=r; } q=b; q.v-=3e-4; }
static bool cond(const Par&q){ I p(q.p),k(q.kap),e(q.eta),m(q.m); return (k-I(.5)*sqr(sqrtI(o+p)-o)).a>=0 && (k+p*(e-o)-sqr(p-k)/I(4.)).a>=0 && q.eta>=1 && ((two-k)*m-p).a>=0; }
int main(){ D m1=0.55; // (N1)
  for(int d=8;d<=9;d++){ long cells=0; nev=0; D mg=9; vector<Par> dum; struct B{D ma,mb,ra,rb;}; vector<B> Q; D r0=(D)(d-2)/d-1e-9; for(int i=0;i<11;i++) for(int j=0;j<8;j++) Q.push_back({m1*i/11,i==10?m1:m1*(i+1)/11,r0+(1-r0)*j/8,j==7?1.:r0+(1-r0)*(j+1)/8});
    while(!Q.empty()){ B b=Q.back(); Q.pop_back(); cells++; Par q; q.rho=b.ra; q.m=b.mb; fit(q); bool good=cond(q)&&prove(q,-q.m,1,0); D gap=-1; if(good){ I dd(d),t=I(d-2)/(two*dd)*I(q.v),A=sqrtI(sqr((dd-o)/dd*I(b.rb))+o/sqr(dd)-two*(dd-o)/sqr(dd)*I(b.rb)*I(b.ma)); D e=max((dd*(I(t.a)-A)).a,(o/(dd+o)).b); I Qe=(dd-o)/(dd+o)+two*I(e)/(dd+o)-sqr(I(e)); gap=(sqr(I(t.a))-Qe).a; }
      if(gap>0){ mg=min(mg,gap); continue; } if(b.mb-b.ma<1e-4&&b.rb-b.ra<1e-4){ printf("FAIL d=%d m [%g,%g] rho [%g,%g]\n",d,b.ma,b.mb,b.ra,b.rb); return 1; }
      if((b.mb-b.ma)*0.6>b.rb-b.ra){ D h=.5*(b.ma+b.mb); Q.push_back({b.ma,h,b.ra,b.rb}); Q.push_back({h,b.mb,b.ra,b.rb}); } else { D h=.5*(b.ra+b.rb); Q.push_back({b.ma,b.mb,b.ra,h}); Q.push_back({b.ma,b.mb,h,b.rb}); } }
    printf("(N1) d=%d: m in [0,0.55], rho in [%.6f,1]: %ld cells, %ld interval evaluations, no exception, smallest gap t^2-Q = %.3g\n",d,r0,cells,nev,mg); }
  { long cells=0; nev=0; D mg=9; vector<pair<D,D>> Q; for(int i=0;i<40;i++) Q.push_back({m1+(0.988-m1)*i/40,i==39?0.988:m1+(0.988-m1)*(i+1)/40}); I g2=sqr(I(153.)/I(100.));
    while(!Q.empty()){ auto b=Q.back(); Q.pop_back(); cells++; Par q; q.rho=1; q.m=b.second; fit(q); D gap=-1; if(cond(q)&&prove(q,-q.m,1,0)) gap=(I(q.v)-sqrtI(two*(o+I(b.first))+two*g2*(o-I(b.first)))).a; if(gap>0){ mg=min(mg,gap); continue; } if(b.second-b.first<1e-6){ printf("FAIL m [%g,%g]\n",b.first,b.second); return 1; } D h=.5*(b.first+b.second); Q.push_back({b.first,h}); Q.push_back({h,b.second}); }
    printf("(N2) gamma=1.53: m in [0.55,0.988]: %ld cells, %ld interval evaluations, no exception, smallest gap %.3g\n",cells,nev,mg); }
  return 0; }
