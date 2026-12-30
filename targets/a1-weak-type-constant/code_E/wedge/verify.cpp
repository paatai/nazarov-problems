// Curated by Paata Ivanisvili
// verify.cpp: checks a finite certificate for an upper bound of C(Q), d=1 (constructor_E.md: conditions (K0)-(K6) of Section 2, Section 3, Lemma 3).
//   g++ -O2 -march=native -o verify verify.cpp                          (80-bit arithmetic, all inequalities with margin EPS=1e-15)
//   g++ -O2 -DEXACT -o verify_exact verify.cpp -lgmpxx -lgmp            (exact rational arithmetic, margin 0)
//   ./verify data.bin delta0 [sh]                                       (default sh=20). Independent of the solver.
// EXACT DEFINITION OF THE CERTIFICATE. The file contains raw doubles W_k(i,j). At a node with i,j>0: g=W_0(raw), r_k=W_k(raw)+p_k Q-g,
//   kappa = largest level with r_kappa < 1e-13; d_k=0 for k<=kappa (so r_k > 0 for k>kappa); for k>=kappa d = lower convex hull of (p_k,r_k) with r_kappa:=0.
//   Phi_k=g+d_k+eta*xi-eps, eta=2^-sh, eps=2^(3-sh), xi=min(1,b/x_1)log(1+a)+min(1,a/x_1)log(1+b) (the computed 64-bit number); delta=delta0+eps.
//   C_k(j): see (K2) below. So all numbers are exact rationals; the contact Phi_k=g (k<=kappa) is exact; (K0), (K5) hold by definition.
// 80-bit version: every quantity is a sum of terms < 32, computed with < 200 operations: error < 200*32*2^-64 < EPS/2. The difference quotients in (K3), (K7) contain
// factors 1/h <= 4096; there the error is < 2e-13 and the margins are 1e-13 (K3: error < 8e-14) and 1e-12 (K7). S (slope of Phi in q) gets the margin 1e-6.
#include <bits/stdc++.h>
using namespace std; typedef long double ld; typedef long long ll;
#ifdef EXACT
#include <gmpxx.h>
typedef mpq_class num; const num EPS=0; double D(const num&a){return a.get_d();}
num ex(ld v){ int e; ld m=frexpl(v,&e); ll k=(ll)ldexpl(m,63); num r((double)(k>>32)*4294967296.0); r+=num((double)(k&0xffffffffLL)); if(e>=63)r*=num(ldexp(1.0,e-63)); else r/=num(ldexp(1.0,63-e)); return r; } // exact conversion
#else
typedef ld num; const num EPS=1e-15L; double D(const num&a){return (double)a;} num ex(ld v){return v;}
#endif
inline num mn(const num&a,const num&b){return a<b?a:b;} inline num mx(const num&a,const num&b){return a<b?b:a;} inline num pos(const num&a){return a<0?num(0):a;}
int N,L,n,MC; /* MC: index of the corner c=x_MC of the wedge (Section 6); MC=n: no wedge */ double Qd; num Q,B,eps,del,smax=0; int bad=0; const num H=num(1)/2;
vector<ll> X; vector<num> x,p,pq,hh; vector<vector<num>> A,Y; vector<int> kap,kC; vector<num> ERR; // X: grid in units 1/8192; x_n=B; x_n..x_N=2B outer nodes; hh=1/h
num& P(int k,int i,int j){return A[k][(size_t)i*(n+1)+j];} // Phi_k(x_i,x_j), 0<=i<=N, 0<=j<=n
num W(int k,int i,int j){return P(k,i,j)-pq[k];}
int& kp(int i,int j){return kap[(size_t)i*(n+1)+j];} // contact level
void fail(const char*s,int k,int i,int j){ if(bad++<6)printf("FAIL %s k=%d i=%d j=%d (%.5f,%.5f)\n",s,k,i,j,D(x[min(i,N)]),D(x[min(j,N)])); }
void hull(vector<num>&y,int k0){ vector<int> st; for(int k=k0;k<L;k++){ while(st.size()>=2){int a=st[st.size()-2],b=st.back(); if(num((y[b]-y[a])*(p[k]-p[a]))>=num((y[k]-y[a])*(p[b]-p[a])))st.pop_back(); else break;} st.push_back(k);}
  for(size_t q=0;q+1<st.size();q++)for(int a=st[q],b=st[q+1],k=a+1;k<b;k++)y[k]=y[a]+(y[b]-y[a])*(p[k]-p[a])/(p[b]-p[a]); }
