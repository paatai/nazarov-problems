// Curated by Paata Ivanisvili
// symmetric functions on {-1,1}^n as a chain with n+1 states; minimize n*M''/M'^2 over the unsafe region at fixed alpha
#define MX 18
#include "core.h"
#include "unsafeq.h"
#include "robust.h"
int main(int argc,char**argv){int nn=atoi(argv[1]);rng.seed(atoi(argv[2]));D tl=atof(argv[3]);Prob p;int n=nn+1;p.n=n;D W[MX][MX],pi[MX];memset(W,0,sizeof(W));D b=pow(2.0,-nn);for(int k=0;k<=nn;k++){pi[k]=b;b=b*(nn-k)/(k+1);}for(int k=0;k<nn;k++){W[k][k+1]=W[k+1][k]=pi[k]*(nn-k)*0.5;}p.fromW(W,pi);
 int st=n<=5?16:n<=9?22:28;
 auto setf=[&](const vector<D>&x){D mx=-1e9;for(int i=0;i<n;i++)mx=max(mx,x[i]);for(int i=0;i<n;i++)p.f[i]=(i&1?-1:1)*exp(x[i]-mx);};
 auto ev=[&](const vector<D>&x,int starts,D*w){D sg=exp(x[n]);if(sg>4||sg<0.01)return 1e3+fabs(x[n]);setf(x);p.setP(sg);p.glob(starts,w);D M1;D M2=p.second(w,M1);if(!isfinite(M2))return 1e2;D mi;bool un=unsafeQ(p,w,mi);D v=nn*M2/(M1*M1);if(!un)return 1+max(v,0.0)+min(mi,10.0)*10;return v;};
 for(int ia=4;ia<argc;ia++){p.a=atof(argv[ia]);clock_t t0=clock();D best=1e9;vector<D>bx;int runs=0,neg=0,uns=0,rej=0;
  while((clock()-t0)/(D)CLOCKS_PER_SEC<tl){runs++;vector<D>x(n+1);D w[MX];D c1=N01()*0.4,c2=N01()*0.1;for(int i=0;i<n;i++){D z=i-nn/2.0;x[i]=c1*z+c2*z*z+0.05*N01()*(rng()%2);}x[n]=log(0.05)+U01()*log(40.0);
   int dim=n+1;vector<vector<D>>S(dim+1,x);vector<D>F(dim+1);for(int i=0;i<dim;i++)S[i+1][i]+=0.12;for(int i=0;i<=dim;i++)F[i]=ev(S[i],st,w);
   for(int it=0;it<70*dim;it++){vector<int>id(dim+1);for(int i=0;i<=dim;i++)id[i]=i;sort(id.begin(),id.end(),[&](int a,int b){return F[a]<F[b];});int b=id[0],wst=id[dim],sw=id[dim-1];if(F[wst]-F[b]<1e-7)break;vector<D>c(dim,0);for(int i=0;i<=dim;i++)if(i!=wst)for(int k=0;k<dim;k++)c[k]+=S[i][k]/dim;auto pt=[&](D t){vector<D>y(dim);for(int k=0;k<dim;k++)y[k]=c[k]+t*(S[wst][k]-c[k]);return y;};
    auto xr=pt(-1);D fr=ev(xr,st,w);if(fr<F[b]){auto xe=pt(-2);D fe=ev(xe,st,w);if(fe<fr){S[wst]=xe;F[wst]=fe;}else{S[wst]=xr;F[wst]=fr;}}else if(fr<F[sw]){S[wst]=xr;F[wst]=fr;}else{auto xc=pt(fr<F[wst]?-0.5:0.5);D fc=ev(xc,st,w);if(fc<min(fr,F[wst])){S[wst]=xc;F[wst]=fc;}else for(int i=0;i<=dim;i++)if(i!=b){for(int k=0;k<dim;k++)S[i][k]=S[b][k]+0.5*(S[i][k]-S[b][k]);F[i]=ev(S[i],st,w);}}}
   int b=min_element(F.begin(),F.end())-F.begin();D v=F[b];if(v<1)uns++;if(v<best){v=ev(S[b],600,w);if(v<best){D sg=exp(S[b][n]);setf(S[b]);D Mv[3];D h=min(0.02,0.3*sg);D d=robustD(p,sg,h,800,w,Mv);D m1=(Mv[2]-Mv[0])/(2*h);D vv=nn*d/(m1*m1);if(fabs(vv-v)<0.2*fabs(v)+1e-7){v=vv;if(v<-1e-7)neg++;if(v<best){best=v;bx=S[b];}}else rej++;}}}
  if(bx.empty())continue;D w[MX];D v=ev(bx,500,w);D M1;int na;p.second(w,M1,&na);D mi;unsafeQ(p,w,mi);printf("n=%d alpha=%.3f runs=%d unsafe=%d rejected=%d neg=%d best n*M''/M'^2=%.5e sigma=%.4f M'=%.4f act=%d log|f|=",nn,p.a,runs,uns,rej,neg,best,p.sig,M1,na);D mx=-1e9;for(int i=0;i<n;i++)mx=max(mx,bx[i]);for(int i=0;i<n;i++)printf("%.3f ",bx[i]-mx);printf("\n");fflush(stdout);}
}
