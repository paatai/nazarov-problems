// Curated by Paata Ivanisvili
// Rigorous check of the planar Lemma P and of the final inequality in the proof of Statement 2 (report, Sections 3 and 4).
#include "iv.h"
const double K=0.75, X1=0.03, X0=0.2; const double PI=3.14159265358979323846;
double M2=2.5;                                   // bound for the second derivatives of R and L where the height is >= C'-0.05 (see the report)
// def(beta) as a function of v = sin beta: lower bound for v >= vlo
double deflo(double vlo){ if(vlo<0.25) return 0; return min(dn(0.1*dn(vlo*vlo)),0.04);}
// upper bound of sup_Q int_Q (height - C) r over convex Q, [-1,1] in Q in {s^2+r^2<=1+2xr, r>=0}; direction (sin b, cos b); C a machine number
double supJ(double x,double b,double C,bool nearp){
  I v=isin(b),w=icos(b),X(x),R=isqrt(I(1)+X*X); double pp=PI/2+std::atan(x); int n=(int)ceil(pp/0.012); double d=pp/n; static const double g3=0.7745966692414834;
  std::vector<I> S(2*n+1),r(2*n+1),h(2*n+1);
  auto dS=[&](double p){I c=icos(p),s=isin(p),ru=X+R*c,hu=v*R*s+w*ru; return R*(R+X*c)*ru*(hu*I(0.25)-I(C)/I(3));};
  for(int i=0;i<=2*n;i++){double p=(i-n)*d; I c=icos(p); r[i]=X+R*c; if(i==0||i==2*n) r[i]=I(0,1e-12); r[i]=pos(r[i]); h[i]=v*R*isin(p)+w*r[i];}
  S[n]=I(0); for(int i=n;i<2*n;i++){double m=(i-n+0.5)*d; I a=(dS(m-0.5*d*g3)+dS(m+0.5*d*g3))*I(5)/I(18)+dS(m)*I(4)/I(9); S[i+1]=S[i]+a*I(dn(d),up(d))+I(-1e-12,1e-12);}
  for(int i=n;i>0;i--){double m=(i-n-0.5)*d; I a=(dS(m-0.5*d*g3)+dS(m+0.5*d*g3))*I(5)/I(18)+dS(m)*I(4)/I(9); S[i-1]=S[i]-a*I(dn(d),up(d))+I(-1e-12,1e-12);}
  double mr=-1e9,ml=-1e9; const double rs=0.2;
  for(int i=0;i<=2*n;i++){ bool ok=false; for(int j=max(0,i-1);j<=min(2*n,i+1);j++) if(h[j].hi>=C) ok=true; if(!ok) continue;
    I r2=sq(r[i])*I(0.5); I tr=r2*((I(2)*h[i]+v)/I(12)-I(C)/I(3)), tl=r2*((I(2)*h[i]-v)/I(12)-I(C)/I(3)); mr=max(mr,(S[i]+tr).hi);
    bool deg=nearp&&i>n&&i+1<=2*n&&r[max(0,i-1)].hi<rs; if(nearp&&i==2*n) deg=true; if(!deg) ml=max(ml,(tl-S[i]).hi);}
  if(mr<-1e8) return -1; double e=up(2*M2*d*d/8*1.0000001); double J=up(up(mr+ml)+e);
  if(nearp){ // u_L close to the end point (1,0), r <= 0.2: J <= r^2 (height/6 - C/3 + 0.0703 r^2) < 0
    double hm=up(up(v.hi*up(std::sqrt(1+2*x*rs)))+w.hi*rs); if(!(up(hm/6)-dn(C/3)+0.0703*rs*rs<-1e-6)) return 1; }
  return J;}
bool rec(double x0,double x1,double b0,double b1,int dep,long&cnt,double&worst){
  double vlo=isin(b0).lo; double C=dn(dn(c3().lo+K*x0)-deflo(vlo)); double bc=0.5*(b0+b1), db=up(0.5*(b1-b0)*1.0000001); C=dn(C-up(db*1.23)); // |point| <= x+sqrt(1+x^2) <= 1.22
  // deflo is the value at the lower end; the claim for larger beta needs def(beta) up to def(b1)
  double dhi=0; {double vh=isin(b1).hi; if(vh>0.25) dhi=min(up(0.1*up(vh*vh)),0.04);} C=dn(C-(dhi-deflo(vlo)));
  double J=supJ(x1,bc,C,isin(b1).hi>0.5); cnt++; if(J<0){worst=max(worst,J); return true;}
  if(dep>14) {printf("FAIL x=[%g,%g] b=[%g,%g] J=%g\n",x0,x1,b0,b1,J); return false;}
  if((x1-x0)*1.4>(b1-b0)*0.6){double m=0.5*(x0+x1); return rec(x0,m,b0,b1,dep+1,cnt,worst)&&rec(m,x1,b0,b1,dep+1,cnt,worst);}
  double m=0.5*(b0+b1); return rec(x0,x1,b0,m,dep+1,cnt,worst)&&rec(x0,x1,m,b1,dep+1,cnt,worst);}
