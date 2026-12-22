// Curated by Paata Ivanisvili
// types of skeletons of N points on the sphere: zero graph as an embedded map (rotation system), novelty search
#include <bits/stdc++.h>
using namespace std; typedef array<double,3> V; typedef complex<double> C;
static mt19937_64 rng; static normal_distribution<double> nd(0,1); static uniform_real_distribution<double> ud(0,1);
static inline double dot(const V&a,const V&b){return a[0]*b[0]+a[1]*b[1]+a[2]*b[2];}
static inline V sc(double s,const V&a){return {s*a[0],s*a[1],s*a[2]};}
static inline V add(const V&a,const V&b){return {a[0]+b[0],a[1]+b[1],a[2]+b[2]};}
static inline V cr(const V&a,const V&b){return {a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]};}
static inline V un(const V&a){double n=sqrt(dot(a,a));return sc(1/n,a);}
static V rnd(){return un(V{nd(rng),nd(rng),nd(rng)});}
struct Cp{V x;double l1,l2;V d;}; // l1<=l2 eigenvalues of Hess, d eigenvector of l1
static int N;
static V X(const V&x,const vector<V>&A){V s={0,0,0};for(auto&a:A){double q=2-2*dot(x,a);s=add(s,sc(1/q,a));}return add(s,sc(-dot(s,x),x));}
static void frame(const V&x,V&e1,V&e2){V e={0,0,0};int k=0;for(int i=1;i<3;i++)if(fabs(x[i])<fabs(x[k]))k=i;e[k]=1;e1=un(add(e,sc(-dot(e,x),x)));e2=cr(x,e1);}
static void hess(const V&x,const vector<V>&A,const V&e1,const V&e2,double&h11,double&h12,double&h22){h11=h12=h22=0;for(auto&a:A){double c=dot(x,a),q=1-c,u=dot(e1,a),v=dot(e2,a);h11+=.5*(c/q-u*u/(q*q));h22+=.5*(c/q-v*v/(q*q));h12-=.5*u*v/(q*q);}}
static bool newton(V x,const vector<V>&A,V&out){for(int it=0;it<80;it++){V g=X(x,A),e1,e2;frame(x,e1,e2);double a,b,c;hess(x,A,e1,e2,a,b,c);double g1=dot(g,e1),g2=dot(g,e2),det=a*c-b*b;if(det==0)return false;double s1=(c*g1-b*g2)/det,s2=(a*g2-b*g1)/det;double l=sqrt(s1*s1+s2*s2);if(l>.3){s1*=.3/l;s2*=.3/l;}x=un(add(x,add(sc(s1,e1),sc(s2,e2))));if(l<1e-13){V h=X(x,A);if(sqrt(dot(h,h))>1e-8)return false;for(auto&a2:A){V d=add(x,sc(-1,a2));if(dot(d,d)<1e-12)return false;}out=x;return true;}}return false;}
static bool crit(const vector<V>&A,vector<Cp>&P){P.clear();int bad=0;for(int st=0;st<4000;st++){V x=rnd();if(st%3==0){int i=rng()%N,j=rng()%N;x=un(add(add(A[i],A[j]),sc(.3,x)));}V y;if(newton(x,A,y)){bool nw=true;for(auto&c:P){V d=add(c.x,sc(-1,y));if(dot(d,d)<1e-14){nw=false;break;}}if(nw){Cp c;c.x=y;V e1,e2;frame(y,e1,e2);double a,b,d;hess(y,A,e1,e2,a,b,d);double m=(a+d)/2,r=sqrt((a-d)*(a-d)/4+b*b);c.l1=m-r;c.l2=m+r;double th=.5*atan2(2*b,a-d);/* eigenvector of l2 */double t1=th+M_PI/2;c.d=add(sc(cos(t1),e1),sc(sin(t1),e2));P.push_back(c);bad=0;}else bad++;}
 if(st%50==49){int s=0,m=0;for(auto&c:P)(c.l2>0?s:m)++;if(s-m==N-2&&bad>40)return true;}}
 return false;}
static V dir(const V&y,const vector<V>&A){V v=X(un(y),A);double n=sqrt(dot(v,v));return sc(1/(n+1e-300),v);}
static int flow(V x,const vector<V>&A,double&ang,double sgap){double h=.01;for(int it=0;it<20000;it++){int k=0;double dm=9;for(int i=0;i<N;i++){V d=add(x,sc(-1,A[i]));double q=dot(d,d);if(q<dm){dm=q;k=i;}}dm=sqrt(dm);double gap=9;for(int i=0;i<N;i++)if(i!=k){V d=add(A[k],sc(-1,A[i]));gap=min(gap,sqrt(dot(d,d)));}
 if(dm<.03*min(1.0,gap)){V e1,e2;frame(A[k],e1,e2);V d=add(x,sc(-1,A[k]));ang=atan2(dot(d,e2),dot(d,e1));return k;}
 double hh=min(h,.15*dm);if(it<400)hh=min(hh,sgap*0.02*(1+it*.05));V k1=dir(x,A),k2=dir(add(x,sc(hh/2,k1)),A),k3=dir(add(x,sc(hh/2,k2)),A),k4=dir(add(x,sc(hh,k3)),A);x=un(add(x,sc(hh/6,add(add(k1,sc(2,k2)),add(sc(2,k3),k4)))));}
 return -1;}
