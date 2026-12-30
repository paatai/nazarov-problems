// Curated by Paata Ivanisvili
// Copy of code/cert_N121_centroid_boxes.cpp with counters (paper audit 1 and merge, N121). The tests of the boxes are not changed.
// Printed in addition: the number of accepted boxes (the final cover), the number of boxes that were divided, the smallest half-width in S,
// and for the two excluded sets the largest amount by which a box that is left out reaches over the end S = 0.05 or S = 0.3,
// and the number of such boxes that begin at the end, i.e. that belong to the next strip (they would be left out wrongly).
// Parts 3 and 4 of the certificate for PLANE_1.md, Part A (planar convex bodies, centroid against circumcentre, mean width).
// Double intervals with outward rounding.  g++ -O2 -frounding-math -ffp-contract=off cert_N121_centroid_boxes.cpp ; ./a.out 0 .93 93   (about 30 s)
// Boxes in (S,u,lam): G = (2-S-2u)/3, Y = 1-u(1-lam).  On each box tau, g_r/tau, g_l/tau are constants from a floating point search;
// W < 0 is proved by the mean value form (value at the centre plus gradient enclosure).  Modes of Lemma A4: F (e = Y), C (e = y2), A (e = s).
#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <algorithm>
#include <vector>
#include <array>
using namespace std;
static double dn(double x){return nextafter(x,-INFINITY);} static double up(double x){return nextafter(x,INFINITY);}
struct V{double a,b;V(double x=0):a(x),b(x){}V(double x,double y):a(x),b(y){}};
static V operator+(V x,V y){return V(dn(x.a+y.a),up(x.b+y.b));} static V operator-(V x){return V(-x.b,-x.a);} static V operator-(V x,V y){return x+(-y);}
static V operator*(V x,V y){double p=x.a*y.a,q=x.a*y.b,r=x.b*y.a,s=x.b*y.b;return V(dn(min(min(p,q),min(r,s))),up(max(max(p,q),max(r,s))));}
static bool bad=false;                                          // set if an operation is not defined on the whole interval
static V inv(V x){if(!(x.a>0||x.b<0)){bad=true;return V(-INFINITY,INFINITY);}return V(dn(1/x.b),up(1/x.a));}
static V sqr(V x){V r=x*x;if(r.a<0)r.a=0;return r;}
static V Sqrt(V x){if(!(x.a>0)){bad=true;return V(0,INFINITY);}return V(dn(sqrt(x.a)),up(sqrt(x.b)));}
static V Sqrt0(V x){double a=max(x.a,0.),b=max(x.b,0.);return V(max(0.,dn(sqrt(a))),up(sqrt(b)));}
static V Acos(V x){double a=min(max(x.a,-1.),1.),b=min(max(x.b,-1.),1.);return V(max(0.,acos(b)-1e-14),acos(a)+1e-14);} // libm error far below 1e-14
static V hull(V x,double h){return V(dn(x.a-h),up(x.b+h));}
struct D{V v,g[3];D(V x=V()):v(x){}};
static D operator+(const D&x,const D&y){D r(x.v+y.v);for(int i=0;i<3;i++)r.g[i]=x.g[i]+y.g[i];return r;} static D operator-(const D&x){D r(-x.v);for(int i=0;i<3;i++)r.g[i]=-x.g[i];return r;} static D operator-(const D&x,const D&y){return x+(-y);}
static D operator*(const D&x,const D&y){D r(x.v*y.v);for(int i=0;i<3;i++)r.g[i]=x.g[i]*y.v+x.v*y.g[i];return r;}
static D ch(const D&x,V v,V d){D r(v);for(int i=0;i<3;i++)r.g[i]=x.g[i]*d;return r;}
static D Sqrt(const D&x){V r=Sqrt(x.v);return ch(x,r,inv(V(2)*r));}
static D sq(const D&x){return ch(x,sqr(x.v),V(2)*x.v);}
static const V half(.5),third(dn(1./3),up(1./3)),e38(.375);
static V rt(V y){return Sqrt0(V(1)-sqr(y));}
static D seg(const D&y){V r=rt(y.v);return ch(y,half*(Acos(y.v)-y.v*r),-r);}         // int_y^1 sqrt(1-t^2) dt
static D mom(const D&y){V r=rt(y.v);return ch(y,r*r*r*third,-(y.v*r));}               // int_y^1 t sqrt(1-t^2) dt
// m = G*/L* (enclosure from part 0 of cert_N121_centroid.py): C = pi m = 0.26349020013 +- 7e-12
static const V PI(dn(3.14159265358979323846),up(3.14159265358979323846)),Cw(0.26349020012,0.26349020014),im=PI*inv(Cw);
static bool side(D s,D G,V t,V g0,D Y,char md,bool hi,D&v,D&gY){
  const int N=6;D x0=Sqrt(D(V(1))-sq(s));auto cap=[&](const D&y){return mom(y)-mom(Y)-(G+D(V(2)*t))*(seg(y)-seg(Y));};
  if(md=='A'){if(!((s-G).v.a>=t.b))return false;v=cap(s)-s*x0*D(t);gY=-(Y*D(t));return true;}
  if(!(g0.b<=0))return false;
  D a=G-s,q=hi?-a:a*D(half);v=x0*D(g0);if(!hi)v=v-sq(a)*x0*D(e38)-a*D(V(1.5)*Sqrt(sqr(t)-sqr(g0)));
  D b=sq(q)*D(half)+D(g0),e;auto r=[&](const D&z){D g=b-sq(z)*D(half);return Sqrt(D(sqr(t))-sq(g));};
  if(md=='C'){e=Sqrt((D(V(2))*G+D(t))*D(t)+sq(q)+D(V(2)*g0))+D(t);if(!((G+e).v.b<=Y.v.a&&e.v.a>=q.v.b))return false;v=v+cap(G+e);gY=-(Y*D(t));}
  else{e=Y-G;gY=b-sq(e)*D(half);if(!(gY.v.a>-t.a))return false;}
  D w=(e-q)*D(inv(V(N))),T=(r(q)+r(e))*D(half);for(int i=1;i<N;i++)T=T+r(q+w*D(V(i)));v=v-T*w;return true;}