int loc(const num&t,int M){ int m=0,e=M-1; while(m<e){int c=(m+e+1)/2; if(x[c]<=t)m=c; else e=c-1;} return m; } // largest m<M with x_m<=t
num rho(int k,const num&t){ int m=loc(t,n); num a=W(k,m,n),b=W(k,m+1,n); return a+(t-x[m])*hh[m]*(b-a)+(B-t)*H; } // W_k(t,B)+(B-t)/2
num sl(int k,int m){ return (P(k,m+1,n)-P(k,m,n))*hh[m]-H; }
void load(const char*fn,double d0,int sh){ FILE*f=fopen(fn,"rb"); vector<double> xx,pp; size_t r=fread(&N,4,1,f)+fread(&L,4,1,f)+fread(&n,4,1,f)+fread(&Qd,8,1,f); Q=Qd; xx.resize(N+1); pp.resize(L); r+=fread(xx.data(),8,N+1,f)+fread(pp.data(),8,L,f);
  vector<vector<double>> F(L,vector<double>((size_t)(N+1)*(N+1))); for(auto&a:F)r+=fread(a.data(),8,a.size(),f); if(fread(&MC,4,1,f)!=1)MC=n; fclose(f);
  for(double y:xx){ ll a=llround(y*8192); if((double)a!=y*8192||(a&1)){puts("grid not dyadic");exit(1);} X.push_back(a); x.push_back(num(y));} for(double y:pp){ if(y*(1<<30)!=floor(y*(1<<30))){puts("levels not dyadic");exit(1);} p.push_back(num(y)); pq.push_back(num(p.back()*Q));}
  B=x[n]; eps=num(ldexp(1,3-sh)); del=num(d0)+eps; if(p[0]!=0||p[L-1]!=1||x[0]!=0||x[N]<2*B){puts("bad header");exit(1);} for(int i=0;i<N;i++){ if(X[i+1]<=X[i])exit(1); hh.push_back(num(1/num(x[i+1]-x[i]))); } for(int k=0;k+1<L;k++)if(p[k+1]<=p[k])exit(1);
  printf("Q=%.4f n=%d N=%d levels=%d B=%.6f delta=%.5e eps=%.3e",Qd,n,N,L,D(B),D(del),D(eps)); if(MC<n)printf(" wedge from c=%.8f (index %d)",D(x[MC]),MC); puts("");
  A.assign(L,vector<num>((size_t)(N+1)*(n+1))); kap.assign((size_t)(N+1)*(n+1),0); double chg=0; ld xm=0; const num eta=num(ldexp(1,-sh)),t13=num(1e-13);
  for(int i=0;i<=MC;i++)for(int j=i;j<=n;j++){ vector<num> G(L,num(Q-x[j]*H-eps)); int kc=L-1; if(i>0){ auto R=[&](int k){return num(F[k][(size_t)i*(N+1)+j]);}; ld xi=min(1.0L,(ld)xx[j]/xx[1])*log1pl(xx[i])+min(1.0L,(ld)xx[i]/xx[1])*log1pl(xx[j]); xm=max(xm,xi); vector<num> d(L,num(0)); kc=0; const num g0=R(0),add=g0+eta*ex(xi)-eps; for(int k=1;k<L;k++)d[k]=R(k)+pq[k]-g0;
      for(int k=1;k<L;k++)if(d[k]<t13)kc=k; vector<num> e=d; for(int k=0;k<=kc;k++)d[k]=0; hull(d,kc); for(int k=0;k<L;k++){chg=max(chg,D(num(e[k]-d[k]))); G[k]=add+d[k];} }
    kp(i,j)=kp(j,i)=kc; for(int k=0;k<L;k++)P(k,i,j)=P(k,j,i)=G[k]; for(int k=max(kc,0);k+1<L;k++)smax=mx(smax,num((G[k+1]-G[k])/(pq[k+1]-pq[k])*Q)); }
  for(int j=MC+1;j<=n;j++)for(int i=MC+1;i<=j;i++){ const num r=(x[j]-x[i])/(x[j]-x[MC]); for(int k=0;k<L;k++)P(k,i,j)=P(k,j,i)=P(k,MC,MC)+r*(P(k,MC,j)-P(k,MC,MC)); kp(i,j)=kp(j,i)=min(kp(MC,j),kp(MC,MC)); } // wedge
  printf("hull in p lowers the file values by at most %.2e; eta*max(xi)/eps=%.3f (<1)\n",chg,(double)(xm*ldexpl(1,-sh)/ldexpl(1,3-sh))); if(xm*ldexpl(1,-3)>=1){puts("eps too small");exit(1);} }
