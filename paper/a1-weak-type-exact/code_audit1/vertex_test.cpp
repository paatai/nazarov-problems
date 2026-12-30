// Curated by Paata Ivanisvili
// Audit 1: numerical test of Section 3 (order n of the data, d = 1 or 2, multipliers +-1) on a lattice.
// g_n = least separately concave f with the jump rule (3.4); X_p by alternating concave envelopes; all values are lower approximations.
#include <bits/stdc++.h>
using namespace std; typedef vector<double> V;
int N,L,D; double Q,h,B; inline int id(int i,int j){return i*(N+1)+j;}
void env(V&f,int n,double sl0){ // least concave majorant of f(0..n) on the grid, slope at 0 bounded by nothing (values at 0 fixed on N)
  static vector<int> st; st.clear(); for(int k=0;k<=n;k++){ while(st.size()>=2){int a=st[st.size()-2],b=st.back(); if((f[b]-f[a])*(k-a)<=(f[k]-f[a])*(b-a))st.pop_back(); else break;} st.push_back(k);} for(size_t q=0;q+1<st.size();q++)for(int a=st[q],b=st[q+1],k=a+1;k<b;k++)f[k]=f[a]+(f[b]-f[a])*(k-a)/(b-a); }
void Xp(V&f,double p){ // f -> X_p[f] on the grid (symmetric functions)
  for(int i=1;i<=N;i++)f[id(i,i)]=max(f[id(i,i)],p*(Q-1)); V r(N+1); for(int it=0;it<4000;it++){ double ch=0; for(int j=0;j<=N;j++){ for(int i=0;i<=N;i++)r[i]=f[id(i,j)]; env(r,N,.5); for(int i=0;i<=N;i++){ch=max(ch,r[i]-f[id(i,j)]); f[id(i,j)]=max(f[id(i,j)],r[i]);} } for(int i=0;i<=N;i++)for(int j=0;j<i;j++){double m=max(f[id(i,j)],f[id(j,i)]);f[id(i,j)]=f[id(j,i)]=m;} if(ch<1e-12)break; } }
