// Curated by Paata Ivanisvili : continuation in alpha of the violation on {-1,1}^d; minimize M''/M'^2 at fixed alpha by Nelder-Mead over (f, sigma)
#include "core.h"
int main(int argc,char**argv){int d=atoi(argv[1]);rng.seed(atoi(argv[2]));D tl=atof(argv[3]);int tail=argc>4?atoi(argv[4]):0; clock_t t0=clock();Prob p;p.cube(d);int n=p.n;
 vector<int>modes;for(int k=0;k<n;k++)if(__builtin_popcount(k)>=tail)modes.push_back(k);int nm=modes.size();
 int st=d==2?14:d==3?26:40;
 auto setf=[&](const vector<D>&x){D mx=0;for(int i=0;i<n;i++){p.f[i]=0;for(int j=0;j<nm;j++)p.f[i]+=x[j]*(__builtin_popcount(i&modes[j])&1?-1:1);mx=max(mx,fabs(p.f[i]));}for(int i=0;i<n;i++)p.f[i]/=mx;};
 auto ev=[&](const vector<D>&x,int starts){D sg=exp(x[nm]);if(sg>6||sg<0.01)return 1e3+fabs(x[nm]);setf(x);p.setP(sg);D w[MX];p.glob(starts,w);D M1;D M2=p.second(w,M1);if(!isfinite(M2))return 1e2;return M2/(M1*M1);};
 D al[]={0.99999,0.9999,0.9997,0.999,0.998,0.995,0.99,0.98,0.97,0.95,0.92,0.9,0.85,0.8,0.7,0.6,0.5};
 vector<D> cur; 
 for(D a:al){p.a=a;D best=1e9;vector<D>bx;clock_t t1=clock();int runs=0,neg=0;
  while((clock()-t1)/(D)CLOCKS_PER_SEC<tl){runs++;vector<D>x(nm+1,0.0);
   if(cur.size()&&U01()<.5){x=cur;for(int j=0;j<nm;j++)x[j]+=(1-a)*3*N01()*U01()+0.3*x[j]*N01()*(fabs(x[j])<0.5);x[nm]+=0.3*N01();}
   else{D e=pow(10,-3.5+3.0*U01());for(int j=0;j<nm;j++)x[j]=e*N01();int top=modes[rng()%nm];for(int j=0;j<nm;j++)if(modes[j]==(U01()<.8?n-1:top)){x[j]=1;break;}x[nm]=log(0.1)+U01()*log(40.0);}
   int dim=nm+1;vector<vector<D>>S(dim+1,x);vector<D>F(dim+1);for(int i=0;i<dim;i++)S[i+1][i]+=i<nm?0.2*(fabs(x[i])<0.5?fabs(x[i])+1e-4:0.01):0.2;for(int i=0;i<=dim;i++)F[i]=ev(S[i],st);
   for(int it=0;it<60*dim;it++){vector<int>id(dim+1);for(int i=0;i<=dim;i++)id[i]=i;sort(id.begin(),id.end(),[&](int a,int b){return F[a]<F[b];});int b=id[0],wst=id[dim],sw=id[dim-1];if(F[wst]-F[b]<1e-6*fabs(F[b])+1e-13)break;vector<D>c(dim,0);for(int i=0;i<=dim;i++)if(i!=wst)for(int k=0;k<dim;k++)c[k]+=S[i][k]/dim;auto pt=[&](D t){vector<D>y(dim);for(int k=0;k<dim;k++)y[k]=c[k]+t*(S[wst][k]-c[k]);return y;};
    auto xr=pt(-1);D fr=ev(xr,st);if(fr<F[b]){auto xe=pt(-2);D fe=ev(xe,st);if(fe<fr){S[wst]=xe;F[wst]=fe;}else{S[wst]=xr;F[wst]=fr;}}else if(fr<F[sw]){S[wst]=xr;F[wst]=fr;}else{auto xc=pt(fr<F[wst]?-0.5:0.5);D fc=ev(xc,st);if(fc<min(fr,F[wst])){S[wst]=xc;F[wst]=fc;}else for(int i=0;i<=dim;i++)if(i!=b){for(int k=0;k<dim;k++)S[i][k]=S[b][k]+0.5*(S[i][k]-S[b][k]);F[i]=ev(S[i],st);}}}
   int b=min_element(F.begin(),F.end())-F.begin();D v=F[b];if(v<-1e-10){v=ev(S[b],500);}
   if(v<-1e-10){neg++;}if(v<best){best=v;bx=S[b];}}
  if(best<-1e-10)cur=bx; setf(bx);p.setP(exp(bx[nm]));D w[MX];D M=p.glob(500,w);D M1;int na;D M2=p.second(w,M1,&na);
  printf("alpha=%.5f p=%.1f runs=%d neg=%d best M''/M'^2=%.4e sigma=%.4f M=%.6f M'=%.6f act=%d f^=",a,2/(1-a),runs,neg,best,exp(bx[nm]),M,M1,na);for(int j=0;j<nm;j++)printf("%d:%.6f ",modes[j],bx[j]/(fabs(bx[nm-1])+1e-300));printf("u=");for(int i=0;i<min(n,8);i++)printf("%.4f ",w[i]*w[i]);printf("\n");fflush(stdout);}
}