void basic(){ // (K1)-(K4), corner values, outer nodes
  num m1=9,m3=9,m4=9,em=0; const num thr=EPS==0?num(0):num(1e-13);
  for(int k=0;k<L;k++)for(int j=1;j<=n;j++){ if(num(P(k,1,j)-P(k,0,j))>num(x[1]*H-EPS))fail("(K1) first slope",k,0,j); for(int i=1;i<(j>MC?MC+1:n);i++){ num a=x[i]-x[i-1],b=x[i+1]-x[i],s=P(k,i,j)-(P(k,i-1,j)*b+P(k,i+1,j)*a)/(a+b); m1=mn(m1,s); if(s<EPS)fail("(K1)",k,i,j);} }
  // (K7) wedge c<=a<=b: concavity in a across a=c on the lines c<b<=B. L_j = slope left of c on b=x_j, N_j=W_k(c,x_j)-W_k(c,c), E_j=(x_j-c)L_j+N_j >= 0 is (K1) at (c,x_j).
  // In the strip b=x_j+t h_j the condition is (1-t)E_j+t E_{j+1}-t(1-t)A >= 0, A=h_j(L_{j+1}-L_j). Also N_j<=0.
  num m7=9; const num TK=EPS==0?num(0):num(1e-12); if(MC<n)for(int k=0;k<L;k++){ num L0=(P(k,MC,MC)-P(k,MC-1,MC))*hh[MC-1],E0=0; for(int j=MC;j<n;j++){ const num N1=P(k,MC,j+1)-P(k,MC,MC),L1=(P(k,MC,j+1)-P(k,MC-1,j+1))*hh[MC-1],E1=(x[j+1]-x[MC])*L1+N1,A=pos(num((x[j+1]-x[j])*(L1-L0))),e=A+TK-E0-E1; if(N1>-EPS||E1<TK)fail("(K7)",k,MC,j+1); if(j==MC){ if(e>0)fail("(K7) first strip",k,MC,j+1); } else if(e>0&&num(e*e)>num(4*E0*E1))fail("(K7) strip",k,MC,j+1); m7=mn(m7,E1); L0=L1; E0=E1; } }
  if(MC<n)printf("(K7) checked: %d failures so far, smallest E_j %.2e\n",bad,D(m7));
  // (K2),(K5): Y_k(j)=C_k+O_k+2p_k Q is the lower convex hull in p of min_{l>=k} y_l, y_k=PO+max(PO,min(PD+(PD-PW)h/h',PE-(PV-PE)h/h'',PD+PE-PO)), P.=Phi_k at
  // D=(j,j), W=(j-1,j), O=(j,j+1), E=(j+1,j+1), V=(j+1,j+2). By (K1) PO is <= the first two terms if 1<=j<=n-2. Contact for k<=kC(j): all y_k, k<=kC, are equal.
  Y.assign(L,vector<num>(n)); kC.assign(n,0); for(int j=0;j<MC;j++){ vector<num> y(L); num h=x[j+1]-x[j]; int kc=min(min(kp(j,j),kp(j,j+1)),kp(j+1,j+1)); if(j>0)kc=min(kc,kp(j-1,j)); if(j+2<=n)kc=min(kc,kp(j+1,j+2)); kC[j]=kc;
    for(int k=0;k<L;k++){ const num &PD=P(k,j,j),&O=P(k,j,j+1),&E=P(k,j+1,j+1); num a,b,c=PD+E-O; if(j>0)a=PD+(PD-P(k,j-1,j))*h*hh[j-1]; else a=PD+h*H; if(j+2<=n)b=E-(P(k,j+1,j+2)-E)*h*hh[j+1]; else b=2*E-O; if(j==n-1&&E<num(O+EPS))fail("(K2) at B",k,j,j); y[k]=O+mx(O,mn(mn(a,b),c)); }
    for(int k=1;k<=kc;k++)y[k]=y[0]; for(int k=L-2;k>=0;k--)y[k]=mn(y[k],y[k+1]); hull(y,0); for(int k=1;k<=kc;k++)y[k]=y[0]; for(int k=0;k<L;k++){ Y[k][j]=y[k]; if(k)smax=mx(smax,num((y[k]-y[k-1])/(pq[k]-pq[k-1])*Q*H));
      num d0=W(k,j,j)+p[k]+del,d1=W(k,j+1,j+1)+p[k]+del,m=mn(d0,d1),s=y[k]-2*pq[k]+2*p[k]+2*del+2*m; m4=mn(m4,mn(m,s)); if(mn(m,s)<EPS)fail("(K4)",k,j,j); } }
  for(int k=0;k<L;k++)for(int i=1;i<=min(MC,n-1);i++){ num t=(P(k,i,n)-P(k,i,n-1))*hh[n-1]+x[i]/B*(P(k,i+1,n)-P(k,i,n))*hh[i]+(B-x[i])/(2*B); m3=mn(m3,t); if(t<thr)fail("(K3)",k,i,n); }
  printf("(K0)-(K5): %d failures; smallest slack (K1) %.2e (K3) %.2e (K4) %.2e; largest slope of Phi in q %.6f\n",bad,D(m1),D(m3),D(m4),D(smax)); fflush(stdout); if(EPS!=0)smax+=num(1e-6);
  // outer nodes x_l>B: W_k(x_l,x_i)=rho_k(x_i B/x_l)-(x_l-x_i)/2; contact level = minimum over the two nodes used on the line B
  for(int l=n+1;l<=N;l++)for(int i=0;i<=n;i++){ const num t=x[i]*B/x[l],c=pq[0]-(x[l]-x[i])*H; for(int k=0;k<L;k++)P(k,l,i)=rho(k,t)+c+pq[k]; int m=0; while(m+1<n&&X[m+1]*X[l]<=X[i]*X[n])m++; kp(l,i)=min(kp(m,n),kp(m+1,n)); }
  // ERR: in the cell [x_l,x_{l+1}]x[x_i,x_{i+1}], l>=n, Phi_k(true) <= bilinear interpolation + ERR for all k (Section 3.2). Two parts:
  // on the edges b=x_q (q=i,i+1): r(y)=rho_k(x_q B/y) is concave between the points where x_q B/y is a grid point; deviation there + len^2/4*|slope|*x_q B/y^3;
  // in b: rho_k is concave, deviation from a chord of length h_i B/y <= length/4*(drop of the slope).
  ERR.assign((size_t)(N-n+1)*n,num(0)); vector<num> S(n),V(n+1); for(int k=0;k<L;k++){ for(int m=0;m<n;m++)S[m]=sl(k,m); for(int m=0;m<=n;m++)V[m]=W(k,m,n)+(B-x[m])*H; for(int l=n;l<N;l++)for(int i=0;i<MC;i++){ const num&y0=x[l],&y1=x[l+1]; num e1=0; int lo=0,hi; while(lo+1<n&&X[lo+1]*X[l+1]<=X[i]*X[n])lo++; hi=lo; while(hi+1<n&&X[hi+1]*X[l]<X[i+1]*X[n])hi++;
    for(int q=max(i,1);q<=i+1;q++){ num aB=x[q]*B,R0=rho(k,num(aB/y0)),R1=rho(k,num(aB/y1)),kink=0,cur=0,bp=y0; int m=0; while(m+1<n&&X[m+1]*X[l]<X[q]*X[n])m++;
      for(;;m--){ bool last=m==0||X[m]*X[l+1]<=X[q]*X[n]; num bn; if(last)bn=y1; else bn=aB/x[m]; num len=bn-bp; cur=mx(cur,num(len*len/4*mx(S[m],num(-S[m]))*aB/(bp*bp*bp))); if(last)break; kink=mx(kink,num(V[m]-R0-(R1-R0)*(bn-y0)*hh[l])); bp=bn; } e1=mx(e1,num(kink+cur)); }
    num e=e1+(x[i+1]-x[i])*B/(4*y0)*pos(num(S[lo]-S[hi]))+4*EPS;
#ifdef EXACT
    e=num(ldexp(ceil(ldexp(D(e),50))+1,-50)); // rounded up to a short number
#endif
    num&r=ERR[(size_t)(l-n)*n+i]; r=mx(r,e); em=mx(em,e); } }
  printf("outer nodes: largest interpolation error of the extension %.3e\n",D(em)); fflush(stdout); }
