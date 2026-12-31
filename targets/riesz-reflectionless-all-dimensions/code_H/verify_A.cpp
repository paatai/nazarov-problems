// Curated by Paata Ivanisvili
// Rigorous verification (interval arithmetic) of the scalar inequality  S(y;s) > 0  and of  kap > A[sigma]  for all s in [sm-hw, sm+hw]; see constructor_H_all_d.md.
// p = (s+1)/2, q = (3-s)/2, e = (3s-4)/2, H = sum C_i (|y-a_i e_1|^2+tau_i)^(-q), X = |y-x|^2, W = |y|^2.  Points y = (y_1, r), a = r^2 >= 0.
// Normalized function: Sn = S X^q (W/(1+W))^(s/4).
// Usage: verify_A cert.txt E ns                      energy, ns subintervals of s
//        verify_A cert.txt B c m1 m2 ns i1 i2 [NQ]   boxes about the centre c (0 or 1), scales 2^m, m1 <= m <= m2, subintervals i1..i2-1 of ns
//        verify_A cert.txt I m ns                    neighbourhood of infinity |y| >= 2^m
//        verify_A cert.txt C ns                      constants at x (K1, alpha) and at 0
#include "iv.h"
static const double U52=2.220446049250313e-16;
static I dec(double x){ double a=fabs(x)*U52+1e-300; return iv(-((-x)+a),x+a); }                 // a decimal number read by strtod
struct Ring{int c;I dx,b,w;int ty;I W,T,ze;};                                                    // ty 0: weight constant; 1: W^(-3(s-sm)/4); 2: W^(-(s-sm)/2); 3: remainder of the tail at 0
static vector<Ring> R; static double SM,HW; static I TT_,kap,wT,h0,rr,wa; struct HT_{I C,a,t;}; static vector<HT_> HH; static const int KT=70; static I hK2;
static bool load(const char*fn){ FILE*f=fopen(fn,"r"); if(!f)return false; char b[512]; if(!fgets(b,512,f))return false; double v[10]; if(fscanf(f,"%lf %lf",&SM,&HW)!=2)return false; for(int i=0;i<6;i++)if(fscanf(f,"%lf",v+i)!=1)return false;
  TT_=dec(v[0]);kap=dec(v[1]);wT=dec(v[2]);h0=dec(v[3]);rr=dec(v[4]);wa=dec(v[5]); if(!(v[2]>0&&v[5]>0&&v[0]>0&&v[3]>0&&v[3]<1&&v[4]>0&&v[4]<1))return false; int n,nh; if(fscanf(f,"%d",&nh)!=1)return false;
  for(int i=0;i<nh;i++){ double c,a,t; if(fscanf(f,"%lf %lf %lf",&c,&a,&t)!=3||!(c>0)||!(t>0))return false; HH.push_back({dec(c),dec(a),dec(t)}); } if(fscanf(f,"%d",&n)!=1)return false;
  for(int i=0;i<n;i++){ int c; double d,bb,w; if(fscanf(f,"%d %lf %lf %lf",&c,&d,&bb,&w)!=4)return false; Ring r; r.c=c;r.dx=dec(d);r.b=dec(bb);r.w=dec(w); if(!(bb>0))return false; r.W=sqr(pt(c)+r.dx)+r.b; r.ze=r.dx+pt(c-1); r.T=sqr(r.ze)+r.b; if(c==1)r.ty=0; else if(hi(r.W)<1)r.ty=1; else if(lo(r.W)>1)r.ty=2; else return false; R.push_back(r);} fclose(f); return true; }
