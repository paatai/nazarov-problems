// Curated by Paata Ivanisvili
#include "bodies.cpp"
int main(int c,char**v){ // N p kappa eta0 xi1 K DH steps chords fourier
  int N=atoi(v[1]),p=atoi(v[2]),K=atoi(v[6]),its=atoi(v[8]),nch=atoi(v[9]),nf=atoi(v[10]);
  Problem P(N,p,v[3],atof(v[4]),atof(v[5]),K,atof(v[7])); printf("N=%d p=%d kappa=%s eta0=%s xi1=%s, %d frequencies, %d poles per arc; H1=%.4f H2=%.4f, precision %d bits\n",N,p,v[3],v[4],v[5],K,P.Q,P.H[0],P.H[1],PREC); fflush(stdout);
  P.newton(its,3*K+4);
  double mz=0,mw=0;for(int j=1;j<200;j++){R th=PI*R(j)/R(200);R W=P.w(th);mz=max(mz,fabs((W-P.c0*Sin(R(2)*th)).d()));mw=max(mw,fabs(W.d()));}
  printf("max|z| = %.3e, max|w| = %.3e on the real line; poles of w have |Im| >= %.3f; %zu pairs of poles\n",mz,mw,P.minim,P.A.size()); fflush(stdout); Body B(P);
  // 1. functional equation: E[T](theta)=e(T-theta)-e(theta-T^{-1}) has period pi
  double e1=0; int ne=min(nch,6); for(int j=0;j<ne;j++){R th=R(1)/R(11)+PI*R(j)/R(ne); R A=B.T(th),A2=B.T(th+PI);
      auto Ti=[&](const R&y){R x=y-(A-th),d;for(int i=0;i<12;i++){R g=B.T(x)-y;if(fabs(g.d())<1e-60)break;R h=P10(-22);if(i<4)d=(B.T(x+h)-B.T(x-h))/(R(2)*h);x=x-g/d;}return x;};
      R E1=P.e(A-th,0)-P.e(th-Ti(th),0),E2=P.e(A2-th-PI,0)-P.e(th+PI-Ti(th+PI),0); e1=max(e1,fabs((E1-E2).d()));}
  printf("functional equation: max |E[T](theta+pi)-E[T](theta)| = %.3e at %d angles\n",e1,ne); fflush(stdout);
  // 2. chords by geometry
  double dc=0,cmin=1e9,cmax=0,db=0; R rot=R(2)*PI/R(N);
  for(int j=0;j<nch;j++){ R phi=R(1)/R(13)+R(2)*rot*R(j)/R(nch); R a=B.chord(phi),b=B.chord(phi+rot); dc=max(dc,fabs((a-b).d())); cmin=min(cmin,a.d());cmax=max(cmax,a.d());
    db=max(db,fabs((B.Rf(phi)-B.Rf(phi+rot)).d())); if(j<4)printf("  phi=%.4f: chord of K   %s\n              chord of Rot K %s; tangent segments %.8f and %.8f\n",phi.d(),str(a,60).c_str(),str(b,60).c_str(),B.Rf(phi).d(),B.Rf(phi+rot).d()); fflush(stdout);}
  printf("chords of K and Rot K on %d tangent lines: max difference %.3e; chord length between %.6f and %.6f; max |R(phi)-R(phi+2 pi/N)| = %.6f\n",nch,dc,cmin,cmax,db); fflush(stdout);
  // 3. Fourier coefficients of q=T-id, convexity, formula (1.4)
  if(nf){ vector<R> q; for(int j=0;j<nf;j++){R th=R(2)*PI*R(j)/R(nf);q.push_back(B.T(th)-th);}
    vector<double> qa(nf/2),qb(nf/2);for(int n=0;n<nf/2;n++){R a,b;for(int j=0;j<nf;j++){R f=R(2)*PI*R(int((long)n*j%nf))/R(nf);a+=q[j]*Cos(f)*R(n?2:1)/R(nf);b+=q[j]*Sin(f)*R(n?2:1)/R(nf);}qa[n]=a.d();qb[n]=b.d();}
    printf("Fourier coefficients |q_n|:");for(int n=0;n<nf/2;n+=(n<4?1:nf/32))printf(" n=%d %.2e",n,hypot(qa[n],qb[n]));printf("\n"); double ep=qb[1];
    double cur=1e9,er=0; for(int j=0;j<2000;j++){double u=2*M_PI*j/2000,th=N*u/2,q0=0,Q1=0,Q2=0;for(int n=0;n<nf/2;n++){double cc=cos(n*th),ss=sin(n*th);q0+=qa[n]*cc+qb[n]*ss;Q1+=n*(-qa[n]*ss+qb[n]*cc);Q2-=double(n)*n*(qa[n]*cc+qb[n]*ss);}
      double a=P.beta.d()+q0/N,a1=Q1/2,a2=Q2*N/4.,r=tan(a),sec=1+r*r,r1=sec*a1,r2=sec*a2+2*r*sec*a1*a1; double X1=-r,Y1=1+r1,X2=-r1-(1+r1),Y2=r2-r; cur=min(cur,(X1*Y2-Y1*X2)/pow(X1*X1+Y1*Y1,1.5));
      double rad=sqrt(1+r*r),phi=u+a,be=P.beta.d(); er=max(er,fabs(rad-1/cos(be)-ep/N/cos(be)*tan(be)*sin(N*(phi-be)/2)));}
    printf("smallest curvature of the boundary of K: %.6f; epsilon (first sine coefficient of T-id) = %.6f; formula (1.4): sup|rho-sec b-(eps/N) sec b tan b sin(N(phi-b)/2)| = %.3e = %.4f eps^2\n",cur,ep,er,er/ep/ep);}
}
