// Curated by Paata Ivanisvili
#include "bodies.cpp"
int main(int c,char**v){ // N p kappa eta0 xi1 K m steps chords fourier
  int N=atoi(v[1]),p=atoi(v[2]),K=atoi(v[6]),m=atoi(v[7]),its=atoi(v[8]),nch=atoi(v[9]),nf=atoi(v[10]);
  Problem P(N,p,v[3],v[4],v[5],K); printf("N=%d p=%d kappa=%s eta0=%s xi1=%s modes=%d; H1=%.4f H2=%.4f, time gap %.4f, exp(-2 pi gap)=%.3e, precision %d bits\n",N,p,v[3],v[4],v[5],K,P.H[0].d(),P.H[1].d(),P.gap.d(),exp(-6.283185*P.gap.d()),PREC);
  newton(P,its,m);
  double mz=0,mw=0;for(int j=1;j<200;j++){R th=PI*R(j)/R(200);mz=max(mz,fabs(P.z(th).d()));mw=max(mw,fabs(P.w(th).d()));}
  printf("max|z| = %.3e, max|w| = %.3e on the real line\n",mz,mw); Body B(P);
  // 1. direct test of the functional equation: E[T](theta)=e(T-theta)-e(theta-T^{-1}) has period pi
  double e1=0; for(int j=0;j<nch;j++){R th=R(1)/R(11)+PI*R(j)/R(nch); R A=B.T(th),A2=B.T(th+PI); // T^{-1} by T^{-1}(y)=pi-T(pi-y) on (0,pi), odd symmetry not used
      auto Ti=[&](const R&y){R x=y-(A-th);for(int i=0;i<12;i++){R g=B.T(x)-y;if(fabs(g.d())<1e-58)break;R h=P10(-22);R d=(B.T(x+h)-B.T(x-h))/(R(2)*h);x=x-g/d;}return x;};
      R E1=P.e(A-th,0)-P.e(th-Ti(th),0),E2=P.e(A2-th-PI,0)-P.e(th+PI-Ti(th+PI),0); e1=max(e1,fabs((E1-E2).d()));}
  printf("functional equation: max |E[T](theta+pi)-E[T](theta)| = %.3e at %d angles\n",e1,nch); fflush(stdout);
  // 2. chords by geometry
  double dc=0,cmin=1e9,cmax=0,db=0; R rot=R(2)*PI/R(N);
  for(int j=0;j<nch;j++){ R phi=R(1)/R(13)+R(2)*rot*R(j)/R(nch); vector<R> r1,r2; R a=B.chord(phi,r1),b=B.chord(phi+rot,r2); dc=max(dc,fabs((a-b).d())); cmin=min(cmin,a.d());cmax=max(cmax,a.d());
    db=max(db,fabs((B.Rf(phi)-B.Rf(phi+rot)).d())); if(j<3)printf("  phi=%.4f: chord of K %s\n              chord of K' %s ; tangent segments %.8f and %.8f\n",phi.d(),str(a,52).c_str(),str(b,52).c_str(),B.Rf(phi).d(),B.Rf(phi+rot).d()); fflush(stdout);}
  printf("chords of K and of K'=rotation of K by 2 pi/N on %d tangent lines: max difference %.3e; chord length between %.6f and %.6f; max |R(phi)-R(phi+2 pi/N)| = %.6f\n",nch,dc,cmin,cmax,db);
  // 3. Fourier coefficients of q=T-id (analyticity) and convexity
  if(nf){ vector<R> q; for(int j=0;j<nf;j++){R th=R(2)*PI*R(j)/R(nf);q.push_back(B.T(th)-th);} printf("Fourier coefficients |q_n|:"); double odd=0;
    for(int n=0;n<nf/2;n+=(n<4?1:nf/32)){R a,b;for(int j=0;j<nf;j++){R f=R(2)*PI*R(int((long)n*j%nf))/R(nf);a+=q[j]*Cos(f)/R(nf);b+=q[j]*Sin(f)/R(nf);}printf(" n=%d %.2e",n,hypot(a.d(),b.d()));} printf("\n");
    // curvature of the boundary from the trigonometric interpolation of q
    vector<double> qa(nf/2),qb(nf/2);for(int n=0;n<nf/2;n++){R a,b;for(int j=0;j<nf;j++){R f=R(2)*PI*R(int((long)n*j%nf))/R(nf);a+=q[j]*Cos(f)*R(n?2:1)/R(nf);b+=q[j]*Sin(f)*R(n?2:1)/R(nf);}qa[n]=a.d();qb[n]=b.d();}
    double cur=1e9; for(int j=0;j<2000;j++){double u=2*M_PI*j/2000,th=N*u/2,Q=0,Q1=0,Q2=0;for(int n=0;n<nf/2;n++){double cc=cos(n*th),ss=sin(n*th);Q+=qa[n]*cc+qb[n]*ss;Q1+=n*(-qa[n]*ss+qb[n]*cc);Q2-=n*n*(qa[n]*cc+qb[n]*ss);}
      double a=P.beta.d()+Q/N,a1=Q1/2,a2=Q2*N/4.,r=tan(a),sec=1+r*r,r1=sec*a1,r2=sec*a2+2*r*sec*a1*a1; // x=(1+ir)e^{iu}
      double X1=-r,Y1=1+r1,X2=-r1-(1+r1),Y2=r2-r; cur=min(cur,(X1*Y2-Y1*X2)/pow(X1*X1+Y1*Y1,1.5));} printf("smallest curvature of the boundary of K: %.6f\n",cur);}
}
