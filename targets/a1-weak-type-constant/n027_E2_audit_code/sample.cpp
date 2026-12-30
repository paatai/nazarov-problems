// Curated by Paata Ivanisvili
// Random test of (K6), of the main inequality (Step 4 of Theorem 2) and of Step 3, by pointwise evaluation of the definitions (a)-(d).
// Only the nodal numbers (load, basic) are shared with chk.cpp; no case distinction of the checker is used. g++ -O2 -o sample sample.cpp -lquadmath
#define main main_chk
#include "chk.cpp"
#undef main
typedef long double T; static T PH[100][230][230],CC[100][230],xs[231],pk[100],Bq,Qq,epq; mt19937_64 rng(12345); T U01(){return (T)(rng()>>11)/9007199254740992.0L;}
T Ph(int k,T a,T b){ if(a>b)swap(a,b); if(a<=0) return Qq-(b-a)/2-epq; if(b>Bq){ T K=Bq/b; return Ph(k,K*a,Bq)-(1-K)*(b-a)/2; }
  int j=int(upper_bound(xs,xs+n+1,b)-xs)-1; if(j>=n)j=n-1; int i=int(upper_bound(xs,xs+n+1,a)-xs)-1; if(i>=n)i=n-1; if(i>j)i=j; T hj=xs[j+1]-xs[j],be=(b-xs[j])/hj,al=(a-xs[i])/(xs[i+1]-xs[i]);
  if(i<j) return (1-al)*((1-be)*PH[k][i][j]+be*PH[k][i][j+1])+al*((1-be)*PH[k][i+1][j]+be*PH[k][i+1][j+1]); return (1-al)*((1-be)*PH[k][j][j]+be*PH[k][j][j+1])+al*((1-be)*CC[k][j]+be*PH[k][j+1][j+1]); }
T Phq(T a,T b,T q){ if(q<=0) return Ph(0,a,b); int k=int(upper_bound(pk,pk+L,q)-pk)-1; k=max(0,min(k,L-2)); T l=(q-pk[k])/(pk[k+1]-pk[k]); return (1-l)*Ph(k,a,b)+l*Ph(k+1,a,b); }
T F(T a,T b,T s){ T m=1e9; for(int k=0;k<L;k++) m=min(m,Ph(k,a,b)-pk[k]*(Qq-s)); return m; }
T pt(T lo,T hi){ int c=rng()%4; if(c==0) return lo+(hi-lo)*U01(); int i=rng()%(n+1); if(c==1) return xs[i]; if(c==2) return xs[i]+(U01()-0.5L)*powl(10,-7*U01()); return Bq*powl(U01(),3); }
int main(int c,char**v){ load(v[1],atof(v[2]),atoi(v[3])); basic(); long M=atol(v[4]); Bq=B;Qq=Q;epq=eps; for(int i=0;i<=n;i++)xs[i]=x[i]; for(int k=0;k<L;k++){pk[k]=p[k]; for(int i=0;i<=n;i++)for(int j=0;j<=n;j++)PH[k][i][j]=P(k,i,j); for(int j=0;j<n;j++)CC[k][j]=Y[k][j]-P(k,j,j+1);}
  T mR=9,mS=9,mM=9,mM2=9; long nR=0,nbad=0,nS=0,nout=0,nzout=0; const T tol=-3e-16L;
  for(long q=0;q<M;q++){ T b=min(Bq,max((T)1e-9,pt(0,Bq))),ap,am; int w=rng()%5; if(w==0){ap=pt(-1,Bq);am=pt(-1,Bq);} else if(w==1){ap=pt(0,Bq);am=ap+(U01()-0.5L)*powl(10,1-6*U01());} else if(w==2){ap=pt(0,Bq);am=Bq+(Bq+1)*U01();} else if(w==3){ap=b;am=pt(-1,2*Bq);} else {ap=pt(-1,2*Bq);am=b;}
    T a=(ap+am)/2; if(a<0||a>Bq) continue; T G=Ph(0,ap,b); if(G>0){ nR++; nout+=am>Bq; T r=Ph(0,a,b)-G/2-Phq(am,b,G/Qq)/2; mR=min(mR,r); if(r<tol){ if(nbad++<5) printf("K6 violated: b=%.12Lf a+=%.12Lf a-=%.12Lf R=%.3Le\n",b,ap,am,r);} }
    if(q%16==0){ nS++; T w1,w2; do{ w1=1+(2*Qq-1)*U01(); w2=1+(Qq-1)*U01(); if(rng()%4==0)w1=2*Qq-w2; if(rng()%4==0)w2=1; }while(w1+w2>2*Qq+1e-15L); T m1=max((T)1,w1/Qq); if(rng()%2) m1=m1+(w1-m1)*U01(); T lhs=F(a,b,(w1+w2)/2),rhs=(m1*F(ap,b,w1/m1)+F(am,b,w2))/2; mS=min(mS,lhs-rhs); if(lhs-rhs<tol){ if(nbad++<5) printf("Step 4 violated: b=%.10Lf a+=%.10Lf a-=%.10Lf w=%.8Lf,%.8Lf m1=%.8Lf: %.3Le\n",b,ap,am,w1,w2,m1,lhs-rhs);} 
      T s1=1+(Qq-1)*U01(),s2=s1+(Qq-s1)*U01(),d=F(ap,b,s2)/s2-F(ap,b,s1)/s1; mM=min(mM,d); if(d<tol){ if(nbad++<5) printf("Step 3 violated: %.3Le\n",d);} T y=-(ap+b)/2,e=F(ap,b,s1)+(T)del*s1-((y>=0?s1:0)-fabsl(b-ap)/2); mM2=min(mM2,e); if(e<tol){ if(nbad++<5) printf("obstacle violated %.3Le\n",e);} } }
  printf("%s: (K6) %ld triples (%ld with a- > B), smallest R %.2Le; Step 4: %ld, smallest %.2Le; Step 3 smallest %.2Le; obstacle smallest %.2Le; violations %ld\n",v[1],nR,nout,mR,nS,mS,mM,mM2,nbad); }
