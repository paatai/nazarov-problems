// Curated by Paata Ivanisvili
// N121, audit 2: independent check of Lemma A14 (W<0 outside the two excluded sets).  Own code: variables (S,G,Y) directly, interval evaluation and mean value form,
// arithmetic with the rounding mode "upward" and stored negative lower ends, own search (Nelder-Mead), 10 trapezoids.
// g++ -O2 -frounding-math -ffp-contract=off -pthread own_partA.cpp -o own_partA ; ./own_partA threads [grid only: 1]
#include <cfenv>
#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <algorithm>
#include <atomic>
#include <thread>
#include <vector>
#include <mutex>
using namespace std;
struct I{double n,h;I(double x=0):n(-x),h(x){}I(double l,double u,int):n(-l),h(u){}double lo()const{return -n;}};   // [-n,h], all operations round up
static inline I operator+(I a,I b){I r;r.n=a.n+b.n;r.h=a.h+b.h;return r;} static inline I operator-(I a){I r;r.n=a.h;r.h=a.n;return r;} static inline I operator-(I a,I b){return a+(-b);}
static inline I operator*(I a,I b){I r;double al=-a.n,bl=-b.n;r.h=max(max(al*bl,al*b.h),max(a.h*bl,a.h*b.h));r.n=max(max(a.n*bl,a.n*b.h),max((-a.h)*bl,(-a.h)*b.h));return r;}
static inline I sqr(I a){double l=-a.n;if(l>=0){I r;r.h=a.h*a.h;r.n=-l*l;r.n=(a.n*l);return r;}if(a.h<=0){I r;r.h=a.n*a.n;r.n=(-a.h)*a.h;return r;}I r;r.h=max(a.n*a.n,a.h*a.h);r.n=0;return r;}
static inline double sdn(double x){double s=sqrt(x);return nextafter(nextafter(s,0),0);}           // sqrt rounded up, two steps down
static inline I Sqrt(I a,bool&bad){double l=-a.n;if(!(l>0)){bad=true;return I(0,1e300,0);}return I(sdn(l),sqrt(a.h),0);}
static inline I Sqrt0(I a){double l=max(-a.n,0.),h=max(a.h,0.);return I(l>0?sdn(l):0,sqrt(h),0);}
static I Acos(I a){double l=min(1.,max(-1.,-a.n)),h=min(1.,max(-1.,a.h));fesetround(FE_TONEAREST);double x=acos(h)-1e-14,y=acos(l)+1e-14;fesetround(FE_UPWARD);return I(max(0.,x),y,0);}
static const I IM(1/0.26349020014*3.14159265358979-1e-12,1/0.26349020012*3.1415926535898+1e-12,0);          // 1/m, m=C/pi, C in [0.26349020012,0.26349020014]
static I third(1./3-1e-15,1./3+1e-15,0);
static I mom(I y){I r=Sqrt0(I(1)-sqr(y));return r*r*r*third;} static I seg(I y){I r=Sqrt0(I(1)-sqr(y));return I(.5)*(Acos(y)-y*r);}
static const int NT=10;
static bool side(I s,I G,I Y,double t,double g0,bool above,I&v,I&gY){     // above: s>=G ; upper bound of the one sided functional and g(Y)
  bool bad=false;I T(t),x0=Sqrt(I(1)-sqr(s),bad);if(bad)return false;I c=G+I(2)*T;
  if(above&&(s-G).lo()>=t){v=mom(s)-mom(Y)-c*(seg(s)-seg(Y))-T*s*x0;gY=-(T*Y);return true;}
  I a=G-s,q=above?-a:a*I(.5);if(above&&q.lo()<0)q.n=0;v=I(g0)*x0;if(!above)v=v-I(.375)*sqr(a)*x0-I(1.5)*a*Sqrt(sqr(T)-sqr(I(g0)),bad);
  I b=I(g0)+sqr(q)*I(.5),d=T*(I(2)*G+T)+sqr(q)+I(2)*I(g0),e;bool C=false;
  if(d.lo()>0){I z=T+Sqrt(d,bad);if((G+z).h<=Y.lo()&&(z-q).lo()>=0){C=true;e=z;}}
  if(C){v=v+mom(G+e)-mom(Y)-c*(seg(G+e)-seg(Y));gY=-(T*Y);}else{e=Y-G;gY=b-sqr(e)*I(.5);if(!(gY.lo()>-t))return false;if(gY.h>0)gY.h=0;}
  auto r=[&](I z){I g=b-sqr(z)*I(.5);return Sqrt0(sqr(T)-sqr(g));};
  I w=e-q;if(w.lo()<0)w.n=0;I sum=(r(q)+r(e))*I(.5);for(int i=1;i<NT;i++){I u(i/(double)NT-1e-15,i/(double)NT+1e-15,0);sum=sum+r(q*(I(1)-u)+e*u);}
  I aux=sum*w*I(1./NT-1e-16,1./NT+1e-16,0);v=v-aux;return !bad;}