struct Par{C3 s,p,q,iq,e;I sd;}; static Par P;
static void setpar(I s){ P.s=lin(s,pt(1)); P.p=lin((s+pt(1))*pt(0.5),pt(0.5)); P.q=lin((pt(3)-s)*pt(0.5),pt(-0.5)); P.iq=cinv(P.q); P.e=lin((pt(3)*s-pt(4))*pt(0.5),pt(1.5)); P.sd=s-dec(SM); }
static C3 cpw(I x,const C3&e){ return cexp(ilog(x)*e); }                                          // x^{e(s)}
struct Wt{C3 w,wT,wf,wfT,wH,wTq;};                                                                // w, w T, w T^-p, w T^(1-p), w H(z), w T^-q
static vector<Ring> RR; static vector<Wt> WW; static C3 k0,k1,HT,Tq,Tq1;
static C3 Hat(I dummy,const Ring&r){ C3 h=cc(pt(0)); for(const HT_&t:HH){ I d=(r.c==1&&lo(t.a)<=1&&hi(t.a)>=1)?r.dx:(pt(r.c)-t.a)+r.dx; h=h+t.C*cpw(sqr(d)+r.b+t.t,-P.q); } return h; }
static void setweights(){ // all rings including the first KT rings of the tail at 0 and the remainder
  RR.clear();WW.clear(); C3 a0=pt(2)*P.q-pt(0.5)*P.s; I h=h0; vector<C3> w0; for(const Ring&r:R){RR.push_back(r); C3 w=cc(r.w); if(r.ty)w=w*cpw(r.W,(r.ty==1?pt(-0.75):pt(-0.5))*lin(P.sd,pt(1))); w0.push_back(w);}
  for(int k=0;k<=KT;k++){ Ring r; r.c=0;r.dx=pt(0);r.b=sqr(h);r.ze=pt(-1); r.ty=3; C3 w=wa*cpw(h,a0); if(k==KT){ hK2=r.b=iv(0,hi(r.b)); w=w*cinv(cc(pt(1))-cpw(rr,a0)); } r.W=r.b; r.T=pt(1)+r.b; RR.push_back(r); w0.push_back(w); h=h*rr; }
  k0=k1=cc(pt(0)); for(size_t i=0;i<RR.size();i++){ const Ring&r=RR[i]; Wt t; t.w=w0[i]; C3 f=cpw(r.T,-P.p); t.wT=r.T*t.w; t.wf=t.w*f; t.wfT=r.T*t.wf; t.wH=t.w*Hat(sqr(pt(r.c)+r.dx),r); t.wTq=t.w*cpw(r.T,-P.q); k0=k0+t.wTq; k1=k1+t.wf; WW.push_back(t); }
  Tq=cpw(TT_,-P.q); Tq1=inv(TT_)*cinv(Tq); HT=cc(pt(0)); for(const HT_&t:HH)HT=HT+t.C*cpw(sqr(pt(1)-t.a)+TT_+t.t,-P.q); }
