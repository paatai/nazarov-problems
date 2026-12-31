// Curated by Paata Ivanisvili
// lower_inner: rigorous lower bound for the solution of the limit problem at the phase theta = log2 b (paper, Sections 4.2, 4.3; the term -A log2 b is omitted).
// G_rho(t) = max_k [al_k(t)+be_k(t) rho]; -al_k' = J_*/eta - t al_k/eta, -be_k' = -(1-t+t be_k)/eta (eta=eta_{J(k)}), solved EXACTLY on a step by interval Taylor models:
// every quantity f(tau), t=t0-tau, 0<=tau<=D, is stored as f(0), f'(0) and enclosures of f, f', f'' on the whole step (interval arithmetic, rounding downwards, upper ends stored with the minus sign).
// al(D) = al+D al'(0)+D^2/2 al''(0)+D^3/6 [enclosure of the third derivative]; the a-priori enclosures of the second derivatives are confirmed by inclusion. Only the lower ends are carried to the next step.
// The neutral mode m is split off: al_k = m+at_k, m = const on a step; J_*[G+m]/eta = J_*[G]/eta+t m/eta-t m/eta_top. S(j) in the program is J_*(t,eta_j)/eta_j.
// Compile: g++ -O2 -march=native -frounding-math -ffp-contract=off -fopenmp -o lower_inner lower_inner.cpp
// Usage: ./lower_inner outer.bin b R Kp c1 tend [threads] ;   used: ./lower_inner h256.bin 1.25 128 64 0.0005 0.000244140625
#include <bits/stdc++.h>
#include <cfenv>
#include <omp.h>
using namespace std; typedef double D;
struct I{D l,n;}; // [l,-n]
static inline I mk(D a,D b){return {a,-b};} static inline I pt(D a){return {a,-a};}
static inline I operator+(I a,I b){return {a.l+b.l,a.n+b.n};} static inline I operator-(I a,I b){return {a.l+b.n,a.n+b.l};} static inline I neg(I a){return {a.n,a.l};}
static inline D mn(D a,D b){return a<b?a:b;}
static inline I operator*(I a,I b){ const D al=a.l,an=a.n,bl=b.l,bn=b.n; // products of end points, each rounded down
  const D l=mn(mn(al*bl,(-al)*bn),mn((-an)*bl,an*bn)); const D n=mn(mn((-al)*bl,al*bn),mn(an*bl,(-an)*bn)); return {l,n}; }