static bool parts(const D x[3],const double p[3],const char*md,bool hi,D&W,D&df,D&Y){
  D S=x[0],u=x[1],l=x[2],one(V(1)),two(V(2));D G=(two-S-two*u)*D(third);Y=one-u*(one-l);V t(p[0]);D v1,g1,v2,g2;
  if(!side(-S,G,t,V(p[1])*t,Y,md[0],false,v1,g1)||!side(S,G,t,V(p[2])*t,Y,md[1],hi,v2,g2))return false;
  W=v1+v2+sq(S)*Sqrt(one-sq(S))*D(V(2)*third)-D(V(2)*t)+G*D(t*im);df=g1-g2;return !bad;}
static int SP;
static bool bound(const double x[3],const double h[3],const double p[3],const char*md,bool hi){ // is W < 0 on the box?
  D c[3],b[3],A[3],R[3];for(int i=0;i<3;i++){c[i]=D(V(x[i]));b[i]=D(hull(V(x[i]),h[i]+1e-12));b[i].g[i]=V(1);}
  bad=false;if(!parts(c,p,md,hi,A[0],A[1],A[2]))return false;if(!parts(b,p,md,hi,R[0],R[1],R[2]))return false;
  V w=A[0].v,d=A[1].v;double cb[3];for(int i=0;i<3;i++){V H(-h[i]-2e-12,h[i]+2e-12);V e=R[0].g[i]*H,f=R[1].g[i]*H;w=w+e;d=d+f;cb[i]=e.b+f.b/2;}
  SP=max_element(cb,cb+3)-cb;V X=rt(V(max(-1.,min(1.,R[2].v.a))));double dm=max(fabs(d.a),fabs(d.b));V W=w+V(dm)*V(X.b);return W.b<0;}
