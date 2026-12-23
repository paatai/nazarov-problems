/* Skeletons of N points on the sphere: critical points of U = sum log|x-a_i|, separatrices, degrees, sides of loop saddles.
   usage: skel N samples seed mode      mode 0 uniform, 1 clustered (random scales), 2 near a great circle, 3 near-coincident pairs */
#include <stdio.h>
#include <stdlib.h>
#include <math.h>
#include <string.h>
#define NM 24
#define CM 400
typedef struct {double x,y,z;} V;
static unsigned long long S0,S1;
static double U01(void){unsigned long long a=S0,b=S1;S0=b;a^=a<<23;S1=a^b^(a>>17)^(b>>26);return ((S1+b)>>11)*(1.0/9007199254740992.0);}
static double G01(void){return sqrt(-2*log(U01()+1e-300))*cos(6.283185307179586*U01());}
static V mk(double x,double y,double z){V v={x,y,z};return v;}
static double dot(V a,V b){return a.x*b.x+a.y*b.y+a.z*b.z;}
static V ax(V a,double t,V b){return mk(a.x+t*b.x,a.y+t*b.y,a.z+t*b.z);}
static V nrm(V a){double r=1/sqrt(dot(a,a));return mk(a.x*r,a.y*r,a.z*r);}
static V cr(V a,V b){return mk(a.y*b.z-a.z*b.y,a.z*b.x-a.x*b.z,a.x*b.y-a.y*b.x);}
static double dist(V a,V b){V d=ax(a,-1,b);return sqrt(dot(d,d));}
static V rnd(void){return nrm(mk(G01(),G01(),G01()));}
static int N; static V A[NM];
/* gradient (tangent) and Hessian in an orthonormal frame e1,e2 of the tangent plane */
static V grad(V x){V g=mk(0,0,0);for(int i=0;i<N;i++){V d=ax(x,-1,A[i]);double q=dot(d,d);double c=dot(A[i],x);V t=ax(A[i],-c,x);g=ax(g,-1/q,t);}return g;}
static void frame(V x,V*e1,V*e2){V h=fabs(x.x)<0.6?mk(1,0,0):mk(0,1,0);*e1=nrm(ax(h,-dot(h,x),x));*e2=cr(x,*e1);}
static void hess(V x,V e1,V e2,double*a,double*b,double*c){ /* U = 1/2 sum log(2-2 a.x): Hess = -(a.x-part)... computed as D^2 along great circles */
  *a=*b=*c=0;for(int i=0;i<N;i++){double q=dot(A[i],x),p=1-q; double u=dot(A[i],e1),v=dot(A[i],e2);
   /* f=1/2 log(1-q), along x cos t + e sin t: q'=u, q''=-q ; f''= 1/2*( q/(1-q) - u^2/(1-q)^2 ) */
   *a+=0.5*(q/p-u*u/(p*p)); *c+=0.5*(q/p-v*v/(p*p)); *b+=-0.5*u*v/(p*p);} }
typedef struct {V x;int type;double l1,l2;V d1;double sc;} C; /* type 1 max, 0 saddle ; d1 ascending dir at a saddle */
static C cp[CM]; static int nc;
static int newton(V x,V*out){for(int it=0;it<60;it++){V e1,e2;frame(x,&e1,&e2);V g=grad(x);double g1=dot(g,e1),g2=dot(g,e2),a,b,c;hess(x,e1,e2,&a,&b,&c);
   double D=a*c-b*b; if(fabs(D)<1e-300) return 0; double s=-(c*g1-b*g2)/D,t=-(a*g2-b*g1)/D; double n=sqrt(s*s+t*t);double mn=9;for(int i=0;i<N;i++){double q=dist(x,A[i]);if(q<mn)mn=q;}
   double lim=0.5*mn;if(lim>0.3)lim=0.3; if(n>lim){s*=lim/n;t*=lim/n;} x=nrm(ax(ax(x,s,e1),t,e2)); if(n<1e-13*(1+0)&&it>1){*out=x;return 1;} if(n<1e-11*mn&&it>3){*out=x;return 1;}}
  return 0;}
static void addc(V x){double mn=9;for(int i=0;i<N;i++){double q=dist(x,A[i]);if(q<mn)mn=q;} for(int k=0;k<nc;k++)if(dist(cp[k].x,x)<1e-7*mn) return; if(nc>=CM)return;
  V e1,e2;frame(x,&e1,&e2);double a,b,c;hess(x,e1,e2,&a,&b,&c);double m=(a+c)/2,r=sqrt((a-c)*(a-c)/4+b*b);C q;q.x=x;q.l1=m+r;q.l2=m-r;q.type=(q.l1<0);
  double th=0.5*atan2(2*b,a-c);q.d1=ax(mk(0,0,0),cos(th),e1);q.d1=ax(q.d1,sin(th),e2);cp[nc++]=q;}