struct Res{bool ok;string code;int M;string info;};
// canonical code of an embedded map given darts: dart 2e,2e+1 ; vertex v[d], angle a[d]
static string canon(int E,const vector<int>&vt,const vector<double>&an,int n){vector<vector<int>> rot(n);for(int d=0;d<2*E;d++)rot[vt[d]].push_back(d);vector<int> nx(2*E),pv(2*E);for(int i=0;i<n;i++){sort(rot[i].begin(),rot[i].end(),[&](int a,int b){return an[a]<an[b];});int k=rot[i].size();for(int j=0;j<k;j++){nx[rot[i][j]]=rot[i][(j+1)%k];pv[rot[i][(j+1)%k]]=rot[i][j];}}
 string best;for(int ori=0;ori<2;ori++)for(int r=0;r<2*E;r++){vector<int> id(2*E,-1),ord;auto&S=ori?pv:nx;function<void(int)> dummy;id[r]=0;ord.push_back(r);string s;for(size_t i=0;i<ord.size();i++){int d=ord[i];int t=d^1,u=S[d];if(id[u]<0){id[u]=ord.size();ord.push_back(u);}if(id[t]<0){id[t]=ord.size();ord.push_back(t);}s+=(char)('A'+id[u]);s+=(char)('a'+id[t]);}if(best.empty()||s<best)best=s;}return best;}
static Res type(const vector<V>&A){Res R;R.ok=false;vector<Cp>P;if(!crit(A,P))return R;int E=0,M=0;vector<int>vt;vector<double>an;for(auto&c:P)if(c.l2<=0)M++;for(size_t i=0;i<P.size();i++)if(P[i].l2>0){double g=9;for(size_t j=0;j<P.size();j++)if(j!=i){V d=add(P[i].x,sc(-1,P[j].x));g=min(g,sqrt(dot(d,d)));}for(auto&a:A){V d=add(P[i].x,sc(-1,a));g=min(g,sqrt(dot(d,d)));}double eps=1e-3*g;for(int s=0;s<2;s++){double a;int k=flow(un(add(P[i].x,sc(s?-eps:eps,P[i].d))),A,a,g);if(k<0)return R;vt.push_back(k);an.push_back(a);}E++;}
 // connected?
 vector<int> f(N);iota(f.begin(),f.end(),0);function<int(int)> fd=[&](int a){return f[a]==a?a:f[a]=fd(f[a]);};for(int e=0;e<E;e++)f[fd(vt[2*e])]=fd(vt[2*e+1]);for(int i=1;i<N;i++)if(fd(i)!=fd(0))return R;
 R.ok=true;R.M=M;R.code=canon(E,vt,an,N);
 // info: degree sequence, number of loops, multiplicities, face degrees
 vector<int>deg(N,0);int loops=0;map<pair<int,int>,int> mu;for(int e=0;e<E;e++){int a=vt[2*e],b=vt[2*e+1];deg[a]++;deg[b]++;if(a==b)loops++;mu[{min(a,b),max(a,b)}]++;}
 vector<vector<int>> rot(N);for(int d=0;d<2*E;d++)rot[vt[d]].push_back(d);vector<int> nx(2*E);for(int i=0;i<N;i++){sort(rot[i].begin(),rot[i].end(),[&](int a,int b){return an[a]<an[b];});int k=rot[i].size();for(int j=0;j<k;j++)nx[rot[i][j]]=rot[i][(j+1)%k];}
 vector<int> fd2;vector<char> seen(2*E,0);for(int d=0;d<2*E;d++)if(!seen[d]){int c=0,x=d;do{seen[x]=1;c++;x=nx[x^1];}while(x!=d);fd2.push_back(c);}
 if((int)fd2.size()!=M){R.ok=false;return R;}
 sort(deg.begin(),deg.end());sort(fd2.begin(),fd2.end());ostringstream o;o<<"M="<<M<<" S="<<E<<" loops="<<loops<<" mult=";vector<int> m2;for(auto&x:mu)if(x.first.first!=x.first.second)m2.push_back(x.second);sort(m2.rbegin(),m2.rend());for(int x:m2)o<<x;o<<" degG=";for(int x:deg)o<<x;o<<" degK=";for(int x:fd2)o<<x<<",";R.info=o.str();return R;}