bool ratio(){ // sup of (1+x/2) R1^3 N/I_1 < 0.75 for x <= X1, sin beta <= 0.25 ; Theta inside [beta-t1, beta+t1], cos t1 = c3
  double b1=0.2527, d=0.008; double f=up(up(1+X1/2)*up(up(1+X1+X1*X1/2)*up(up(1+X1+X1*X1/2)*up(1+X1+X1*X1/2)))); double worst=0; int nb=8; double t1=0.9310; if(!(icos(t1).hi<c3().lo+1e-9)&&!(icos(0.9315).hi<c3().lo)) return false; t1=0.9315;
  for(int k=0;k<nb;k++){ double be0=b1*k/nb, be1=b1*(k+1)/nb; double lo=be0-t1-0.001, hi=be1+t1+0.001; int n=(int)ceil((hi-lo)/d); double dd=(hi-lo)/n; std::vector<double> N(n+1,0.0);
    for(int i=0;i<n;i++){ double a=lo+i*dd,b=a+dd; auto cmax=[&](double p,double q){ if(p<=0&&q>=0) return 1.0; return max(icos(p).hi,icos(q).hi);}; double g=max(0.0,up(cmax(a-be1,b-be0)-c3().lo)); double cc=cmax(a,b); N[i+1]=up(N[i]+up(up(g*up(cc*cc))*up(dd)));}
    auto cmin=[&](double p,double q){return max(0.0,min(icos(p).lo,icos(q).lo));};
    for(int i=0;i<n;i++)for(int j=i;j<n;j++){ // theta_1 in cell i, theta_2 in cell j
      double num=up(N[j+1]-N[i]); double s=j>i?dn(isin(lo+j*dd).lo-isin(lo+(i+1)*dd).hi):0; double c1=cmin(lo+i*dd,lo+(i+1)*dd),c2=cmin(lo+j*dd,lo+(j+1)*dd); double den=dn(dn(s/3)+dn(dn(c1*c1+c2*c2)/6)); worst=max(worst,up(num/den));}}
  printf("(d) small x: sup N/I_1 <= %.5f, times (1+x/2)(1+x+x^2/2)^3 at x=%.2f: %.5f  (must be < 0.75)\n",worst,X1,up(worst*f)); return up(worst*f)<0.75;}
