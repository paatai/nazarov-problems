// Curated by Paata Ivanisvili
// PLANAR_LOWER.md: lower bound of a(S) on cells of (rho_0, R, r*).  All bounds are upper bounds of F_lambda for the whole cell.
// usage: lower table [rows rho0 L] [first cell] [last cell] [verbose]
// For every cell of rho_0 (consecutive rows of the table) and all cells of (R, r*) the program looks for a lambda with
//   lambda*pi - F >= L at both ends of the cell; it prints the smallest slack.
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <vector>
#include <algorithm>
using namespace std;
typedef double D; const D PI=3.14159265358979323846, MU=0.56; const int NL=24; D lam[NL];
static int m,n; static vector<D> ph,S_,C_,dh;           // nodes, sine, cosine, largest adjacent interval
static vector<D> f1,Bt; static D b1;                    // f1[i*n+j][l], Bt[i*n+j][l]
#define AT(T,i,j) (&T[((size_t)(i)*n+(j))*NL])
static D MM;
static D bfun(D v){ D t=PI*PI/4-v*v; return t>1?sqrt(t):1.0; }
static D beta(D v){ D b=bfun(v),K=(PI/2)*(1-1/b),lo=0,hi=PI/2; if(K>=PI/2-1) return MU; for(int i=0;i<70;i++){ D x=(lo+hi)/2; if(x-sin(x)<K) lo=x; else hi=x; } return max(MU,b*cos(hi)-1e-10); }
static inline D ILog(D z1,D z2){ D t=(z2-z1)/z1; if(fabs(t)<1e-9) return (1-t/2)/z1; return log1p(t)/(z2-z1); }      // int_0^1 du/((1-u)z1+u z2)
static inline D I_(D z1,D s1,D z2,D s2){ return (s1*z2-s2*z1)*ILog(z1,z2); }
static void nodes(D b,D q,D dl){ b1=b; vector<D> h; D x=b; while(x<PI/4){ h.push_back(x); x+=min(dl,q*x); } D sc=0; { // stretch the last steps so that pi/4 is a node
    h.push_back(PI/4); int k=h.size(); if(h[k-1]-h[k-2]<.5*(h[k-2]-h[k-3])) h.erase(h.begin()+k-2); } (void)sc;
  vector<D> B=h; for(int i=(int)h.size()-2;i>=0;i--) B.push_back(PI/2-h[i]); m=B.size(); for(D y:B) ph.push_back(y); ph.push_back(PI/2); for(D y:B) ph.push_back(PI/2+y); n=ph.size();
  for(int i=0;i<n;i++){ S_.push_back(sin(ph[i])); C_.push_back(cos(ph[i])); D l=i?ph[i]-ph[i-1]:0,r=i+1<n?ph[i+1]-ph[i]:0; dh.push_back(max(l,r)); } }
static void tables(){ f1.assign((size_t)n*n*NL,-1e30); Bt=f1;
  for(int i=0;i<n;i++) for(int j=i+1;j<n;j++){ D x=ph[j]-ph[i],h=(dh[i]+dh[j])/2,ec=.25*sin(min(PI/2,(x+2*h)/2))*h*h; if(j-i<=2) ec=max(ec,x*x*x/24); D ch=2*sin(x/2),I=sin(x)*ILog(S_[i],S_[j]); for(int l=0;l<NL;l++) AT(f1,i,j)[l]=lam[l]*(ch+ec)-I; }
  for(int i=n-1;i>=0;i--){ for(int l=0;l<NL;l++) AT(Bt,i,i)[l]=0; for(int k=i+1;k<n;k++){ const D*f=AT(f1,i,k); for(int j=k;j<n;j++){ D*b=AT(Bt,i,j); const D*c=AT(Bt,k,j); for(int l=0;l<NL;l++){ D v=f[l]+c[l]; if(v>b[l]) b[l]=v; } } } } }