// ---------- jets of the building blocks at the point (or box) y = c+lam(al+u), a = lam^2(be+v)
static J quad(I e,I lam,I a){ J r=jc(sqr(e)+a); if(QQ>=1){r.c[idx(1,0)]=pt(2)*lam*e; r.c[idx(0,1)]=lam*lam;} if(QQ>=2)r.c[idx(2,0)]=lam*lam; return r; }
static J quadS(I al,I be,I lam){ J r=jc(lam*lam*(sqr(al)+be)); if(QQ>=1){r.c[idx(1,0)]=pt(2)*lam*lam*al; r.c[idx(0,1)]=lam*lam;} if(QQ>=2)r.c[idx(2,0)]=lam*lam; return r; }
static J log2(const J&f){ int q=QQ,k=KK; setqk(q,0); J l=jlog(f); setqk(q,k); J r=jc(pt(0)); for(int i=0;i<NB;i++)r.c[i]=l.c[i]; return r; }
static J jp(const J&L,const C3&e){ return jexp(e*L); }
static bool NEAR0; static double EXTRA,EXTRA1; static const double LAM0=1.0/32;       // for |y| < 1/16 the rings of the tail at 0 are treated without cancellation
static J Sn(int c,I lam,I al,I be){ // normalized S (lower version: H of the tail replaced by its value at T)
  const I half=pt(0.5); I a=lam*lam*be, xi=c?lam*al:lam*al+pt(-1), y1=c?pt(1)+lam*al:lam*al; J X=c?quadS(al,be,lam):quad(xi,lam,a), W=c?quad(y1,lam,a):quadS(al,be,lam); J lX=log2(X),lW=log2(W); J W1=W; W1.c[0]=W1.c[0]+pt(1); J l1=log2(W1);
  J S1=jc(pt(0)),S2=S1,S4=S1,S5=S1,S0=S1,S3=S1,S6=S1,P0=S1; C3 mq=-(P.q+cc(pt(1))); NEAR0=(c==0&&hi(lam)<LAM0); C3 ex=cc(pt(0));
  for(size_t i=0;i<RR.size();i++){ const Ring&r=RR[i]; const Wt&t=WW[i]; I e=(c==r.c)?lam*al-r.dx:(c==0?lam*al-pt(1)-r.dx:pt(1)+lam*al-r.dx); J D=quad(e,lam,a+r.b); J E=jp(log2(D),mq);
    J Dq=D.c[0]*E; for(int k=0;k<=KK;k++)for(int d=1;d<=QQ;d++)for(int j=0;j<=d;j++){ int ii=d-j; I&x=Dq.c[k*NB+idx(ii,j)]; if(ii>=1)mac(x,D.c[idx(1,0)],E.c[k*NB+idx(ii-1,j)]); if(j>=1)mac(x,D.c[idx(0,1)],E.c[k*NB+idx(ii,j-1)]); if(ii>=2)mac(x,D.c[idx(2,0)],E.c[k*NB+idx(ii-2,j)]); }
    if(NEAR0&&r.ty==3){ // f_y-f_z = -p (X-T) int_0^1 (T+v(X-T))^(-p-1)dv ; the integral is M^(-p-1)+(Dl^2/24)(p+1)(p+2)zz^(-p-3), Dl = X-T, M = (X+T)/2, zz between X and T.
      // The first part is taken into the jet, the second one (and its s-derivative) is estimated: ex
      J Dl=W; Dl.c[0]=Dl.c[0]-pt(2)*y1-r.b; if(QQ>=1)Dl.c[idx(1,0)]=Dl.c[idx(1,0)]-pt(2)*lam; J M=half*addC(X,cc(r.T)); J t1=(Dl*Dl)*(jp(log2(M),-(P.p+cc(pt(1))))*E); axpy(P0,pt(-0.5)*(P.p*t.w),t1);
      I h={mx(X.c[0].n,r.T.n),mx(X.c[0].h,r.T.h)}, d2=sqr(Dl.c[0]); C3 p1=P.p+cc(pt(1)),p2=P.p+cc(pt(2)),p3=P.p+cc(pt(3)),E0=cpw(D.c[0],mq); C3 z=(pt(0.5)*d2*(d2*inv(pt(24))))*(P.p*(p1*(p2*(cpw(h,-p3)*(t.w*E0))))); for(int k=0;k<3;k++)ex.c[k]=ex.c[k]+pt(mag(z.c[k])); }
    else { axpy(S1,t.w,E);axpy(S2,t.wT,E);axpy(S4,t.wf,E);axpy(S5,t.wfT,E); }
    axpy(S0,t.w,Dq);axpy(S3,t.wf,Dq);axpy(S6,t.wH,Dq); }
  C3 i2q=half*P.iq, pq=P.p*i2q, g2=pq; g2=(cc(pt(1))-P.q)*i2q; C3 wq=wT*P.iq; J XT=X; XT.c[0]=XT.c[0]+TT_; J lXT=log2(XT), XTq=jp(lXT,-P.q);
  J B=half*(X*S1-S2)+pq*S0; B=addC(B,-(pt(2)*(g2*k0))); { J t=addC(pt(-1)*XTq,Tq); B=B-(TT_*wq)*t; } { J t=jp(lW,half*P.e); t.c[0]=t.c[0]-pt(1); B=B-(P.s-cc(pt(1)))*t; }
  J H=jc(pt(0)); for(const HT_&t:HH){ J Xh=quad(c?(pt(1)-t.a)+lam*al:lam*al-t.a,lam,a+t.t); axpy(H,cc(t.C),jp(log2(Xh),-P.q)); } C3 om=cc(pt(1))-P.q; J X1q=jp(lX,om), Jt=(lo(X.c[0])>100*hi(TT_))?TT_*jp(log2(addC(X,cc(iv(0,hi(TT_))))),-P.q):cinv(om)*(jp(lXT,om)-X1q); J Q=P0+half*(S5-X*S4)+pq*S3+i2q*(H*S0+S6)-(wq*Tq1)*XTq+(wT*i2q)*(addC(H,HT)*Jt);
  for(const HT_&t:HH){ // H*: |x-a y|^2+t W = (1-a y1)^2+a^2 r^2+t W
    I f=(hi(t.a)>=1&&lo(t.a)<=1)?-xi:pt(1)-t.a*y1, a2=sqr(t.a); J U=t.t*W; U.c[0]=U.c[0]+sqr(f)+a2*a; if(QQ>=1){U.c[idx(1,0)]=U.c[idx(1,0)]-pt(2)*t.a*lam*f; U.c[idx(0,1)]=U.c[idx(0,1)]+a2*lam*lam;} if(QQ>=2)U.c[idx(2,0)]=U.c[idx(2,0)]+a2*lam*lam;
    Q=Q-t.C*jexp((-P.q)*log2(U)-(pt(0.25)*P.s)*lW); }
  C3 K1=wq*Tq1-pt(2)*(g2*k1)-kap*i2q; J Z=jp(lX,P.q-P.p)*B+jp(lX,P.q)*Q; Z=addC(Z,K1); J Nw=jp(lW-l1,pt(0.25)*P.s); EXTRA=EXTRA1=0; if(NEAR0){ C3 nn=cpw(X.c[0],P.q)*cpw(W.c[0]*inv(W1.c[0]),pt(0.25)*P.s); I e0=ex.c[0]*pt(mag(nn.c[0])),e1=ex.c[0]*pt(mag(nn.c[1]))+ex.c[1]*pt(mag(nn.c[0])); EXTRA=hi(e0); EXTRA1=hi(e1); } return Nw*Z; }