static int findall(int mult){nc=0;V o;int G=60*N*mult;for(int i=0;i<G;i++){double z=1-2*(i+0.5)/G,ph=2.399963229728653*i,r=sqrt(1-z*z);if(newton(mk(r*cos(ph),r*sin(ph),z),&o))addc(o);}
  for(int i=0;i<N;i++)for(int j=0;j<N;j++)if(i!=j){double d=dist(A[i],A[j]);for(int k=0;k<8*mult;k++){V r=rnd();r=ax(r,-dot(r,A[i]),A[i]);if(newton(nrm(ax(A[i],d*(0.3+1.2*U01()),nrm(r))),&o))addc(o);} if(newton(nrm(ax(A[i],1,A[j])),&o))addc(o);}
  int M=0,S=0;for(int k=0;k<nc;k++){if(cp[k].type)M++;else S++;} return M-S+N==2;}
static V *path; static int np,cap;
static void push(V x){if(np==cap){cap=cap?2*cap:4096;path=realloc(path,cap*sizeof(V));}path[np++]=x;}
/* follow sgn*grad with unit speed; returns index of the maximum (sgn>0) or of the point of A (sgn<0), -1 on failure */
static int follow(V x,int sgn,int store){V k1,k2,k3,k4;for(long it=0;it<2000000;it++){ if(store)push(x);
   double da=9;int ia=0;for(int i=0;i<N;i++){double q=dist(x,A[i]);if(q<da){da=q;ia=i;}} double dc=9;int ic=0;for(int k=0;k<nc;k++){double q=dist(x,cp[k].x);if(q<dc){dc=q;ic=k;}}
   if(sgn<0){double o=9;for(int i=0;i<N;i++)if(i!=ia){double q=dist(A[i],A[ia]);if(q<o)o=q;} for(int k=0;k<nc;k++){double q=dist(cp[k].x,A[ia]);if(q<o)o=q;} if(da<0.02*o){if(store)push(A[ia]);return ia;}}
   if(sgn>0&&cp[ic].type&&dc<0.02*cp[ic].sc) return ic;
   double h=0.04*(da<dc?da:dc); double hl=0.04*(cp[ic].sc); if(h<1e-3*hl)h=1e-3*hl; if(h>0.02)h=0.02;
   #define F(y,k) {V g=grad(y);double n=sqrt(dot(g,g));k=ax(mk(0,0,0),sgn/n,g);}
   F(x,k1) V y=nrm(ax(x,h/2,k1));F(y,k2) y=nrm(ax(x,h/2,k2));F(y,k3) y=nrm(ax(x,h,k3));F(y,k4)
   V s=ax(ax(ax(k1,2,k2),2,k3),1,k4);x=nrm(ax(x,h/6,s)); } return -1;}