struct Pair{ D r[2],R[2]; vector<D> toA[4],fr[4],H[4],G[4]; };       // index 2*s+t: rho0 end s, R end t
static void prepare(Pair&p){ D rm=p.r[0],rp=p.r[1],Rp=p.R[1],tm=sqrt(max(0.,rp*rp/MU/MU-1))+1e-9; vector<D> cA(n),cE(n);
  auto pole=[&](D lo,D hi,D t){ if(lo>=PI/2) return 0.; D a=Rp*cos(lo)-rm,b=t*Rp*sin(min(hi,PI/2))+Rp*(cos(lo)-cos(hi)); return max(0.,min(a,b))/(sin(lo)*sin(lo)); };
  for(int k=0;k<n;k++){ cA[k]=cE[k]=0; if(k) { cA[k]=max(cA[k],pole(ph[k-1],ph[k],tm)); cE[k]=max(cE[k],pole(PI-ph[k],PI-ph[k-1],1.)); } if(k+1<n){ cA[k]=max(cA[k],pole(ph[k],ph[k+1],tm)); cE[k]=max(cE[k],pole(PI-ph[k+1],PI-ph[k],1.)); } }
  for(int s=0;s<2;s++) for(int t=0;t<2;t++){ int q=2*s+t; D r=p.r[s],R=p.R[t]; p.G[q].assign(n*NL,0); p.H[q].assign(n*NL,0); p.toA[q].assign(n*NL,-1e30); p.fr[q].assign(n*NL,-1e30);
    for(int k=0;k<n;k++){ D z=R*S_[k],y=R*C_[k],la=hypot(z,y-r),le=hypot(z,y+r),lg=r*log(z/(2*r)),q8=dh[k]*dh[k]/8; for(int l=0;l<NL;l++){ p.G[q][k*NL+l]=lam[l]*la-lg+q8*(lam[l]*(la+(Rp-R)+Rp*dh[k])/4+cA[k]); p.H[q][k*NL+l]=lam[l]*le-lg+q8*(lam[l]*(le+(Rp-R)+Rp*dh[k])/4+cE[k]); } }
    for(int i=0;i<n;i++) for(int k=0;k<=i;k++){ const D*b=AT(Bt,k,i),*g=&p.G[q][k*NL]; D*o=&p.toA[q][i*NL]; for(int l=0;l<NL;l++){ D v=g[l]+R*b[l]; if(v>o[l]) o[l]=v; } }
    for(int i=0;i<n;i++) for(int k=i;k<n;k++){ const D*b=AT(Bt,i,k),*g=&p.H[q][k*NL]; D*o=&p.fr[q][i*NL]; for(int l=0;l<NL;l++){ D v=g[l]+R*b[l]; if(v>o[l]) o[l]=v; } } } }
