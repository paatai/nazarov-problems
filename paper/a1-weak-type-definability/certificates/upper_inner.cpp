// Curated by Paata Ivanisvili
// upper_inner.cpp: rigorous upper bound for P[pi+](theta), theta=log2 b: a supersolution of the limit problem (Lemma lem:sup of the paper), all operations rounded in the safe direction.
// Outer datum: t>=t*: the function Phi written by upper_outer (DUMP=file): Phi(t,v)/v = chord of B(.,v)/v + d_c(t) L_{V_c}(v)/v on the cell c; t<=t*: the function E_* of Lemma lem:smallu.
// The term -A(t) log2 b is left out in H (datum pi+ + A(t) log2 b); so P = 6 G_0(0+) - log2 b.
// Unknown G_m(t)=G_{rho_m}(t), linear in rho between the grid points, constant beyond the last one. c_m=rho_m(1-t)+t G_m, c_rho=c_0 for rho<0; J_j=J_{j+R}/2+c_{rho_j}/2, rho_j=2 eta_j t-t^3/2; top octave J_j<=H_j+tG_{rho_j}-t^3(1-t)/2.
// Condition: -G_m'(t) eta_j >= J_j(t)-c_m(t) for all t in the step, all nodes eta_j>=t^2/4 (eta_j = b 2^e(1+r/64), e<=35) and the next one below; larger eta: see Lemma lem:sup. On a step t=ta-tau, 0<=tau<=D: G_m=G_m(0)+k0 tau+k1 tau^2/2.
// J_j is bounded above and c_m below by functions that are LINEAR in tau (value and derivative at tau=0, interval enclosure of the second derivative), so that the ends tau=0, D suffice.
// If rho_j(t) leaves the segment of the rho-grid, the difference (slope change) x (overshoot) is added. Violations of convexity in rho (rounding) are measured and paid for.
// At tau=0 the condition is tested with the last evaluation, and a missing amount is paid in the neutral mode. The remaining hypotheses of Lemma lem:sup are tested on every step: c_rho increases in rho; G is (up to eps0) convex and nonincreasing in rho. At the ends of the steps G is only raised (rounding, eps0).
// The last lines add the explicit tail (0,tau): tau^2/2 (3 log2(1/tau)+2+theta+3/(2 log 2)); this is slightly more than in Lemma lem:tail.
// usage: upper_inner phi.bin b Rr ns tau_oct threads
#include <bits/stdc++.h>
#include <cfenv>
#include <omp.h>
using namespace std; typedef double D; typedef long double LD;
struct I{D l,n;}; // [l,-n]
static inline I mk(D a,D b){return {a,-b};} static inline I pt(D a){return {a,-a};}
static inline I operator+(I a,I b){return {a.l+b.l,a.n+b.n};} static inline I operator-(I a,I b){return {a.l+b.n,a.n+b.l};} static inline I neg(I a){return {a.n,a.l};}
static inline D mn(D a,D b){return a<b?a:b;} static inline D mx(D a,D b){return a>b?a:b;}
static inline I operator*(I a,I b){ const D al=a.l,an=a.n,bl=b.l,bn=b.n; const D l=mn(mn(al*bl,(-al)*bn),mn((-an)*bl,an*bn)); const D n=mn(mn((-al)*bl,al*bn),mn(an*bl,(-an)*bn)); return {l,n}; }
static inline D hi(I a){return -a.n;} static inline I inv(I a){ return {1/hi(a),-1/a.l}; } // a>0 : lower end 1/hi rounded down, upper end: -(−1/lo rounded down)
struct TM{ I c0,c1,r0,r1,r2; }; static D DD; static I T1,T2;
static inline TM fin(I c0,I c1,I r2){ TM f; f.c0=c0;f.c1=c1;f.r2=r2; f.r1=c1+r2*T1; f.r0=c0+c1*T1+r2*T2; return f; }
static inline TM operator+(const TM&a,const TM&b){return fin(a.c0+b.c0,a.c1+b.c1,a.r2+b.r2);} static inline TM operator-(const TM&a,const TM&b){return fin(a.c0-b.c0,a.c1-b.c1,a.r2-b.r2);}
static inline TM operator*(const TM&a,const TM&b){return fin(a.c0*b.c0,a.c0*b.c1+a.c1*b.c0,a.r2*b.r0+pt(2)*(a.r1*b.r1)+a.r0*b.r2);} static inline TM scl(I c,const TM&a){return fin(c*a.c0,c*a.c1,c*a.r2);}
static inline D up(LD v){ D d=(D)v; if((LD)d<v)d=nextafter(d,INFINITY); return nextafter(d,INFINITY); }
int main(int ac,char**av){ FILE*f=fopen(av[1],"rb"); int N0; size_t z=fread(&N0,4,1,f); vector<LD> y(N0),B((size_t)N0*N0),V(N0),Vn(N0),ee(N0); z+=fread(y.data(),16,N0,f)+fread(B.data(),16,B.size(),f)+fread(V.data(),16,N0,f)+fread(Vn.data(),16,N0,f)+fread(ee.data(),16,N0,f); fclose(f); const D b=atof(av[2]); const int Rr=atoi(av[3]),ns=atoi(av[4]),oct=atoi(av[5]); omp_set_num_threads(atoi(av[6])); const int R=64,Mp=16; const LD l2=logl(2.0L);
  auto nd=[&](LD v){ int i=int(lower_bound(y.begin(),y.end(),v*(1-1e-15L))-y.begin()); if(fabsl(y[i]-v)>1e-17L*v+1e-30L){puts("node");exit(1);} return i; }; int cs=0; while(V[cs]<=0)cs++; // y[cs]=t*
  auto lV=[](LD W,LD v)->LD{ if(v>=W||v<=0)return 0; LD add=0,g=1; while(2*v<=W){add+=v*g;v*=2;g/=2;} return add+g*(W-v); };
  // cells in t, from 1 downwards: ends, W at the ends, ell
  struct Cell{D hi,lo;vector<D> wh,wl,el;}; vector<Cell> C; auto Es=[&](LD t,LD v)->LD{ LD q=t-ldexpl(1,-7); return -t*log2l(t)-t*(1-t)*log2l(v)-2.76L*(t-ldexpl(1,-15))+(q>0?10*q*q:0); }; vector<LD> v(R); for(int q=0;q<R;q++)v[q]=ldexpl(1+(LD)q/R,-Mp); LD ring=1e9; bool tn=true;
  for(int c=N0-2;c>=cs;c--){ Cell q; q.hi=(D)y[c+1];q.lo=(D)y[c]; if(c==cs)q.lo=nextafter((D)y[c],1.0); for(int r=0;r<R;r++){ const int j=nd(v[r]); LD a=B[(size_t)(c+1)*N0+j]/v[r],bb=B[(size_t)c*N0+j]/v[r]; if(c==cs){ const LD Z=Es(y[c],v[r])+y[c]/(4.0L*R*R); ring=min(ring,Z-bb); if(Z<bb){puts("E*<Phi at t*");return 1;} bb=Z*(1+1e-15L); } q.wh.push_back(up(a));q.wl.push_back(up(bb));q.el.push_back(up(lV(V[c],v[r])/v[r])); if(v[r]*2>min(Vn[c],Vn[c+1]))tn=false; } C.push_back(q); }
  { vector<LD> t={(LD)C.back().lo}; for(int q=7;q<oct;q++)for(int i=0;i<R;i++)t.push_back(ldexpl(1-(LD)i/(2*R),-q)); t.push_back(ldexpl(1,-oct)); for(size_t i=0;i+1<t.size();i++){ Cell q;q.hi=(D)t[i];q.lo=(D)t[i+1]; for(int r=0;r<R;r++){ const LD mg=1/(4.0L*R*R); q.wh.push_back(up((Es(t[i],v[r])+t[i]*mg)*(1+1e-15L)));q.wl.push_back(up((Es(t[i+1],v[r])+t[i+1]*mg)*(1+1e-15L)));q.el.push_back(up(-log2l(v[r])+1/(2*t[i+1]*l2))); } C.push_back(q); } }
  printf("cells %zu, t*=%.9Lf, smallest E*-Phi/v at t*: %.4Le, exact growth below 2^-15: %s\n",C.size(),y[cs],ring,tn?"yes":"NO"); if(!tn)return 1;
#pragma omp parallel
  fesetround(FE_DOWNWARD);
  fesetround(FE_DOWNWARD);
  const int E0=-2*oct-4,E1=36,N=(E1-E0)*R; vector<D> eta(N); for(int j=0;j<N;j++)eta[j]=b*ldexp(1+(D)(j%R)/R,E0+j/R); const int P0=-3*oct-6,P1=22,K=(P1-P0)*Rr+1; vector<D> rho(K+1); rho[0]=0; for(int m=1;m<=K;m++)rho[m]=ldexp(1+(D)((m-1)%Rr)/Rr,P0+(m-1)/Rr); // exact numbers
  if(ldexp(1.,-oct)*(2*eta[N-R]-0.5)<rho[K]){puts("top octave too low: t(2eta-t^2/2)<rho_n possible");return 1;} // hypothesis of Lemma lem:sup for eta above the top octave (rounding is downward here)
  auto seg=[&](D r)->int{ if(r<rho[1])return 0; if(r>=rho[K])return K; int e; D g=2*frexp(r,&e);e--; int m=1+(e-P0)*Rr+min(Rr-1,(int)((g-1)*Rr)); while(m<K&&rho[m+1]<=r)m++; while(m>0&&rho[m]>r)m--; return m; };
  vector<D> G(K+1,0.),k0(K+1,0.),k1(K+1,0.),kD(K+1,0.),kn(K+1),J0(N),JD(N),c0(K+1),cD(K+1); vector<TM> Gt(K+1),J(N); vector<I> isg(K+1); for(int m=0;m<K;m++)isg[m]=inv(pt(rho[m+1])-pt(rho[m])); long steps=0,evals=0; D conv=0,wmax=0; double w0=omp_get_wtime(); const D q=1; (void)q; vector<int> hs(N);
  auto kmax=[&](const vector<D>&yy,const vector<D>&cc,int j0,D rd,vector<D>&out){ int s=0; for(int j=j0;j<N;j++){ while(s>=2){int a=hs[s-2],g=hs[s-1]; if((yy[g]-yy[a])*(eta[j]-eta[a])<=(yy[j]-yy[a])*(eta[g]-eta[a]))s--; else break;} hs[s++]=j; } int p=0; auto val=[&](int p,D c){return (yy[hs[p]]-c)/eta[hs[p]];}; for(int m=0;m<=K;m++){ while(p+1<s&&val(p+1,cc[m])>=val(p,cc[m]))p++; while(p>0&&val(p-1,cc[m])>val(p,cc[m]))p--; out[m]=val(p,cc[m])+rd; } for(int m=K-1;m>=0;m--)out[m]=mx(out[m],out[m+1]); };
  D monmin=1e300,begs=0,begm=0; long begn=0; D t=1; bool first=true; int lastoct=0;
  for(size_t ic=0;ic<C.size();ic++){ const Cell&ce=C[ic]; const D du=ce.hi-ce.lo; const int nst=max(1,(int)ceil(ns*du/(ce.hi/(R)))); for(int is=0;is<nst;is++){ const D ta=t,tb=is==nst-1?ce.lo:ce.hi-(is+1)*(du/nst); if(is==0&&ta!=ce.hi){printf("gap %.17g %.17g\n",ta,ce.hi);return 1;} DD=ta-tb; /* exact */ T1=mk(0,DD);T2=mk(0,-(-DD*DD/2));
      int j0=int(lower_bound(eta.begin(),eta.end(),tb*tb/4*(1-1e-14))-eta.begin())-1; if(j0<0){puts("j0");return 1;} const D rd=1e-13*(1+1/eta[j0]);
      const TM tm=fin(pt(ta),pt(-1),pt(0)),om=fin(pt(1)-pt(ta),pt(1),pt(0)),t3=tm*(tm*tm),At=tm*om,q3=scl(pt(.5),t3*om); const I idu=inv(pt(ce.hi)-pt(ce.lo)); const TM a1=fin(pt(ta)-pt(ce.lo),pt(-1),pt(0)),a2=fin(pt(ce.hi)-pt(ta),pt(1),pt(0)); const TM wt=scl(idu,a1),wo=scl(idu,a2),dt=a1*a2;
      auto eval=[&](){ evals++; // from G, k0, k1: linear bounds J0,JD (above) and c0,cD (below)
#pragma omp parallel for schedule(static)
        for(int m=0;m<=K;m++){ Gt[m]=fin(pt(G[m]),pt(k0[m]),pt(k1[m])); const TM c=scl(pt(rho[m]),om)+tm*Gt[m]; c0[m]=c.c0.l; cD[m]=(pt(c0[m])+pt(DD)*c.c1).l+mn(0,c.r2.l*DD*DD/2*(1+1e-15)); }
#pragma omp parallel for schedule(static)
        for(int r=0;r<R;r++)for(int j=N-R+r;j>=j0;j-=R){ const TM rj=scl(pt(2*eta[j]),tm)-scl(pt(.5),t3); const D rl=rj.r0.l,rh=hi(rj.r0); TM cc; D exc=0; // upper bound of c_{rho_j}
            if(rh<=0)cc=tm*Gt[0]; else if(rl<=0){ cc=tm*Gt[0]; exc=-((-rh)*hi(om.r0)); if(exc<0)exc=0; } // c_rho<=c_0+rho(1-t)
            else { const int m=seg(rj.c0.l>0?rj.c0.l:rl); if(m>=K)cc=rj*om+tm*Gt[K]; else { const TM la=scl(isg[m],rj-fin(pt(rho[m]),pt(0),pt(0))); cc=rj*om+tm*(Gt[m]+la*(Gt[m+1]-Gt[m])); }
              // the function rho -> G_rho minus the line of the segment m, outside of the segment: sum of (slope change at rho_q) x (overshoot over rho_q)
              auto dsl=[&](int q)->D{ const TM u=q>=K?fin(pt(0),pt(0),pt(0)):scl(isg[q],Gt[q+1]-Gt[q]),w=scl(isg[q-1],Gt[q]-Gt[q-1]); const D x=hi((u-w).r0); return x>0?x:0; };
              D e1=0,e2=0; for(int q=m+1;q<=K&&rho[q]<rh;q++)e1=-((-e1)+(-dsl(q))*(-(rho[q]-rh))); for(int q=m;q>=1&&rho[q]>rl;q--)e2=-((-e2)+(-dsl(q))*(-(rl-rho[q]))); exc=-((-mx(e1,e2))*ta); }
            cc.c0=cc.c0+mk(0,exc);
            if(j>=N-R){ const int e=E0+j/R; TM F=scl(mk(ce.wh[r],ce.wh[r]),wt)+scl(mk(ce.wl[r],ce.wl[r]),wo)+scl(pt(ce.el[r]),dt)-scl(pt(e+Mp),At); /* H/eta */ TM Q=scl(pt(eta[j]),F)+(cc-rj*om)-q3; J[j]=Q; if(rl<=rho[1])abort(); } else J[j]=scl(pt(.5),J[j+R]+cc);
            const TM&Q=J[j]; J0[j]=hi(Q.c0); const D quad=mx(0,hi(Q.r2)); JD[j]=-((-J0[j])+(pt(DD)*Q.c1).n+(-quad)*DD*DD/2*(1+1e-15)); } };
      if(first){ fill(k0.begin(),k0.end(),0.);fill(k1.begin(),k1.end(),0.); eval(); kmax(J0,c0,j0,rd,k0); kD=k0; first=false; }
      else { // k0: from the state at ta (J0, c0 do not depend on k)
        for(int m=0;m<=K;m++)k0[m]=kD[m]; eval(); kmax(J0,c0,j0,rd,kn); for(int m=0;m<=K;m++)k0[m]=kn[m]; }
      bool ok=false; for(int it=0;it<60&&!ok;it++){ for(int m=0;m<=K;m++)k1[m]=(kD[m]-k0[m])/DD; eval(); kmax(JD,cD,j0,rd,kn); D ch=0; for(int m=0;m<=K;m++)ch=mx(ch,fabs(kn[m]-kD[m])); for(int m=0;m<=K;m++)kD[m]=kn[m]; if(ch<1e-11*(1+1/ta)){ const D zz=4e-11*(1+1/ta); for(int m=0;m<=K;m++){ k1[m]=(kD[m]+zz-k0[m])/DD; } eval(); kmax(JD,cD,j0,rd,kn); ok=true; for(int m=0;m<=K;m++)if(k0[m]+k1[m]*DD<kn[m]){ok=false;break;} } } if(!ok){printf("no convergence at t=%g\n",ta);return 1;}
      // the beginning tau=0 of the step with the J0, c0 of the last evaluation (the overshoot terms in J0 depend on k0, k1): the missing amount beg is paid in the neutral mode, the same number for all m, which changes no J_j-c_m
      kmax(J0,c0,j0,rd,kn); D beg=0; for(int m=0;m<=K;m++)beg=mx(beg,-(k0[m]-kn[m]));
      for(int m=0;m<=K;m++)if(J0[j0]!=J0[j0]){puts("nan");return 1;}
      // convexity in rho: G_m(tau) is a convex combination (Bernstein form) of G, G+k0 D/2, G(D). eps0 = largest distance of these three sequences from their lower convex hulls:
      // G = convex function + error in [0,eps0], so J is convex between the eta-nodes up to t eps0; this costs t eps0/eta in k. (Neutral mode: the same number for all m.)
      auto defect=[&](const vector<D>&g)->D{ static vector<int> h_; h_.resize(K+1); int n=0; for(int m=0;m<=K;m++){ while(n>=2){const int a=h_[n-2],c=h_[n-1]; if((g[c]-g[a])*(rho[m]-rho[a])>=(g[m]-g[a])*(rho[c]-rho[a]))n--; else break;} h_[n++]=m; } D e=0; for(int q=0;q+1<n;q++){const int a=h_[q],c=h_[q+1]; for(int m=a+1;m<c;m++)e=mx(e,g[m]-(g[a]+(g[c]-g[a])*((rho[m]-rho[a])/(rho[c]-rho[a]))));} D low=g[0]; for(int m=0;m<=K;m++){ low=mn(low,g[m]); e=mx(e,-(low-g[m])); } /* G is constant beyond rho_n, so the convex function has to be nonincreasing */ return e+1e-15; };
      // hypothesis of Lemma lem:sup: c_rho does not decrease in rho on the whole step. c_(m+1)-c_m=(1-t)dr+t dG, dG quadratic in tau; lower bound (1-ta)dr+ta min(0,Bernstein coefficients of dG); on the first step (ta=1, G=0) divide by tau
      for(int m=0;m<K;m++){ const D dr=rho[m+1]-rho[m],d0=G[m+1]-G[m],e0=k0[m+1]-k0[m],e1=k1[m+1]-k1[m]; D lo; if(ta==1)lo=dr+mn(0,mn(e0,e0+e1*DD/2)); else lo=(1-ta)*dr+ta*mn(0,mn(d0,mn(d0+e0*DD/2,d0+e0*DD+e1*DD*DD/2))); if(!(lo>0)){printf("c not increasing in rho on the step from t=%.12g, m=%d: %g\n",ta,m,lo);return 1;} const D q5=ta==1?1:1-ta*ta*ta*ta*ta; monmin=mn(monmin,lo/(dr*q5)); }
      vector<D>&g=kn; const D kk0=defect(G); for(int m=0;m<=K;m++)g[m]=-(((-G[m])+(-k0[m])*DD)+(-k1[m])*DD*DD/2); const D kk1=defect(g); vector<D>&gm=c0; for(int m=0;m<=K;m++)gm[m]=G[m]+k0[m]*DD/2; const D kkm=defect(gm); const D ep0=mx(kk0,mx(kk1,kkm)),pay=-(-1.01*ta*ep0/eta[j0]-beg); conv+=(pay-beg)*DD; begs+=beg*DD; begm=mx(begm,beg); if(beg>0)begn++; wmax=mx(wmax,ep0);
      for(int m=0;m<=K;m++){ G[m]=-((-g[m])-pay*DD*1.0001); } for(int m=0;m<=K;m++){ const D kd=k0[m]+k1[m]*DD; kD[m]=kd+(kd-k0[m]); } // guess for the next step
      for(int m=0;m<K;m++)if(G[m+1]>G[m]+1e-13){printf("G increases in rho at t=%g m=%d %g\n",tb,m,G[m+1]-G[m]);return 1;}
      for(int m=0;m<K;m++)if(rho[m+1]*(1-tb)+tb*G[m+1]<rho[m]*(1-tb)+tb*G[m]){printf("c decreases at t=%g m=%d\n",tb,m);return 1;}
      for(int m=K-1;m>=0;m--)G[m]=mx(G[m],G[m+1]); t=tb; steps++; }
    int o=(int)floor(-log2(t)+1e-9); if(o>lastoct){ lastoct=o; printf("t=%.6g steps %ld evaluations %ld: G_0 <= %.10f, 6G_0-log2 b <= %.8f; convexity in rho: paid %.1e, largest defect %.1e  %.0f s\n",t,steps,evals,G[0],6*G[0]-log2(b),conv,wmax,omp_get_wtime()-w0); fflush(stdout); } }
#pragma omp parallel
  { if(fegetround()!=FE_DOWNWARD)abort(); }
  fesetround(FE_TONEAREST); printf("beginning of the steps: on %ld steps k0 is smaller than the last evaluation requires, by at most %.2e; paid in G: %.2e\n",begn,begm,begs); printf("c_rho increases in rho on every step: smallest value of the lower bound for (c_rho'-c_rho)/((rho'-rho)(1-t^5)), t the upper end of the step: %.4f\n",monmin); const D tau=t,th=log2(b),tail=tau*tau/2*(3*log2(1/tau)+2+th+3/(2*log(2.)))*(1+1e-12); printf("b=%g: tail %.3e (with the term A theta); P(log2 b) <= %.8f\n",b,tail,6*(G[0]+tail)-th+1e-12); }