// (K6) on horizontal lines (vertical lines by symmetry), Section 3: strips x_j<=b=x_j+t h_j<=x_{j+1}; vertices in a: grid abscissae and the diagonal point a=b (index j+1).
void split(){ long nbox=0,cbox=0,cver=0,nver=0; num mr=9; double ms=9; int nv=N+2,dbg=getenv("DBG")?40:0; const num q4=num(1)/4;
 auto need=[&](const num&G){ num g=G+EPS; return min<int>(lower_bound(pq.begin(),pq.end(),g)-pq.begin(),L-1); }; // smallest level with p_k Q>=G
 for(int j=0;j<=n;j++)for(int i=0;i<=n;i++)if(mx(P(0,i,j),num(-P(0,i,j)))<num(1e-14))fail("g=0 at a node",0,i,j);
 for(int j=MC;j<=n&&MC<n;j++)for(int i=0;i<=n;i++)if(P(0,i,j)>-EPS)fail("g>0 above the corner",0,i,j); // so (K6) is needed only for b<=c
 for(int j=0;j<MC;j++){ const num h=x[j+1]-x[j]; const int dv=j+1; auto i0=[&](int q){return q<=j?q:q-1;}; auto i1=[&](int q){return q<=dv?q:q-1;}; // abscissa of vertex q on the line j / j+1
  bool any=false; for(int i=0;i<=n;i++)if(P(0,i,j)>-EPS||P(0,i,j+1)>-EPS)any=true; if(!any)continue;
  auto Phi=[&](int i,int l,const num&G)->num{ if(G<=0)return P(0,i,l); int k=upper_bound(pq.begin(),pq.end(),G)-pq.begin()-1; k=max(0,min(k,L-2)); return P(k,i,l)+(G-pq[k])/(pq[k+1]-pq[k])*(P(k+1,i,l)-P(k,i,l)); };
  auto cell=[&](ll a2){ int m=0,M=N-1; while(m<M){int c=(m+M+1)/2; if(2*X[c]<=a2)m=c; else M=c-1;} return m; }; // a2 = twice the abscissa in units 1/8192
  auto gl=[&](ll a2,int l)->num{ int m=cell(a2); if(2*X[m]==a2)return P(0,m,l); num u=(num((double)a2)/16384-x[m])*hh[m]; return P(0,m,l)+u*(P(0,m+1,l)-P(0,m,l)); };
  const num D0=P(0,j,j),D1=P(0,j+1,j+1),O0=P(0,j,j+1),C0=Y[0][j]-O0,c0=Y[0][j]-D0-D1,cp=pos(c0),cn=pos(num(-c0)); num cm=0,cd=0; for(int k=0;k<L;k++){ num c=Y[k][j]-P(k,j,j)-P(k,j+1,j+1); cm=mx(cm,c); cd=mx(cd,num(c-c0)); } // W_k(b,b)=chord+t(1-t)cc_k
  auto gat=[&](const num&a,const num&t)->num{ int m=loc(a,N); num u=(a-x[m])*hh[m]; if(m!=j){ num y0=P(0,m,j)+u*(P(0,m+1,j)-P(0,m,j)),y1=P(0,m,j+1)+u*(P(0,m+1,j+1)-P(0,m,j+1)); return y0+t*(y1-y0);} num al=mn(u,t),be=mx(u,t); return (1-al)*(1-be)*D0+al*(1-be)*C0+(1-al)*be*O0+al*be*D1; };
  auto gab=[&](int m)->num{ num d; if(m==j)d=D0+D1-O0-C0; else d=P(0,m,j)+P(0,m+1,j+1)-P(0,m+1,j)-P(0,m,j+1); return pos(d)*h*hh[m]; }; // h^2*(mixed derivative)^+
  vector<int> kc(N); for(int m=0;m<N;m++)kc[m]=m==j?kC[j]:min(min(kp(m,j),kp(m+1,j)),min(kp(m,j+1),kp(m+1,j+1)));
  vector<signed char> st[2]; st[0].assign((size_t)nv*nv,-1); st[1]=st[0]; const num F0=(1+smax/Q)*cp*H;
  auto test=[&](int q,int r,bool out)->bool{ const int a0=i0(q),a1=i1(q),b0=i0(r),b1=i1(r); const bool dq=q==dv,dr=r==dv; const num &g0=P(0,a0,j),&g1=P(0,a1,j+1); num xs=0,gm=mx(g0,g1); if(dq)gm+=cp*q4; if(out){ if(b0<N)xs=ERR[(size_t)(b0-n)*n+j]; if(b0>n)xs=mx(xs,ERR[(size_t)(b0-1-n)*n+j]); xs*=H; }
    if(gm<=-EPS)return true; const int kq=need(gm); const ll A0=X[a0]+X[b0],A1=X[a1]+X[b1]; const int m0=cell(A0),m1=cell(A1); // A = 2*(abscissa of z)
    bool con=true; if(!dq&&!dr&&A0==2*X[m0])con=kp(m0,j)>=kq&&kp(m0,j+1)>=kq; else for(int m=m0;m<=m1;m++)if((m==m0||2*X[m]<A1)&&kc[m]<kq)con=false; // contact at z for all t
    if(!out&&!con)con=dr?kC[j]>=kq:kp(b0,j)>=kq&&kp(b1,j+1)>=kq; con=con&&!out; // or contact at z- for all t
    auto R=[&](int l,const num&G,int im,ll A)->num{ num v=gl(A,l)-G*H-Phi(im,l,G)*H;
#ifdef EXACT
      if(l==0){ if(v!=0)fail("b=0",0,im,l); return num(0); } if(!con)mr=mn(mr,num(v-xs)); return v-xs; };
    if(con){ cver++; if((g0>0&&R(j,g0,b0,A0)<0)||(g1>0&&R(j+1,g1,b1,A1)<0)){fail("contact rule",j,b0,b1);return false;} return true; }
#else
      if(l==0)return 0; int k=need(G),m=cell(A); bool e=!out&&(kp(im,l)>=k||(kp(m,l)>=k&&(A==2*X[m]||kp(m+1,l)>=k))); if(!e)mr=min(mr,v-xs); return e?max(v-EPS,(num)0):v-EPS-xs; }; // >=0 exactly if e or b=0
    if(con){ cver++; return true; }
#endif
    nver++; num kab=0; if(dq!=dr)for(int m=m0;m<=m1;m++)if(m==m0||2*X[m]<A1)kab=mx(kab,gab(m));
    auto good=[&](const num&r0,const num&r1,const num&E)->bool{ if(r0<0||r1<0)return false; double s=sqrt(D(r0))+sqrt(D(r1)); ms=min(ms,s*s-D(E)); num e=E+EPS-r0-r1; return e<=0||num(e*e)<=num(4*r0*r1); }; // sqrt(r0)+sqrt(r1)>=sqrt(E)
    num E,r0,r1; bool ok;
    if(g0>EPS&&g1>EPS){ r0=R(j,g0,b0,A0); r1=R(j+1,g1,b1,A1); E=pos(num(Phi(b0,j,g1)+Phi(b1,j+1,g0)-Phi(b0,j,g0)-Phi(b1,j+1,g1)))*H+kab*H; if(dq)E+=F0; if(dr)E+=cm*H; if(dq&&dr)E+=cn; ok=good(r0,r1,E); }
    else if(g0>EPS||g1>EPS){ const bool f=g0>EPS; const num G=f?g0:g1; r0=f?R(j,g0,b0,A0):R(j+1,g1,b1,A1); // g(z+)>0 only for t between the end f and the zero T of g(z+)
      num T; if(!dq||c0==0)T=g0/(g0-g1); else { auto gp=[&](const num&t)->num{return (1-t)*g0+t*g1+t*(1-t)*c0;}; ld u=0,w=1,G0=D(g0),G1=D(g1),cc=D(c0); for(int it=0;it<64;it++){ ld c=(u+w)/2; ((((1-c)*G0+c*G1+c*(1-c)*cc)>0)==f?u:w)=c; } T=ex(roundl(ldexpl((u+w)/2,52))/ldexpl(1,52)); const num st=num(ldexp(f?1:-1,-52)); while(gp(T)>0)T+=st; if(T<0||T>1)return false; } // g(z+)<=0 at T
      num len=f?T:num(1-T),bb=x[j]+T*h,zp=dq?bb:x[a0],zm=dr?bb:x[b0],mid=(zp+zm)*H; r1=gat(mid,T)-gat(zm,T)*H-(j==0?T:num(1))*xs-10*EPS; /* strip 0: the extension is affine in b, so its error at height t*x_1 is <= t*ERR */ if(!out)r1=pos(r1); // z- in the box: >=0 by concavity
      const int s=f?b0:b1,o=f?b1:b0,ls=f?j:j+1,lo=f?j+1:j; E=kab*H; if(dq)E+=F0; if(dr)E+=cm*H; if(dq&&dr)E+=cn; E*=len*len; E+=len*pos(num(Phi(o,lo,G)-P(0,o,lo)-Phi(s,ls,G)+P(0,s,ls)))*H; if(dr)E+=len*(1-len)*cd*H; ok=good(r0,r1,E); }
    else ok=false;
    if(!ok&&dbg-->0)printf("  strip %d b=%.4f z+=%.4f%s z-=%.4f%s out=%d g=%.2e,%.2e r=%.3e,%.3e E=%.3e xs=%.1e\n",j,D(x[j]),D(x[a0]),dq?"d":"",D(x[b0]),dr?"d":"",out,D(g0),D(g1),D(r0),D(r1),D(E),D(xs)); return ok; };
  for(int q=0;q+1<nv;q++){ num G=mx(mx(P(0,i0(q),j),P(0,i1(q),j+1)),mx(P(0,i0(q+1),j),P(0,i1(q+1),j+1))); if(q==dv||q+1==dv)G+=cp*q4; if(G<=-EPS)continue; if(i0(q+1)>n)fail("g>0 at B",0,q,j); const int kq=need(G);
   for(int r=0;r+1<nv;r++){ const ll lo=X[i0(q)]+X[i0(r)],hi=X[i1(q+1)]+X[i1(r+1)]; if(lo>=2*X[n])break; nbox++; const bool out=i0(r)>=n; bool con=true; for(int m=cell(lo);m<n&&con;m++){ if(m>cell(lo)&&2*X[m]>=hi)break; if(kc[m]<kq)con=false; } if(con){cbox++;continue;}
    for(int a=0;a<2;a++)for(int b=0;b<2;b++){ signed char&s=st[out][(size_t)(q+a)*nv+r+b]; if(s<0){ s=test(q+a,r+b,out); if(!s)fail("(K6)",j,i0(q+a),i0(r+b)); } } } } }
 printf("(K6): %ld boxes, %ld by contact; vertices: %ld by contact, %ld by numbers; smallest slack %.2e, smallest (sqrt r0+sqrt r1)^2-E %.2e; failures so far %d\n",nbox,cbox,cver,nver,D(mr),ms,bad); fflush(stdout); }
