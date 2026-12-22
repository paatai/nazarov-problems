// Curated by Paata Ivanisvili
// Verification of the computation for n = 6, 1 <= lambda <= 1.003: hypotheses of Proposition 6.3 of the paper "The eighth Busemann-Petty problem in dimensions five and six".
// Input: the output of convert_region6.py (parameters and multipliers only).  Interval arithmetic and Taylor forms of verify6.cpp.
#define PART_OF_REGION
#include "verify6.cpp"
static T tp1(I x){return T{x,I(1),I(0)};}
static Cert rc3(){rd();return rc();}                                                                                                  // the stored m_0 is ignored
static T poly(I x,const Po&p){return Pl(p)(x);}
// Gamma(a, max(kh chi_*(a), x0)) <= C (a-1)^2 - g for all a in [alo, ahi]
static bool gamok(double Cc,double g,double x0,double alo,double ahi,double kh){Po M;M[0]=I(Cc)-I(g);M[1]=-(I(2)*I(Cc));M[2]=I(Cc);
  auto G=[&](I x,I X){double z=max(dn(kh*chi(dn(X.a))),x0);Po p;for(auto&t:M)p[t.first]=-t.second;if(dn(X.a*z)>=1){I Z(z);add(p,n+1,I(1)-Z);add(p,0,(I(1)-I(1)/ipow(Z,n))/I(n));}else{add(p,n+1,I(1));add(p,n,-(I(n+1)/I(n)));add(p,0,I(1)/I(n));}return poly(x,p);};
  if(g>0)return sup(G,pieces(alo,ahi,64),0,NA,0.0,true)<0;
  // g = 0: G(a) <= C (a-1)^2 is an equality at a = 1; near a = 1 use G(a) = (a-1)^2 (1/n) sum j a^{j-1}
  for(int i=0;i<200;i++){I A(0.98+0.0002*i-1e-12,0.9802+0.0002*i+1e-12);I s(0);for(int j=1;j<=n;j++)s=s+I(j)*ipow(A,j-1);if(!((s/I(n)).b<=Cc))return false;}
  return sup(G,pieces(alo,0.98,64),0,NA,0.0,true)<0&&sup(G,pieces(1.02,ahi,64),0,NA,0.0,true)<0;}