static double WU(I S,I G,I Y,const double*p,bool above){I v1,g1,v2,g2;if(!side(-S,G,Y,p[0],p[1]*p[0],false,v1,g1)||!side(S,G,Y,p[0],p[2]*p[0],above,v2,g2))return 9;
  I d=g1-g2;double m=max(fabs(d.h),fabs(d.lo()));I W=v1+v2+I(2)*third*sqr(S)*Sqrt0(I(1)-sqr(S))-I(2)*I(p[0])+I(p[0])*G*IM+I(0,m,0)*Sqrt0(I(1)-sqr(I(Y.lo())));return W.h;}
// ----- floating point search
// ----- mean value form: value and three partial derivatives (S,G,Y) in intervals
struct D{I v,d[3];D(double x=0):v(x){}D(I x):v(x){}};
static inline D operator+(const D&a,const D&b){D r;r.v=a.v+b.v;for(int i=0;i<3;i++)r.d[i]=a.d[i]+b.d[i];return r;} static inline D operator-(const D&a){D r;r.v=-a.v;for(int i=0;i<3;i++)r.d[i]=-a.d[i];return r;}
static inline D operator-(const D&a,const D&b){return a+(-b);} static inline D operator*(const D&a,const D&b){D r;r.v=a.v*b.v;for(int i=0;i<3;i++)r.d[i]=a.d[i]*b.v+a.v*b.d[i];return r;}
static inline D ch(const D&a,I v,I dv){D r;r.v=v;for(int i=0;i<3;i++)r.d[i]=dv*a.d[i];return r;}         // chain rule
static inline D sqr(const D&a){return ch(a,sqr(a.v),I(2)*a.v);} static inline I inv(I a){return I(nextafter(1/a.h,-1e300),1/a.lo(),0);}   // a>0; rounding is upward
static inline D Sqrt(const D&a,bool&bad){I w=Sqrt(a.v,bad);if(bad||!(w.lo()>1e-6)){bad=true;return D(0);}return ch(a,w,I(.5)*inv(w));}
static inline D momD(const D&y){return ch(y,mom(y.v),-(y.v*Sqrt0(I(1)-sqr(y.v))));} static inline D segD(const D&y){return ch(y,seg(y.v),-Sqrt0(I(1)-sqr(y.v)));}
static bool sideD(const D&s,const D&G,const D&Y,double t,double g0,bool above,D&v,D&gY){bool bad=false;D T(t),x0=Sqrt(D(1)-sqr(s),bad);if(bad)return false;D c=G+T+T;
  if(above&&(s-G).v.lo()>=t){v=momD(s)-momD(Y)-c*(segD(s)-segD(Y))-T*s*x0;gY=-(T*Y);return true;}
  D a=G-s,q=above?-a:a*D(.5);if(above&&q.v.lo()<0)return false;v=D(g0)*x0;if(!above)v=v-D(.375)*sqr(a)*x0-D(1.5)*a*D(Sqrt(sqr(I(t))-sqr(I(g0)),bad));
  D b=D(g0)+sqr(q)*D(.5),d=T*(G+G+T)+sqr(q)+D(2*g0),e;bool C=false;
  if(d.v.lo()>0){D z=T+Sqrt(d,bad);if(bad)return false;if((G+z).v.h<=Y.v.lo()&&(z-q).v.lo()>=0){C=true;e=z;}}
  if(C){v=v+momD(G+e)-momD(Y)-c*(segD(G+e)-segD(Y));gY=-(T*Y);}else{e=Y-G;gY=b-sqr(e)*D(.5);if(!(gY.v.lo()>-t))return false;}
  D w=e-q;auto r=[&](const D&z){D g=b-sqr(z)*D(.5);return Sqrt(sqr(T)-sqr(g),bad);};
  D sum=r(q)*D(.5);sum=sum+r(e)*D(.5);for(int i=1;i<NT;i++){I u(i/(double)NT-1e-15,i/(double)NT+1e-15,0);sum=sum+r(q*D(I(1)-u)+e*D(u));}
  v=v-sum*w*D(I(1./NT-1e-16,1./NT+1e-16,0));return !bad;}