static long evals=0;
// cell a of r*: a=-1: [0,b1], 0<=a<=m-2: [ph[a],ph[a+1]], a=m-1: [ph[m-1],pi/2].  returns max_l min_s ( lam pi - F - errors - L[s] )
static D cell(const Pair&p,int a,const D L[2],int*bl){
  evals++; D rm=p.r[0],rp=p.r[1],R0=p.R[0],R1=p.R[1],be=beta(R0),tm=sqrt(max(0.,rp*rp/MU/MU-1))+1e-9; D lo=a<0?0:ph[a],hi=a<0?b1:ph[a+1];
  if(R0*cos(hi)-rp>tm*R1*sin(hi)) return 1e9;                                  // V* above the highest support line
  if(1/rp>sin(hi)/be+cos(lo)/R0+1e-12) return 1e9;                             // A_0 below the chord from -W to V*
  D wl=PI/2+lo,wh=PI/2+hi,da=hi-lo; static vector<D> F(4*NL); fill(F.begin(),F.end(),-1e30);
  if(a==m-1){ for(int q=0;q<4;q++) for(int v=a;v<=a+1;v++) for(int l=0;l<NL;l++) F[q*NL+l]=max(F[q*NL+l],p.toA[q][v*NL+l]+p.fr[q][v*NL+l]); }
  else { int i0=a<0?0:a,i1=a<0?m+1:a+m+2,j0=a<0?m:a+m+1; int wi[2]={j0,j0+1};
    D gam=.75*PI+asin(min(1.,rm/(sqrt(2.)*R1))); int jg=j0; while(jg<n&&ph[jg]<max(wl,gam)-dh[jg]) jg++;
    static vector<int> aEnd,bEnd,jm; static vector<vector<int>> jA; aEnd.assign(n+1,0); bEnd.assign(n+1,0); jm.assign(n+1,n); jA.assign(n+1,vector<int>());
    for(int ii=(a<0?-1:i0);ii<=i1;ii++){ int id=ii<0?n:ii; // -1: start at A_0
      for(int j=max(j0,ii+1);j<n;j++){ D Xs,Xi; if(ii>=0){ D x=ph[j]-ph[ii],h=(dh[ii]+dh[j])/2,q0=(ph[ii]+ph[j])/2,pl=max(0.,x/2-h),pH=x/2+h,tH=max(fabs(wl-q0),fabs(wh-q0))+h,tL=max(0.,max(wl-q0,q0-wh)-h); Xs=tH>=PI/2-1e-9?1e9:R1*cos(pl)/cos(tH); Xi=pH>=PI/2?0:R0*cos(pH)/cos(tL); }
        else { D r0=ph[j]-dh[j],r1=min(PI,ph[j]+dh[j]); D sM=(r0<=PI/2&&r1>=PI/2)?1:max(sin(r0),sin(r1)),sm=min(sin(r0),sin(r1)); D n1=min(sin(max(0.,r0-wh)),sin(max(0.,r1-wh))),N1=max(sin(max(0.,r0-wl)),sin(min(PI/2,r1-wl))); D inf=(n1/(rp+4*b1)+(sin(wh)-b1)/R1)/(sM+b1),sup=(N1/rm+1/R0)/max(1e-12,sm-b1); Xs=1/inf; Xi=1/sup; }
        if(Xs>=be-1e-9) jA[id].push_back(j); if(Xi<=be+1e-9&&j<jm[id]) jm[id]=j; }
      if(ii>=0){ D r0=ph[ii]-dh[ii],r1=ph[ii]+dh[ii]; D sM=(r0<=PI/2&&r1>=PI/2)?1:max(sin(r0),sin(r1)),sm=min(sin(r0),sin(r1)); D inf=1e9,sup=0; D N=0,Nw=0; for(D w:{wl,wh}){ D x0=sin(max(0.,w-r1)),x1=sin(max(0.,min(PI/2+.1,w-r0))); inf=min(inf,(min(x0,x1)/(rp+2.5*b1)+max(0.,sin(w)-b1)/R1)/(sM+b1)); N=max(N,(w-r0>=PI/2&&w-r1<=PI/2)?1.:max(x0,x1)); Nw=max(Nw,sin(w)); } sup=(N/rm+Nw/R0)/max(1e-12,sm-b1);
        aEnd[id]=(1/inf>=be-1e-9); bEnd[id]=(1/sup<=be+1e-9); } }
    for(int q=0;q<4;q++){ D r=p.r[q/2],R=p.R[q%2]; const vector<D>&fr=p.fr[q],&H=p.H[q],&toA=p.toA[q],&G=p.G[q]; static vector<D> T; T.assign((n+1)*NL,-1e30);   // T[i]: best continuation from node i (n: from A_0)
      for(int ii=(a<0?-1:i0);ii<=i1;ii++){ int id=ii<0?n:ii; D*o=&T[id*NL]; for(int j:jA[id]){ const D*g=&fr[j*NL]; if(ii>=0){ const D*f=AT(f1,ii,j); for(int l=0;l<NL;l++){ D v=R*f[l]+g[l]; if(v>o[l]) o[l]=v; } } else { const D*f=&G[j*NL]; for(int l=0;l<NL;l++){ D v=f[l]+g[l]; if(v>o[l]) o[l]=v; } } }
        if(ii>=0&&aEnd[id]) for(int l=0;l<NL;l++) o[l]=max(o[l],H[ii*NL+l]); }
      for(int wk=0;wk<2;wk++){ int wn=wi[wk]; D pz=be*S_[wn],ps=be*C_[wn],sw=max(1e-12,min(sin(wl),sin(wh))),cw0=max(0.,-cos(wl)); static vector<D> SM,SG; SM.assign((n+1)*NL,-1e30); SG=SM; D a8=da*da/8;
        for(int j=n-1;j>=j0;j--){ D z=R*S_[j],y=R*C_[j],le=hypot(z-pz,y-ps),I=I_(pz,ps,z,y),lx=le+(R1-R)+R1*dh[j]+be*da; D er0=(dh[j]*dh[j]/8+a8)*lx/4,er1=dh[j]*dh[j]/8*be*(dh[j]+da)/max(1e-12,S_[j]-dh[j])*0+a8*R1*da/sw; for(int l=0;l<NL;l++){ D e=lam[l]*(le+er0)-I+er1; SM[j*NL+l]=max(SM[(j+1)*NL+l],e+fr[j*NL+l]); SG[j*NL+l]=max(SG[(j+1)*NL+l],e+H[j*NL+l]); } }
        D lE=hypot(pz,ps+r),IE=r*log(pz/(2*r)),cE=min(be/sw,max(0.,be-rm)/(sw*sw)); 
        for(int ii=(a<0?-1:i0);ii<=i1;ii++){ int id=ii<0?n:ii; D*o=&T[id*NL]; D z,y,le,I,e0=0,e1=0; if(ii>=0){ z=R*S_[ii]; y=R*C_[ii]; le=hypot(z-pz,y-ps); I=I_(z,y,pz,ps); D rl=max(ph[0],ph[ii]-dh[ii]),rh=min(wh,ph[ii]+dh[ii]),smn=min(sin(rl),sin(rh)); D cU=rh>PI/2?max(0.,R1*fabs(cos(rh))-be*cw0)/(smn*smn):0; cU+=be*(dh[ii]+da)/smn; D lx=le+(R1-R)+R1*dh[ii]+be*da; e0=(dh[ii]*dh[ii]/8+a8)*lx/4; e1=dh[ii]*dh[ii]/8*cU+a8*(max(0.,R1-be)/(R0*smn*sw)*be+R1*da/sw); }
          else { z=0; y=r; le=hypot(pz,ps-r); I=r*log(pz/(2*r)); e0=a8*(le+be*da)/4; e1=0; }
          D ee0=e0+a8*(lE+be*da)/4,ee1=e1+a8*cE; int j=jm[id]; bool en=ii<0?true:bEnd[id]; const D*sm=&SM[(j<n?j:n)*NL],*sg=&SG[min(jg,n)*NL];
          for(int l=0;l<NL;l++){ D v=lam[l]*(le+e0)-I+e1+sm[l]; if(en){ v=max(v,lam[l]*(le+lE+ee0)-I-IE+ee1); v=max(v,lam[l]*(le+e0)-I+e1+sg[l]); } if(v>o[l]) o[l]=v; } } }
      if(a<0){ for(int l=0;l<NL;l++) F[q*NL+l]=max(F[q*NL+l],T[n*NL+l]); for(int i=0;i<=i1;i++) for(int l=0;l<NL;l++) F[q*NL+l]=max(F[q*NL+l],toA[i*NL+l]+T[i*NL+l]); }
      else for(int v=a;v<=a+1;v++) for(int i=v;i<=i1;i++){ const D*b=AT(Bt,v,i),*t=&T[i*NL],*g=&toA[v*NL]; for(int l=0;l<NL;l++){ D x=g[l]+R*b[l]+t[l]; if(x>F[q*NL+l]) F[q*NL+l]=x; } } } }
  D best=-1e30; for(int l=0;l<NL;l++){ D w=1e30; for(int s=0;s<2;s++) w=min(w,lam[l]*(PI-14.2*b1)-max(F[(2*s)*NL+l],F[(2*s+1)*NL+l])-L[s]-1e-7); if(w>best){ best=w; *bl=l; } } return best; }