int main(){
  constants();trap();joint();double la=rd(),lb=rd();if(la!=1.0)die("lambda_a");Cell q(la,lb,1.0,9.0,0.0);if(q.r1!=q.r)die("r1");Cert cN=rc3(),cb=rc3(),far[3]={rc3(),rc3(),rc3()},cv=rc3();
  double x0=rd(),eps=rd(),ej=rd(),c=rd(),cq=rd(),kap4=rd(),Cc=rd(),g1=rd(),g2=rd();Po zero,xn;xn[n]=I(1);double N1=min(bound(q,cN,xn,1e-10),q.Nb),b=bound(q,cb,zero,1e-10,0,true,I(-1));
  Po y=YY(),Q;Q[n+2]=I(1);Q[0]=I(-1);I X0(x0),Q0=ipow(X0,n+2)-I(1),y0=ipow(X0,m)-I(1),w0=q.om0(x0);
  auto farb=[&](const Cert&ce,const Po&f){Fun A,B;A.q=B.q=&q;Po p;add(p,q.comb(ce),I(-1));A.P=Pl(p);add(p,f,I(1));B.P=Pl(p);return max(sup(A,pieces(q.r,x0,64),1e-9,NB),sup(B,pieces(x0,q.R,64),1e-9,NB));};
  Po fQ=Q,fy=y,f1;add(fQ,0,-Q0);add(fy,0,-y0);f1[0]=I(1);double BQ=farb(far[0],fQ),By=farb(far[1],fy),Bs=farb(far[2],f1);
  I th4=NU2-NU4;Po y2;add(y2,2*m,I(1));add(y2,m,I(-2));add(y2,0,I(1));Po gy=y;add(gy,Q,-I(cq));Po U;add(U,y2,NU4);double v=bound(q,cv,U,1e-10,0,false,I(0),I(0),{Cap{th4.b,1e150,false,Pl(gy)}});
  I s1=q.d1(1.0)/I(m),b1=I(b)+s1*I(By),L=I(m)/I(n)*Log(I(N1))+I(Cc)*I(v);double Lb=L.b;I eL(wid(exp(Lb),-1),wid(exp(Lb),1));I th((I(Lb)/(eL-I(1))).a);                      // L/(e^L-1) decreases in L
  double be=0.05;while(!(cap(be).a>=Bs))be+=0.0002;double jz=4.4934;I js=Sin(jz),jc2(wid(cos(jz),-1),wid(cos(jz),1));bool okj=(js-I(jz)*jc2).a>0&&jz>3.1416&&jz<6.28;                       // sin z - z cos z increases on (0,pi), decreases on (pi,2pi): no zero of J_{3/2} on (0, 4.4934]
  double Lam=(sq(I(jz)/I(be))-I(10)/I(3)).a;I cn=I(9)*PI/I(32);double kf=1e9;for(double t=0.05;t<1.55;t+=0.005){I s=Sin(t),co(wid(cos(t),-1),wid(cos(t),1)),s3=(I(2)-I(3)*co+co*sq(co))/I(3),s4=(I(12)*I(t)-I(8)*Sin(2*t)+Sin(4*t))/I(32);I ym=ipow(I(q.R),m)-I(1)-y0;kf=min(kf,(cn*(I(By)/s+I(2)*ym*(s3-s4/s)/(I(3)*PI/I(8)))).b);}
  // the inequality (H), that is (6.2)
  double alo=(YN/I(q.smax)).a,ahi=min(MN.b,(MN*I(N1)).b),kh=(Sqrt(I(1)/I(n+2))/I(q.sb)).a;bool o4=Cc>3.5&&g1>=0&&g2>=0&&gamok(Cc,0,0,alo,ahi,kh);
  // 0 <= xi <= 0.02, all a > 0:  C(a-1)^2 - Gamma(a,1+xi) >= xi^2 min( (7/2)(1-7/(2C)) - (28/3) xi, (C-7/2)/(1+xi)^2 )   (Lemma 6.4)
  for(int i=0;i<200;i++){I X(0.0001*i,0.0001*(i+1)+1e-18);I m1=I(3.5)*(I(1)-I(3.5)/I(Cc))-I(28)/I(3)*X,m2=(I(Cc)-I(3.5))/sq(I(1)+X),g=I(g1)/(I(1)+I(g2)*X);if(!(m1.a>=g.b&&m2.a>=g.b))o4=false;}
  double x=0.02;while(o4&&x<q.R-0.99){double z=x*1.003;I Z(z);if(!gamok(Cc,(I(g1)*sq(Z)/(I(1)+I(g2)*Z)).b,dn(1+x),alo,ahi,kh)){o4=false;printf("(H) fails near xi = %.4f\n",x);}x=z;}
  // the function F of Proposition 6.3 minus (x-1)^2/4
  I E(eps),EJ(ej),cc(c),cQ(cq),d2(20),k1=(I(1)+I(1)/E)*d2*I(BQ);double c0=q.sb;Po vol;vol[n]=I(m)/I(n);vol[m]=I(-1);vol[0]=I(1)/I(n);Po sqr;sqr[2]=I(1);sqr[1]=I(-2);sqr[0]=I(1);
  auto gam=[&](I x){T xi=I(1)/I(c0)*tp1(x)-C(I(1));I u=I(1)+I(g2)*xi.v;T iu{I(1)/u,-(I(g2)*xi.d)/sq(u),sq(I(g2)*xi.d)/(u*sq(u))};return I(g1)*(sq(xi)*iu);};
  auto Fn=[&](I x,bool g){T w=q.om(x),yy=poly(x,y),QQ=poly(x,Q);T r=th*(I(32)*(sq(w)-b1*(s1*yy-w))-I(20)*(I(1)+E)*sq(w-cc*QQ))-I(Cc)*(I(1)+EJ)*(NU4*sq(yy)+th4*(I(1)+E)*sq(yy-cQ*QQ))-poly(x,vol)-I(kap4)*poly(x,sqr);return g?r+gam(x):r;};
  auto Ff=[&](I x){T w=q.om(x),Qf=poly(x,fQ),yf=poly(x,fy),wf=w-C(w0),yy=poly(x,y);return th*(C(I(32)*sq(w0))-(I(32)*b1)*(s1*yy-C(w0))-I(20)*(C((I(1)+E)*sq(w0-cc*Q0))+(k1*sq(cc))*Qf)+I(Lam)*sq(wf))-I(Cc)*((I(1)+EJ)*(C(NU4*sq(y0)+th4*(I(1)+E)*sq(y0-cQ*Q0))+(th4*k1*sq(cQ))*Qf)+((I(1)+I(1)/EJ)*I(kf))*yf)+gam(x)-poly(x,vol)-I(kap4)*poly(x,sqr);};
  auto neg=[](T t){return T{-t.v,-t.d,-t.s};};T at=Fn(I(1),false);bool o1=at.v.a<=0&&at.v.b>=0&&at.d.a<=0&&at.d.b>=0;double ms=1e9;for(int i=0;i<400;i++){I X(0.97+0.00015*i-1e-12,0.97015+0.00015*i+1e-12);ms=min(ms,Fn(X,false).s.a);}
  bool o2=sup([&](I x,I){return neg(Fn(x,false));},pieces(q.r,0.971,64),0,NB,0.0)<0;
  bool o3n=sup([&](I x,I){return neg(Fn(x,false));},pieces(1.029,x0,64),0,NB,0.0)<0,o3=o3n||(sup([&](I x,I){return neg(Fn(x,false));},pieces(1.029,c0>1.029?c0:1.029,8),0,NB,0.0)<0&&sup([&](I x,I){return neg(Fn(x,true));},pieces(max(1.029,c0),x0,64),0,NB,0.0)<0);
  bool o5=sup([&](I x,I){return neg(Ff(x));},pieces(x0,q.R,64),0,NB,0.0)<0;
  printf("n = 6, 1 <= lambda <= %.17g: N1 %.7f, b %.7f, B_Q %.6f, B_y %.6f, B_sigma %.6f, v %.7f, b_1 %.6f, theta >= %.5f\n",lb,N1,b,BQ,By,Bs,v,b1.b,th.a);
  printf("Faber-Krahn: angle %.4f, Lambda >= %.2f (first zero %s); kernel bound kappa_f <= %.6f; inequality (H), C' = %.5f, gamma = %.4f xi^2/(1+%.2f xi), a in [%.4f,%.4f]: %s\n",be,Lam,okj?"ok":"NO",kf,Cc,g1,g2,alo,ahi,o4?"ok":"NO");
  printf("F - (x-1)^2/4: value and derivative 0 at x = 1: %s; half second derivative >= %.4f on [0.97,1.03]: %s; > 0 on [%.5f,0.971]: %s; on [1.029,x0]: %s (without gamma: %s); on [x0,%.5f]: %s\n",o1?"ok":"NO",ms,ms>0?"ok":"NO",q.r,o2?"ok":"NO",o3?"ok":"NO",o3n?"ok":"NO",q.R,o5?"ok":"NO");
  printf(okj&&o4&&o1&&ms>0&&o2&&o3&&o5?"REGION PROVED\n":"REGION NOT PROVED\n");}