static bool WD(const D&S,const D&G,const D&Y,const double*p,bool above,D&W,D&df){D v1,g1,v2,g2;if(!sideD(-S,G,Y,p[0],p[1]*p[0],false,v1,g1)||!sideD(S,G,Y,p[0],p[2]*p[0],above,v2,g2))return false;bool bad=false;
  df=g1-g2;W=v1+v2+D(I(2)*third)*sqr(S)*Sqrt(D(1)-sqr(S),bad)-D(I(2)*I(p[0]))+G*D(I(p[0])*IM);return !bad;}
static double WM(I S,I G,I Y,const double*p,bool above){D s(S),g(G),y(Y),W,df,W0,d0;s.d[0]=I(1);g.d[1]=I(1);y.d[2]=I(1);if(!WD(s,g,y,p,above,W,df))return 9;     // enclosure of the gradient on the box
  double c[3]={(S.lo()+S.h)/2,(G.lo()+G.h)/2,(Y.lo()+Y.h)/2};if(!WD(D(c[0]),D(c[1]),D(c[2]),p,above,W0,d0))return 9;                                      // same modes at the centre
  I x[3]={S-I(c[0]),G-I(c[1]),Y-I(c[2])},a=W0.v,b=d0.v;for(int i=0;i<3;i++){a=a+W.d[i]*x[i];b=b+df.d[i]*x[i];}
  double m=max(fabs(b.h),fabs(b.lo()));return (a+I(0,m,0)*Sqrt0(I(1)-sqr(I(Y.lo())))).h;}