int main_old(int c,char**v){N=atoi(v[1]);double tl=atof(v[2]);rng.seed(atoi(v[3]));struct Ar{vector<V>A;string info;long n;};map<string,Ar> ar;auto t0=chrono::steady_clock::now();long tot=0,bad=0;auto el=[&]{return chrono::duration<double>(chrono::steady_clock::now()-t0).count();};
 auto rec=[&](const vector<V>&A){Res r=type(A);tot++;if(!r.ok){bad++;return;}auto it=ar.find(r.code);if(it==ar.end()){ar[r.code]={A,r.info,1};printf("%.0fs new type %zu: %s  code %s\n",el(),ar.size(),r.info.c_str(),r.code.c_str());fflush(stdout);}else{it->second.n++;if(ud(rng)<.1)it->second.A=A;}};
 if(c>4){ifstream f(v[4]);double x,y;vector<V>A;while(f>>x>>y){double q=1+x*x+y*y;A.push_back(V{2*x/q,2*y/q,(x*x+y*y-1)/q});if((int)A.size()==N){rec(A);A.clear();}}}
 for(int i=0;i<200&&el()<tl;i++){vector<V>A(N);for(auto&a:A)a=rnd();rec(A);}
 while(el()<tl){auto it=ar.begin();advance(it,rng()%ar.size());vector<V>A=it->second.A;double s=exp(log(1e-4)+ud(rng)*log(7000.0));if(ud(rng)<.5){for(auto&a:A)a=un(add(a,sc(s,V{nd(rng),nd(rng),nd(rng)})));}else{int k=rng()%N;A[k]=un(add(A[k],sc(s,V{nd(rng),nd(rng),nd(rng)})));}rec(A);if(ud(rng)<.02){vector<V>B(N);for(auto&a:B)a=rnd();rec(B);}}
 printf("total %ld bad %ld types %zu\n",tot,bad,ar.size());for(auto&x:ar){printf("%s n=%ld code=%s :",x.second.info.c_str(),x.second.n,x.first.c_str());for(auto&a:x.second.A)printf(" (%.10f,%.10f,%.10f)",a[0],a[1],a[2]);printf("\n");}}

static vector<C> roots(vector<C> a){int n=a.size()-1;vector<C> z(n);C w(.4,.9);double R=0;for(int i=0;i<n;i++)R=max(R,abs(a[i]/a[n]));R=1+R;for(int i=0;i<n;i++)z[i]=R*pow(w,i+1);for(int it=0;it<500;it++){double m=0;for(int i=0;i<n;i++){C p=a[n];for(int k=n-1;k>=0;k--)p=p*z[i]+a[k];C q=a[n];for(int j=0;j<n;j++)if(j!=i)q*=z[i]-z[j];C d=p/q;z[i]-=d;m=max(m,abs(d));}if(m<1e-15)break;}return z;}
// configurations of 4 points near the cusp locus: 1/z_i roots of b^4-(2-dl/2)b^2-(s/3)b+e4
int main(int c,char**v){N=4;double tl=atof(v[1]);rng.seed(atoi(v[2]));auto t0=chrono::steady_clock::now();auto el=[&]{return chrono::duration<double>(chrono::steady_clock::now()-t0).count();};
 struct R0{long n;string info;double s;C p4;double dl;};map<string,R0> ar;long tot=0,bad=0;
 while(el()<tl){double s,x,y;do{s=ud(rng)<.5?ud(rng)*12:ud(rng)*3;x=ud(rng)<.5?-20+40*ud(rng):-3+8*ud(rng);y=ud(rng)<.5?20*ud(rng):4*ud(rng);}while(-x/4+1+s*s/16<=0.02);C p4(x,y);double dl=exp(log(1e-3)+ud(rng)*log(60.));
  vector<C> b=roots({(8.-p4)/4.,-s/3,-(2-dl/2),0,1});vector<V>A;for(auto&t:b){C z=1./t;double q=1+norm(z);A.push_back(V{2*z.real()/q,2*z.imag()/q,(norm(z)-1)/q});}
  Res r=type(A);tot++;if(!r.ok){bad++;continue;}auto it=ar.find(r.code);if(it==ar.end()){ar[r.code]={1,r.info,s,p4,dl};printf("%.0fs new %zu: %s s=%.4f p4=%.4f%+.4fi dl=%.4g code %s\n",el(),ar.size(),r.info.c_str(),s,x,y,dl,r.code.c_str());fflush(stdout);}else it->second.n++;}
 printf("total %ld bad %ld\n",tot,bad);for(auto&q:ar)printf("%ld %s s=%.4f p4=%.4f%+.4fi dl=%.4g code %s\n",q.second.n,q.second.info.c_str(),q.second.s,q.second.p4.real(),q.second.p4.imag(),q.second.dl,q.first.c_str());}
