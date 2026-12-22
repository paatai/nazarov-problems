// Curated by Paata Ivanisvili
// Second proof of the table of Proposition 5.3 on single intervals, with the reduction of blind_reconstruction_A4.md, Section 6 (polygonal arcs with vertices on the circle,
// support line y=z+c z x at Z, multiplier lam for the length), with these changes: the target is the line l+k(rho0-c) of lower_table.txt; the circle has the radius M(h) of (5.5),
// computed for ranges of h=z (functions iotaLow, Mup); the line at P0 has the slope rho0/h at most; no ellipse; finer grids. Interval arithmetic: iv.hpp of the folder code_blind_A4.
// VARIANT 1, 2, 3: coarser to finer grids (multipliers, angles, ranges of h; in 2 and 3 smaller multipliers are tried when one fails). Every variant is a proof for the intervals it accepts.
// usage: g++ -O2 -std=c++17 -frounding-math -ffp-contract=off -DVARIANT=1 -I<folder of iv.hpp> own_table.cpp ; ./a.out lower_table.txt first last
#include "iv.hpp"
#include <vector>
#include <cstdlib>
#include <cstring>
using std::vector; using std::min; using std::max;
const I RIN=rat(5778,10000), Rr=isqrt(sqr(PI)*rat(1,4)-I(1)), HPI=PI*rat(1,2); const double INF=1e18;
#if VARIANT==1
const int NL=33; static double LAM[NL];
#elif VARIANT==2
const int NL=33; static double LAM[NL];
#else
const int NL=61; static double LAM[NL];
#endif
struct P{I x,y;};
// Lam(a,b)=log(b/a)/(b-a)=int_0^1 ds/((1-s)a+s b), decreasing in a and b
static I Lpt(double a,double b){I A(a),B(b),S=A+B,w=(B-A)/S; if(std::fabs(mid(w))<0.35){I x=sqr(w),s(0);for(int k=24;k>=0;k--)s=rat(1,2*k+1)+x*s; return I(2)/S*(s+I(0,1e-20));} return ilog(B/A)/(B-A);} // remainder x^25/51/(1-x)<1e-23
static I Lm(const I&a,const I&b){return I(Lpt(a.hi,b.hi).lo,Lpt(a.lo,b.lo).hi);}
static I EA(const P&a,const P&b){return (a.x*b.y-b.x*a.y)*Lm(a.y,b.y);} static I EL(const P&a,const P&b){return isqrt(sqr(a.x-b.x)+sqr(a.y-b.y));}
static double pos(double x){return x>0?x:0;}
// upper bound of d^2/dt^2 E(V(t),Q) for V(t)=(a cos t,b sin t), t in [t0,t1], Q in a box:  V''=-V. first=true: V is the first vertex (N=x_V y_Q-x_Q y_V), else N=x_Q y_V-x_V y_Q
static double d2E(I a,I b,I t,const P&Q,bool first){I c=icos(t),s=isin(t),x=a*c,y=b*s,xp=-(a*s),yp=b*c,q=Q.y; I N=first?x*q-Q.x*y:Q.x*y-x*q, Np=first?xp*q-Q.x*yp:Q.x*yp-xp*q; double m=min(y.lo,q.lo); if(m<=0)return INF;
  double d1=(I(1)/(I(2)*sqr(I(m)))).hi,d2=(I(2)/(I(3)*I(m)*sqr(I(m)))).hi; // |Lam_1|, Lam_11
  if(q.lo>y.hi){I e=q-y;d1=min(d1,(I(1)/(y*e)).hi);d2=min(d2,(I(1)/(sqr(y)*e)).hi);} else if(y.lo>q.hi){I e=y-q,l=Lm(y,q);d1=min(d1,(l/e).hi);d2=min(d2,(I(2)*l/sqr(e)).hi);}
  double Nm=max(std::fabs(N.lo),std::fabs(N.hi)); I r=I(0)-N*Lm(y,q); double v=pos(up(r.hi)); if(N.lo>=0)v=min(0.,r.hi); I w=I(2)*I(0,max(std::fabs(Np.lo),std::fabs(Np.hi)))*I(0,max(std::fabs(yp.lo),std::fabs(yp.hi)))*I(0,d1)+I(0,Nm)*(I(0,d2)*sqr(yp)+I(0,d1)*y); double r1=up(v+w.hi);
  if(first){ // second bound: E=x_V log(q/y)+(x_V-x_Q)psi(log(q/y)), psi(u)=u/(e^u-1), psi'<=0, psi''+psi'<=0, |psi'|,|psi''+psi'|<=1:  E''<=x_V(2+1/sin^2 t-log(q/y))+(x_Q-x_V)_+(cot^2 t+1)
    I s2=sqr(s),e=x*(I(2)+I(1)/s2-ilog(q/y))+I(0,pos(Q.x.hi-x.lo))*(sqr(c)/s2+I(1)); r1=min(r1,e.hi);} return r1;}
