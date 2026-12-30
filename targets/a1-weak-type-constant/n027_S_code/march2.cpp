// Curated by Paata Ivanisvili
// N027: march for the family X_p (d=1, multipliers +-1). a upwards, on each line p downwards from 1. Only admissible strategies: lower values
// (up to linear interpolation). Output: C estimate, and for chosen lines the contact points, jumps.
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <vector>
#include <algorithm>
#include <string>
using namespace std; typedef double D;
int main(int c,char**v){ D Q=atof(v[1]); int N=atoi(v[2]); int P=atoi(v[3]); D amax=atof(v[4]), bmax=atof(v[5]); const char*out=c>6?v[6]:0;
  D h=amax/N; int M=(int)round(bmax/h); vector<D> p(P+1); for(int k=0;k<=P;k++) p[k]=1-(D)k/P;
  // X[k][i][j] for i<=N,j<=M (a=ih smaller coordinate index used for all j)
  size_t W=(size_t)(N+1)*(M+1); vector<vector<float>> dummy; vector<D> lam((size_t)(P+1)*(M+1),1e9);
  vector<D> X((size_t)(P+1)*W); auto id=[&](int k,int i,int j)->D&{return X[((size_t)k*(N+1)+i)*(M+1)+j];};
  for(int k=0;k<=P;k++) for(int j=0;j<=M;j++){ id(k,0,j)=Q-j*h/2; if(j>0) lam[(size_t)k*(M+1)+j]=(p[k]*(Q-1)-(Q-j*h/2))/(j*h);}
  vector<D> O(M+1),Y(M+1); vector<int> H(M+1); vector<vector<D>> Jq(N+1,vector<D>(P+1)); vector<vector<int>> who; 
  FILE*f=out?fopen(out,"w"):0; D Cest=0;
  vector<int> bestq(M+1); vector<D> bestJ(M+1); vector<char> isO(M+1); struct R{D beta,q,J,bm,B,sl;D nxt;}; vector<R> rec((size_t)(N+1)*(P+1));
  for(int i=1;i<=N;i++){ D a=i*h; fill(O.begin(),O.end(),-1e9); fill(bestq.begin(),bestq.end(),-1);
    for(int k=0;k<=P;k++){ D*lm=&lam[(size_t)k*(M+1)]; D dg=p[k]*(Q-1);
      for(int j=0;j<=M;j++){ D b=j*h; if(j==0) Y[j]=Q-a/2; else if(j<i) Y[j]=id(k,j,i); else if(j==i) Y[j]=max(dg,O[j]); else Y[j]=max(dg-lm[j]*(b-a),O[j]); if(j>0&&j<i) Y[j]=max(Y[j],O[j]); }
      for(int j=0;j<=M;j++) isO[j]=(O[j]>=Y[j]-1e-12&&bestq[j]>=0);
      // concave majorant on grid
      int n=0; for(int j=0;j<=M;j++){ while(n>=2){ int u=H[n-2],w=H[n-1]; if((Y[w]-Y[u])*(j-u)<=(Y[j]-Y[u])*(w-u)) n--; else break;} H[n++]=j; }
      for(int t=0;t+1<n;t++){ int u=H[t],w=H[t+1]; for(int j=u+1;j<w;j++) Y[j]=Y[u]+(Y[w]-Y[u])*(j-u)/(w-u);}      
      if(getenv("LINE")&&i==atoi(getenv("LINE"))&&k==atoi(getenv("KK"))){ for(int t=0;t<n;t++){ int j=H[t]; D s1=t>0?(Y[j]-Y[H[t-1]])/((j-H[t-1])*h):0, s2=t+1<n?(Y[H[t+1]]-Y[j])/((H[t+1]-j)*h):0; printf("b=%.4f Y=%.5f kink=%.2e %c q=%.4f J=%.4f b-=%.4f\n",j*h,Y[j],s1-s2,isO[j]?'O':(j<=i?'l':'c'),bestq[j]>=0?p[bestq[j]]:-1,bestJ[j],2*j*h-bestJ[j]); } }
      { R r; r.beta=-1;r.q=-1;r.J=-1;r.bm=-1;r.B=-1;r.sl=0;r.nxt=-1; for(int t=n-1;t>=0;t--){ int j=H[t]; if(isO[j]){ r.beta=j*h; r.q=p[bestq[j]]; r.J=bestJ[j]; r.bm=2*j*h-r.J; if(t+1<n){ r.B=H[t+1]*h; r.sl=(Y[H[t+1]]-Y[j])/((H[t+1]-j)*h);} break; } if(j<=i){ r.beta=-j*h; if(t+1<n){r.B=H[t+1]*h; r.sl=(Y[H[t+1]]-Y[j])/((H[t+1]-j)*h);} break;} } rec[(size_t)i*(P+1)+k]=r; }
      if(getenv("ZONES")&&k==(getenv("KZ")?atoi(getenv("KZ")):P)){ static FILE*z=fopen(getenv("ZONES"),"w"); fprintf(z,"%.5f",a); for(int t=0;t<n;t++){ int j=H[t]; if(j<=i) continue; D s1=(Y[j]-Y[H[t-1]])/((j-H[t-1])*h), s2=t+1<n?(Y[H[t+1]]-Y[j])/((H[t+1]-j)*h):s1; fprintf(z," %.4f,%.3e,%d,%.4f",j*h,s1-s2,(int)isO[j],isO[j]?bestJ[j]:-9); } fprintf(z,"\n"); fflush(z);}
      D*row=&id(k,i,0); for(int j=0;j<=M;j++) row[j]=Y[j];
      for(int j=i+1;j<=M;j++){ D l=(dg-Y[j])/(j*h-a); if(l<lm[j]) lm[j]=l; }
      // J_q: last b with X_q>=qQ (b may be negative: then value Q-(a-b)/2)
      D qQ=p[k]*Q, J; int jl=-1; for(int j=M;j>=0;j--) if(Y[j]>=qQ-1e-14){jl=j;break;}
      if(jl<0){Jq[i][k]=-1e9;continue;} J=(jl<M)?(jl+max(0.0,(Y[jl]-qQ))/max(Y[jl]-Y[jl+1],1e-300))*h:M*h;
      Jq[i][k]=J;
      if(k>0||1){ for(int j=0;j<=M;j++){ D b=j*h; if(b<=J) continue; D t=(2*b-J)/h; int m=(int)t; if(m>=M) break; D val=(t<=0)?Q-(a-t*h)/2:Y[m]+(t-m)*(Y[m+1]-Y[m]); D s=0.5*qQ+0.5*val; if(s>O[j]+1e-15){O[j]=s;bestq[j]=k;bestJ[j]=J;} } }
    }
    D diag=id(P,i,i); if(diag>1e-13) Cest=a; 
    if(f){ fprintf(f,"%d %.10g",i,a); for(int j=0;j<=M;j++) fprintf(f," %.10g",id(P,i,j)); fprintf(f,"\n"); fprintf(f,"%d O",i); for(int j=0;j<=M;j++) fprintf(f," %.10g %d %.6g",O[j],bestq[j],bestJ[j]); fprintf(f,"\n"); }
  }
  // taut string for g=X_0 with sigma: phi from the zone-b lines: slope of last affine piece; report variance formula from lattice: phi(a)^2=g+(b-a)sigma
  printf("Q=%g N=%d P=%d h=%.4g: last a with g(a,a)>0: %.6f",Q,N,P,h,Cest); int i=N; 
  // string over g for F2: nodes a_i, anchors b_j<=c_{i+1}
  { D t=0,ph=sqrt(Q),sg=.5; D cc=0; int cur=0; int steps=0; while(1){ // largest slope q with (phi-q(s-t))^2-(b-s)(sg-q^2(s-t)) >= g(s,b) for nodes s>t, b in [s, zero of line]
      D q=sg/ph; int arg=-1; for(int s=cur+1;s<=N;s++){ D ds=s*h-t; for(int j=s;j<=M;j++){ D b=j*h; D G=id(P,s,j); // need E(q)>=b
            auto ok=[&](D qq){ D y=ph-qq*ds; if(y<=0) return false; return y*y-(b-s*h)*(sg-qq*qq*ds)>=G-1e-13; };
            if(t+ph/q<b) continue; if(!ok(q)){ D lo=0,hi=q; for(int it=0;it<60;it++){ D m=(lo+hi)/2; if(ok(m)) lo=m; else hi=m;} q=lo; arg=s; } } }
      if(arg<0){ cc=t+ph/q; break;} D ds=arg*h-t; ph-=q*ds; sg-=q*q*ds; t=arg*h; cur=arg; steps++; if(ph<=0||sg<=0||cur>=N){cc=t;break;} }
    printf("  taut string c=%.7f (%d nodes)\n",cc,steps); }
  if(c>7){ FILE*g=fopen(v[7],"w"); for(int i=1;i<=N;i++) for(int k=0;k<=P;k++){ R&r=rec[(size_t)i*(P+1)+k]; fprintf(g,"%.6g %.6g %.6g %.6g %.6g %.6g %.6g %.6g %.6g\n",i*h,p[k],r.beta,r.q,r.J,r.bm,r.B,r.sl,Jq[i][k]); } fclose(g);}
  if(getenv("DUMP")){ FILE*g=fopen(getenv("DUMP"),"wb"); int k0=getenv("KD")?atoi(getenv("KD")):P; for(int i=0;i<=N;i++) fwrite(&id(k0,i,0),8,M+1,g); fclose(g);}
  if(f) fclose(f); (void)i; return 0; }