int main(int c,char**v){ D l0=.3,l1=3.2; for(int l=0;l<NL;l++) lam[l]=l0+(l1-l0)*l/(NL-1); MM=sqrt(PI*PI/4-1); D dl=c>5?atof(v[5]):PI/150; nodes(1e-4,.3,dl); tables();
  vector<D> X,Y; FILE*f=fopen(v[1],"r"); char buf[400]; D x,y; while(fgets(buf,400,f)) if(buf[0]!='#'&&sscanf(buf,"%lf %lf",&x,&y)==2){ X.push_back(x); Y.push_back(y); } fclose(f); int N=X.size(); int c0=c>2?atoi(v[2]):0,c1=c>3?atoi(v[3]):N-2; D goal=c>4?atof(v[4]):0;
  printf("# nodes %d (m=%d), lambda %d values in [%.2f,%.2f], b1=%g, goal slack %.4f\n",n,m,NL,l0,l1,b1,goal); D tot=1e9;
  for(int k=c0;k<=c1&&k+1<N;k++){ D worst=1e9,wR=0,wr=0,wl=0; D L[2]={Y[k],Y[k+1]}; long e0=evals; int bad=0; vector<pair<D,D>> st; D Ra=max(1.,X[k]),Rb=MM+1e-12; int nb=(int)ceil((Rb-Ra)/.02)+0; if(nb<1) nb=1; vector<vector<int>> todo; 
    vector<vector<int>> li; for(int i=nb-1;i>=0;i--){ st.push_back({Ra+(Rb-Ra)*i/nb,Ra+(Rb-Ra)*(i+1)/nb}); vector<int> al; for(int a=-1;a<m;a++) al.push_back(a); li.push_back(al); }
    while(!st.empty()){ pair<D,D> u=st.back(); st.pop_back(); vector<int> al=li.back(); li.pop_back(); Pair p; p.r[0]=X[k]; p.r[1]=X[k+1]; p.R[0]=u.first; p.R[1]=u.second; prepare(p); vector<int> re; D wh=u.second-u.first;
      for(int a:al){ int bl=0; D g=cell(p,a,L,&bl); if(g<goal&&wh>2e-4){ re.push_back(a); continue; } if(g<goal) bad++; if(g<worst){ worst=g; wR=u.first; wr=a<0?0:ph[a]*180/PI; wl=lam[bl]; } }
      if(!re.empty()){ D md=(u.first+u.second)/2; st.push_back({md,u.second}); li.push_back(re); st.push_back({u.first,md}); li.push_back(re); } }
    printf("rho0 [%.5f,%.5f] L %.4f %.4f : smallest slack %.4f at R=%.4f r*=%.2f lam=%.2f  evals %ld %s\n",X[k],X[k+1],L[0],L[1],worst,wR,wr,wl,evals-e0,bad?"NOT VERIFIED":"ok"); fflush(stdout); tot=min(tot,worst); }
  printf("# smallest slack %.5f\n",tot); return 0; }
