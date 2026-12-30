// Curated by Paata Ivanisvili
// N121, audit of Theorem 2: test of the box bounds evalS, evalL of theorem2_own.cpp against values computed directly (fine grids, ordinary arithmetic) for random concave sigma in random boxes.
// g++ -O2 -frounding-math -ffp-contract=off theorem2_own_test.cpp -o own2_test ; ./own2_test N seed
#define MARGIN 1e9      // no early exit: evalS, evalL return their best bound
#define main own_main
#include "theorem2_own.cpp"
#undef main
#include <random>
static D kp=3.141592653589793-3,cs=2-4/3.141592653589793,Cd=(5-4/3.141592653589793-.75*3.141592653589793)/3;
static D TT(D A){D a=sqrt(max(A*A-1,0.));return (a-atan(a)+kp*(A-1))/6.283185307179586;}
static D Ainv(D v){if(v<=0)return 1;D l=1,h=2;while(TT(h)<v)h*=2;for(int i=0;i<60;i++){D m=(l+h)/2;(TT(m)<=v?l:h)=m;}return h;}
static D truth(D rho,const vector<D>&y,const vector<D>&s){                                                    // the margin of (2.3) with all h in (b) and exact nu-integral (midpoint rule)
  vector<D> g;for(int i=0;i<=400;i++)g.push_back(i/400.);for(int i=0;i<=200;i++)g.push_back(min(1.,rho*1e-3*pow(3e4,i/200.)));for(D x:y)g.push_back(x);sort(g.begin(),g.end());g.erase(unique(g.begin(),g.end()),g.end());size_t n=g.size();vector<D> S(n);
  for(size_t i=0,k=0;i<n;i++){while(k+2<y.size()&&y[k+1]<g[i])k++;D t=(g[i]-y[k])/(y[k+1]-y[k]);S[i]=s[k]+t*(s[k+1]-s[k]);}
  D M=0;for(int j=0;j<400;j++){D f=(j+.5)/400*1.5707963267948966,th=tan(f),w=2/3.141592653589793*(4*pow(cos(f),3)*sin(f)+(1.5*3.141592653589793-4.5)*pow(cos(f),3))*1.5707963267948966/400,m=0;for(size_t i=0;i<y.size();i++)m=max(m,rho*s[i]-th*y[i]);M+=m*w;}
  vector<D> a2(n,0.),a3(n,0.);D n2=0,n3=0;for(size_t i=0;i+1<n;i++){D d=g[i+1]-g[i],a=S[i],b=S[i+1],u=d*(a*a+a*b+b*b)/3,v=d*(a+b)*(a*a+b*b)/4;n2+=u;n3+=v;a2[i+1]=n2;a3[i+1]=a3[i]+v/max(1-(g[i]+g[i+1])/2,1e-9);}D r=n3/n2,G=0,A=1e9;
  for(int it=0;it<30;it++){D An=Ainv(Cd*rho*r-cs*G);if(An>A-1e-9)break;A=An;vector<D> F(n);for(size_t i=0;i<n;i++){D P=n2-a2[i];F[i]=P>1e-13?cbrt(P/(P+A*a2[i]+2*rho*a3[i])):0;}F[n-1]=0;vector<int> st;for(size_t i=0;i<n;i++){while(st.size()>1){int p=st[st.size()-1],q=st[st.size()-2];if((F[p]-F[q])*(g[i]-g[q])<=(F[i]-F[q])*(g[p]-g[q]))st.pop_back();else break;}st.push_back(i);}
    D q=-.25;for(size_t i=0;i+1<st.size();i++){D d=g[st[i+1]]-g[st[i]],a=F[st[i]],b=F[st[i+1]];q+=d*(a+b)*(a*a+b*b)/4;}G=max(G,q);}
  return M/rho+cs*G/rho-Cd*r;}
