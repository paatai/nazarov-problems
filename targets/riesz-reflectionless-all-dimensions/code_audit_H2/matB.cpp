// Curated by Paata Ivanisvili
// own matrices A[sigma_i,sigma_j], M^(i,j) for the four nodes 0,a,b,i, at given s and eta (s'=4-s-eta, e=(3s-4)/2+eta, Q=2-s, dl=2Q-2q); eta=0: limit values. Exact k and |zeta|^dl on the tail at x.
#include "own2.h"
int main(int ac,char**av){string pre=av[1];Q_ s=strtoflt128(av[2],0),eta=strtoflt128(av[3],0);gl(12);Pr P=eta==0?lim(s):pert(s,eta);const char*nm[4]={"_0.txt","_a.txt","_b.txt","_i.txt"};vector<Mod> M;for(int i=0;i<4;i++){Cert C=loadc((pre+nm[i]).c_str());M.push_back(setup(C,P));}
  Mod&F=M[1];size_t n=F.N.size(),n0=M[0].N.size();for(int i=0;i<4;i++)for(size_t k=0;k<n0;k++)if(M[i].N[k].z.c!=F.N[k].z.c||M[i].N[k].z.u!=F.N[k].z.u||M[i].N[k].z.a!=F.N[k].z.a){printf("different rings\n");return 1;}
  auto w=[&](int i,size_t k)->Q_{return k<M[i].N.size()?M[i].N[k].w:(Q_)0;};Q_ A[4][4]={},L[4]={};vector<At> at_;for(size_t k=0;k<n;k++)at_.push_back(at(F,F.N[k].z));
  for(size_t a=0;a<n;a++)for(size_t b=0;b<=a;b++){Q_ v=(twoK0(P,F.N[a].z,at_[a],F.N[b])+two2(P,F.N[a].z,at_[a],F.N[b]))/2;for(int i=0;i<4;i++)for(int j=0;j<4;j++)A[i][j]+=v*(w(i,a)*w(j,b)+(a!=b?w(i,b)*w(j,a):0));}
  for(size_t a=0;a<n;a++){Q_ v=potTq(F,F.N[a].z,at_[a])/2;for(int i=0;i<4;i++)L[i]+=w(i,a)*v;}
  // self energy of the unit tail: K0-part (2/q)T0^(2-p-q) int_0^oo F_0(w)dw, F_0(w)=sinh(pw)(2cosh w)^-q-sinh((p-q)w) (own closed form of -int u kk(u)du)
  Q_ p=P.p,q=P.q,I=0;for(int k=0;k<300;k++)for(size_t j=0;j<GX.size();j++){Q_ x=k+0.5Q+0.5Q*GX[j];Q_ f=0.5Q*expq((p-q)*x)*(expm1q(-q*log1pq(expq(-2*x)))+expq(-2*(p-q)*x)-expq(-2*p*x)*pw(1+expq(-2*x),-q));I+=0.5Q*GW[j]*f;}
  Q_ T0=F.C.T0,g=(p+q)/2,e0=2/q*pw(T0,2-p-q)*I,eQ=0;vector<Q_> ta,wt;for(int k=0;k<70;k++)for(size_t j=0;j<GX.size();j++){Q_ t=k+0.5Q+0.5Q*GX[j];ta.push_back(T0*expq(-t));wt.push_back(0.5Q*GW[j]*T0*expq(-g*t));}
  vector<Q_> kk,ff;for(Q_ t:ta){kk.push_back(kf(F,{1,0,t}));ff.push_back(pw(1+t,P.dl/2));}for(size_t a=0;a<ta.size();a++)for(size_t b=0;b<=a;b++)eQ+=(a==b?1:2)*wt[a]*wt[b]*(kk[a]+kk[b])/2*ff[a]*ff[b]*pw(ta[a]+ta[b],-P.Q);
  for(int i=0;i<4;i++)for(int j=0;j<4;j++)A[i][j]+=M[i].C.wT*L[j]+M[j].C.wT*L[i]+M[i].C.wT*M[j].C.wT*(e0+eQ);
  printf("%s s=%.6f eta=%.0e: tail self energy K0/w^2 %.10f (e_0(q)=%.10f)\n",pre.c_str(),D(s),D(eta),D(e0),D((3-pw(2,2-q))/(2*q*(1-q))));
  for(int i=0;i<3;i++){int j=i+1;const Cert&a=M[i].C,&b=M[j].C;Q_ m11=a.kp1*a.g0+a.kp2*a.g1-A[i][i],m22=b.kp1*b.g0+b.kp2*b.g1-A[j][j],m12=(a.kp1*b.g0+a.kp2*b.g1+b.kp1*a.g0+b.kp2*a.g1)/2-A[i][j];bool ok=m11>0&&m22>0&&(m12>=0||m12*m12<m11*m22);printf("   M(%d,%d) = [%.8f %.8f; %.8f]  strictly copositive: %d  positive definite: %d\n",i,j,D(m11),D(m12),D(m22),ok,m11>0&&m11*m22>m12*m12);}
  fflush(stdout);}
