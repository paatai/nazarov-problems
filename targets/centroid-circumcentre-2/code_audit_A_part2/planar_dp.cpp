// Curated by Paata Ivanisvili
// Numerical attack on Proposition A of constructor_A_part2.md (N121) in one half-plane; no proof uses this file and no weight is used here.
// For given (d,sigma,a) the ratio J(M)/V(M), J = int F(u,rho_M(u)) cos^m u du, V = int rho_M(u)^d cos^m u du, is maximized over ALL convex sets M in the unit half disc
// that contain [0,1]x{0} and have their vertices on a polar grid (arcs of the unit circle are allowed): dynamic programming over edges, convexity = increasing direction angles, Dinkelbach iteration.
// Proposition A needs: the maximum is < 0 for a < 1 (and tends to 0 at (sigma,a) = (0,1)).
#include <cstdio>
#include <cmath>
#include <vector>
#include <algorithm>
#include <cstdlib>
using namespace std; typedef double D; const D PI=acos(-1.0);
struct Par{int d; D eta,kap,k,c,sg,a,u0,tau; bool plain;};
D ip(D x,int n){D r=1; while(n){if(n&1)r*=x; x*=x; n>>=1;} return r;}
D CC(int k,D u){return k==0?u:k==1?sin(u):(ip(cos(u),k-1)*sin(u)+(k-1)*CC(k-2,u))/k;}
Par mk(int d,D sg,D a,bool plain){D lo=.01,hi=1.4; for(int i=0;i<100;i++){D t=(lo+hi)/2; D e=CC(d-1,t)-cos(t)*CC(d-2,t)-ip(cos(t),d)/(d*(d-1.0)); (e<0?lo:hi)=t;} Par p; p.d=d; p.eta=cos(lo); p.kap=sin(lo); p.k=((d-1)*p.kap+1)/p.eta; p.c=d*p.eta/(d+1); p.sg=sg; p.a=a; p.tau=sqrt(a*a-sg*sg); p.u0=asin(sg/a); p.plain=plain; return p;}
D F(const Par&p,D u,D r){D Y=p.sg*sin(u)+p.tau*cos(u), h=ip(r,p.d)*(r*Y-p.eta); if(p.plain) return h; D ch=(sin(u)-p.sg*Y)/sqrt(max(1-Y*Y,1e-14)); D v=(1+ch)*h; if(Y>p.eta&&r*Y>p.c){D hm=ip(p.c/Y,p.d)*(p.c-p.eta); v-=(ch+p.k*p.sg)*(Y-p.eta)*(h-hm)/(Y-p.eta-hm);} return v;}
struct Node{D chi,r,x,y; int i;}; struct Edge{int from,to; D phi,J,V,best,bV; int prev;};
D solve(const Par&p,int nu,const vector<D>&rad,int nf,vector<pair<D,D>>*shape,D*wJ){int m=p.d-2; vector<D> ch; for(int i=0;i<=nu;i++) ch.push_back(PI*i/nu); 
  auto add=[&](D x){if(x>0&&x<PI) ch.push_back(x);}; D th=p.a>p.eta?acos(p.eta/p.a):0; if(p.a>p.eta){for(int j=-4;j<=4;j++) add(PI/2-(p.u0+th*j/4.0)); D h=p.eta-p.sg/p.d; if(p.a>h){add(PI/2-(p.u0+acos(h/p.a))); add(PI/2-(p.u0-acos(h/p.a)));}} sort(ch.begin(),ch.end()); vector<D> c2; for(D x:ch) if(c2.empty()||x-c2.back()>1e-6) c2.push_back(x); ch=c2; int n=ch.size();
  vector<Node> N; N.push_back({0,1,1,0,0}); for(int i=1;i<n;i++) for(D r:rad) N.push_back({ch[i],r,r*cos(ch[i]),r*sin(ch[i]),i});
  // fine quadrature nodes: nf Gauss-3 panels in every sector between neighbouring rays
  static const D gx[3]={0.5-sqrt(.15),0.5,0.5+sqrt(.15)},gw[3]={5./18,8./18,5./18}; vector<D> qx,qw; vector<int> st(n,0); for(int i=0;i+1<n;i++){st[i]=qx.size(); int k=max(1,(int)ceil((ch[i+1]-ch[i])/(PI/nf))); for(int s=0;s<k;s++)for(int g=0;g<3;g++){D w=(ch[i+1]-ch[i])/k; qx.push_back(ch[i]+w*(s+gx[g])); qw.push_back(w*gw[g]);}} st[n-1]=qx.size();
  int Q=qx.size(); vector<D> cm(Q),Y(Q),chv(Q),hm(Q); for(int q=0;q<Q;q++){D u=PI/2-qx[q]; cm[q]=ip(max(cos(u),0.0),m)*qw[q];}
  vector<Edge> E; vector<vector<int>> in(N.size()),out(N.size()); 
  for(size_t A=0;A<N.size();A++) for(size_t B=A+1;B<N.size();B++) if(N[B].i>N[A].i){ if(N[B].chi-N[A].chi>=PI-1e-9) continue; D x=N[B].x-N[A].x,y=N[B].y-N[A].y; D f=atan2(y,x); if(f<0) f+=2*PI; bool arc=N[A].r==1&&N[B].r==1&&N[B].i==N[A].i+1; D J=0,V=0,cr=N[A].x*N[B].y-N[A].y*N[B].x; for(int q=st[N[A].i];q<st[N[B].i];q++){D c=cos(qx[q]),s=sin(qx[q]); D r=arc?1.0:cr/((N[B].y-N[A].y)*c-(N[B].x-N[A].x)*s); r=min(r,1.0); J+=F(p,PI/2-qx[q],r)*cm[q]; V+=ip(r,p.d)*cm[q];} E.push_back({(int)A,(int)B,f,J,V,0,0,-1}); in[B].push_back(E.size()-1); out[A].push_back(E.size()-1);}
  for(auto&v:in) sort(v.begin(),v.end(),[&](int a,int b){return E[a].phi<E[b].phi;});
  D lam=-1; D ratio=-9; for(int it=0;it<30;it++){ // maximize J - lam V
    D bb=-1e300; int be=-1; for(size_t v=0;v<N.size();v++){ vector<int>&I=in[v]; vector<int> pre(I.size()); for(size_t j=0;j<I.size();j++) pre[j]=(j==0||E[I[j]].best>E[pre[j-1]].best)?I[j]:pre[j-1]; 
      for(int o:out[v]){Edge&e=E[o]; e.best=e.J-lam*e.V; e.bV=e.V; e.prev=-1; if(v!=0){size_t k=upper_bound(I.begin(),I.end(),e.phi+1e-12,[&](D f,int b){return f<E[b].phi;})-I.begin(); if(k==0){e.best=-1e300; continue;} Edge&g=E[pre[k-1]]; if(g.best<-1e299){e.best=-1e300; continue;} e.best+=g.best; e.bV+=g.bV; e.prev=pre[k-1];} if(e.best>bb){bb=e.best; be=o;}}}
    D J=bb+lam*E[be].bV; ratio=J/E[be].bV; if(shape){shape->clear(); int q=be; shape->push_back({N[E[q].to].chi,N[E[q].to].r}); while(q>=0){shape->push_back({N[E[q].from].chi,N[E[q].from].r}); q=E[q].prev;}} if(wJ) *wJ=J; if(ratio<=lam+1e-10) break; lam=ratio;}
  return ratio;}
