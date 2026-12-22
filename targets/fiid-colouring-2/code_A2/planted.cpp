// Curated by Paata Ivanisvili
// Numerical experiment for Section 5 of constructor_A2.md (not part of any proof): the planted free q-colouring of T_d with side information.
//   usage: planted d q law N T t_1 t_2 ...   (law 1: erasures, each vertex revealed with probability t; law 0: Gaussian channel)
// Output: probability of the right colour with free start and with the true colours at the start ("rec"), growth factor (d-1)*E|influence|^2 per step
// ("L2", weighted by the influence along the path) and the same for the total variation norm ("L1").
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <vector>
#include <random>
#include <algorithm>
using namespace std; typedef mt19937_64 RNG; int q,B,law; double t;
static inline double U(RNG&R){ return ((R()>>11)+0.5)*(1.0/9007199254740992.0); }
struct M{ float p[8]; };
void fieldinit(RNG&R,int s,double*h){ static normal_distribution<double> G; for(int a=0;a<q;a++)h[a]=0; if(law==0){ for(int a=0;a<q;a++) h[a]=sqrt(t)*G(R)+(a==s?t:0);} else if(U(R)<t){ for(int a=0;a<q;a++) if(a!=s) h[a]=-1e9; } }
// child with true colour c: message from population (true colour 0) with a random permutation taking 0 to c
void child(RNG&R,const M&m,int c,double*p){ int perm[8]; int k=0; for(int a=0;a<q;a++) if(a!=c) perm[++k]=a; perm[0]=c; for(int i=q-1;i>1;i--){int j=1+R()%i; swap(perm[i],perm[j]);} for(int a=0;a<q;a++) p[perm[a]]=m.p[a]; }
int main(int c,char**v){ int d=atoi(v[1]); q=atoi(v[2]); law=atoi(v[3]); int N=atoi(v[4]),T=atoi(v[5]); B=d-1; RNG R(7); for(int z=6;z<c;z++){ t=atof(v[z]); vector<M> P[2]; double ov[2];
    for(int w=0;w<2;w++){ P[w].resize(N); for(auto&m:P[w]) for(int a=0;a<q;a++) m.p[a]= w==0?1.0/q:(a==0); vector<M> Q(N); double h[8],p[8]; double o=0; for(int it=0;it<T;it++){ o=0; for(int i=0;i<N;i++){ fieldinit(R,0,h); for(int j=0;j<B;j++){ int cc=1+R()%(q-1); child(R,P[w][R()%N],cc,p); for(int a=0;a<q;a++) h[a]+=log(max(1e-300,1-p[a])); } double mx=*max_element(h,h+q),s=0; for(int a=0;a<q;a++){h[a]=exp(h[a]-mx);s+=h[a];} for(int a=0;a<q;a++)Q[i].p[a]=h[a]/s; o+=Q[i].p[0]; } swap(P[w],Q); } ov[w]=o/N; }
    double res[2]; for(int mode=0;mode<2;mode++){ // tagged chains with perturbation y of the child's message (sum zero)
      int A=min(N,60000); vector<M> X(A),Y(A); for(int i=0;i<A;i++){ X[i]=P[0][R()%N]; double g[8],m=0; for(int a=0;a<q;a++){g[a]=U(R)-.5;} for(int a=0;a<q;a++)m+=g[a]*X[i].p[a]; for(int a=0;a<q;a++)Y[i].p[a]=X[i].p[a]*(g[a]-m); }
      auto norm=[&](const M&x,const M&y){ double s=0; if(mode==0){ for(int a=0;a<q;a++) if(x.p[a]>1e-12) s+=y.p[a]*(double)y.p[a]/x.p[a]; } else for(int a=0;a<q;a++) s+=fabs(y.p[a]); return s; };
      double lam=0; int cn=0; for(int it=0;it<30;it++){ vector<double> n0(A); double tot=0; for(int i=0;i<A;i++){n0[i]=norm(X[i],Y[i]);tot+=n0[i];} if(!(tot>0)){lam=0;cn=1;break;} // resample proportional to n0, normalise
          vector<M> X2(A),Y2(A); double u=U(R),acc=0; int k=0; for(int i=0;i<A;i++){ double target=(i+u)/A*tot; while(acc+n0[k]<target&&k<A-1){acc+=n0[k];k++;} X2[i]=X[k]; double sc= mode==0? 1/sqrt(n0[k]):1/n0[k]; for(int a=0;a<q;a++)Y2[i].p[a]=Y[k].p[a]*sc; }
          double g=0; double h[8],p[8]; for(int i=0;i<A;i++){ int s=1+R()%(q-1); // child true colour 0, parent true colour s
              fieldinit(R,s,h); double gp[8]; for(int a=0;a<q;a++){ double om=max(1e-300,1-(double)X2[i].p[a]); h[a]+=log(om); gp[a]= X2[i].p[a]>1-1e-7?0:-Y2[i].p[a]/om; } for(int j=0;j<B-1;j++){ int cc=R()%(q-1); if(cc>=s)cc++; child(R,P[0][R()%N],cc,p); for(int a=0;a<q;a++) h[a]+=log(max(1e-300,1-p[a])); }
              double mx=*max_element(h,h+q),ss=0; for(int a=0;a<q;a++){h[a]=exp(h[a]-mx);ss+=h[a];} double m=0; for(int a=0;a<q;a++){h[a]/=ss;m+=h[a]*gp[a];} M nx,ny; // relabel s->0
              for(int a=0;a<q;a++){ int b= a==s?0:(a==0?s:a); nx.p[b]=h[a]; ny.p[b]=h[a]*(gp[a]-m);} g+=norm(nx,ny); X[i]=nx;Y[i]=ny; }
          if(it>=12){lam+=g/A*B;cn++;} } res[mode]=lam/cn; }
    printf("d=%d q=%d law %d t=%.3f: P(correct) free %.4f rec %.4f %s  L2 %.4f  L1 %.4f\n",d,q,law,t,ov[0],ov[1],fabs(ov[0]-ov[1])>0.004?"DIFFERENT":"",res[0],res[1]); fflush(stdout); } }