// ---------- enclosure of S (normalized) and of its first two s-derivatives on a cell x (interval of s), written so that no large terms cancel; used for the remainder in s
static C3 one(){return cc(pt(1));}
static C3 omp(I v,const C3&q){ // 1-(1+v)^(-q) for v > -1 : = q v (1+th v)^(-q-1), 0 < th < 1 (mean value theorem in v; the same for the s-derivatives, because the function is q int_0^v (1+w)^(-q-1) dw)
  I w=pt(1)+v, z={mx(w.n,-1.0),mx(w.h,1.0)}; return v*(q*cpw(z,-(q+one()))); }
static I hul(I a,I b){return {mx(a.n,b.n),mx(a.h,b.h)};}
static C3 Sbox(int c,I lam,I al,I be){ const I half=pt(0.5); I a=lam*lam*be,xi=c?lam*al:lam*al+pt(-1),y1=c?pt(1)+lam*al:lam*al,X,W,WY; if(c){X=lam*lam*(sqr(al)+be);W=sqr(y1)+a;WY=pt(0);} else {W=lam*lam*(sqr(al)+be);X=sqr(xi)+a;WY=W-pt(2)*y1;}
  C3 i2q=half*P.iq,pq=P.p*i2q,g2=(one()-P.q)*i2q,g22=pt(2)*g2,fy=cpw(X,-P.p),Xq=cpw(X,-P.q),q1=-(P.q+one()); I iX=inv(X); C3 Hy=cc(pt(0)); for(const HT_&t:HH)Hy=Hy+t.C*cpw(sqr(c?(pt(1)-t.a)+lam*al:lam*al-t.a)+a+t.t,-P.q);
  C3 S=cc(pt(0));
  for(size_t i=0;i<RR.size();i++){ const Ring&r=RR[i]; const Wt&t=WW[i]; I e=(c==r.c)?lam*al-r.dx:(c==0?lam*al-pt(1)-r.dx:pt(1)+lam*al-r.dx); I D=sqr(e)+a+r.b,iD=inv(D); C3 Dq=cpw(D,-P.q),fz=cpw(r.T,-P.p),Tqk=cpw(r.T,-P.q),K; I iT=inv(r.T); I h=hul(X,r.T);
    I Dl=(c==0&&r.c==0)?WY-(r.W-pt(2)*r.dx):X-r.T; bool near=hi(h)<1.5*lo(h)&&hi(D)<0.75*lo(h);
    if(near){ K=(pt(-0.5)*sqr(Dl)*iD)*((P.p*cpw(h,-(P.p+one())))*Dq)+pq*((fy+fz)*Dq)-g22*(fy*Tqk+fz*Xq); }
    else { I ex=c==1&&r.c==1?X-pt(2)*xi*r.dx:X-pt(2)*xi*r.ze, u=ex*iT, ex2=r.T-pt(2)*xi*r.ze, u2=ex2*iX; C3 b,b2; // D = T(1+u) = X(1+u2)
      if(mag(u)<0.5) b=Tqk*((half*(X+ex)*iD)*cpw(pt(1)+u,-P.q)-g22*omp(u,P.q)); else b=(half*(X-r.T)*iD)*Dq+pq*Dq-g22*Tqk;
      if(mag(u2)<0.5) b2=Xq*((half*(r.T+ex2)*iD)*cpw(pt(1)+u2,-P.q)-g22*omp(u2,P.q)); else b2=(half*(r.T-X)*iD)*Dq+pq*Dq-g22*Xq; K=fy*b+fz*b2; }
    K=K+i2q*((Hy+Hat(pt(0),r))*Dq); S=S+t.w*K; }
  C3 wq=wT*P.iq; I iTT=inv(TT_); C3 XTq=cpw(X+TT_,-P.q),d1,d2,Jt; if(lo(X)>=lo(TT_)){ d1=Xq*omp(TT_*iX,P.q); d2=Tq-XTq; Jt=TT_*cpw(X+iv(0,hi(TT_)),-P.q); } else { d1=Xq-XTq; d2=Tq*omp(X*iTT,P.q); C3 om=one()-P.q; Jt=cinv(om)*(cpw(X+TT_,om)-cpw(X,om)); }
  S=S+wq*(Tq1*d1-TT_*(fy*d2))+(wT*i2q)*((Hy+HT)*Jt);
  C3 lw=(half*ilog(W))*P.e, ew=cexp(lw); ew.c[0]=ew.c[0]-pt(1); S=S-(P.s-one())*(ew*fy); C3 Hs=cc(pt(0)); for(const HT_&t:HH){ I f=(hi(t.a)>=1&&lo(t.a)<=1)?-xi:pt(1)-t.a*y1; Hs=Hs+t.C*cpw(sqr(f)+sqr(t.a)*a+t.t*W,-P.q); } S=S-Hs*cpw(W,pt(-0.25)*P.s)-kap*(i2q*Xq);
  return S*cpw(X,P.q)*cpw(W*inv(W+pt(1)),pt(0.25)*P.s); }
