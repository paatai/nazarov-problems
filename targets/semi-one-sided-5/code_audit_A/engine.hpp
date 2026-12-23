// Curated by Paata Ivanisvili
// cost_mu(K) from the definition: v = x/|x|^2, x = C_0 - (projection of C_0 on span{C_k, k in K}), C_k = sum_{i<=k} conj(delta(k-i)) z^i. Own code.
#pragma once
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <vector>
#include <algorithm>
#include <random>
#include <functional>
typedef long double R;
struct C { R r, i; C(R a=0, R b=0):r(a),i(b){} };
static inline C operator+(C a, C b){return C(a.r+b.r,a.i+b.i);} static inline C operator-(C a, C b){return C(a.r-b.r,a.i-b.i);}
static inline C operator*(C a, C b){return C(a.r*b.r-a.i*b.i,a.r*b.i+a.i*b.r);} static inline C operator*(R s, C a){return C(s*a.r,s*a.i);}
static inline C conj(C a){return C(a.r,-a.i);} static inline R nrm(C a){return a.r*a.r+a.i*a.i;}
const R PI2 = 6.283185307179586476925286766559L;
struct Eng {
  std::vector<C> del, v; std::vector<std::vector<C>> Q; R cost2;
  // atoms: angle th[j], mass ms[j]
  void solve(const std::vector<R>&th, const std::vector<R>&ms, const std::vector<int>&K){
    int m = K.empty()?0:K.back(), J = th.size(), n = K.size(); std::vector<C> mu(m+1); del.assign(m+1, C());
    for(int j=0;j<J;j++){ C w(cosl(th[j]),-sinl(th[j])), p(1,0); for(int q=1;q<=m;q++){ p = p*w; mu[q] = mu[q]+ms[j]*p; } }
    del[0] = C(1,0); for(int q=1;q<=m;q++){ C s; for(int j=1;j<=q;j++) s = s+(R)j*(mu[j]*del[q-j]); del[q] = (-(R)2/q)*s; }
    Q.assign(n, std::vector<C>());
    for(int a=0;a<n;a++){ int k = K[a]; std::vector<C> u(m+1); for(int i=0;i<=k;i++) u[i] = conj(del[k-i]);
      for(int pass=0;pass<2;pass++) for(int b=0;b<a;b++){ C s; int kb = K[b]; for(int i=0;i<=kb;i++) s = s+u[i]*conj(Q[b][i]); for(int i=0;i<=kb;i++) u[i] = u[i]-s*Q[b][i]; }
      R z = 0; for(int i=0;i<=k;i++) z += nrm(u[i]); z = 1/sqrtl(z); for(int i=0;i<=k;i++) u[i] = z*u[i]; Q[a] = u; }
    std::vector<C> x(m+1); x[0] = C(1,0);
    for(int pass=0;pass<3;pass++) for(int b=n-1;b>=0;b--){ C s; int kb = K[b]; for(int i=0;i<=kb;i++) s = s+x[i]*conj(Q[b][i]); for(int i=0;i<=kb;i++) x[i] = x[i]-s*Q[b][i]; }
    R z = 0; for(int i=0;i<=m;i++) z += nrm(x[i]); cost2 = 1/z; v.resize(m+1); for(int i=0;i<=m;i++) v[i] = cost2*x[i];
  }
  void at(R th, R&w, R&dw){ // |v|^2 and its derivative in the angle
    C e(cosl(th),sinl(th)), s, d; for(int k=(int)v.size()-1;k>=0;k--){ d = d*e+(R)k*C(0,0)+C(0,0); s = s*e+v[k]; }
    C p(1,0); d = C(); for(size_t k=0;k<v.size();k++){ d = d+(R)k*(C(0,1)*(v[k]*p)); p = p*e; } w = nrm(s); dw = 2*(s.r*d.r+s.i*d.i); }
};
static void Eq(int n, R M, std::vector<R>&E){ E.assign(n+1,0); E[0]=1; R s=0,t=0; for(int q=1;q<=n;q++){ s+=E[q-1]; t+=s; E[q]=2*M*t/q; } }
static R D2(int n, R M){ std::vector<R> E; Eq(n,M,E); R s=0; for(R e:E) s+=e*e; return s; }
static R invD(int n, R s){ if(s<=1) return 0; R lo=0,hi=1; while(D2(n,hi)<s) hi*=2; for(int i=0;i<200&&hi-lo>1e-19L*hi;i++){ R c=(lo+hi)/2; (D2(n,c)<s?lo:hi)=c; } return (lo+hi)/2; } // t with D(t,n)^2 = s
static R Psi(int n, R s){ // Psi_n(s): t with D2(n,t) = s, then (sum E)^2
  if(s<=1) return 1; R lo=0,hi=1; while(D2(n,hi)<s) hi*=2; for(int i=0;i<200&&hi-lo>1e-19L*hi;i++){ R c=(lo+hi)/2; (D2(n,c)<s?lo:hi)=c; } std::vector<R> E; Eq(n,(lo+hi)/2,E); R a=0; for(R e:E) a+=e; return a*a; }
