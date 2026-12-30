// Curated by Paata Ivanisvili
// paper audit 1, N121: search for counterexamples to the seven inequalities among convex hulls of 40 points (no structure assumed)
#include <bits/stdc++.h>
using namespace std; typedef double D; typedef complex<D> C; typedef vector<C> P; const D pi=acos(-1.);
D cr(C a,C b){return a.real()*b.imag()-a.imag()*b.real();}
P hull(P p){sort(p.begin(),p.end(),[](C a,C b){return a.real()<b.real()||(a.real()==b.real()&&a.imag()<b.imag());});P h(2*p.size());int k=0,n=p.size();
 for(int i=0;i<n;i++){while(k>1&&cr(h[k-1]-h[k-2],p[i]-h[k-1])<=0)k--;h[k++]=p[i];}for(int i=n-2,t=k+1;i>=0;i--){while(k>=t&&cr(h[k-1]-h[k-2],p[i]-h[k-1])<=0)k--;h[k++]=p[i];}h.resize(k-1);return h;}
struct Q{C o;D r;}; Q two(C a,C b){return{(a+b)/2.,abs(a-b)/2};} Q three(C a,C b,C c){C u=b-a,v=c-a;D d=2*cr(u,v);C z=C(v.imag()*norm(u)-u.imag()*norm(v),u.real()*norm(v)-v.real()*norm(u))/d;return{a+z,abs(z)};}
Q circ(const P&p){Q q{p[0],0};int n=p.size();auto out=[&](C z){return abs(z-q.o)>q.r*(1+1e-12);};for(int i=1;i<n;i++)if(out(p[i])){q={p[i],0};for(int j=0;j<i;j++)if(out(p[j])){q=two(p[i],p[j]);for(int k=0;k<j;k++)if(out(p[k]))q=three(p[i],p[j],p[k]);}}return q;}
D val(const P&pp,int t){P h=hull(pp);int n=h.size();if(n<3)return 0;D L=0,A=0,dm=0;C b=0,g=0,s=0;for(int i=0;i<n;i++){C a=h[i],c=h[(i+1)%n],z=h[(i+n-1)%n];D l=abs(c-a);L+=l;b+=(a+c)/2.*l;D w=cr(a-h[0],c-h[0]);A+=w/2;g+=w*(a+c+h[0])/6.;s+=a*arg((c-a)/(a-z));for(int j=i+1;j<n;j++)dm=max(dm,abs(h[j]-a));}
 b/=L;g/=A;s/=2*pi;Q q=circ(h);D w=L/pi;switch(t){case 0:return abs(b-q.o)/q.r;case 1:return abs(b-q.o)/dm;case 2:return abs(b-q.o)/w;case 3:return abs(s-b)/w;case 4:return abs(s-b)/dm;case 5:return abs(s-b)/q.r;}return abs(g-q.o)/w;}
int main(){const char*nm[]={"b,o/R","b,o/diam","b,o/w","s,b/w","s,b/diam","s,b/R","g,o/w"};D c[]={.389004677,.1945023385,.237882574,.0579023389,.04057788123,.08115576247,.26349020013};mt19937_64 r(11);normal_distribution<D>N;uniform_real_distribution<D>U;
 for(int t=0;t<7;t++){D best=0;for(int st=0;st<6;st++){P p(40);D asp=.2+.8*U(r);for(auto&z:p)z=C(N(r),asp*N(r));D v=val(p,t),sg=.5;int ok=0;for(int it=1;it<=150000;it++){P q=p;int i=r()%40;D sc=sg*pow(10,-3*U(r));q[i]+=sc*C(N(r),N(r));if(it%7==0)q[r()%40]+=sc*C(N(r),N(r));if(it%50==1)q[i]=(q[r()%40]+q[r()%40])/2.*1.02;D u=val(q,t);if(u>v){v=u;p=q;}if(it%30000==0)sg/=3;}best=max(best,v);}
 printf("%-9s best %.8f  constant %.8f  quotient %.6f %s\n",nm[t],best,c[t],best/c[t],best>c[t]?"EXCEEDED":"");fflush(stdout);}}