struct Node{double t0,t1; I a,b; P v0,v1; bool ell;};       // cell of the boundary of Omega
static P pt(I a,I b,double t){return P{a*icos(I(t)),b*isin(I(t))};}
static vector<double> TX,TY; static double tip(double x){size_t i=0;while(i+2<TX.size()&&x>TX[i+1])i++;double t=(x-TX[i])/(TX[i+1]-TX[i]);t=min(1.,max(0.,t));return TY[i]+t*(TY[i+1]-TY[i]);}
static double iotaLow(double d){ I h2=sqr(HPI)-sqr(I(d)); if(h2.lo<1)h2=I(1,max(1.,h2.hi)); I h=isqrt(h2),q=HPI/h; double a=0,b=1.5707963; for(int i=0;i<60;i++){double m=.5*(a+b);((I(m)+icos(I(m))).hi<=q.lo?a:b)=m;} double m=(h*isin(I(a))).lo; if(m<=0)return 0; return (I(1)/isqrt(I(1)/sqr(I(d))+I(1)/sqr(I(m)))).lo; } // alpha>=a, m(d)>=h sin a
static double Mup(double z){ double hi=up(Rr.hi),lo=.6; if(iotaLow(Rr.lo)<=z)return hi; hi=Rr.lo; for(int i=0;i<50;i++){double m=.5*(lo+hi);(iotaLow(m)>=z?hi:lo)=m;} return hi; }
#if VARIANT==1
int main(int argc,char**argv){ for(int l=0;l<NL;l++)LAM[l]=1.2+0.025*l; // usage: planar_lower targets.txt loss [from to]
#elif VARIANT==2
int main(int argc,char**argv){ for(int l=0;l<NL;l++)LAM[l]=1.2+0.025*l; // usage: planar_lower targets.txt loss [from to]
#else
int main(int argc,char**argv){ for(int l=0;l<NL;l++)LAM[l]=l<=20?1.0+.03*l:1.6+.01*(l-20); // usage: planar_lower targets.txt loss [from to]
#endif
 vector<vector<double>> TB; {FILE*f=fopen(argv[1],"r");char L[512];double a,b,c,l,k;while(fgets(L,512,f))if(L[0]!='#'&&sscanf(L,"%lf %lf %lf %lf %lf",&a,&b,&c,&l,&k)==5)TB.push_back({a,b,c,l,k});fclose(f);} int i0=atoi(argv[2]),i1=atoi(argv[3]); int nbad=0;
 for(int ic=i0;ic<=i1;ic++){ double ra=TB[ic][0],rb=min(TB[ic][1],up(Rr.hi)); bool allok=true; long tb=0; double tw=INF;
  I s2=sqr(HPI)-sqr(I(ra)); double sE=isqrt(s2).hi, s=min(Rr.hi,sE); double r2=RIN.lo;
  if(ra>=1.0){ // r2: per(strip|y|<=r in disc of radius s)>=2pi  =>  r>=r2; function increasing in r
    double a=RIN.lo,b=min(1.0,s); for(int i=0;i<60;i++){double m=.5*(a+b); I f=isqrt(sqr(I(s))-sqr(I(m)))+I(s)*iasin(I(m)/I(s))-HPI; (f.hi<0?a:b)=m;} r2=max(r2,a);}
#if VARIANT==1
  const double cuts[]={0,.59,.60,.61,.62,.63,.64,.65,.66,.67,.68,.69,.70,.71,.72,.73,.74,.75,.76,.7711,9}; for(int kc=0;kc<20;kc++){ double zl=max(r2,cuts[kc]),zu=min(s,cuts[kc+1]); if(zl>=zu)continue; const I RD(Mup(zu)); if(RD.lo<max(rb,zu)){printf("radius\n");return 1;}
#elif VARIANT==2
  for(int kc=-1;kc<66;kc++){ double c0=kc<0?0:.577+.003*kc,c1=kc<65?.577+.003*(kc+1):9; double zl=max(r2,c0),zu=min(s,c1); if(zl>=zu)continue; const I RD(Mup(zu)); if(RD.lo<max(rb,zu)){printf("radius\n");return 1;}
#else
  for(int kc=-1;kc<50;kc++){ double c0=kc<0?0:.577+.004*kc,c1=kc<49?.577+.004*(kc+1):9; double zl=max(r2,c0),zu=min(s,c1); if(zl>=zu)continue; const I RD(Mup(zu)); if(RD.lo<max(rb,zu)){printf("radius\n");return 1;}
#endif
  double qm=min(isqrt(sqr(I(rb)/RIN)-I(1)).hi,(I(rb)/I(zl)).hi); qm=min(qm,(I(rb)/I(r2)).hi); I QM(qm);
  // boundary of Omega: circle, and the ellipse |x-P0|+|x+P0|<=pi for rho0=ra (larger than for all rho0 in the cell)
  vector<Node> G; bool ell=false; double re=HPI.hi,te=HPI.hi; if(ell){double Rm=mid(RD),A2=mid(sqr(HPI)),b2=mid(s2),x2=(1-Rm*Rm/b2)/(1/A2-1/b2),x=std::sqrt(x2),y=std::sqrt(Rm*Rm-x2); re=std::atan2(y,x)+1e-9; te=std::atan2(y/std::sqrt(b2),x/std::sqrt(A2))-1e-9;}
  double tmin=.003,ex=0; {I c=icos(I(tmin)),q=isin(I(tmin)); if((RD*c-QM*RD*q).lo<=rb){tmin=2e-4; c=icos(I(tmin));q=isin(I(tmin)); if((RD*c-QM*RD*q).lo<=rb)ex=(I(2)*(RD-I(ra)+RD*I(tmin))+RD*I(tmin)).hi;}} // circle points with angle<tmin (only near rho0=R): at most two vertices there; dropping them lowers A and changes L by at most ex
  if(ell){I cr=icos(I(re)),sr=isin(I(re)),ct=icos(I(te)),st=isin(I(te)); if((sqr(RD)*(sqr(cr)/sqr(HPI)+sqr(sr)/s2)).lo<1||(sqr(HPI*ct)+s2*sqr(st)).lo<sqr(RD).hi){printf("corner of Omega\n");return 1;}} // the two parts overlap
#if VARIANT==1
  {vector<double> T; double t=tmin; while(t<.25){T.push_back(t);t*=1.09;} double st=.0125; int k=std::ceil((re-t)/st); for(int i=0;i<=k;i++)T.push_back(t+(re-t)*i/k); for(size_t i=0;i+1<T.size();i++)G.push_back({T[i],T[i+1],RD,RD,pt(RD,RD,T[i]),pt(RD,RD,T[i+1]),false});
#elif VARIANT==2
  {vector<double> T; double t=tmin; while(t<.25){T.push_back(t);t*=1.09;} double st=.012; int k=std::ceil((re-t)/st); for(int i=0;i<=k;i++)T.push_back(t+(re-t)*i/k); for(size_t i=0;i+1<T.size();i++)G.push_back({T[i],T[i+1],RD,RD,pt(RD,RD,T[i]),pt(RD,RD,T[i+1]),false});
#else
  {vector<double> T; double t=tmin; while(t<.25){T.push_back(t);t*=1.09;} double st=(zl>.655&&zl<.725)?.006:.0145; int k=std::ceil((re-t)/st); for(int i=0;i<=k;i++)T.push_back(t+(re-t)*i/k); for(size_t i=0;i+1<T.size();i++)G.push_back({T[i],T[i+1],RD,RD,pt(RD,RD,T[i]),pt(RD,RD,T[i+1]),false});
#endif
   if(ell){I b(isqrt(s2)); int k2=std::ceil((HPI.hi-te)/st); for(int i=0;i<k2;i++){double a0=te+(HPI.hi-te)*i/k2,a1=te+(HPI.hi-te)*(i+1)/k2;G.push_back({a0,a1,HPI,b,pt(HPI,b,a0),pt(HPI,b,a1),true});}}}
  int n=G.size(); double lamE=INF; if(ell){I b=isqrt(s2),D=(HPI-I(te))*rat(1,2),S2=sqr(HPI*isin(I(te)))+sqr(b*icos(I(te))),q=HPI*b*D/(I(2)*S2); I tn=isin(q)/icos(q); lamE=(isin(D)*isqrt(S2)/(tn*b)).lo;}
  // nodes admissible at P0: x-qm*y<=rho0 somewhere in the cell
  vector<char> okP(n); for(int j=0;j<n;j++)okP[j]=(G[j].v1.x-QM*G[j].v1.y).lo<=rb;
  // prefix values: PV[k][j][side][corner rho][l] = min over chains with k vertices ending in cell j at endpoint 'side'
  auto w8=[&](int j){return (sqr(I(G[j].t1)-I(G[j].t0))*rat(1,8)).hi;}; const double amax=ell?HPI.hi:RD.hi;
  vector<double> best(n*2*2*NL,INF),cur=best,nxt=best; auto id=[&](int j,int sd,int c,int l){return ((j*2+sd)*2+c)*NL+l;}; double RC[2]={ra,rb};
  vector<double> F2(n); for(int j=0;j<n;j++){F2[j]=-(I(ra)/sqr(isin(I(G[j].t0,G[j].t1)))).lo;}
  for(int j=0;j<n;j++)if(okP[j])for(int sd=0;sd<2;sd++)for(int c=0;c<2;c++){const P&v=sd?G[j].v1:G[j].v0; I A=I(RC[c])*ilog(v.y/(I(2)*I(RC[c]))),L=EL(P{I(RC[c]),I(0)},v); for(int l=0;l<NL;l++)cur[id(j,sd,c,l)]=(A-I(LAM[l])*L).lo;}
  // single vertex: correction with h'' is added below; store separately
  vector<double> P1=cur; int kmax=ell?4:2; vector<double> E1(n*n,0.),E2(n*n,0.);
  for(int i=0;i<n;i++)if(okP[i])for(int j=i;j<n;j++){I ti(G[i].t0,G[i].t1),tj(G[j].t0,G[j].t1); P qi{G[i].a*icos(ti),G[i].b*isin(ti)},qj{G[j].a*icos(tj),G[j].b*isin(tj)}; E1[i*n+j]=d2E(G[i].a,G[i].b,ti,qj,true); E2[i*n+j]=d2E(G[j].a,G[j].b,tj,qi,false);}
  for(int k=2;k<=kmax;k++){ std::fill(nxt.begin(),nxt.end(),INF);
   for(int j=0;j<n;j++)if(okP[j])for(int i=0;i<=j;i++)if(okP[i]){ double c1=w8(i)*pos((k==2?F2[i]:0)+E1[i*n+j]),c2=w8(j)*pos(E2[i*n+j]); double cl=2*w8(i)*amax+w8(j)*amax;   // second derivative of -|V-Q| is <= |V''|<=amax
     for(int sj=0;sj<2;sj++)for(int si=0;si<2;si++){const P&u=si?G[i].v1:G[i].v0,&v=sj?G[j].v1:G[j].v0; I A=EA(u,v),L=EL(u,v); if(i==j&&si>sj)L=-L; for(int c=0;c<2;c++)for(int l=0;l<NL;l++){double p=cur[id(i,si,c,l)]; if(p>1e17)continue; double x=(I(p)+A-I(LAM[l])*(L+I(cl))-I(c1)-I(c2)).lo; double&q=nxt[id(j,sj,c,l)]; if(x<q)q=x;}}}
   cur=nxt; for(size_t q=0;q<best.size();q++)best[q]=min(best[q],nxt[q]); }
  // verification of the target T by adaptive subdivision in (z,c); a margin of 1e-9 covers the few double operations outside interval arithmetic (relative error<1e-15)
  I tv0=I(TB[ic][3])+I(TB[ic][4])*(I(ra)-I(TB[ic][2])),tv1=I(TB[ic][3])+I(TB[ic][4])*(I(rb)-I(TB[ic][2])); double T[2]={tv0.hi,tv1.hi}; long boxes=0; bool ok=true; double worst=INF,lastv=0; vector<std::pair<double,double>> ZS; int nz0=max(1,(int)std::ceil((zu-zl)/.03)); for(int iz=nz0-1;iz>=0;iz--)ZS.push_back({zl+(zu-zl)*iz/nz0,iz==nz0-1?zu:zl+(zu-zl)*(iz+1)/nz0}); double zw=(s-r2)/16/160;
  while(!ZS.empty()&&ok){ double za=ZS.back().first,zb=ZS.back().second; ZS.pop_back(); double ZC[2]={za,zb};
   vector<double> W(n*4*NL,INF); auto iw=[&](int j,int c,int cz,int l){return ((j*2+c)*2+cz)*NL+l;};
   for(int j=0;j<n;j++)if(okP[j]){ P Zb{I(0),I(za,zb)}; double h2=d2E(G[j].a,G[j].b,I(G[j].t0,G[j].t1),Zb,true); double c1=w8(j)*pos(F2[j]+h2),c2=w8(j)*pos(h2),cl=2*w8(j)*amax;
     for(int cz=0;cz<2;cz++)for(int sd=0;sd<2;sd++){const P&v=sd?G[j].v1:G[j].v0; P Z{I(0),I(ZC[cz])}; I A=EA(v,Z),L=EL(v,Z); for(int c=0;c<2;c++)for(int l=0;l<NL;l++){I e=A-I(LAM[l])*(L+I(cl)); double x=min((I(P1[id(j,sd,c,l)])+e-I(c1)).lo,best[id(j,sd,c,l)]>1e17?INF:(I(best[id(j,sd,c,l)])+e-I(c2)).lo); double&q=W[iw(j,c,cz,l)]; if(x<q)q=x;}}}
   double cmax=min((I(1)/I(ra)).hi,isqrt(imax(I(0),sqr(I(1)/RIN)-sqr(I(1)/I(zb)))).hi); vector<std::pair<double,double>> CS; int nc0=6; for(int k=0;k<nc0;k++)CS.push_back({cmax*k/nc0,k==nc0-1?cmax:cmax*(k+1)/nc0}); bool split=false;
   while(!CS.empty()&&!split){ double ca=CS.back().first,cb=CS.back().second; CS.pop_back(); boxes++; I Ca(ca),Cb(cb),kb=Cb*I(zb); bool bad=false;
     double g[2][2][2][NL]; double lmax=INF;
     for(int c=0;c<2;c++)for(int cz=0;cz<2;cz++){I r(RC[c]),z(ZC[cz]); I A=r*ilog(z/(I(2)*r)),L=isqrt(sqr(r)+sqr(z)); for(int l=0;l<NL;l++)g[0][c][cz][l]=g[1][c][cz][l]=(A-I(LAM[l])*L).lo;}
     // arc 1 (ascending line): chains on the boundary of Omega below the line
     double ymax=0; for(int j=0;j<n;j++)if(okP[j]&&(G[j].v0.y-kb*G[j].v0.x).lo<=zb){ if(!G[j].ell)ymax=max(ymax,min(G[j].v1.y.hi,RD.hi)); else lmax=min(lmax,lamE); for(int c=0;c<2;c++)for(int cz=0;cz<2;cz++)for(int l=0;l<NL;l++)g[0][c][cz][l]=min(g[0][c][cz][l],W[iw(j,c,cz,l)]);}
     if(ymax>0)lmax=min(lmax,(I(2)*RD/I(ymax)).lo);
     // corner X of the support lines at P0 (slope qm) and Z (ascending), if it can lie in the disc
     for(int c0=0;c0<3;c0++)for(int z0=0;z0<3;z0++)for(int k0=0;k0<3;k0++){I r(ra+(rb-ra)*c0/3,c0==2?rb:ra+(rb-ra)*(c0+1)/3),z(za+(zb-za)*z0/3,z0==2?zb:za+(zb-za)*(z0+1)/3),cc(ca+(cb-ca)*k0/3,k0==2?cb:ca+(cb-ca)*(k0+1)/3); I kk=cc*z,dd=I(1)-kk*QM; if(dd.hi<=0)continue; I num=z+kk*r; double ylo=(I(num.lo)/I(dd.hi)).lo, xlo=(I(r.lo)+QM*I(ylo)).lo; if((sqr(I(xlo))+sqr(I(ylo))).lo>sqr(RD).hi)continue; if(dd.lo<=0){bad=true;continue;}
        I y=num/dd,x=r+QM*y; P X{x,y},Zz{I(0),z}; I A=r*ilog(y/(I(2)*r))+EA(X,Zz),L=EL(P{r,I(0)},X)+EL(X,Zz); for(int c=0;c<2;c++)for(int cz=0;cz<2;cz++)for(int l=0;l<NL;l++)g[0][c][cz][l]=min(g[0][c][cz][l],(A-I(LAM[l])*L).lo);}
     // arc 2 (descending line y=z(1-c x)); y+c z x is concave along the boundary, so its minimum over a cell is at an end point
     vector<char> al(n,0); bool any=false; for(int j=0;j<n;j++)if(okP[j]){I h=G[j].v0.y+Ca*I(za)*G[j].v0.x,h1=G[j].v1.y+Ca*I(za)*G[j].v1.x; if(min(h.lo,h1.lo)<=zb){al[j]=1;any=true; for(int c=0;c<2;c++)for(int cz=0;cz<2;cz++)for(int l=0;l<NL;l++)g[1][c][cz][l]=min(g[1][c][cz][l],W[iw(j,c,cz,l)]);}}
     double send=((I(rb)+QM*I(zb))/(I(1)+QM*Ca*I(za))).hi; if(ca>0)send=min(send,(I(1)/Ca).hi); send=min(send,RD.hi); {I zz=sqr(I(za)),p=zz*Cb,q=I(1)+p*Cb; double root=((p+isqrt(sqr(p)+q*imax(I(0),sqr(RD)-zz)))/q).hi; if((I(root)*Cb).hi<=1)send=min(send,root);} /* |Vb|<=R implies s^2+za^2(1-cb s)^2<=R^2 as long as cb s<=1 */ if(!(send>1e-6))send=1e-6; int ns=std::ceil(send/.04);
     for(int is=0;is<ns;is++){double sa=send*is/ns,sb=is==ns-1?send:send*(is+1)/ns; I one=I(1)-Ca*I(sa); double G0=0,G1=0; if(one.lo>1e-9){I H=ca>1e-9?-(ilog(one))/Ca:I(sa); double f=pos((I(1)-I(rb)*Cb).lo); G0=max(0.,(I(f)*H).lo); G1=(I(G0)+I(f)*(I(sb)-I(sa))/one).lo;}
       for(int c=0;c<2;c++)for(int cz=0;cz<2;cz++){I r(RC[c]),z(ZC[cz]),A=r*ilog(z/(I(2)*r)); double Lv[2]; for(int e=0;e<2;e++){I ss(e?sb:sa); I yy=imax(I(0),I(1)-Ca*ss)*z; Lv[e]=(isqrt(sqr(ss-r)+sqr(yy))+ss*isqrt(I(1)+sqr(z*Cb))).hi;} for(int l=0;l<NL;l++){double x=min((A+I(G0)-I(LAM[l])*I(Lv[0])).lo,(A+I(G1)-I(LAM[l])*I(Lv[1])).lo); if(x<g[1][c][cz][l])g[1][c][cz][l]=x;}}}
     auto val=[&](int l){double m=INF; for(int c=0;c<2;c++)for(int cz=0;cz<2;cz++)m=min(m,(I(LAM[l])*(PI-I(2*ex))+I(g[0][c][cz][l])+I(g[1][c][cz][l])-I(T[c])).lo); return m;};
     int lb=-1; double v=-INF; for(int l=0;l<NL&&LAM[l]<=lmax;l++){double m=val(l); if(m>v){v=m;lb=l;}}
     // family (3): chain on the boundary of Omega ending at U in cell j, then Vb=(s,z(1-c s)) on the line, 0<=s<=x_U; only for the chosen multiplier.
     // Three lower bounds of g, each a smooth function of the parameter of U, so each is estimated by its values at the two ends of the cell (minus the second-order term) before the maximum is taken:
     //  b0: A>=A(U->Z), L(s;c)<=L(s;ca);   b1: A(s;c)>=A(s;cb), L(s;c)<=L(s;ca);   bc: A>=A(U->Z), length of the arc from U to Z <= x_U+z-y_U (monotone arc).
     // A(.;cb) is convex in s if D=z(1-cb x_U)-y_U>=0 (then it lies above the extension of the previous chord) and concave if D<=0. -lam*L is concave in s.
#if VARIANT==1
     if(!bad&&v>=1e-9&&any){ int l=lb; for(int j=0;j<n;j++)if(al[j]){ double xm=min(send,G[j].v0.x.hi),yu=G[j].v0.y.lo,cl=2*w8(j)*amax; int ns3=max(1,(int)std::ceil(xm/.06));
#elif VARIANT==2
     if(!bad&&v>=1e-9&&any)for(int at=0;at<6;at++){ int l=lb-at*at; if(at&&(l<0||val(l)<1e-9))continue; for(int j=0;j<n;j++)if(al[j]){ double xm=min(send,G[j].v0.x.hi),yu=G[j].v0.y.lo,cl=2*w8(j)*amax; int ns3=max(1,(int)std::ceil(xm/.06));
#else
     if(!bad&&v>=1e-9&&any)for(int at=0;at<6;at++){ int l=lb-at*at; if(at&&(l<0||val(l)<1e-9))continue; for(int j=0;j<n;j++)if(al[j]){ double xm=min(send,G[j].v0.x.hi),yu=G[j].v0.y.lo,cl=2*w8(j)*amax; int ns3=max(1,(int)std::ceil(xm/.06));
#endif
        // second derivative of E(U,Q): Q=Z or Vb(s;c) with y>=y_U>=yu (bounds b0, bc), and Q=Vb(s;cb) with y>=za(1-cb s) on the s-interval 'is' (bound b1)
        auto D2=[&](double yl){return d2E(G[j].a,G[j].b,I(G[j].t0,G[j].t1),P{I(0,xm),I(yl,zb)},true);}; double h3=D2(yu); vector<double> H(ns3); for(int is=0;is<ns3;is++){double yl=(I(za)*(I(1)-Cb*I(is==ns3-1?xm:xm*(is+1)/ns3))).lo; H[is]=yl>=yu?h3:yl>1e-6?D2(yl):INF;}
        auto pr=[&](double h,int sd,int c){return h>1e17?-INF:min((I(P1[id(j,sd,c,l)])-I(w8(j)*pos(F2[j]+h))).lo,(I(best[id(j,sd,c,l)])-I(w8(j)*pos(h))).lo);};
        double pre[2][2]; for(int sd=0;sd<2;sd++)for(int c=0;c<2;c++)pre[sd][c]=pr(h3,sd,c);
        for(int cz=0;cz<2;cz++){I z(ZC[cz]); P Z{I(0),z}; vector<double> b0[2],b1[2]; double bc[2]; 
          for(int sd=0;sd<2;sd++){const P&u=sd?G[j].v1:G[j].v0; I E0=EA(u,Z),Dd=z*(I(1)-Cb*u.x)-u.y; I fp=E0,fi=E0,Li=EL(u,Z); bc[sd]=(E0-I(LAM[l])*(u.x+z-u.y+I(2*cl))).lo;
            for(int is=0;is<ns3;is++){ I sn(is==ns3-1?xm:xm*(is+1)/ns3); P Vn{sn,imax(I(0),I(1)-Ca*sn)*z}; I Ln=EL(u,Vn)+sn*isqrt(I(1)+sqr(z*Cb)); b0[sd].push_back(min((E0-I(LAM[l])*(Li+I(2*cl))).lo,(E0-I(LAM[l])*(Ln+I(2*cl))).lo));
              I yn=(I(1)-Cb*sn)*z,line=is==0?E0:I(2)*fi-fp,fn=line; bool act=yn.lo>1e-6; if(act){P Vb{sn,yn}; fn=EA(u,Vb)+(cb>1e-9?-(ilog(I(1)-Cb*sn))/Cb:sn);} double x=-INF; if(Dd.lo>=0)x=min((fi-I(LAM[l])*(Li+I(2*cl))).lo,(line-I(LAM[l])*(Ln+I(2*cl))).lo); else if(Dd.hi<=0&&act)x=min((fi-I(LAM[l])*(Li+I(2*cl))).lo,(fn-I(LAM[l])*(Ln+I(2*cl))).lo); if(!act&&Dd.lo<0)fn=I(-INF); b1[sd].push_back(x); fp=fi; fi=fn; Li=Ln; }}
#if VARIANT==1
          for(int c=0;c<2;c++){ double r=INF; for(int is=0;is<ns3;is++)r=min(r,max(min((I(pre[0][c])+I(b0[0][is])).lo,(I(pre[1][c])+I(b0[1][is])).lo),H[is]>1e17?-INF:min((I(H[is]==h3?pre[0][c]:pr(H[is],0,c))+I(b1[0][is])).lo,(I(H[is]==h3?pre[1][c]:pr(H[is],1,c))+I(b1[1][is])).lo))); r=max(r,min((I(pre[0][c])+I(bc[0])).lo,(I(pre[1][c])+I(bc[1])).lo)); if(r<g[1][c][cz][l])g[1][c][cz][l]=r; }}} v=val(l); }
#elif VARIANT==2
          for(int c=0;c<2;c++){ double r=INF; for(int is=0;is<ns3;is++)r=min(r,max(min((I(pre[0][c])+I(b0[0][is])).lo,(I(pre[1][c])+I(b0[1][is])).lo),H[is]>1e17?-INF:min((I(H[is]==h3?pre[0][c]:pr(H[is],0,c))+I(b1[0][is])).lo,(I(H[is]==h3?pre[1][c]:pr(H[is],1,c))+I(b1[1][is])).lo))); r=max(r,min((I(pre[0][c])+I(bc[0])).lo,(I(pre[1][c])+I(bc[1])).lo)); if(r<g[1][c][cz][l])g[1][c][cz][l]=r; }}} v=val(l); if(v>=1e-9)break; }
#else
          for(int c=0;c<2;c++){ double r=INF; for(int is=0;is<ns3;is++)r=min(r,max(min((I(pre[0][c])+I(b0[0][is])).lo,(I(pre[1][c])+I(b0[1][is])).lo),H[is]>1e17?-INF:min((I(H[is]==h3?pre[0][c]:pr(H[is],0,c))+I(b1[0][is])).lo,(I(H[is]==h3?pre[1][c]:pr(H[is],1,c))+I(b1[1][is])).lo))); r=max(r,min((I(pre[0][c])+I(bc[0])).lo,(I(pre[1][c])+I(bc[1])).lo)); if(r<g[1][c][cz][l])g[1][c][cz][l]=r; }}} v=val(l); if(v>=1e-9)break; }
#endif
     if(!bad&&v>=1e-9){worst=min(worst,v);continue;} lastv=bad?-99:v;
     if(cb-ca>cmax/400){double m=.5*(ca+cb);CS.push_back({ca,m});CS.push_back({m,cb});} else split=true;
   }
   if(split){ if(zb-za>zw){double m=.5*(za+zb);ZS.push_back({za,m});ZS.push_back({m,zb});} else {ok=false;printf("FAIL at z=%.4f value %.4f ",za,lastv);} }
  }
  allok=allok&&ok; tb+=boxes; tw=min(tw,worst); }
  printf("%d %.5f %.5f %s boxes %ld slack %.5f\n",ic,ra,rb,allok?"verified":"FAILED",tb,tw); fflush(stdout); if(!allok)nbad++;
 }
 printf("done, failed %d\n",nbad); return nbad; }
