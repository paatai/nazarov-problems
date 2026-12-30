// Curated by Paata Ivanisvili
// Random containment test for reg1.hpp / reg2.hpp: random concave profiles sigma, random boxes around their node values;
// compares the bounds of the box routine (info[]) with values computed from sigma on a fine grid.
#include <random>
#include <vector>
#ifdef REG1
#include "reg1.hpp"
#else
#include "reg2.hpp"
#endif
int main(){ mt19937_64 g(5); uniform_real_distribution<double> U(0,1); long long n=0,bad=0; double w1=9,w2=9,w3=9,w4=9;
  for(int tr=0;tr<60000;tr++){
    // random concave sigma: minimum of a few affine functions, normalized to max 1, sigma>=0
    int k=2+int(U(g)*5); vector<double> c(k),s(k); double steep=pow(10,U(g)*2.5); for(int i=0;i<k;i++){ s[i]=(U(g)-.5)*2*(i==0?steep:(i==1?-steep*U(g):3)); double x0=U(g)*(U(g)<.5?1:0.1); c[i]=1-s[i]*x0; }
    s[0]=fabs(s[0]); s[1]=-fabs(s[1])*U(g);
    const int M=4000; vector<double> v(M+1); double mx=-1e9; int im=0; auto f=[&](double y){double m=1e9; for(int i=0;i<k;i++) m=min(m,c[i]+s[i]*y); return m;};
    double mn=1e9; for(int i=0;i<=M;i++){v[i]=f(double(i)/M); if(v[i]>mx){mx=v[i];im=i;} mn=min(mn,v[i]);} double sh=-mn+U(g)*U(g)*(mx-mn); if(mx-mn<1e-3) continue; double sc=1/(mx+sh); for(auto&z:v) z=(z+sh)*sc; auto sig=[&](double y){return (f(y)+sh)*sc;}; double T=double(im)/M;
#ifdef REG1
    double rho=0.1*U(g);
#else
    double rho=0.06*pow(2/0.06,U(g)); if(T<0.03) continue;
#endif
    // true quantities
    double A=0; for(int j=0;j<NC;j++){ // sum over cells with Jensen points: compare with the same discretization, but max over all y
      double m=0; for(int i=0;i<=M;i++) m=max(m,NUM[j]*v[i]-NUC[j]*double(i)/M/rho); A+=m; }
    double m2=0,m3=0; vector<double> S2(M+1,0); for(int i=0;i<M;i++){double a=v[i],b=v[i+1]; m2+=I2(a,b)/M;m3+=I3(a,b)/M; S2[i+1]=m2;} double r=m3/m2;
    Bx b; double wd=pow(10,-3+2.5*U(g)); auto lohi=[&](double x,double&l,double&u,double w){l=max(0.0,x-w*U(g));u=x+w*U(g);};
#ifdef REG1
    lohi(rho,b.r0,b.r1,0.02*U(g)); b.r1=min(b.r1,0.1); double H=rho*et[J],PiH=0; for(int i=0;i<2000;i++){double y=H+(1-H)*(i+.5)/2000; double z=sig(y); PiH+=z*z/2000;} b.P0=max(0.0,PiH-1e-5-wd*U(g)); b.P1=min(1.0,PiH+1e-5+wd*U(g)); for(int i=0;i<=J;i++){lohi(sig(rho*et[i]),b.l[i],b.u[i],wd); b.u[i]=min(b.u[i],1.0);}
#else
    b.r0=rho*(1-0.1*U(g)*wd);b.r1=rho*(1+0.1*U(g)*wd); b.T0=T*(1-0.1*wd*U(g)); b.T1=min(1.0,T*(1+0.1*wd*U(g))); double P=0; if(T<1){for(int i=0;i<2000;i++){double y=T+(1-T)*(i+.5)/2000; double z=sig(y); P+=z*z/2000;}} else P=0.5; b.P0=max(1.0/3-1e-12,P-1e-5-wd*U(g)); b.P1=min(1.0,P+1e-5+wd*U(g)); for(int i=0;i<J;i++){lohi(sig(T*xx[i]),b.l[i],b.u[i],wd); b.u[i]=min(b.u[i],1.0);} b.l[J]=b.u[J]=1;
#endif
    if(!tighten(b)){ bad++; if(bad<5) printf("tighten rejects a valid box\n"); continue; }
    double in[4]; evalb(b,in); double At=in[3]; if(At<1) At=1;
    // true G for A=At: F^3=Pi/(Pi+Y) at all grid points, but F itself (true) is unknown; the bound must be below the concave majorant of these points
    vector<double> X,F; X.push_back(0);F.push_back(1); double Y=0; for(int i=0;i<M;i++){double a=(v[i]+v[i+1])/2,z=(i+.5)/M; Y+=a*a*(At+2*rho*a/(1-z))/M; double Pi=m2-S2[i+1]; X.push_back(double(i+1)/M);F.push_back(cbrt(max(0.0,Pi)/(Pi+Y+1e-300)));} F.back()=0; vector<int> st; for(int i=0;i<=M;i++){ while(st.size()>1){int p=st[st.size()-1],q=st[st.size()-2]; if((F[p]-F[q])*(X[i]-X[q])<=(F[i]-F[q])*(X[p]-X[q])) st.pop_back(); else break;} st.push_back(i);} double G=0; for(size_t i=0;i+1<st.size();i++) G+=(X[st[i+1]]-X[st[i]])*I3(F[st[i]],F[st[i+1]]); G-=0.25;
#ifdef REG1
    double Gl=in[2]*1.0, Gt=G/rho;
#else
    double Gl=in[2], Gt=G;
#endif
    n++; double e1=A-in[0],e2=in[1]-r,e3=Gt-Gl; w1=min(w1,e1);w2=min(w2,e2);w3=min(w3,e3/(1+fabs(Gt))); if(e1<-1e-3||e2<-1e-3||e3<-2e-3*(1+Gt)){bad++; if(bad<8) printf("violation: A %.5f>=%.5f r %.5f<=%.5f G %.5f>=%.5f rho %.4f T %.4f wd %.4f\n",A,in[0],r,in[1],Gt,Gl,rho,T,wd);} }
  printf("tests %lld violations %lld; smallest slack: A %.2e, r %.2e, G %.2e (grid error about 1e-3)\n",n,bad,w1,w2,w3); }