// objective and gradient; variables: u_j (masses M e^{u_j}/sum), th_j
struct Prob { R B=1; int mode; R M; std::vector<int> K; R logD; Eng e;
  Prob(int md, R M_, const std::vector<int>&K_):mode(md),M(M_),K(K_){ logD = .5L*logl(D2(K.size(),M)); }
  void split(const std::vector<R>&x, std::vector<R>&th, std::vector<R>&ms){ int J=x.size()/2; th.resize(J); ms.resize(J); if(mode==3||mode==4){ for(int j=0;j<J;j++){ ms[j]=expl(x[j]); th[j]=x[J+j]; } return; } R mx=-1e300L; for(int j=0;j<J;j++) mx=std::max(mx,x[j]); R s=0; for(int j=0;j<J;j++){ ms[j]=expl(x[j]-mx); s+=ms[j]; th[j]=x[J+j]; } for(int j=0;j<J;j++) ms[j]*=M/s; }
  R val(const std::vector<R>&x){ std::vector<R> th,ms; split(x,th,ms); e.solve(th,ms,K); if(mode==0) return .5L*logl(e.cost2)-logD;
    if(mode==3){ R s=0; for(R w:ms) s+=w; return invD(K.size(),e.cost2)-s; } // mode 3: W = t - mu(T), D(t,n) = cost; Conjecture X says W <= 0
    if(mode==5){ int k=K.back(); R n2=0,s=0; for(int i=0;i<k;i++) n2+=nrm(e.del[i]); for(size_t j=0;j<th.size();j++){ C w(cosl(th[j]),sinl(th[j])),p(1,0),t; for(int i=0;i<k;i++){ t=t+(1-(R)i/k)*(e.del[i]*p); p=p*w; } s+=ms[j]*nrm(t); } return logl(s/M/n2); } // mode 5: log of int |W_k/k|^2 dmubar / sum_{i<k} |delta(i)|^2 for K = {k}
    if(mode==4){ R m=0,s=0,w,d; for(size_t j=0;j<th.size();j++){ e.at(th[j],w,d); s+=ms[j]*w; m+=ms[j]; } R def=B*K.size()-.5L*logl(e.cost2); return s/m/e.cost2-1-(def>0?20*def*def+def:0); } // mode 4: U - 1 = int |v|^2 dmubar / |v|^2 - 1 under the condition cost >= e^{B|K|} (penalty)
    R s=0,w,d; for(size_t j=0;j<th.size();j++){ e.at(th[j],w,d); s+=ms[j]*w; } s/=M; R c=e.cost2; if(mode==1) return .5L*logl(s/Psi(K.size(),c));
    if(c<1+1e-9L) return -1; return (s-c)/(Psi(K.size(),c)-c)-1; } // mode 2: T - 1, where T = (int |v|^2 dmubar - |v|^2)/(Psi_n(|v|^2) - |v|^2); (S) says T <= 1
  R grad(const std::vector<R>&x, std::vector<R>&g){ int J=x.size()/2; g.assign(2*J,0); R f=val(x); if(mode==0){ std::vector<R> th,ms; split(x,th,ms); std::vector<R> w(J),d(J); R wb=0; for(int j=0;j<J;j++){ e.at(th[j],w[j],d[j]); wb+=ms[j]*w[j]/M; } for(int j=0;j<J;j++){ g[j]=ms[j]*(w[j]-wb)/e.cost2; g[J+j]=ms[j]*d[j]/e.cost2; } }
    else if(mode==3){ std::vector<R> th,ms; split(x,th,ms); R w,d,ps=Psi(K.size(),e.cost2)-e.cost2; if(ps<1e-12L) return f; for(int j=0;j<J;j++){ e.at(th[j],w,d); g[j]=ms[j]*((w-e.cost2)/ps-1); g[J+j]=ms[j]*d/ps; } }
    else { std::vector<R> y=x; const R h=1e-6L; for(int j=0;j<2*J;j++){ y[j]=x[j]+h; R a=val(y); y[j]=x[j]-h; R b=val(y); y[j]=x[j]; g[j]=(a-b)/2/h; } }
    return f; }
  R maximize(std::vector<R>&x, int its){ int N=x.size(); std::vector<R> g,g2,H(N*N,0),p(N),y(N),xn(N); for(int i=0;i<N;i++) H[i*N+i]=.3L; R f=grad(x,g);
    for(int it=0;it<its;it++){ R gp=0,pm=0; for(int i=0;i<N;i++){ p[i]=0; for(int j=0;j<N;j++) p[i]+=H[i*N+j]*g[j]; gp+=g[i]*p[i]; pm=std::max(pm,fabsl(p[i])); } if(gp<=0){ for(int i=0;i<N;i++) for(int j=0;j<N;j++) H[i*N+j]=i==j?.3L:0; gp=0; pm=0; for(int i=0;i<N;i++){ p[i]=.3L*g[i]; gp+=g[i]*p[i]; pm=std::max(pm,fabsl(p[i])); } }
      if(gp<1e-24L) break; R s=pm>.7L?.7L/pm:1, fn=0; bool ok=false; for(int b=0;b<40;b++){ for(int i=0;i<N;i++) xn[i]=x[i]+s*p[i]; fn=val(xn); if(fn>=f+1e-4L*s*gp){ ok=true; break; } s*=.4L; } if(!ok) break;
      grad(xn,g2); R sy=0; std::vector<R> S(N); for(int i=0;i<N;i++){ S[i]=xn[i]-x[i]; y[i]=g[i]-g2[i]; sy+=S[i]*y[i]; } R df=fn-f; x=xn; f=fn; g=g2; if(sy>1e-22L){ std::vector<R> Hy(N,0); R yHy=0; for(int i=0;i<N;i++){ for(int j=0;j<N;j++) Hy[i]+=H[i*N+j]*y[j]; yHy+=y[i]*Hy[i]; } for(int i=0;i<N;i++) for(int j=0;j<N;j++) H[i*N+j]+=(1+yHy/sy)*S[i]*S[j]/sy-(Hy[i]*S[j]+S[i]*Hy[j])/sy; }
      for(int i=0;i<N/2;i++) if(x[i]<-40) x[i]=-40; if(df<1e-15L) break; }
    return f; }
};