/* number of points of A on the side of the closed path not containing A[ref] (winding number in the stereographic plane from A[ref]) */
static int side(int ref,int own){V n=A[ref],e1,e2;frame(n,&e1,&e2);int cnt=0;for(int i=0;i<N;i++)if(i!=ref&&i!=own){double w=0;double d=1-dot(A[i],n),ux=dot(A[i],e1)/d,uy=dot(A[i],e2)/d;double pa=0;for(int k=0;k<=np;k++){V p=path[k%np];double q=1-dot(p,n);double X=dot(p,e1)/q-ux,Y=dot(p,e2)/q-uy;double an=atan2(Y,X);if(k){double t=an-pa;while(t>M_PI)t-=2*M_PI;while(t<-M_PI)t+=2*M_PI;w+=t;}pa=an;} if(fabs(w)>3)cnt++;} return cnt;}
int main(int c,char**v){N=atoi(v[1]);long ns=atol(v[2]);S0=atoll(v[3])*0x9E3779B97F4A7C15ULL+1;S1=0xD1B54A32D192ED03ULL^S0;int mode=atoi(v[4]);for(int i=0;i<20;i++)U01();
  long ok=0,bad=0,fail=0,degh[12]={0},mind=99,loops=0,badloop=0,types[8]={0},tmax=0,tsad=0,mindarea=99;
  int rep=(mode==-1);if(mode==-2)mode=-1;int brief=(atoi(v[4])==-2);
  for(long s=0;s<ns;s++){
    if(mode==-1){for(int i=0;i<N;i++){double x,y;if(scanf("%lf %lf",&x,&y)!=2)return 0;if(!isfinite(x))A[i]=mk(0,0,1);else{double q=1+x*x+y*y;A[i]=mk(2*x/q,2*y/q,(q-2)/q);}}}
    if(mode==0)for(int i=0;i<N;i++)A[i]=rnd();
    if(mode==1){int K=1+(int)(U01()*N);V ce[NM];double sc[NM];for(int k=0;k<K;k++){ce[k]=rnd();sc[k]=pow(10,-2.2*U01());}for(int i=0;i<N;i++){int k=(int)(U01()*K);A[i]=nrm(ax(ce[k],sc[k],mk(G01(),G01(),G01())));}}
    if(mode==2){double e=pow(10,-3*U01());for(int i=0;i<N;i++){double t=6.283185307179586*U01();A[i]=nrm(mk(cos(t),sin(t),e*G01()));}}
    if(mode==3){for(int i=0;i<N;i++){if(i%2==0)A[i]=rnd();else A[i]=nrm(ax(A[i-1],pow(10,-2.5*U01()),rnd()));}}
    int good=findall(1);if(!good)good=findall(6);if(!good)good=findall(40);if(!good){bad++;if(brief)printf("M 0 deg0 0 mindeg 0 double 0 loops 0\n");continue;}
    for(int k=0;k<nc;k++){double o=9;for(int i=0;i<N;i++){double q=dist(cp[k].x,A[i]);if(q<o)o=q;}for(int l=0;l<nc;l++)if(l!=k){double q=dist(cp[k].x,cp[l].x);if(q<o)o=q;}cp[k].sc=o;}
    int deg[CM]={0},f=0,M=0,self=0;static int ends[CM][4];for(int k=0;k<nc;k++)M+=cp[k].type;
    for(int k=0;k<nc&&!f;k++)if(!cp[k].type){V d=cp[k].d1,e=cr(cp[k].x,d);double h=1e-3*cp[k].sc;int a=follow(nrm(ax(cp[k].x,h,d)),1,0),b=follow(nrm(ax(cp[k].x,-h,d)),1,0);if(a<0||b<0){f=1;break;}deg[a]++;deg[b]++;if(a==b)self++;ends[k][2]=a;ends[k][3]=b;
       int p=follow(nrm(ax(cp[k].x,h,e)),-1,0),q=follow(nrm(ax(cp[k].x,-h,e)),-1,0);if(p<0||q<0){f=1;break;}
       ends[k][0]=p;ends[k][1]=q;
       if(p==q){loops++;np=0;push(cp[k].x);follow(nrm(ax(cp[k].x,h,e)),-1,1);int n1=np;follow(nrm(ax(cp[k].x,-h,e)),-1,1);for(int i=n1,j=np-1;i<j;i++,j--){V t=path[i];path[i]=path[j];path[j]=t;}
          int ref=p==0?1:0;if(N<3||side(ref,p)==0)badloop++;}}
    if(f){fail++;if(brief)printf("M 0 deg0 0 mindeg 0 double 0 loops 0\n");continue;}
    if(brief){int dbl=0,k0=0;double b=9;for(int k=0;k<nc;k++)if(cp[k].type){double q=dist(cp[k].x,mk(0,0,-1));if(q<b){b=q;k0=k;}}for(int k=0;k<nc;k++)if(!cp[k].type)for(int l=0;l<k;l++)if(!cp[l].type){int p=ends[k][0],q=ends[k][1],r=ends[l][0],t=ends[l][1];if((p==r&&q==t)||(p==t&&q==r))dbl++;}int mn=99;for(int k=0;k<nc;k++)if(cp[k].type&&deg[k]<mn)mn=deg[k];printf("M %d deg0 %d mindeg %d double %d loops %ld\n",M,deg[k0],mn,dbl,loops);}
    if(rep){for(int k=0;k<nc;k++){V x=cp[k].x;printf("  %s at z = %.6f %+.6fi  U=%.8f",cp[k].type?"max   ":"saddle",x.x/(1-x.z),x.y/(1-x.z),({double u=0;for(int i=0;i<N;i++)u+=log(dist(x,A[i]));u;}));if(cp[k].type)printf("  degree %d",deg[k]);else printf("  ends: a%d a%d  from max: %d %d",ends[k][0],ends[k][1],ends[k][2],ends[k][3]);printf("\n");}}
    ok++;int mn=99;for(int k=0;k<nc;k++)if(cp[k].type){tmax++;degh[deg[k]<11?deg[k]:11]++;if(deg[k]<mn)mn=deg[k];}else tsad++; if(mn<mind)mind=mn;
    if(N==3){int t;if(M==1)t=1;else{if(mn==3)t=self?4:2;else if(mn==2)t=3;else t=5;}types[t]++;
      if(t==3||t==4||t==5){printf("TYPE %d seed %s sample %ld\n",t,v[3],s);for(int i=0;i<3;i++)printf("  %.15g %.15g %.15g\n",A[i].x,A[i].y,A[i].z);}}
    if(mn<2){printf("DEGREE %d sample %ld\n",mn,s);for(int i=0;i<N;i++)printf("  %.15g %.15g %.15g\n",A[i].x,A[i].y,A[i].z);}
  }
  printf("N=%d mode=%d samples ok %ld, Euler not satisfied %ld, integration failed %ld | maxima %ld saddles %ld | degrees 0..10,>10:",N,mode,ok,bad,fail,tmax,tsad);for(int i=0;i<12;i++)printf(" %ld",degh[i]);
  printf(" | min degree %ld | loop saddles %ld, with an empty side %ld",mind,loops,badloop);if(N==3){printf(" | types");for(int i=1;i<6;i++)printf(" (%d):%ld",i,types[i]);}printf("\n");return 0;}