// ---- Statement 2, tau = |p+q|/|p-q| = 0.2 : boxes in (v_e, sigma)
bool stat2(double tau){ I T(tau), l=I(1)/isqrt(I(1)+T*T), h=T*l, b=c3()*l; long n1=0,n2=0,n3=0; double wr=0,wd=-9; 
  struct B{double e0,e1,s0,s1;int d;}; std::vector<B> st; for(int i=0;i<40;i++)for(int j=0;j<44;j++) st.push_back({i/40.0,(i+1)/40.0,-0.4+j*0.05,-0.4+(j+1)*0.05,0});
  while(!st.empty()){ B q=st.back(); st.pop_back(); I e(q.e0,q.e1); I vp=isqrt(I(1)-sq(e)); double s1=min(q.s1,PI/2+1e-9); if(q.s0>PI/2) continue; I sn(isin(max(q.s0,-PI/2)).lo,isin(min(s1,PI/2)).hi); if(q.s1>PI/2) sn.hi=1;
    I vm=-(vp*sn); // hypothesis v_m <= tau |v_e|
    if((vm-T*e).lo>0) continue; vm.hi=min(vm.hi,up(tau*q.e1)); I vmp=pos(vm);
    if((I(3)+h*vmp-l*(e+I(4)*c3())).hi<0){n1++; continue;}                       // Minkowski-Radon
    double df=deflo(q.e0); int N=720; double dd=2*PI/N, Pos=0, D=-9;
    for(int i=0;i<N;i++){ double a=-PI+i*dd, c=a+dd; double sp=0; {double m=max(isin(a).hi,isin(c).hi); if(a<=PI/2&&c>=PI/2) m=1; sp=max(0.0,m);} // sup of sin^+ delta
      double p=a-q.s1, r=c-q.s0; double cm; {double x=p,y=r; cm=max(icos(x).hi,icos(y).hi); if((x<=0&&y>=0)||(x<=-2*PI&&y>=-2*PI)||(x<=2*PI&&y>=2*PI)) cm=1;} if(cm<=0) continue;
      I af=isqrt(sq(e)+sq(vp)*I(up(cm*cm))); double a1=min(1.0,af.hi); double Dd=up((h*vm+I(K)*h*I(0,sp)-b*I(dn(1-a1))-l*I(df)).hi); D=max(D,Dd);
      if(Dd>0){double x=up(tau*sp); double A=up(up((1+x*x)*(1.5707963268+x))+x); double Im=up(0.66666666667+up(x*A)); Pos=up(Pos+up(up(Dd*Im)*up(dd)));}}
    if(D<0){n2++; wd=max(wd,D); continue;}
    // negative part: y in [b,1]
    double Neg=1e9; I ch=isqrt(I(1)-sq(e)-sq(vm)), sh=isqrt(sq(e)+sq(vm)); bool good=(h*vmp+l*e-b).hi<0; int M=40; for(int i=0;i<M&&good;i++){ double y0=b.lo+(1-b.lo)*i/M,y1=min(1.0,up(b.lo+(1-b.lo)*(i+1)/M)); double om=(I(y0)*ch-isqrt(I(1)-I(y0)*I(y0))*sh).lo; if(om<=0){good=false;break;} double z=(h*l/I(3)*I(om)*(b-h*vmp*I(0.5)-I(y1)*I(0.25))).lo; Neg=min(Neg,z);}
    if(good&&Pos<Neg){n3++; wr=max(wr,Pos/Neg); continue;}
    if(q.d>12){printf("FAIL v_e=[%g,%g] sigma=[%g,%g] D=%g Pos=%g Neg=%g\n",q.e0,q.e1,q.s0,q.s1,D,Pos,Neg); return false;}
    double me=0.5*(q.e0+q.e1),ms=0.5*(q.s0+q.s1); if(q.e1-q.e0>q.s1-q.s0){st.push_back({q.e0,me,q.s0,q.s1,q.d+1});st.push_back({me,q.e1,q.s0,q.s1,q.d+1});} else {st.push_back({q.e0,q.e1,q.s0,ms,q.d+1});st.push_back({q.e0,q.e1,ms,q.s1,q.d+1});}}
  printf("(e) Statement 2, tau=%.2f: boxes by Minkowski-Radon %ld, by D<0 %ld (largest %.2e), by Pos<Neg %ld (largest quotient %.3f)\n",tau,n1,n2,wd,n3,wr); return true;}
int main(){ printf("c_3 in [%.15f, %.15f]\n",c3().lo,c3().hi); bool ok=true; ok&=ratio(); long cnt=0; double w=-9;
  double bq=std::asin(0.25), be=std::asin(0.78); { for(double x=X1;x<X0-1e-12;){double y=min(X0,x*1.05); int m=(int)ceil(bq*1.001/(0.1*x)); for(int j=0;j<m;j++) ok&=rec(x,y,bq*1.001*j/m,bq*1.001*(j+1)/m,0,cnt,w); x=y;} } printf("(a) 0.03<=x<=0.2, sin b<=0.25: %ld boxes, largest bound %.2e\n",cnt,w);
  cnt=0;w=-9; for(int i=0;i<40;i++)for(int j=0;j<60;j++) ok&=rec(X0*i/40,X0*(i+1)/40,bq*0.999+(be*1.001-bq*0.999)*j/60,bq*0.999+(be*1.001-bq*0.999)*(j+1)/60,0,cnt,w); printf("(b) 0<=x<=0.2, 0.25<=sin b<=0.78: %ld boxes, largest bound %.2e\n",cnt,w);
  {bool c=true; for(int i=0;i<200;i++){double x0=X0*i/200,x1=X0*(i+1)/200; double L=((I(3)*(isqrt(I(1)+I(x1)*I(x1))+I(x1)*isqrt(I(1)-I(0.78)*I(0.78)))-I(0.78))/I(4)).hi; if(!(L<dn(c3().lo-0.04+K*x0))) c=false;} printf("(c) sin b>=0.78 by Minkowski-Radon: %s\n",c?"ok":"FAIL"); ok&=c;}
  ok&=stat2(0.15); ok&=stat2(0.2); printf("%s\n",ok?"ALL CHECKS PASSED":"SOME CHECK FAILED"); }