// Final bound (Lemma 3): W_k(z)<=-theta|x| whenever max(a,b)>=c1  ==>  C(Q)<=c1/(1-(p_k+delta)/theta). On the grid: W_k(i,j)<=-theta(x_j-x_i)/2 for x_j>=c1, i<j,
// D_k(j)<=0 and C_k(j)+O_k(j)<=0 for x_j>=c1, theta<=1-2Q/c1 (region a<=0).
int main(int ac,char**v){ if(ac<3)return 1; load(v[1],atof(v[2]),ac>3?atoi(v[3]):20); basic(); split(); num best=1000,c1=0,th1=0; int kb=0;
  for(int k=0;k<L&&p[k]<num(1)/20;k++){ num th=1; bool ok=true; for(int j=n;j>=1&&ok;j--){ if(W(k,j,j)>-EPS||(j<MC&&num(Y[k][j]-2*pq[k])>-EPS)){ok=false;break;} for(int i=0;i<j;i++)th=mn(th,num((-W(k,i,j)-EPS)*2/(x[j]-x[i]))); num t=mn(th,num(1-2*Q/x[j]))-EPS; if(t<=0)break; if(j==n)continue; num q=(p[k]+del)/t; if(q>=1)continue; num c=x[j]/(1-q); if(c<best){best=c;c1=x[j];th1=t;kb=k;} } }
  double b6=ceil(D(best)*1e6+1e-3)/1e6; if(num(b6)<best)b6+=1e-6; printf("BOUND: c1=%.8f, p_k=%.4e, theta=%.6f, delta=%.5e  ==>  C(%.4f) <= %.6f\n%s (%d failures)%s\n",D(c1),D(p[kb]),D(th1),D(del),Qd,b6,bad?"NOT VERIFIED":"ALL CONDITIONS VERIFIED",bad,EPS==0?" in exact rational arithmetic":""); return bad?1:0; }