// ---------- floating point search for the dual parameters (no rigour needed)
static const double GX[5]={-.906179845938664,-.538469310105683,0,.538469310105683,.906179845938664},GW[5]={.236926885056189,.478628670499367,.568888888888889,.478628670499367,.236926885056189},fm=0.26349020013/3.14159265358979;
static double fseg(double y){return .5*(acos(y)-y*sqrt(1-y*y));} static double fmom(double y){return pow(1-y*y,1.5)/3;}
static double fside(double s,double G,double t,double g0,double Y,double mar,double&gY,char&md){double x0=sqrt(1-s*s);md='X';
  if(s>=G+t+mar){md='A';gY=-t*Y;return fmom(s)-fmom(Y)-(G+2*t)*(fseg(s)-fseg(Y))-t*s*x0;} if(s>=G+t-mar||g0>0||g0<=-.97*t)return 9;
  double a=G-s,q=a>0?a/2:-a,v=g0*x0-(a>0?.375*a*a*x0+1.5*a*sqrt(t*t-g0*g0):0),d=t*(2*G+t)+q*q+2*g0;if(d<=1e-4||t+sqrt(d)<q+mar/2)return 9;
  double e=t+sqrt(d),b=g0+q*q/2;if(G+e<Y-mar){v+=fmom(G+e)-fmom(Y)-(G+2*t)*(fseg(G+e)-fseg(Y));gY=-t*Y;md='C';}else{e=Y-G;gY=b-e*e/2;if(gY<-.98*t+mar*Y)return 9;md='F';}
  for(int i=0;i<5;i++){double z=(e+q)/2+(e-q)/2*GX[i],g=b-z*z/2;v-=(e-q)/2*GW[i]*sqrt(max(0.,t*t-g*g));}return v;}
static double fW(double S,double G,double Y,const double*p,double mar,char*md){md[0]=md[1]='X';if(!(p[0]>.02&&p[0]<.4))return 9;double g1,g2;double r=fside(-S,G,p[0],p[1]*p[0],Y,mar,g1,md[0]);if(r>8)return 9;double l=fside(S,G,p[0],p[2]*p[0],Y,mar,g2,md[1]);if(l>8)return 9;
  return r+l+fabs(g1-g2)*sqrt(max(0.,1-Y*Y))+2./3*S*S*sqrt(1-S*S)-2*p[0]+p[0]*G/fm;}
