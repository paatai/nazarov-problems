// Curated by Paata Ivanisvili
// B15, Sections 1 and 2 in miniature: TRUE Leja process (tau=1) on a closed Jordan domain K_h with WEDGE teeth over a THICK set K_0.
// K_0 = filled ellipse {|xi|<=e^del}, z=xi+1/xi (half thickness 2 sinh(del)); g_0 = log|xi|-del;
// q = (xi e^-del)^N exp(H(z)-m),  H = C2 - sum_c D_c s^2/(s^2+(z-c)^2): three wells whose sites c are INTERIOR points of K_0.
// K_h = {|q|<=e^-a} u wedges {log q = 2 pi i l - s + i y, 0<=s<=a, |y|<=th*s}.   w = e^-H (q-1) up to the correction J (not used: the nodes are the exact zeros of q-1).
// optional arguments 8, 9: offset number of the first point (0 = tip; else a point on a wedge side or on the body), factor for the depth of the wells (0 = no wells)
// usage: wedge_leja N a m del th seed mode     mode 0: Leja sequence from tip nr. seed;  mode 2: targeted attack on the local lemma (1, 2, 5 unvisited tips near a well)
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <complex>
#include <vector>
#include <algorithm>
using namespace std; typedef complex<double> C;
int N; double m,del,C2=9,sw=.08; double wc[3]={-1.1,.25,1.3},D[3]={9,8.2,7.4};
C H(C z){C h=C2;for(int i=0;i<3;i++)h-=D[i]*sw*sw/(sw*sw+(z-wc[i])*(z-wc[i]));return h;}
C dH(C z){C h=0;for(int i=0;i<3;i++){C u=z-wc[i],d=sw*sw+u*u;h+=D[i]*sw*sw*2.*u/(d*d);}return h;}
C solve(C Z){C g((m+Z.real())/N+del,Z.imag()/N),L=g;C z0=exp(g)+exp(-g);L=(m+Z-H(z0))/double(N)+del;
  for(int it=0;it<80;it++){C x=exp(L),z=x+1./x,f=double(N)*(L-del)+H(z)-m-Z,d=double(N)+dH(z)*(x-1./x);C st=f/d;L-=st;if(abs(st)<1e-15)break;}return L;}
int main(int c,char**v){N=atoi(v[1]);double a=atof(v[2]);m=atof(v[3]);del=atof(v[4]);double th=atof(v[5]);int seed=atoi(v[6]),mode=atoi(v[7]),off0=c>8?atoi(v[8]):0;if(c>9){double f=atof(v[9]);for(double&q:D)q*=f;}
  vector<double> ds={.03,.1,.3,.6,1,1.6,2.3};for(double s=3.2;s<a-.3;s+=1.1)ds.push_back(s);while(ds.back()>a-.05)ds.pop_back();ds.push_back(a);
  vector<C> off={C(0,0)};for(double s:ds){off.push_back(C(-s,th*s));if(th>0)off.push_back(C(-s,-th*s));}int T=off.size();
  int B=5;for(int k=1;k<=B;k++)off.push_back(C(-a,th*a+(2*M_PI-2*th*a)*k/(B+1.)));int P=off.size();long G=(long)N*P;
  vector<double>x(G),y(G),L(G,0.),ell(G),lq(G);double res=0;
  for(int l=0;l<N;l++)for(int k=0;k<P;k++){C Z=off[k]+C(0,2*M_PI*l);C w=solve(Z),z=exp(w)+exp(-w);long i=(long)l*P+k;x[i]=z.real();y[i]=z.imag();ell[i]=H(z).real();lq[i]=log(abs(exp(Z)-1.));
    C f=double(N)*(w-del)+H(z)-m-Z;res=max(res,abs(f));}
  {double lo=1e9,hi=-1e9;srand(7);for(int t=0;t<300;t++){long i=(long)(rand()%N)*P+1+rand()%(P-1);double s=0;for(int l=0;l<N;l++){double p=x[i]-x[(long)l*P],q=y[i]-y[(long)l*P];s-=.5*log(p*p+q*q);}double d=s-(ell[i]-lq[i]);lo=min(lo,d);hi=max(hi,d);}
   double ty=0;for(int l=0;l<N;l++)ty=max(ty,fabs(y[(long)l*P]));
   printf("N=%d a=%.0f m=%.0f del=%.3f (half thickness of K_h %.3f, width of the wells %.2f) th0=%.2f: residual %.0e, oscillation of -log|w|-(Re H-log|q-1|) on K_h: %.1e\n",N,a,m,del,ty,sw,th,res,hi-lo);}
  auto add=[&](long j,double sg){double X=x[j],Y=y[j];
   #pragma omp simd
   for(long i=0;i<G;i++){double p=x[i]-X,q=y[i]-Y;L[i]+=sg*.5*log(p*p+q*q+1e-300);}};
  auto near=[&](long im,vector<char>&un){int l=im/P,d=0;for(;d<=N/2;d++)if(un[(l+d)%N]||un[(l-d+N)%N])break;return d;};
  if(mode==0){vector<char>un(N,1);int left=N,sec=0,t=0,mind=1<<30,far=0;long j=(long)(seed*7919L%N)*P+off0;if(off0==0){un[j/P]=0;left--;}else printf("  first point is NOT a tip: 𝓏-offset (%.2f,%.2f) from tip %ld\n",off[off0].real(),off[off0].imag(),j/P);
   while(sec<12){add(j,1);t++;long im=max_element(L.begin(),L.end())-L.begin();if(im%P==0&&un[im/P]){un[im/P]=0;left--;j=im;continue;}
    int d=left?near(im,un):-1,w=0;for(int i=1;i<3;i++)if(fabs(x[im]-wc[i])<fabs(x[im]-wc[w]))w=i;if(d>=0)mind=min(mind,d);double dc=hypot(x[im]-wc[w],y[im]);if(dc>sw)far++;
    printf("  second visit %2d at t=%d: %s, distance to site %d: %.3f, side %c, unvisited tips %d, nearest one %d spacings away\n",sec,t,im%P<T?(im%P==0?"VISITED TIP?":"wedge side"):"body",w,dc,y[im]>0?'+':'-',left,d);sec++;j=im;}
   printf("  summary: smallest distance of a non-tip maximum from an unvisited tip %d spacings; second visits farther than the well width from a site: %d\n",mind==1<<30?-1:mind,far);}
  else{int lw=0;for(int l=0;l<N;l++)if(y[(long)l*P]>0&&fabs(x[(long)l*P]-wc[0])<fabs(x[(long)lw*P]-wc[0]))lw=l;for(int l=0;l<N;l++)add((long)l*P,1);
   for(int cnt:{1,2,5}){int first=-1;for(int dd=0;dd<=N/12;dd++){vector<char>un(N,0);for(int q=0;q<cnt;q++){int l=(lw+dd+q)%N;un[l]=1;add((long)l*P,-1);}long im=max_element(L.begin(),L.end())-L.begin();bool ok=im%P==0&&un[im/P];if(!ok&&first<0)first=dd;
     for(int q=0;q<cnt;q++)add((long)((lw+dd+q)%N)*P,1);if(first>=0&&dd>first+2)break;}
    if(first<0)printf("  %d unvisited tip(s) dd spacings from the site, all others visited: maximum at an unvisited tip for all dd <= %d\n",cnt,N/12);else printf("  %d unvisited tip(s) dd spacings from the site, all others visited: first maximum elsewhere at dd = %d\n",cnt,first);}}
}
