// Curated by Paata Ivanisvili
// formal next-order problem (corrected): chi_rho' = -max_eta (f(t,eta)-rho-t chi)/eta, chi_rho(1)=-rho; Delta = c_rho - c computed directly
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <vector>
#include <algorithm>
using namespace std;
const double GR=2.0; int M,R,n0,n1; double theta; int NN;
vector<vector<double>> f,Jv; vector<double> u,c,k0,et,tn; vector<vector<int>> hs; // hull nodes
double Pi(double e){ double z=log2(e)-theta; double fr=z-floor(z+1e-12); if(fr<0)fr=0; double x=pow(2,fr)-1; return log2(1+x)-2*x/(1+x);} 
// slope function: K(i,C)=max_n (f[i][n]-C)/et[n] over hull nodes, C>=c[i]
double Kmax(int i,double C){ const vector<int>&h=hs[i]; int lo=0,hi=h.size()-1; // unimodal in node index
  while(lo<hi){int m=(lo+hi)/2; double a=(f[i][h[m]]-C)/et[h[m]],b=(f[i][h[m+1]]-C)/et[h[m+1]]; if(a>=b)hi=m; else lo=m+1;} return (f[i][h[lo]]-C)/et[h[lo]]; }
double Delta(int i,double rho){ // integrate Delta' = (Delta-rho)/t + t (k0-krho), Delta(1)=0, down to u_i ; Heun
  double D=0; for(int m=M;m>i;m--){ double t=u[m],h=u[m]-u[m-1],t2=u[m-1]; auto rhs=[&](int q,double tt,double DD){ double kk=(q>=0&&hs[q].size())?Kmax(q,c[q]+DD):0; return (DD-rho)/tt+tt*(k0[q]-kk); };
      double r1=rhs(m,t,D); double D1=D-h*r1; double r2=rhs(m-1,t2,D1); D-=0.5*h*(r1+r2); } return D; }
int main(int argc,char**argv){ M=atoi(argv[1]); R=atoi(argv[2]); theta=atof(argv[3]); int sw=atoi(argv[4]); int oct1=16,oct0=-14; n0=oct0*R;n1=oct1*R; NN=n1-n0+1; et.resize(NN); for(int n=0;n<NN;n++)et[n]=pow(2,theta+(double)(n+n0)/R);
  u.resize(M+1); for(int i=0;i<=M;i++)u[i]=pow((double)i/M,GR); c.assign(M+1,0);k0=c;tn=c; f.assign(M+1,vector<double>(NN,0)); Jv=f; hs.resize(M+1);
  auto far=[&](int i,int n){double e=et[n]; return u[i]*(1-u[i])*e*(-log2(e)+Pi(e));};
  for(int i=0;i<=M;i++){for(int n=0;n<NN;n++){ double e=et[n]; f[i][n]= e>1?far(i,n):0; } hs[i].clear(); for(int n=0;n<NN;n++)hs[i].push_back(n);} 
  double old=1e9; for(int s=0;s<sw;s++){
#pragma omp parallel for schedule(dynamic,2)
    for(int i=1;i<=M;i++){ for(int n=NN-1;n>=0;n--){ double e=et[n]; double rho=u[i]*(2*e-u[i]*u[i]/2); if(n>=NN-R){Jv[i][n]=far(i,n); continue;} if(rho<=0){Jv[i][n]=-1e300; continue;} Jv[i][n]=0.5*(f[i][n+R]+c[i]+Delta(i,rho)); } }
    double chi=0; for(int i=M;i>=1;i--){ auto kk=[&](double w,double ch,double uu){ double b=-1e300; for(int n=0;n<NN;n++){ double Jn; if(i==M) Jn=Jv[M][n]; else { double A=Jv[i][n],B=Jv[i+1][n]; if(A<-1e200||B<-1e200) continue; Jn=A*(1-w)+B*w;} if(Jn<-1e200) continue; double v=(Jn-uu*ch)/et[n]; if(v>b)b=v; } return b; };
        if(i<M){ double h=u[i+1]-u[i]; int sub=4; for(int q=0;q<sub;q++){ double w1=1-(double)q/sub,w2=1-(double)(q+1)/sub,wm=(w1+w2)/2; double u1=u[i]+h*w1,um=u[i]+h*wm; double k1=kk(w1,chi,u1); double k2=kk(wm,chi+0.5*h/sub*k1,um); chi+=h/sub*k2; } }
        c[i]=u[i]*chi; k0[i]=kk(0,chi,u[i]); }
    double ch=0; for(int i=1;i<=M;i++){ vector<int> st; auto X=[&](int q){return q<0?0.0:et[q];}; auto Y=[&](int q){return q<0?c[i]:Jv[i][q];}; st.push_back(-1); for(int n=0;n<NN;n++){ if(Jv[i][n]<-1e200) continue; while(st.size()>=2){int b=st.back(),a=st[st.size()-2]; if((Y(b)-Y(a))*(X(n)-X(a))<=(Y(n)-Y(a))*(X(b)-X(a))) st.pop_back(); else break;} st.push_back(n);} 
      size_t p=0; for(int n=0;n<NN;n++){ while(p+1<st.size()&&X(st[p+1])<et[n])p++; int a=st[p],b=st[min(p+1,st.size()-1)]; double v= a==b?Y(a):Y(a)+(Y(b)-Y(a))*(et[n]-X(a))/(X(b)-X(a)); if(st[p]==n) v=Y(n); ch=max(ch,fabs(v-f[i][n])/(1+et[n])); f[i][n]=v; } tn[i]=st.size()>1?X(st[1]):0; hs[i].assign(st.begin()+1,st.end()); }
    double I=0; for(int i=0;i<M;i++) I+=0.5*(k0[i]+k0[i+1])*(u[i+1]-u[i]); double I2=c[M/5]/u[M/5]; bool fin=fabs(I-old)<1e-9; if(fin||s==sw-1){printf("theta %.4f M %d R %d sweep %d ch %.1e I %.8f c/u(at %.4f) %.8f\n",theta,M,R,s,ch,I,u[M/5],I2); break;} old=I; }
  if(argc>5) for(int i=0;i<=M;i+=M/20) { printf("u %.4f c %.6f k0 %.6f nodes(log2-theta):",u[i],c[i],k0[i]); for(size_t q=0;q<hs[i].size()&&q<9;q++)printf(" %.3f",log2(et[hs[i][q]])-theta); printf("\n"); }
}