int main(int c,char**v){int nu=c>1?atoi(v[1]):18; bool table=c>2; vector<D> rad={.1,.2,.3,.4,.5,.6,.7,.8,.88,.94,.97,1};
  printf("maximum of J/V over all convex sets with vertices on the grid (%d rays and up to 13 special rays, %zu radii); it must be < 0 for a < 1.  J uses F for sigma >= -sigma_1 and h for sigma <= -sigma_1.\n",nu,rad.size());
  if(table){ for(int d:{3,5,7,9}){D s1=d<9?.36:.27; Par q=mk(d,0,1,false); D k1=1/q.k,del=d*(1-q.eta); printf("d=%d, a = 1-1e-6:",d); for(D s:{-s1,-.2,-.1,-.05,-.02,-.01,0.,.01,.02,.05,.1,.2,k1*.97}) printf("  sigma=%.3f: %.6f",s,solve(mk(d,s,1-1e-6,false),nu,rad,90,nullptr,nullptr)); printf("  | h: sigma=%.3f: %.6f, sigma=%.3f: %.6f\n",-s1,solve(mk(d,-s1,1-1e-6,true),nu,rad,90,nullptr,nullptr),-.98*del,solve(mk(d,-.98*del,1-1e-6,true),nu,rad,90,nullptr,nullptr)); fflush(stdout);} return 0;}
  for(int d:{3,4,6,9}){D s1=d<9?.36:.27; Par q=mk(d,0,1,false); D del=d*(1-q.eta),k1=1/q.k; D worst=-9,ws=0,wa=0; int cnt=0; vector<D> S; for(int i=-6;i<=6;i++) S.push_back(i<0?i*s1/6:i*k1/6.2); for(D x:{-.03,-.01,.01,.03}) S.push_back(x);
    for(D s:S) for(D l:{1e-5,1e-3,.02,.1,.3,.6,.9}){D a=1-l*(1-q.eta); D r=solve(mk(d,s,a,false),nu,rad,90,nullptr,nullptr); cnt++; if(r>worst){worst=r;ws=s;wa=a;}}
    D w2=-9,w2s=0,w2a=0; for(int i=0;i<=4;i++) for(D l:{1e-5,.02,.1,.3,.6}){D s=-(s1+(del-s1)*i/4.05),a=1-l*(1-q.eta); D r=solve(mk(d,s,a,true),nu,rad,90,nullptr,nullptr); cnt++; if(r>w2){w2=r;w2s=s;w2a=a;}}
    vector<pair<D,D>> sh; D r0=solve(mk(d,0,1,false),nu,rad,90,&sh,nullptr); printf("d=%d: %d half-planes; largest ratio for F: %.6f at sigma=%.4f, a=%.6f; for h: %.5f at sigma=%.4f, a=%.6f; at (0,1): %.6f, maximizer (angle from e, radius):",d,cnt,worst,ws,wa,w2,w2s,w2a,r0); for(int i=(int)sh.size()-1;i>=0;i--) if(i==(int)sh.size()-1||i==(int)sh.size()-2||i==0) printf(" (%.4f,%.2f)",sh[i].first,sh[i].second); printf(" with an arc from the second point to pi minus this angle; pi/2-theta_0=%.4f\n",PI/2-acos(q.eta)); fflush(stdout);}
}