// ---------- boxes
static int NQ=6; static double S0c,ETA; static long nev=0,nbox=0; static double minlow=1e9; static int maxdep=0;
struct Bx{int c,m;double a0,ha,b0,hb;};
struct Pol{I p0[NXY],p1[NXY];double r0,r1,c2;int q;};
static void mkpol(const Bx&B,Pol&O){ I lam=pt(ldexp(1.0,B.m)); I A=iv(B.a0-B.ha,B.a0+B.ha),Be=iv(B.b0-B.hb,B.b0+B.hb); // dyadic numbers: exact
  setpar(pt(S0c)); setqk(NQ,1); setweights(); J j1=Sn(B.c,lam,pt(B.a0),pt(B.b0)); O.q=NQ; for(int i=0;i<NB;i++){O.p0[i]=j1.c[i];O.p1[i]=j1.c[NB+i];}
  setqk(NQ+1,1); J j2=Sn(B.c,lam,A,Be); double ex_=EXTRA,ex1_=EXTRA1; double R[2]={0,0}; for(int k=0;k<2;k++)for(int j=0;j<=NQ+1;j++){ double t=mag(j2.c[k*NB+idx(NQ+1-j,j)]); for(int i=0;i<NQ+1-j;i++)t=t*B.ha; for(int i=0;i<j;i++)t=t*B.hb; R[k]=R[k]+t; } O.r0=R[0];O.r1=R[1];
  setpar(iv(-((-S0c)+ETA),S0c+ETA)); setqk(0,2); setweights(); C3 j3=Sbox(B.c,lam,A,Be); O.c2=lo(j3.c[2]); O.r0=O.r0+ex_; O.r1=O.r1+ex1_; nev+=3; }
static I pev(const I*p,int q,I u,I v){ I r=pt(0); for(int j=q;j>=0;j--){ I t=pt(0); for(int i=q-j;i>=0;i--)t=t*u+p[idx(i,j)]; r=r*v+t; } return r; }
static double lowpoly(const Pol&O,double uc,double hu,double vc,double hv,double tgt,int dep){ // lower bound of P0 +- ETA P1 on the cell, mean value form, adaptive
  I u=iv(-((-uc)+hu),uc+hu),v=iv(-((-vc)+hv),vc+hv); I c0=pev(O.p0,O.q,pt(uc),pt(vc)),c1=pev(O.p1,O.q,pt(uc),pt(vc)); int q=O.q; double best=1e9;
  I d[2][NXY]; double g[2]={0,0}; // gradient of P0 and P1 separately
  for(int w=0;w<2;w++){ const I*p=w?O.p1:O.p0; for(int dd=0;dd<q;dd++)for(int j=0;j<=dd;j++){ d[0][idx(dd-j,j)]=pt(dd-j+1)*p[idx(dd-j+1,j)]; d[1][idx(dd-j,j)]=pt(j+1)*p[idx(dd-j,j+1)]; } g[w]=mag(pev(d[0],q-1,u,v))*hu+mag(pev(d[1],q-1,u,v))*hv; }
  I val=iv(lo(c0),lo(c0))-pt(mag(c1))*pt(ETA)-pt(g[0])-pt(g[1])*pt(ETA); best=lo(val); if(best>tgt||dep>=5)return best;
  double b=1e9; for(int i=-1;i<=1;i+=2)for(int j=-1;j<=1;j+=2){ double t=lowpoly(O,uc+i*hu/2,hu/2,vc+j*hv/2,hv/2,tgt,dep+1); if(t<b)b=t; if(b<=tgt)break; } return b; }
