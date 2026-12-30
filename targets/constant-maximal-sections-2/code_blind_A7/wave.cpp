// Curated by Paata Ivanisvili
// d=3. For a grid of u: E_lambda(u) = V_phi - V_{phi+psi}, and S0(u) = int_{C_u} sigma0 <xi_1,u>^2,
// sigma0 = 2(mu_phi(xi)-v)h - h^2 (and the control without mu_phi), h = -a sin(lambda x_1).
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <vector>
#include <complex>
#include <thread>
using namespace std; typedef complex<double> cd; typedef double D;
static D lam; static const D X0=0.45, RAD=0.30, AMP=0.5;
static cd z3[3], z5[3]; static D A3=0.35, A5=0.12;
static cd dotc(const cd*z,const D*t){return z[0]*t[0]+z[1]*t[1]+z[2]*t[2];}
static D phi_mu(const D*u){ // mu_phi = k P_{k-1}(0) phi_k : factors -3/2, 15/8
  cd a=dotc(z3,u), b=dotc(z5,u); return -1.5*A3*real(a*a*a)+1.875*A5*real(b*b*b*b*b);}
static void gradphi(const D*t,D*g){ cd a=dotc(z3,t), b=dotc(z5,t); // euclidean gradient (only products with tangent vectors are used)
  for(int i=0;i<3;i++) g[i]=A3*3*real(a*a*z3[i])+A5*5*real(b*b*b*b*z5[i]);}
static D dot(const D*a,const D*b){return a[0]*b[0]+a[1]*b[1]+a[2]*b[2];}
static void work(const vector<D>&z,int B,int NT,int i0,int i1,vector<D>&out){
  int NL=2*B+2;
  for(int i=i0;i<i1;i++) for(int j=0;j<NL;j++){
    D s=sqrt(1-z[i]*z[i]), f=2*M_PI*j/NL; D u[3]={s*cos(f),s*sin(f),z[i]};
    D p[3]={-sin(f),cos(f),0}, q[3]={-z[i]*cos(f),-z[i]*sin(f),s};
    D muu=phi_mu(u), M=0,I1=0,I2=0,S0=0,Sc=0;
    for(int k=0;k<NT;k++){ D t=M_PI*k/NT; D th[3]; for(int l=0;l<3;l++) th[l]=cos(t)*p[l]+sin(t)*q[l];
      if(th[2]>0) for(int l=0;l<3;l++) th[l]=-th[l];
      D w=1-th[2], x1=th[0]/w, x2=th[1]/w; D r2=((x1-X0)*(x1-X0)+(x2-X0)*(x2-X0))/(RAD*RAD); if(r2>=1) continue;
      D a=AMP*exp(1-1/(1-r2)); D da=-a/((1-r2)*(1-r2)); // da/d(r2)
      D xi[3]={1-x1*th[0], -x1*th[1], x1*(1-th[2])}, xi2[3]={-x2*th[0],1-x2*th[1],x2*(1-th[2])};
      D c1=dot(xi,u), c2=dot(xi2,u); // grad x_i = xi_i/w
      D ax1=da*2*(x1-X0)/(RAD*RAD), ax2=da*2*(x2-X0)/(RAD*RAD);
      // d_u of atilde=(1-theta_3)a : -u_3 a + w*(ax1*c1+ax2*c2)/w
      D dut=-u[2]*a+ax1*c1+ax2*c2;
      D sn=sin(lam*x1), cs=cos(lam*x1), h=-a*sn, dpsi=h*c1+cs*dut/lam;
      D g[3]; gradphi(th,g); D dphi=dot(g,u), v=dot(g,xi), mx=phi_mu(xi);
      M+=dpsi; I1+=dphi*dpsi; I2+=dpsi*dpsi; S0+=(2*(mx-v)*h-h*h)*c1*c1; Sc+=(-2*v*h-h*h)*c1*c1; }
    D c=2*M_PI/NT; M*=c;I1*=c;I2*=c;S0*=c;Sc*=c;
    D E=2*muu*M+M*M/(2*M_PI)-2*I1-I2; D*o=&out[4*((size_t)i*NL+j)]; o[0]=E;o[1]=S0;o[2]=Sc;o[3]=M; }}
int main(int ac,char**av){ lam=atof(av[1]); int B=atoi(av[2]), NT=atoi(av[3]); 
  cd I(0,1); D al=0.7, be=0.4; // null vectors
  z3[0]=cos(al); z3[1]=I; z3[2]=sin(al); z5[0]=I*cos(be); z5[1]=I*sin(be); z5[2]=1.0;
  vector<D> z(B+1); FILE*f=fopen("nodes.bin","rb"); if(fread(z.data(),8,B+1,f)!=(size_t)B+1) return 1; fclose(f);
  vector<D> out(4*(size_t)(B+1)*(2*B+2)); int T=8; vector<thread> th;
  for(int t=0;t<T;t++) th.emplace_back(work,cref(z),B,NT,(B+1)*t/T,(B+1)*(t+1)/T,ref(out)); for(auto&x:th) x.join();
  f=fopen("out.bin","wb"); fwrite(out.data(),8,out.size(),f); fclose(f); }
