// Curated by Paata Ivanisvili
// Search tool (floating point, heuristic; irrelevant for the proof): log-det barrier method for   min q'x  subject to  b-Ax in K,
// K = product of small positive semidefinite cones (upper triangle by columns, off-diagonal entries times sqrt 2) and half-lines.
// Structure: global variables and variables attached to the nodes 0..G of a grid; every cone involves global variables and at most two neighbouring nodes.
// compile: g++ -O3 -march=native -funroll-loops -shared -fPIC -o barrier.so barrier.cpp
#include <vector>
#include <cmath>
#include <cstring>
#include <algorithm>
#include <cstdio>
using namespace std; typedef double D; static const D R2=1.4142135623730951;
struct Cone{ int dim,ns,r0,p,ng,na,nb,node; vector<int> var,pos,ap,ar; vector<D> ax; };
static bool chol(D*A,int n){ for(int j=0;j<n;j++){ D*aj=A+j*n; for(int i=0;i<j;i++){ D s=aj[i]; D*ai=A+i*n; for(int k=0;k<i;k++) s-=aj[k]*ai[k]; aj[i]=s*ai[i]; } D s=aj[j]; for(int k=0;k<j;k++) s-=aj[k]*aj[k]; if(!(s>0)) return false; aj[j]=1.0/sqrt(s); } return true; } // lower factor, diagonal stored inverted
static void jacobi(D*A,int n,D*ev){ for(int sw=0;sw<30;sw++){ D off=0,dg=0; for(int i=0;i<n;i++){ dg+=A[i*n+i]*A[i*n+i]; for(int j=0;j<i;j++) off+=A[i*n+j]*A[i*n+j]; } if(off<=1e-20*(dg+1e-300)) break; for(int p=0;p<n;p++)for(int q=p+1;q<n;q++){ D a=A[p*n+q]; if(a==0) continue; D th=(A[q*n+q]-A[p*n+p])/(2*a),t=(th>=0?1:-1)/(fabs(th)+sqrt(th*th+1)),c=1/sqrt(t*t+1),s=t*c; for(int k=0;k<n;k++){ D x=A[k*n+p],y=A[k*n+q]; A[k*n+p]=c*x-s*y; A[k*n+q]=s*x+c*y; } for(int k=0;k<n;k++){ D x=A[p*n+k],y=A[q*n+k]; A[p*n+k]=c*x-s*y; A[q*n+k]=s*x+c*y; } } } for(int i=0;i<n;i++) ev[i]=A[i*n+i]; }
extern "C" int solve_barrier(int nv,int nr,int nc,const int*ctype,const int*cdim,const int*ptr,const int*idx,const D*val,const D*b,const D*q,const int*node,int nn,int ie,D qe,D*x,const D*par,D*info){
  // par: t0, factor, delta, lo, frac, infeasible level, maxit, verbose ;  eps = x[ie]*qe
  vector<int> pos(nv),sz(nn+1,0); int ng=0; for(int v=0;v<nv;v++) pos[v]= node[v]<0? ng++ : sz[node[v]]++;
  vector<Cone> C; int r=0; for(int c=0;c<nc;c++){ int cnt=ctype[c]==1?1:cdim[c]; for(int h=0;h<cnt;h++){ Cone k; k.dim=ctype[c]==1?cdim[c]:1; k.ns=k.dim*(k.dim+1)/2; k.r0=r; vector<pair<int,int>> vs; vector<int> seen; int nmin=1<<30; for(int i=r;i<r+k.ns;i++) for(int e=ptr[i];e<ptr[i+1];e++){ int v=idx[e]; if(node[v]>=0) nmin=min(nmin,node[v]); seen.push_back(v); } sort(seen.begin(),seen.end()); seen.erase(unique(seen.begin(),seen.end()),seen.end()); k.node=nmin==(1<<30)?-1:nmin; k.ng=k.na=k.nb=0; for(int s=0;s<3;s++) for(int v:seen){ int g=node[v]; int w= g<0?0:(g==k.node?1:(g==k.node+1?2:9)); if(w==9) return -5; if(w==s){ k.var.push_back(v); k.pos.push_back(pos[v]); (s==0?k.ng:(s==1?k.na:k.nb))++; } } k.p=k.var.size(); vector<vector<pair<int,D>>> col(k.p); vector<pair<int,int>> loc; for(int a=0;a<k.p;a++) loc.push_back({k.var[a],a}); sort(loc.begin(),loc.end()); for(int i=r;i<r+k.ns;i++) for(int e=ptr[i];e<ptr[i+1];e++) if(val[e]!=0){ auto it=lower_bound(loc.begin(),loc.end(),make_pair(idx[e],-1)); col[it->second].push_back({i-r,val[e]}); } k.ap.push_back(0); for(int a=0;a<k.p;a++){ for(auto&u:col[a]){ k.ar.push_back(u.first); k.ax.push_back(u.second); } k.ap.push_back(k.ar.size()); } C.push_back(k); r+=k.ns; } }
  D nu=0; int mxd=1,mxp=1,mxs=1; for(auto&k:C){ nu+=k.dim; mxd=max(mxd,k.dim); mxp=max(mxp,k.p); mxs=max(mxs,k.ns); } int NC=C.size();
  vector<vector<D>> Dg(nn),Wg(nn); vector<int> wd(nn); for(int g=0;g<nn;g++){ int s2=g+1<nn?sz[g+1]:0; wd[g]=s2+ng; Dg[g].resize(sz[g]*sz[g]); Wg[g].resize(sz[g]*wd[g]); } vector<D> GG(ng*ng); vector<vector<D>> Lc(NC); for(int c=0;c<NC;c++) Lc[c].resize(C[c].dim*C[c].dim);
  vector<D> s(nr),ds(nr),gb(nv),dx(nv),rh(nv),ev; ev.reserve((int)nu); vector<D> P(mxd*mxd),Li(mxd*mxd),K(mxs*mxs),KA(mxs*mxp),Mc(mxp*mxp),sv(mxs),W(mxd*mxd),W2(mxd*mxd),e8(mxd);
  D t=par[0],fac=par[1],del=par[2],lo=par[3],frac=par[4],inf=par[5]; int maxit=(int)par[6],verb=(int)par[7],status=-1,it=0; D eps=0,lam2=0,alpha=0;
  for(it=0;it<maxit;it++){
    for(int i=0;i<nr;i++){ D a=b[i]; for(int e=ptr[i];e<ptr[i+1];e++) a-=val[e]*x[idx[e]]; s[i]=a; }
    for(int g=0;g<nn;g++){ fill(Dg[g].begin(),Dg[g].end(),0.0); fill(Wg[g].begin(),Wg[g].end(),0.0); } fill(GG.begin(),GG.end(),0.0); for(int v=0;v<nv;v++) gb[v]=del*x[v];
    for(int c=0;c<NC;c++){ Cone&k=C[c]; int n=k.dim,ns=k.ns,p=k.p; D*L=Lc[c].data(); for(int j=0;j<n;j++)for(int i=0;i<=j;i++) L[j*n+i]=s[k.r0+j*(j+1)/2+i]/(i==j?1.0:R2); if(!chol(L,n)){ status=-3; goto done; }
      // P=S^-1
      for(int j=0;j<n;j++){ for(int i=0;i<n;i++) Li[i*n+j]=0; Li[j*n+j]=L[j*n+j]; for(int i=j+1;i<n;i++){ D a=0; for(int h=j;h<i;h++) a-=L[i*n+h]*Li[h*n+j]; Li[i*n+j]=a*L[i*n+i]; } } for(int i=0;i<n;i++)for(int j=0;j<=i;j++){ D a=0; for(int h=i;h<n;h++) a+=Li[h*n+i]*Li[h*n+j]; P[i*n+j]=P[j*n+i]=a; }
      { int u=0; for(int j=0;j<n;j++)for(int i=0;i<=j;i++,u++){ sv[u]=P[i*n+j]*(i==j?1.0:R2); int w=0; for(int l=0;l<n;l++)for(int h=0;h<=l;h++,w++){ D a; if(i==j) a= h==l? P[i*n+h]*P[i*n+h] : R2*P[i*n+h]*P[i*n+l]; else a= h==l? R2*P[i*n+h]*P[j*n+h] : P[i*n+h]*P[j*n+l]+P[i*n+l]*P[j*n+h]; K[u*ns+w]=a; } } }
      // KA (ns x p, stored by variable), Mc=A'KA
      for(int a=0;a<p;a++){ D*o=&KA[a*ns]; for(int u=0;u<ns;u++) o[u]=0; D gr=0; for(int e=k.ap[a];e<k.ap[a+1];e++){ D w=k.ax[e]; const D*kr=&K[k.ar[e]*ns]; for(int u=0;u<ns;u++) o[u]+=w*kr[u]; gr+=w*sv[k.ar[e]]; } gb[k.var[a]]+=gr; }
      for(int a=0;a<p;a++) for(int h=0;h<=a;h++){ const D*o=&KA[a*ns]; D w=0; for(int e=k.ap[h];e<k.ap[h+1];e++) w+=k.ax[e]*o[k.ar[e]]; Mc[a*p+h]=w; }
      int n1=k.ng,n2=n1+k.na; int g=k.node; int s1=g>=0?sz[g]:0,s2=(g>=0&&g+1<nn)?sz[g+1]:0; D*Dn=g>=0?Dg[g].data():0,*Wn=g>=0?Wg[g].data():0; int wn=g>=0?wd[g]:0; D*D2=s2?Dg[g+1].data():0,*W2n=s2?Wg[g+1].data():0; int w2=s2?wd[g+1]:0,o2=s2?(w2-ng):0;
      for(int a=0;a<p;a++){ int pa=k.pos[a]; for(int h=0;h<=a;h++){ D w=Mc[a*p+h]; if(w==0) continue; int ph=k.pos[h]; if(a<n1){ if(pa>=ph) GG[pa*ng+ph]+=w; else GG[ph*ng+pa]+=w; } else if(a<n2){ if(h<n1) Wn[pa*wn+s2+ph]+=w; else { if(pa>=ph) Dn[pa*s1+ph]+=w; else Dn[ph*s1+pa]+=w; } } else { if(h<n1) W2n[pa*w2+o2+ph]+=w; else if(h<n2) Wn[ph*wn+pa]+=w; else { if(pa>=ph) D2[pa*s2+ph]+=w; else D2[ph*s2+pa]+=w; } } } } }
    for(int g=0;g<nn;g++) for(int i=0;i<sz[g];i++) Dg[g][i*sz[g]+i]=Dg[g][i*sz[g]+i]*(1+1e-13)+del; for(int i=0;i<ng;i++) GG[i*ng+i]=GG[i*ng+i]*(1+1e-13)+del;
    for(int g=0;g<nn;g++){ int m=sz[g]; if(!m) continue; int wn=wd[g],s2=wn-ng; D*L=Dg[g].data(),*Wn=Wg[g].data(); if(!chol(L,m)){ status=-4; goto done; } for(int i=0;i<m;i++){ D*wi=Wn+i*wn; for(int h=0;h<i;h++){ D a=L[i*m+h]; const D*wh=Wn+h*wn; for(int u=0;u<wn;u++) wi[u]-=a*wh[u]; } D a=L[i*m+i]; for(int u=0;u<wn;u++) wi[u]*=a; }
      for(int i=0;i<m;i++){ const D*wi=Wn+i*wn,*be=wi+s2; if(s2){ D*D2=Dg[g+1].data(),*W2n=Wg[g+1].data(); int w2=wd[g+1],o2=w2-ng; for(int a=0;a<s2;a++){ D u=wi[a]; if(u==0) continue; for(int h=0;h<=a;h++) D2[a*s2+h]-=u*wi[h]; D*o=W2n+a*w2+o2; for(int h=0;h<ng;h++) o[h]-=u*be[h]; } } }
      // global block, four rows at a time
      for(int a=0;a<ng;a++){ D*o=&GG[a*ng]; int i=0; for(;i+3<m;i+=4){ const D*b0=Wn+i*wn+s2,*b1=b0+wn,*b2=b1+wn,*b3=b2+wn; D u0=b0[a],u1=b1[a],u2=b2[a],u3=b3[a]; for(int h=0;h<=a;h++) o[h]-=u0*b0[h]+u1*b1[h]+u2*b2[h]+u3*b3[h]; } for(;i<m;i++){ const D*b0=Wn+i*wn+s2; D u0=b0[a]; for(int h=0;h<=a;h++) o[h]-=u0*b0[h]; } } }
    if(!chol(GG.data(),ng)){ status=-4; goto done; }
    { int rounds=0; bool stop=false; vector<vector<D>> rl(nn); vector<D> rg(ng);
      while(true){ // direction for the present t
        for(int g=0;g<nn;g++) rl[g].assign(sz[g],0.0); for(int v=0;v<nv;v++){ D a=-(gb[v]+t*q[v]); if(node[v]<0) rg[pos[v]]=a; else rl[node[v]][pos[v]]=a; }
        for(int g=0;g<nn;g++){ int m=sz[g]; int wn=wd[g],s2=wn-ng; const D*L=Dg[g].data(),*Wn=Wg[g].data(); for(int i=0;i<m;i++){ D a=rl[g][i]; for(int h=0;h<i;h++) a-=L[i*m+h]*rl[g][h]; rl[g][i]=a*L[i*m+i]; } for(int i=0;i<m;i++){ D a=rl[g][i]; const D*wi=Wn+i*wn; for(int h=0;h<s2;h++) rl[g+1][h]-=a*wi[h]; for(int h=0;h<ng;h++) rg[h]-=a*wi[s2+h]; } }
        for(int i=0;i<ng;i++){ D a=rg[i]; for(int h=0;h<i;h++) a-=GG[i*ng+h]*rg[h]; rg[i]=a*GG[i*ng+i]; } for(int i=ng-1;i>=0;i--){ D a=rg[i]*GG[i*ng+i]; rg[i]=a; for(int h=0;h<i;h++) rg[h]-=GG[i*ng+h]*a; }
        for(int g=nn-1;g>=0;g--){ int m=sz[g]; int wn=wd[g],s2=wn-ng; const D*L=Dg[g].data(),*Wn=Wg[g].data(); for(int i=0;i<m;i++){ const D*wi=Wn+i*wn; D a=rl[g][i]; for(int h=0;h<s2;h++) a-=wi[h]*rl[g+1][h]; for(int h=0;h<ng;h++) a-=wi[s2+h]*rg[h]; rl[g][i]=a; } for(int i=m-1;i>=0;i--){ D a=rl[g][i]*L[i*m+i]; rl[g][i]=a; for(int h=0;h<i;h++) rl[g][h]-=L[i*m+h]*a; } }
        lam2=0; for(int v=0;v<nv;v++){ dx[v]= node[v]<0? rg[pos[v]] : rl[node[v]][pos[v]]; lam2-=dx[v]*(gb[v]+t*q[v]); } eps=x[ie]*qe;
        if(lam2<0.6&&rounds<1){ D gap=nu/t; if(verb) printf("   centre it %d t %.2e eps %.3e gap %.2e lam2 %.1e\n",it,t,eps,gap,lam2); if(eps>lo&&eps>=frac*(eps+gap)){ status=1; stop=true; break; } if(eps+1.2*gap<inf){ status=2; stop=true; break; } t*=fac; rounds++; continue; } break; }
      if(stop) break; }
    // exact line search
    for(int i=0;i<nr;i++){ D a=0; for(int e=ptr[i];e<ptr[i+1];e++) a-=val[e]*dx[idx[e]]; ds[i]=a; } ev.clear(); D qd=0,xx=0,dd=0; for(int v=0;v<nv;v++){ qd+=t*q[v]*dx[v]; xx+=x[v]*dx[v]; dd+=dx[v]*dx[v]; }
    for(int c=0;c<NC;c++){ Cone&k=C[c]; int n=k.dim; const D*L=Lc[c].data(); if(n==1){ ev.push_back(ds[k.r0]*L[0]*L[0]); continue; } for(int j=0;j<n;j++)for(int i=0;i<=j;i++) W[i*n+j]=W[j*n+i]=ds[k.r0+j*(j+1)/2+i]/(i==j?1.0:R2); for(int j=0;j<n;j++) for(int i=0;i<n;i++){ D a=W[i*n+j]; for(int h=0;h<i;h++) a-=L[i*n+h]*W[h*n+j]; W[i*n+j]=a*L[i*n+i]; } for(int i=0;i<n;i++) for(int j=0;j<n;j++){ D a=W[i*n+j]; for(int h=0;h<j;h++) a-=L[j*n+h]*W[i*n+h]; W[i*n+j]=a*L[j*n+j]; } if(n==2){ D m=.5*(W[0]+W[3]),d=.5*(W[0]-W[3]),o=.5*(W[1]+W[2]),rr=sqrt(d*d+o*o); ev.push_back(m-rr); ev.push_back(m+rr); } else { for(int i=0;i<n;i++)for(int j=0;j<i;j++) W[i*n+j]=W[j*n+i]=.5*(W[i*n+j]+W[j*n+i]); jacobi(W.data(),n,e8.data()); for(int i=0;i<n;i++) ev.push_back(e8[i]); } }
    { D mn=0; for(D l:ev) mn=min(mn,l); D amax= mn<0? -1/mn : 1e6; auto dphi=[&](D a){ D u=qd+del*(xx+a*dd); for(D l:ev) u-=l/(1+a*l); return u; }; D a0=0,a1=amax*(1-1e-9); if(dphi(a1*.999)<=0) alpha=.99*a1; else { a1*=.999; for(int h=0;h<40;h++){ D m=.5*(a0+a1); if(dphi(m)<0) a0=m; else a1=m; if(a1-a0<1e-3*a1) break; } alpha=a0>0?a0:.5*(a0+a1); } alpha=min(alpha,.98*amax); }
    for(int v=0;v<nv;v++) x[v]+=alpha*dx[v]; if(verb>1) printf(" it %d t %.2e eps %.3e lam2 %.2e alpha %.3f\n",it,t,eps,lam2,alpha);
    if(!isfinite(lam2)){ status=-4; break; } }
  done: eps=x[ie]*qe; info[0]=it; info[1]=t; info[2]=nu/t; info[3]=eps; info[4]=lam2; info[5]=nu; info[6]=ng; info[7]=NC; return status; }