int main(int c,char**v){int N=atoi(v[1]);mt19937_64 rg(atoi(v[2]));auto U=[&]{return uniform_real_distribution<D>(0,1)(rg);};fesetround(FE_UPWARD);init();D mn[2]={9,9},tight[2]={0,0};long cnt[2]={0,0};
  while(cnt[0]<N||cnt[1]<N){int reg=cnt[0]<N&&(cnt[1]>=N||U()<.5)?0:1;fesetround(FE_TONEAREST);D rho=reg?.08*pow(25.,U()):.1*U()+1e-6;int m=2+rg()%5;vector<D> P,w;for(int i=0;i<m;i++){D p=U()<.5?U():min(.999,rho*3*U());P.push_back(min(.9999,max(1e-6,p)));w.push_back(U()*(U()<.7));}D a=U()*(U()<.7),b=U()*(U()<.4);
    vector<D> y={0,1};for(D p:P)y.push_back(p);for(int i=0;i<=JS;i++)if(rho*eS[i]<1)y.push_back(rho*eS[i]);sort(y.begin(),y.end());y.erase(unique(y.begin(),y.end()),y.end());auto f=[&](D x){D s=a*(1-x)+b*x;for(int i=0;i<m;i++)s+=w[i]*min(x/P[i],(1-x)/(1-P[i]));return s;};
    D mx=0,T=0;for(D x:y)if(f(x)>mx)mx=f(x),T=x;if(mx<1e-3)continue;auto g=[&](D x){return min(1.,f(x)/mx);};if(reg)for(int i=0;i<=JL;i++)y.push_back(xL[i]*T);sort(y.begin(),y.end());y.erase(unique(y.begin(),y.end()),y.end());vector<D> s;for(D x:y)s.push_back(g(x));
    D H=reg?T:rho*eS[JS],p2=0;for(size_t i=0;i+1<y.size();i++)if(y[i]>=H-1e-15){D A=s[i],B=s[i+1];p2+=(y[i+1]-y[i])*(A*A+A*B+B*B)/3;}D PP=H<1?p2/(1-H):.6;D wd=pow(10.,-3.5*U());auto lo=[&](D x){return x-wd*U()*.5;};auto hi=[&](D x){return x+wd*U()*.5;};D e;
    if(reg){if(T<.04||T<=rho/2)continue;BL b;b.r0=max(.08,rho*(1-.3*wd*U()));b.r1=min(2.,rho*(1+.3*wd*U()));b.T0=max(.04,T*(1-.3*wd*U()));b.T1=min(1.,T*(1+.3*wd*U()));b.P0=max(.33333333,lo(PP));b.P1=min(1.,hi(PP));for(int i=0;i<JL;i++)b.l[i]=max(0.,lo(g(xL[i]*T))),b.u[i]=min(1.,hi(g(xL[i]*T)));b.l[JL]=b.u[JL]=1;fesetround(FE_UPWARD);if(!conc(JL,xL,b.l,b.u,true)){printf("L: box of an existing sigma declared empty\n");return 1;}e=evalL(b);}
    else{BS b;b.r0=max(0.,rho-.05*wd*U());b.r1=min(.1,rho+.05*wd*U());b.P0=max(.18,lo(PP));b.P1=min(1.,hi(PP));for(int i=0;i<=JS;i++)b.l[i]=max(0.,lo(g(rho*eS[i]))),b.u[i]=min(1.,hi(g(rho*eS[i])));fesetround(FE_UPWARD);if(!conc(JS,eS,b.l,b.u,false)){printf("S: box of an existing sigma declared empty\n");return 1;}e=evalS(b);}
    fesetround(FE_TONEAREST);D t=truth(rho,y,s);mn[reg]=min(mn[reg],t-e);if(wd<2e-3)tight[reg]=max(tight[reg],-(t-e));cnt[reg]++;if(t-e<-1e-3){printf("VIOLATION region %d: rho %g T %g true %g bound %g\n",reg,rho,T,t,e);}}
  printf("region S: %ld tests, smallest (true margin - bound) %.2e ; region L: %ld tests, smallest %.2e\n",cnt[0],mn[0],cnt[1],mn[1]);}
