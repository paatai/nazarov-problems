// Curated by Paata Ivanisvili
// Test of the time shift (11.16) for the actual orbits: complex times x_1, x_2 at which the unstable curves of the two families for
// w = 2 sinh^2(kappa/2) sin 2 theta pass the same complex point c = Theta(xi - i eta). Theory: x_1 - x_2 = kappa_1 (c - pi/2) + O(eps), kappa_1 = (4/3) tan(beta)/N.
#include "bodies.cpp"
double centre(const Dbl&D,int f){double x=0;for(int it=0;it<60;it++){int L=D.len(x+.5);double g=D.orb(x,f,L).back().real()-M_PI/2,d=(D.orb(x+1e-5,f,L).back()-D.orb(x-1e-5,f,L).back()).real()/2e-5;x-=g/d;if(fabs(g/d)<1e-14)break;}return x;}
Z time_(const Dbl&D,Z c,int f,Z x){for(int it=0;it<60;it++){int L=D.len(x.real()+.5);Z g=D.orb(x,f,L).back()-c,d=(D.orb(x+1e-5,f,L).back()-D.orb(x-1e-5,f,L).back())/2e-5;x-=g/d;if(abs(g/d)<1e-13)break;}return x;}
int main(){ int Ns[3]={4,8,6},ps[3]={1,3,1}; for(int a=0;a<3;a++)for(double ka:{0.2,0.1,0.05,0.025}){ int N=Ns[a]; Dbl D; double be=M_PI*ps[a]/N; D.N=N;D.beta=be;D.cb=cos(be);D.tb=tan(be);D.nc=N*D.cb*D.cb;D.kappa=ka;D.lam=exp(ka);D.c0=2*sinh(ka/2)*sinh(ka/2);
    double l=D.lam,il=1/l,k=D.tb/N; D.c2=-k*((l-1)*(l-1)-(1-il)*(1-il))/(l*l-l+il*il-il); double k1=4*k/3,x1=centre(D,0),x2=centre(D,1); double worst=0; 
    printf("N=%d p=%d kappa=%.2f:",N,ps[a],ka); for(int j=0;j<4;j++){ double xi[4]={2,0,-2,1},et[4]={1.0,1.3,1.2,0.6}; Z u(xi[j],-et[j]),c=2.*atan(exp(u)); Z t1=time_(D,c,0,u/ka)-x1,t2=time_(D,c,1,u/ka)-x2,th=k1*(c-M_PI/2),df=t1-t2; worst=max(worst,abs(df-th)); if(j==1)printf("  x1-x2 = %.5f%+.5fi, theory %.5f%+.5fi;",df.real(),df.imag(),th.real(),th.imag()); }
    printf("  largest error at 4 points %.5f = %.3f kappa\n",worst,worst/ka); } }
