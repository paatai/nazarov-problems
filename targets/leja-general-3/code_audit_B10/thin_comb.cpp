// Curated by Paata Ivanisvili
// TRUE Leja process (tau=1) on a set K_h as in constructor_B10, Section 2, for K_0=[-2,2]: q = xi^N exp(H(z)-m), z=xi+1/xi, H = C2 - sum D_c s^2/(s^2+(z-c)^2) (three wells),
// body {|q|<=e^-a}, teeth {log q = 2 pi i l - s, 0<=s<=a}.  usage: thin_comb N a m seed mode    mode 0: true Leja from tip nr. seed;  mode 1: maxima for many arbitrary visited sets.
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <complex>
#include <vector>
#include <random>
#include <algorithm>
#include <string>
using namespace std; typedef complex<double> C;
int N; double m,C2=9,sw=.08; double wc[3]={-1.1,.25,1.3},D[3]={9,8.2,7.4};
C H(C z){C h=C2;for(int i=0;i<3;i++)h-=D[i]*sw*sw/(sw*sw+(z-wc[i])*(z-wc[i]));return h;}
C dH(C z){C h=0;for(int i=0;i<3;i++){C u=z-wc[i],d=sw*sw+u*u;h+=D[i]*sw*sw*2.*u/(d*d);}return h;}
C point(C Z,C L){for(int it=0;it<60;it++){C x=exp(L),z=x+1./x,f=double(N)*L+H(z)-m-Z,d=double(N)+dH(z)*(x-1./x);C st=f/d;L-=st;if(abs(st)<1e-15)break;}return L;}
int main(int c,char**v){N=atoi(v[1]);double a=atof(v[2]);m=atof(v[3]);int seed=atoi(v[4]),mode=atoi(v[5]);mt19937 R(seed);
 vector<double> ds={0,.1,.3,.6,1,1.6,2.4,3.4};for(double s=4.5;s<a-.3;s+=1.2)ds.push_back(s);while(ds.back()>a-.05)ds.pop_back();ds.push_back(a);int T=ds.size(),B=5,P=T+B;long G=(long)N*P;vector<double>x(G),y(G),L(G,0.),dep(G),lq(G),ell(G);
 double mxH=-1e9,mnH=1e9;C Lg=0;
 for(int l=0;l<N;l++)for(int k=0;k<P;k++){C Z=k<T?C(-ds[k],2*M_PI*l):C(-a,2*M_PI*(l+(k-T+1)/double(B+1)));C g=C((m+Z.real())/N,Z.imag()/N);C z0=exp(g)+exp(-g);g=(m+Z-H(z0))/double(N);C w=point(Z,g),z=exp(w)+exp(-w);long i=(long)l*P+k;x[i]=z.real();y[i]=z.imag();dep[i]=k<T?ds[k]:-1;lq[i]=log(abs(exp(Z)-1.));ell[i]=H(z).real();mxH=max(mxH,ell[i]);mnH=min(mnH,ell[i]);}
 // identity check: -sum log|z-x_l| = Re H - log|q-1| + const
 {double lo=1e9,hi=-1e9;for(int t=0;t<400;t++){long i=(long)(R()%N)*P+1+R()%(P-1);double s=0;for(int l=0;l<N;l++){double p=x[i]-x[(long)l*P],q=y[i]-y[(long)l*P];s-=.5*log(p*p+q*q);}double d=s-(ell[i]-lq[i]);lo=min(lo,d);hi=max(hi,d);}printf("N=%d a=%.1f m=%.0f: Re H in [%.2f,%.2f]; oscillation of -log|w|-(Re H-log|q-1|): %.1e\n",N,a,m,mnH,mxH,hi-lo);}
 auto add=[&](long j,double sg){double X=x[j],Y=y[j];
  #pragma omp simd
  for(long i=0;i<G;i++){double p=x[i]-X,q=y[i]-Y;L[i]+=sg*.5*log(p*p+q*q+1e-300);}};
 auto near=[&](long im,vector<char>&un){int l=im/P,d=0;for(;d<=N/2;d++)if(un[(l+d)%N]||un[(l-d+N)%N])break;return d;};
 if(mode==0){vector<char>un(N,1);int left=N,sec=0,t=0;long j=(long)(seed*7919%N)*P;un[j/P]=0;left--;int mind=1<<30;
  while(sec<14){add(j,1);t++;long im=max_element(L.begin(),L.end())-L.begin();if(im%P==0&&un[im/P]){un[im/P]=0;left--;j=im;continue;}
   int d=left?near(im,un):-1;int w=0;for(int i=1;i<3;i++)if(fabs(x[im]-wc[i])<fabs(x[im]-wc[w]))w=i;if(d>=0)mind=min(mind,d);
   if(sec<14)printf("  second visit %2d at t=%d: %s, dist to well %d centre %.3f (width %.2f), l=Re H %.2f, unvisited tips %d, nearest unvisited tip %d spacings away\n",sec,t,im%P<T?(im%P==0?"VISITED TIP?":"tooth"):"body",w,fabs(x[im]-wc[w]),sw,ell[im],left,d);sec++;j=im;}
  printf("  smallest distance of a non-tip maximum from an unvisited tip: %d spacings (-: none left)\n",mind==1<<30?-1:mind);}
 else if(mode==2){// targeted: all tips visited except a group of cnt tips starting dd spacings from the centre of the deepest reachable well; where is the maximum?
  int lw=0;for(int l=0;l<N;l++)if(y[(long)l*P]>0&&fabs(x[(long)l*P]-wc[0])<fabs(x[(long)lw*P]-wc[0]))lw=l;fill(L.begin(),L.end(),0.);for(int l=0;l<N;l++)add((long)l*P,1);
  for(int cnt:{1,2,5}){int first=-1;string r;for(int dd=0;dd<=N/12;dd++){vector<char>un(N,0);for(int q=0;q<cnt;q++){int l=(lw+dd+q)%N;un[l]=1;add((long)l*P,-1);}long im=max_element(L.begin(),L.end())-L.begin();bool ok=im%P==0&&un[im/P];if(!ok&&first<0)first=dd;if(!ok&&dd<first)first=dd;
    for(int q=0;q<cnt;q++){int l=(lw+dd+q)%N;add((long)l*P,1);}if(first>=0&&dd>first+3)break;}
   if(first<0)printf("  %d unvisited tip(s) dd spacings from the well centre, all others visited: maximum at an unvisited tip for ALL tested dd <= %d\n",cnt,N/12);else printf("  %d unvisited tip(s) dd spacings from the well centre, all others visited: first failure (maximum elsewhere) at dd = %d\n",cnt,first);}}
 else{int bad=0,tot=0,nt=0,mind=1<<30;for(int run=0;run<atoi(v[6]);run++){fill(L.begin(),L.end(),0.);vector<char>un(N,1);int kind=R()%5,cen=R()%N,wid=1+R()%(N/4),nu;double pr=(R()%1000)/1000.;
   for(int l=0;l<N;l++){int e=abs(l-cen);e=min(e,N-e);bool u=kind==0?(R()%1000<1000*pr):kind==1?e<wid:kind==2?e>=wid:kind==3?(e<wid&&R()%2):(l%(2+wid%7)!=0&&e<wid*2);un[l]=u;}
   nu=count(un.begin(),un.end(),1);if(nu==0||nu==N)continue;for(int l=0;l<N;l++)if(!un[l])add((long)l*P,1);long im=max_element(L.begin(),L.end())-L.begin();tot++;if(im%P==0&&un[im/P])continue;nt++;int d=near(im,un);mind=min(mind,d);if(d<30)bad++;}
  printf("  arbitrary visited sets: %d tested, maximum not at an unvisited tip in %d, of these within 30 spacings of an unvisited tip: %d; smallest distance %d\n",tot,nt,bad,mind==1<<30?-1:mind);}
}