static double WB(I S,I G,I Y,const double*p,bool above){double a=WU(S,G,Y,p,above);if(a<0)return a;return min(a,WM(S,G,Y,p,above));}
struct Bx{I S,G,Y;bool on,lo,hi;};static thread_local Bx B={I(0),I(0),I(0),false,false,false};
static double f(double S,double G,double Y,const double*p){if(B.on){if(!(p[0]>.01&&p[0]<.4&&p[1]<=0&&p[1]>-.985&&p[2]<=0&&p[2]>-.985))return 9;return max(B.lo?WB(B.S,B.G,B.Y,p,false):-9.,B.hi?WB(B.S,B.G,B.Y,p,true):-9.);}if(!(p[0]>.01&&p[0]<.4&&p[1]<=0&&p[1]>-.985&&p[2]<=0&&p[2]>-.985))return 9;return WU(I(S),I(G),I(Y),p,S>=G);}
static double nm(double S,double G,double Y,double*p,double st,int it){double x[4][3],v[4];for(int i=0;i<4;i++){for(int j=0;j<3;j++)x[i][j]=p[j];if(i)x[i][i-1]+=(i==1?.4:1)*st;v[i]=f(S,G,Y,x[i]);}
  for(int k=0;k<it;k++){int o[4]={0,1,2,3};sort(o,o+4,[&](int a,int b){return v[a]<v[b];});int w=o[3];double c[3];for(int j=0;j<3;j++)c[j]=(x[o[0]][j]+x[o[1]][j]+x[o[2]][j])/3;
    auto pt=[&](double a,double*y){for(int j=0;j<3;j++)y[j]=c[j]+a*(x[w][j]-c[j]);return f(S,G,Y,y);};double y[3],z[3],a=pt(-1,y);
    if(a<v[o[0]]){double b=pt(-2,z);if(b<a){copy(z,z+3,x[w]);v[w]=b;}else{copy(y,y+3,x[w]);v[w]=a;}}else if(a<v[o[2]]){copy(y,y+3,x[w]);v[w]=a;}
    else{double b=pt(a<v[w]?-.5:.5,z);if(b<min(a,v[w])){copy(z,z+3,x[w]);v[w]=b;}else for(int i=1;i<4;i++){for(int j=0;j<3;j++)x[o[i]][j]=(x[o[i]][j]+x[o[0]][j])/2;v[o[i]]=f(S,G,Y,x[o[i]]);}}}
  int b=min_element(v,v+4)-v;copy(x[b],x[b]+3,p);return v[b];}
static const double ST[8][3]={{.12,-.4,-.4},{.05,-.3,-.4},{.2,-.4,-.5},{.05,-.7,-.4},{.12,-.8,-.5},{.3,-.6,-.6},{.03,-.5,-.4},{.12,-.4,-.05}};
static double best(double S,double G,double Y,double*p){double b=9,q[3];for(auto&s:ST){copy(s,s+3,q);double v=nm(S,G,Y,q,.08,60);if(v<b){b=v;copy(q,q+3,p);}}return nm(S,G,Y,p,.02,60);}
static const double Gs=.426656871440339,ts=.123859202698,gs=-.049996191083,G0=4*0.26349020012/3.1415926535898-1e-9,G1=.42788;
static double y2(double S,double G,double sg){double t=ts-.3*(G-Gs),q=(G+sg*S)/2;return G+t+sqrt(t*(2*G+t)+q*q+2*(gs+sg*.02*S));}
static atomic<long> cnt(0),fails(0);static atomic<int> nxt(0);static mutex mu;
static bool prove(double S1,double S2,double A1,double A2,double Y1,double Y2,const double*p0,int dep){
  if(Y2<(3*A1+S1)/2-1e-12)return true;                                       // Y < (3G+S)/2 on the whole box
  if(S2<=.05&&Y2<1.83*A1-.84*S2-1e-9)return true;                            // Lemma A11
  if(S2<=.30){double t=ts-.3*(A1-Gs),q=(A2+S2)/2,y=A2+t+sqrt(t*(2*A2+t)+q*q+2*(gs+.02*S2))+1e-9;if(Y1>y)return true;}   // Lemma A13
  cnt++;I S(S1,S2,0),G(A1,A2,0),Y(max(Y1,0.),min(Y2,1.),0);bool lo=S1<=A2,hi=S2>=A1;double S0=(S1+S2)/2,g=(A1+A2)/2,y=max((Y1+min(Y2,1.))/2,min(1.,(3*g+S0)/2));
  auto ok=[&](const double*p){return (!lo||WB(S,G,Y,p,false)<0)&&(!hi||WB(S,G,Y,p,true)<0);};
  double p[3];if(p0){copy(p0,p0+3,p);if(ok(p))return true;}
  if(!p0||dep%6==0){B.on=false;best(S0,g,y,p);}
  B={S,G,Y,true,lo,hi};double v=nm(S0,g,y,p,.03,25);if(v>=0&&dep%4==3){double r[3],w=S0-g;copy(p,p+3,r);for(int i=0;i<14&&v>=0;i++){if(i<8)copy(ST[i],ST[i]+3,r);else{r[0]=min(.39,max(.03,w+(i%2?.02:-.02)*(i/2-3)));r[1]=-.6;r[2]=-.5;}double z=nm(S0,g,y,r,.05,40);if(z<v){v=z;copy(r,r+3,p);}}}B.on=false;if(v<0&&ok(p))return true;
  if(dep>45){if(fails++<5){lock_guard<mutex> l(mu);printf("FAIL S %.9g G %.9g Y %.9g  W %.3g\n",S0,g,y,f(S0,g,y,p));}return false;}
  double c[3]={(S2-S1)*.7,(A2-A1)*1.6,(Y2-Y1)*(.25+.0)};int k=max_element(c,c+3)-c;double m=k==0?S0:k==1?g:(Y1+Y2)/2;
  if(k==0){bool a=prove(S1,m,A1,A2,Y1,Y2,p,dep+1);return prove(m,S2,A1,A2,Y1,Y2,p,dep+1)&&a;}if(k==1){bool a=prove(S1,S2,A1,m,Y1,Y2,p,dep+1);return prove(S1,S2,m,A2,Y1,Y2,p,dep+1)&&a;}
  bool a=prove(S1,S2,A1,A2,Y1,m,p,dep+1);return prove(S1,S2,A1,A2,m,Y2,p,dep+1)&&a;}