struct Sol{double b;char md[2];double p[3];};
static Sol srch(double S,double G,double Y,const double*p0,double mar){Sol s;copy(p0,p0+3,s.p);s.b=fW(S,G,Y,s.p,mar,s.md);double st[3]={.03,.1,.1};int n=0;while(max(st[0],max(st[1],st[2]))>.004&&n<500){bool im=false;for(int i=0;i<3;i++)for(int sg=1;sg>=-1;sg-=2){Sol q=s;q.p[i]+=sg*st[i];n++;q.b=fW(S,G,Y,q.p,mar,q.md);if(q.b<s.b-1e-7){s=q;im=true;break;}}if(!im)for(double&x:st)x/=2;}return s;}
static const double starts[7][3]={{.12,-.4,-.4},{.05,-.3,-.4},{.2,-.4,-.5},{.05,-.7,-.4},{.12,-.8,-.5},{.3,-.6,-.6},{.03,-.5,-.4}};
static long cnt=0,fails=0,acc=0,divided=0,wrong=0;static double minhS=1,over1=-1,over2=-1;
static void note(double S,double hS,double end,double&over){over=max(over,S+hS-end);if(S-hS>end-1e-13)wrong++;}
static const double f4m=4*fm,Gs=.42665687144033,ts=.12385920269788,gs=-.04999619108;
static bool prove(const double x[3],const double h[3],const double*p0,int dep){
  double S=x[0],u=x[1],l=x[2],hS=h[0],hu=h[1],hl=h[2],G=(2-S-2*u)/3,hG=(hS+2*hu)/3,e=1e-9;if(G+hG<f4m-e||G-hG>.42788+e)return true;
  double Yh=1-(u-hu)*(1-l-hl),Yl=1-(u+hu)*(1-l+hl);if(S+hS<=.05+e&&Yh<1.83*(G-hG)-.84*(S+hS)-e){note(S,hS,.05,over1);return true;}
  if(S+hS<=.30+e){ // covered by part 2 if Y >= y2 (right side): upper bound of y2 on the box, monotone in every variable
    double Gu=G+hG,Su=S+hS,tu=ts-.3*(G-hG-Gs),q=(Gu+Su)/2,y2=Gu+tu+sqrt(tu*(2*Gu+tu)+q*q+2*(gs+.02*Su))+1e-9;if(Yl>y2){note(S,hS,.30,over2);return true;}}
  cnt++;minhS=min(minhS,hS);SP=-1;double Y=1-u*(1-l),mar=1.1*((1-l)*hu+u*hl+.5*hS+1.5*hG);
  auto ok=[&](const Sol&s){bool lo=S-hS<=G+hG+e,hi=S+hS>=G-hG-e;return s.b<0&&(!lo||bound(x,h,s.p,s.md,false))&&(!hi||bound(x,h,s.p,s.md,true));};
  Sol s;if(p0){s=srch(S,G,Y,p0,mar);if(ok(s)){acc++;return true;}}
  if(dep>=2||!p0){vector<Sol>v;for(auto&q:starts)v.push_back(srch(S,G,Y,q,mar));sort(v.begin(),v.end(),[](const Sol&a,const Sol&b){return a.b<b.b;});for(auto&q:v)if(ok(q)){acc++;return true;}s=v[0];}
  if(dep>28){if(fails++<5)printf("FAIL %.8g %.8g %.8g  %.3g %.3g %.3g  W %.5f\n",S,u,l,hS,hu,hl,s.b);return false;}
  divided++;double c[3]={h[0]*.4,h[1],h[2]*(.35*u+.02)};int k=SP>=0&&!bad?SP:max_element(c,c+3)-c;double H[3]={h[0],h[1],h[2]};H[k]/=2;bool r=true;for(int sg=-1;sg<=1;sg+=2){double z[3]={x[0],x[1],x[2]};z[k]+=sg*H[k];r=prove(z,H,s.p,dep+1)&&r;}return r;}
int main(int c,char**v){double S1=atof(v[1]),S2=atof(v[2]);int n=atoi(v[3]);bool all=true;double hS=(S2-S1)/n/2*(1+1e-12);
  for(int i=0;i<n;i++){double S=S1+(2*i+1)*(S2-S1)/n/2,umax=(2-3*(f4m-1e-9)-S+hS)/2,umin=max(0.,(2-3*.42788-S-hS)/2);int k=max(1,(int)ceil((umax-umin)/.03));double hu=(umax-umin)/k/2;long c0=cnt;bool r=true;
    for(int j=0;j<k;j++)for(int q=0;q<4;q++){double x[3]={S,umin+(2*j+1)*hu,(2*q+1)/8.},h[3]={hS,hu*(1+1e-12),.125};r=prove(x,h,nullptr,0)&&r;}all=all&&r;printf("S %.4f %s boxes %ld\n",S,r?"proved":"NOT PROVED",cnt-c0);fflush(stdout);}
  printf("accepted %ld, divided %ld, smallest half-width in S %.3g, reach over 0.05: %.3g, over 0.3: %.3g, left out in the next strip: %ld\n",acc,divided,minhS,over1,over2,wrong);printf("Parts 3, 4 on S in [%g,%g]: %s, %ld boxes, %ld failures\n",S1,S2,all?"proved":"NOT PROVED",cnt,fails);}