static bool inX(const Bx&B,bool&cut){ // region about 0: is the cell inside the square |y1-1| <= 1/2, a <= 1/4 about x ?
  cut=false; if(B.c==1||B.m<-1||B.m>0)return false; double l=ldexp(1.0,B.m),y0=l*(B.a0-B.ha),y1=l*(B.a0+B.ha),a0=l*l*(B.b0-B.hb),a1=l*l*(B.b0+B.hb); if(y0>=0.5&&y1<=1.5&&a1<=0.25)return true; if(y1<=0.5||y0>=1.5||a0>=0.25)return false; cut=true; return false; }
static bool rec(const Bx&B,int dep){ bool cut; if(inX(B,cut))return true; if(dep>maxdep)maxdep=dep; if(dep>40){printf("FAIL depth c %d m %d a %.6g +- %.2g b %.6g +- %.2g s %.5f\n",B.c,B.m,B.a0,B.ha,B.b0,B.hb,S0c);return false;}
  bool splita=B.ha>=0.5*B.hb; if(!cut){ Pol O; mkpol(B,O); double off=-((-lo(iv(-(-O.r0),0)))); (void)off; // total = poly - r0 - ETA r1 + ETA^2 c2
    double e2=O.c2<0?-(ETA*ETA*(-O.c2)):0; double sub=O.r0+ETA*O.r1-e2; double b=lowpoly(O,0,B.ha,0,B.hb,sub,0); double low=-(sub-b); if(low>0){ nbox++; if(low<minlow)minlow=low; return true; }
    // direction of the subdivision: compare the influence of the two half-lengths on the remainder and the variation
    double ga=0,gb=0; for(int j=0;j<=NQ;j++)for(int i=0;i+j<=NQ;i++){ double t=mag(O.p0[idx(i,j)]); for(int k=0;k<i;k++)t*=B.ha; for(int k=0;k<j;k++)t*=B.hb; ga+=i*i*t; gb+=j*j*t; } splita=ga>=gb; }
  else splita=true; Bx L=B,H=B; if(cut){ // split at the boundary direction
    double l=ldexp(1.0,B.m),y0=l*(B.a0-B.ha),y1=l*(B.a0+B.ha); splita=(y0<0.5||y1>1.5); }
  if(splita){L.ha=H.ha=B.ha/2;L.a0=B.a0-B.ha/2;H.a0=B.a0+B.ha/2;} else {L.hb=H.hb=B.hb/2;L.b0=B.b0-B.hb/2;H.b0=B.b0+B.hb/2;} return rec(L,dep+1)&&rec(H,dep+1); }
#include "ends.h"
int main(int ac,char**av){ fesetround(FE_UPWARD); initjets(); if(ac<4||!load(av[1])){printf("usage or bad certificate\n");return 1;} char md=av[2][0]; bool ok=true;
  if(md=='B'){ int c=atoi(av[3]),m1=atoi(av[4]),m2=atoi(av[5]),ns=atoi(av[6]),i1=atoi(av[7]),i2=atoi(av[8]); if(ac>9)NQ=atoi(av[9]);
    for(int i=i1;i<i2&&ok;i++){ grid(i,ns); for(int m=m1;m<=m2&&ok;m++){ // cells: a in [1,2],[-2,-1] with b in [0,4]; a in [-1,1] with b in [1,4]
        Bx b[8]={{c,m,1.5,.5,1,1},{c,m,1.5,.5,3,1},{c,m,-1.5,.5,1,1},{c,m,-1.5,.5,3,1},{c,m,.5,.5,1.5,.5},{c,m,.5,.5,3,1},{c,m,-.5,.5,1.5,.5},{c,m,-.5,.5,3,1}}; for(int k=0;k<8&&ok;k++)ok=rec(b[k],0); } }
    printf("B centre %d scales 2^%d..2^%d subintervals %d..%d of %d: %s, %ld cells, %ld evaluations, max depth %d, smallest lower bound %.3e\n",c,m1,m2,i1,i2-1,ns,ok?"VERIFIED":"NOT VERIFIED",nbox,nev,maxdep,minlow); }
  else ok=ends(md,ac,av); return ok?0:3; }