int main(int c,char**v){int nt=atoi(v[1]);bool grid=c>2;fesetround(FE_UPWARD);
  if(grid){double w[4]={-9,-9,-9,-9};for(int i=0;i<=93;i++)for(int j=0;j<=12;j++)for(int k=0;k<=12;k++){double S=i*.01,G=G0+(G1-G0)*j/12,a=(3*G+S)/2;if(a>1)continue;double Y=a+(1-a)*k/12;bool e1=S<=.05&&Y<1.83*G-.84*S,e2=S<=.3&&Y>=y2(S,G,1);if(e1||e2)continue;double p[3],b=best(S,G,Y,p);if(b>w[0]){w[0]=b;w[1]=S;w[2]=G;w[3]=Y;if(1)printf("largest optimal W so far %.5f at S %.3f G %.4f Y %.4f  p %.3f %.3f %.3f\n",b,S,G,Y,p[0],p[1],p[2]);}}return 0;}
  const int NS=186,NG=8,NY=10;double Ylo=(3*G0)/2;vector<thread> T;atomic<bool> all(true);
  for(int t=0;t<nt;t++)T.emplace_back([&]{fesetround(FE_UPWARD);for(int i;(i=nxt++)<NS*NG*NY;){int a=i/(NG*NY),b=i/NY%NG,d=i%NY;double S1=.93*a/NS-1e-13,S2=.93*(a+1)/NS+1e-13;
    double A1=G0+(G1-G0)*b/NG-1e-13,A2=G0+(G1-G0)*(b+1)/NG+1e-13,Y1=Ylo+(1-Ylo)*d/NY-1e-13,Y2=Ylo+(1-Ylo)*(d+1)/NY+1e-13;S1=max(S1,0.);if(!prove(S1,S2,A1,A2,Y1,Y2,nullptr,0))all=false;if(i%80==79){printf("S<=%.3f boxes %ld fails %ld\n",S2,(long)cnt,(long)fails);fflush(stdout);}}});
  for(auto&x:T)x.join();printf("own check of Lemma A14 on 0<=S<=.93, 4m-1e-9<=G<=.42788: %s, %ld boxes, %ld failures\n",all?"PROVED":"NOT PROVED",(long)cnt,(long)fails);}