static inline I sc(D c,I a){return {c*a.l,c*a.n};} // c>=0 exact
struct TM{ I c0,c1,r0,r1,r2; };
static D DD; static I T1,T2,T3; // [0,D],[0,D^2/2]
static inline TM fin(I c0,I c1,I r2){ TM f; f.c0=c0;f.c1=c1;f.r2=r2; f.r1=c1+r2*T1; f.r0=c0+c1*T1+r2*T2; return f; }
static inline TM add(const TM&a,const TM&b){ return fin(a.c0+b.c0,a.c1+b.c1,a.r2+b.r2);} static inline TM sub(const TM&a,const TM&b){ return fin(a.c0-b.c0,a.c1-b.c1,a.r2-b.r2);} 
static inline TM mul(const TM&a,const TM&b){ return fin(a.c0*b.c0,a.c0*b.c1+a.c1*b.c0,a.r2*b.r0+sc(2,a.r1*b.r1)+a.r0*b.r2);} static inline TM scl(I c,const TM&a){ return fin(c*a.c0,c*a.c1,c*a.r2);} 
int main(int ac,char**av){ FILE*f=fopen(av[1],"rb"); int n,M; size_t z=fread(&n,4,1,f)+fread(&M,4,1,f); vector<D> x(n),h((size_t)n*n); z+=fread(x.data(),8,n,f)+fread(h.data(),8,h.size(),f); fclose(f); const int No=(n-2)/M; const D b=atof(av[2]); const int R=atoi(av[3]),Kp=atoi(av[4]); const D cs=atof(av[5]),tend=atof(av[6]); const int nt=ac>7?atoi(av[7]):1; omp_set_num_threads(nt); const int st=M/R; if(M%R)return 1;
#pragma omp parallel
  fesetround(FE_DOWNWARD);
  fesetround(FE_DOWNWARD);
  const int Et=24,Emin=2*(int)lround(log2(tend))-3,N=(Et-Emin+1)*R; vector<D> eta(N); for(int j=0;j<N;j++)eta[j]=b*ldexp(1+(D)(j%R)/R,Emin+j/R); // exact numbers (b=5/4,7/4)
  vector<I> ie(N); for(int j=0;j<N;j++)ie[j]=mk(1/eta[j],-((-1)/eta[j])); // 1/eta
  const D EPT=5.1e-7; // >= eps_E=((1/4)log2 E+4)/E, E=b 2^24
  vector<D> rk={0}; for(int i=0;i<=(Et+1+36)*Kp;i++)rk.push_back(exp2(-36+(D)i/Kp)); const int K=rk.size(); vector<D> al(K,0.),be(K,0.); vector<int> J(K,0),kj(N,0); vector<TM> A(K),Bt(K),S(N); vector<I> a2(K,pt(0)),b2(K,pt(0)); D m=0,t=1; long steps=0,redo=0; vector<int> hs(N);
  auto Gv=[&](int k,D r){return al[k]+be[k]*r;};
  D tprint=.5; double w0=omp_get_wtime();
  for(int iu=n-1;iu>=1&&t>tend;iu--){ const D uh=x[iu],ul=x[iu-1],du=uh-ul; if(ul<tend)break; int no=0; while(ldexp(2.,-no)>.5*ul)no++; no=min(max(no,2),No); const D v0=ldexp(1.,-no); D dm=cs*(uh>.5?1:2*uh); int ns=max(1,(int)ceil(du/dm)); if(iu==n-1)ns*=6;
    vector<D> h1(R),h0(R); for(int q=0;q<R;q++){ const int c=1+(No-no)*M+q*st; h1[q]=h[(size_t)iu*n+c]; h0[q]=h[(size_t)(iu-1)*n+c]; }
    for(int is=0;is<ns;is++){ if(is==0&&t!=uh){puts("gap");return 1;} const D t0=t,t1=is==ns-1?ul:uh-(is+1)*(du/ns); DD=t0-t1; T1=mk(0,DD); T2=mk(0,-(-DD*DD/2)); // t0,t1: any doubles; D=t0-t1 exact (Sterbenz)
      const int j0=lower_bound(eta.begin(),eta.end(),t0*t0/4*(1+1e-14))-eta.begin();
      // current (non-rigorous) values for the choice of the lines and nodes
      static vector<D> Sv; Sv.resize(N); static vector<int> ord,env; if(ord.empty()){ord.resize(K);iota(ord.begin(),ord.end(),0);} // upper envelope of the lines, slopes increasing
      for(int i=1;i<K;i++){ const int q=ord[i]; int p=i-1; while(p>=0&&(be[ord[p]]>be[q]||(be[ord[p]]==be[q]&&al[ord[p]]>al[q]))){ord[p+1]=ord[p];p--;} ord[p+1]=q; }
      env.clear(); for(int i=0;i<K;i++){ const int q=ord[i]; if(!env.empty()&&be[env.back()]==be[q])env.pop_back(); while(!env.empty()&&al[env.back()]<=al[q])env.pop_back(); while(env.size()>=2){ const int a1=env[env.size()-2],b1=env.back(); if((al[a1]-al[q])*(be[b1]-be[a1])<=(al[a1]-al[b1])*(be[q]-be[a1]))env.pop_back(); else break; } env.push_back(q); } int ep=env.size()-1; { const D A0=t0*(1-t0),w=(t0-ul)/du; for(int j=N-1;j>=j0;j--){ if(j>=N-R){const int q=j%R;Sv[j]=((1-w)*h0[q]+w*h1[q])/(v0*(1+(D)q/R))-(Et+no)*A0;continue;} const D r=2*eta[j]*t0-t0*t0*t0/2; while(ep>0&&Gv(env[ep-1],r)>=Gv(env[ep],r))ep--; const int k=env[ep]; kj[j]=k; Sv[j]=Sv[j+R]+(r*(1-t0)+t0*Gv(k,r))/(2*eta[j]); } }
      if(steps==0){ for(int k=0;k<K;k++)J[k]=min(N-1,max(j0,(int)(lower_bound(eta.begin(),eta.end(),max(.5,rk[k]))-eta.begin()))); }
      else if(steps%4==0){ int s=0; for(int j=j0;j<N;j++){ const D y=eta[j]*Sv[j]; while(s>=2){int p=hs[s-2],q=hs[s-1]; if((eta[q]*Sv[q]-eta[p]*Sv[p])*(eta[j]-eta[p])<=(y-eta[p]*Sv[p])*(eta[q]-eta[p]))s--; else break;} hs[s++]=j; } int p=0,eq=0; for(int k=0;k<K;k++){ while(eq+1<(int)env.size()&&Gv(env[eq+1],rk[k])>=Gv(env[eq],rk[k]))eq++; const D c=rk[k]*(1-t0)+t0*Gv(env[eq],rk[k]); while(p+1<s&&Sv[hs[p+1]]-c/eta[hs[p+1]]>=Sv[hs[p]]-c/eta[hs[p]])p++; J[k]=hs[p]; } }
      TM tm=fin(pt(t0),pt(-1),pt(0)),om=fin(pt(1)-pt(t0),pt(1),pt(0)),t3=mul(tm,mul(tm,tm)); TM At=mul(tm,om); const I idu=mk(1/du,-(-1/du));
      TM wt=scl(idu,fin(pt(t0)-pt(ul),pt(-1),pt(0))),wo=scl(idu,fin(pt(uh)-pt(t0),pt(1),pt(0))); if(!(wt.r0.l>=-1e-9)){puts("w");return 1;}
      vector<D> wa(K,0.),wb(K,0.); bool ok=false; vector<I> na(K),nb(K); vector<TM> RA(K),RB(K);
      for(int tr=0;tr<30&&!ok;tr++){ // a2,b2: guesses for the enclosures of al'', be''
#pragma omp parallel for schedule(static)
        for(int k=0;k<K;k++){ const I e=ie[J[k]]; // be: decoupled
          Bt[k].c0=pt(be[k]); I g0=pt(1)-pt(t0)+pt(t0)*pt(be[k]); Bt[k]=fin(pt(be[k]),neg(e*g0),b2[k]); TM gg=add(om,mul(tm,Bt[k])); RB[k]=scl(neg(e),gg); nb[k]=RB[k].r1; }
#pragma omp parallel for schedule(static)
        for(int q=0;q<R;q++){ // al'(0) is needed inside S'(0): first pass computes S(0) and al'(0)
          for(int j=N-R+q;j>=j0;j-=R){ if(j>=N-R){ const D v=v0*(1+(D)q/R); const I iv=mk(1/v,-(-1/v)); TM s=add(scl(pt(h0[q])*iv,wo),scl(pt(h1[q])*iv,wt)); s=sub(s,scl(pt(Et+no),At)); const I ee=pt(EPT)+pt(max(m,0.))*ie[j]*mk(0,1); s.c0=s.c0-mk(EPT,-ee.n); s=fin(s.c0,s.c1,s.r2); S[j]=s; } else { const I e2=sc(.5,ie[j]),r=pt(2*eta[j])*pt(t0)-sc(.5,t3.c0); const int k=kj[j]; S[j].c0=S[j+R].c0+e2*(r*(om.c0+pt(t0)*pt(be[k]))+pt(t0)*pt(al[k])); } } }
#pragma omp parallel for schedule(static)
        for(int k=0;k<K;k++){ const I e=ie[J[k]]; const I r0=S[J[k]].c0-e*(pt(t0)*pt(al[k])); A[k]=fin(pt(al[k]),r0,a2[k]); }
#pragma omp parallel for schedule(static)
        for(int q=0;q<R;q++)for(int j=N-2*R+q;j>=j0;j-=R){ const I e2=sc(.5,ie[j]); TM r=sub(scl(pt(2*eta[j]),tm),scl(pt(.5),t3)); if(r.r0.l<0)r.r0.l=max(r.r0.l,-1e-300); const int k=kj[j]; TM g=add(om,mul(tm,Bt[k])); TM c=add(mul(r,g),mul(tm,A[k])); S[j]=add(S[j+R],scl(e2,c)); }
#pragma omp parallel for schedule(static)
        for(int k=0;k<K;k++){ const I e=ie[J[k]]; RA[k]=sub(S[J[k]],scl(e,mul(tm,A[k]))); na[k]=RA[k].r1; }
        ok=true; for(int k=0;k<K;k++){ if(!(na[k].l>a2[k].l&&na[k].n>a2[k].n))ok=false; if(!(nb[k].l>b2[k].l&&nb[k].n>b2[k].n))ok=false; }
        if(!ok){ redo++; for(int k=0;k<K;k++){ auto wid=[&](I v,D f)->I{ const D w=-(v.l+v.n)*f+1e-7*(1+fabs(v.l))+1e-9; return {v.l-w,v.n-w}; }; const D fct=.05+.1*tr; a2[k]=wid(na[k],fct); b2[k]=wid(nb[k],fct); } } }
      if(!ok){printf("no inclusion at t=%g\n",t0);return 1;}
      const I D1=pt(DD),D2=mk(DD*DD/2,-(-DD*DD/2)),D3=mk(DD*DD/3*DD/2,-(-DD*DD/3*DD/2)); // D^3/6
      for(int k=0;k<K;k++){ const D an=(pt(al[k])+D1*RA[k].c0+D2*RA[k].c1+D3*RA[k].r2).l,bn=(pt(be[k])+D1*RB[k].c0+D2*RB[k].c1+D3*RB[k].r2).l; al[k]=an; be[k]=bn; }
      // recentre: m += mm, al_k -= mm (rounded down)
      const D mm=floor(al[0]*1048576)/1048576; const D m2=m+mm; if(m2-m==mm&&mm!=0){ m=m2; for(int k=0;k<K;k++)al[k]-=mm; }
      steps++; for(int k=0;k<K;k++){ // guess for the next step
        const D w=.02*fabs(na[k].l+na[k].n)+1e-6*(1+fabs(na[k].l)),w2=.02*fabs(nb[k].l+nb[k].n)+1e-6*(1+fabs(nb[k].l)); a2[k]={na[k].l-w,na[k].n-w}; b2[k]={nb[k].l-w2,nb[k].n-w2}; }
      t=t1; }
    if(t<=tprint){ D g=-9; for(int k=0;k<K;k++)g=max(g,al[k]); const D G=m+g; 
#pragma omp parallel
 { if(fegetround()!=FE_DOWNWARD)abort(); }
 printf("t=2^%g steps %ld (repeated evaluations %ld): G_0 >= %.10f; 6 G_0-log2 b >= %.8f  %.0f s\n",log2(t),steps,redo,G,6*G-log2(b)-1e-12,omp_get_wtime()-w0); fflush(stdout); tprint=t/2; } } }