int main(int ac,char**v){ Q=atof(v[1]); D=atoi(v[2]); int m=atoi(v[3]); B=atof(v[4]); L=atoi(v[5]); int nmax=atoi(v[6]); h=1.0/m; N=(int)lround(B*m); double kap=1-1/Q; int R=(1<<D)-1; // z+ - z = R*k steps, z- = z - k steps
  auto base=[&](){V f((N+1)*(N+1)); for(int i=0;i<=N;i++)for(int j=0;j<=N;j++){double x=fabs(i-j)*h/2; f[id(i,j)]=(min(i,j)==0)?Q-x:(i==j?0:-1e9);} return f;};
  V f=base(); Xp(f,0); vector<V> hist; V Y; double Cprev=0; vector<double> Cs;
  auto zero=[&](const V&g){ double c=B; for(int i=0;i<=N;i++)if(g[id(i,i)]<=1e-9){ // linear extrapolation of sqrt-like zero from the two last positive values
        int k=i-1; double a=g[id(k,k)],b=g[id(k-1,k-1)]; c=k*h+h*(a>0&&b>a?1/(sqrt(b/a)-1):1); break;} return c; };
  for(int n=0;n<=nmax;n++){ bool inf=n==nmax; if(n>0){ for(int it=0;it<400;it++){ vector<V> X(L+1); for(int k=0;k<=L;k++){X[k]=f; Xp(X[k],double(k)/L);} V g=f; double ch=0;
        for(int i=1;i<=N;i++)for(int j=1;j<=N;j++){ double best=f[id(i,j)]; for(int dir=0;dir<2;dir++)for(int s=-1;s<=1;s+=2)for(int k=1;;k++){ int ip=i,jp=j,im=i,jm=j; (dir?ip:jp)+=s*R*k; (dir?im:jm)-=s*k; if(min(ip,jp)<0||max(ip,jp)>N||min(im,jm)<0||max(im,jm)>N)break; double y=inf?f[id(ip,jp)]:Y[id(ip,jp)]; if(y<=0)continue; double t=y/Q*L; int q=min(L-1,(int)t); t-=q; double xx=(1-t)*X[q][id(im,jm)]+t*X[q+1][id(im,jm)]; // convex in p: this is an upper value of X; use the left level for a lower bound
              xx=X[q][id(im,jm)]; double w=1.0/(1<<D); best=max(best,w*y+(1-w)*xx);} g[id(i,j)]=best; ch=max(ch,best-f[id(i,j)]); }
        Xp(g,0); for(size_t q=0;q<g.size();q++)ch=max(ch,g[q]-f[q]); f=g; if(ch<1e-9)break; } }
    // Y = hat g_n : largest q with X_q[g_n] >= qQ, times Q
    Y.assign(f.size(),-1); { vector<V> X(L+1); for(int k=0;k<=L;k++){X[k]=f; Xp(X[k],double(k)/L);} for(size_t z=0;z<f.size();z++){ if(f[z]<=0){Y[z]=f[z];continue;} double y=f[z]; for(int k=1;k<=L;k++)if(X[k][z]>=double(k)/L*Q-1e-12)y=max(y,double(k)/L*Q); Y[z]=y; } }
    double C=zero(f); Cs.push_back(C); printf("n=%s  C_n ~ %.4f",inf?"inf":to_string(n).c_str(),C);
    // Lemma 3.4: deviation of g_n(.,b) from the affine function on [C_{n-1},b]
    double Cp=inf?C:Cprev,dev=0; for(int j=0;j<=N*0.8;j++){ int i0=(int)ceil(Cp/h-1e-9); if(j<=i0+1)continue; double F=f[id(i0,j)],E=f[id(j,j)]; for(int i=i0;i<=j;i++)dev=max(dev,fabs(f[id(i,j)]-(F+(E-F)*(i-i0)/(j-i0)))); } printf("  max deviation from affine on [C_{n-1},b]: %.2e",dev);
    // Lemma 3.2(a): ray-convexity, monotonicity along the diagonal; Lemma 3.3(c)
    double rc=0,mo=0,d2=0; for(int i=0;i<=N;i++)for(int j=i;j<=N;j++){ for(int g=2;g*max(i,1)<=N&&g*j<=N;g++){} int gg=__gcd(i,j); if(gg==0)continue; int a=i/gg,b=j/gg; if(gg>=2&&(gg+1)*b<=N){double u=f[id((gg-1)*a,(gg-1)*b)],w=f[id((gg+1)*a,(gg+1)*b)]; rc=max(rc,2*f[id(i,j)]-u-w);} if(i>0)mo=max(mo,f[id(i,j)]-f[id(i-1,j-1)]); if(i>0)d2=max(d2,f[id(i,j)]-f[id(i,i)]); } printf("  ray-convexity defect %.1e  monotone defect %.1e  g(a,b)-D(a) max %.1e\n",rc,mo,d2);
    if(!inf&&n<nmax){ // Prop 3.5 with k from the two last values
      if(n>0||true){ int i0=(int)ceil(Cprev/h-1e-9); double k=1e9; for(int j=i0+2;j*h<C-2*h;j++)k=min(k,0.0+(f[id(i0,j)]-0)/((C-j*h)*(j-i0)*h)*1.0); printf("     smallest g_n(C',b)/((C_n-b)(b-C')) = %.5f\n",k);} Cprev=C; }
    if(inf){ // Lemma 3.7: p(b) concave and increasing in zeta, 0<p<1/2 ; Theorem 1.11(b)
      printf("     b, p(b), p/zeta:"); int c0=(int)ceil(C/h+1e-9); for(int j=c0+1;j<=N*0.9;j+=max(1,(int)(N*0.9-c0)/10)){ double b=j*h,p=-f[id(c0,j)]/(b-c0*h),z=1/C-1/b; printf(" (%.3f %.4f %.3f)",b,p,p/z);} printf("\n     u, D(C-u), local exponent:"); for(double u=2;u>2*h;u/=1.5){ auto DD=[&](double c){int i=(int)floor(c/h); double t=c/h-i; return (1-t)*f[id(i,i)]+t*f[id(i+1,i+1)];}; double x=DD(C-u),y=DD(C-u/1.5); printf(" (%.3f %.5f %.3f)",u,x,log(x/y)/log(1.5)); } printf("\n");
      FILE*o=fopen("g_line.txt","w"); fprintf(o,"%.10f %.10f %d %d\n",Q,h,N,c0); for(auto z:f)fprintf(o,"%.12f\n",z); fclose(o); } }
  printf("increments C_{n+1}-C_n over kappa^2/66 (C_n-C_{n-1}):"); double p0=0; for(size_t i=0;i+2<Cs.size();i++){ printf(" %.2f",(Cs[i+1]-Cs[i])/(kap*kap/66*(Cs[i]-p0))); p0=Cs[i]; } printf("\n"); }
