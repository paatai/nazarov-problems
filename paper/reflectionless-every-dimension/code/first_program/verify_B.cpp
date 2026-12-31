// Curated by Paata Ivanisvili
// Rigorous verification (interval arithmetic) for the second class of forms (two constants c, c'); see constructor_H_all_d_2.md.
// p=(s+1)/2, q=(3-s)/2, e=(3s-4)/2, Q=2-s, dl=1-s ; A(y,z) = K0(y,z)+(1/2)(k(y)+k(z))|y|^dl |z|^dl D^(-2Q), k = sum C_i(|y-a_i e_1|^2+tau_i)^(-Q)
// S = 2A sigma - g0*G0 - g1*k# - kp1 phi - kp2 psi,  G0=(s-1)(|y|^e-1)X^-p, k#=|y|^(-s/2) sum C_i(|x-a_i y|^2+tau_i|y|^2)^(-Q), phi=X^-q/(2q), psi=|y|^dl X^-Q
// Normalized: S X^q (W/(1+W))^nu, nu = s/4 if g1>0, (s-1)/2 if g1=0.
// Usage: verify_B cert B c m1 m2 ns i1 i2 [NQ] | cert X m ns | cert I m ns | cert O m ns | cert M cert2 ns
#include "iv.h"
static const double U52=2.220446049250313e-16;
static I dec(double x){ double a=fabs(x)*U52+1e-300; return iv(-((-x)+a),x+a); }
struct Ring{int c;I dx,b,w;int ty;I W,T,ze;};              // ty 0: constant weight; 1: W^(-(s-sm)/4); 2: W^(-(s-sm)/2); 3: tail at 0
struct HT_{I C,a,t;}; struct Cert{vector<Ring> R;I g0,g1,kp1,kp2,T,wT,h0,rr,wa;vector<HT_> H;double SM,HW;bool pos1,tail;}; static Cert CC;
static const int KT=70; static double SM,HW;
static bool load(const char*fn,Cert&K){ FILE*f=fopen(fn,"r"); if(!f)return false; char b[512]; if(!fgets(b,512,f))return false; double v[9]; if(fscanf(f,"%lf %lf",&K.SM,&K.HW)!=2)return false; for(int i=0;i<9;i++)if(fscanf(f,"%lf",v+i)!=1)return false;
  K.g0=dec(v[0]);K.g1=dec(v[1]);K.kp1=dec(v[2]);K.kp2=dec(v[3]);K.T=dec(v[4]);K.wT=dec(v[5]);K.h0=dec(v[6]);K.rr=dec(v[7]);K.wa=dec(v[8]); K.pos1=v[1]>0; K.tail=v[8]!=0; if(v[0]==0)K.g0=pt(0); if(v[1]==0)K.g1=pt(0); if(v[8]==0)K.wa=pt(0);
  if(!(v[4]>0&&v[4]<1e-3&&v[8]>=0&&v[6]>0&&v[6]<=.001&&v[7]>.5&&v[7]<1&&v[0]>=0&&v[1]>=0&&(v[1]>0?v[8]>0:v[8]==0)))return false; int n,nh; if(fscanf(f,"%d",&nh)!=1)return false;
  for(int i=0;i<nh;i++){ double c,a,t; if(fscanf(f,"%lf %lf %lf",&c,&a,&t)!=3||!(c>0)||!(t>0))return false; K.H.push_back({dec(c),dec(a),dec(t)}); } if(fscanf(f,"%d",&n)!=1)return false;
  for(int i=0;i<n;i++){ int c; double d,bb,w; if(fscanf(f,"%d %lf %lf %lf",&c,&d,&bb,&w)!=4)return false; Ring r; r.c=c;r.dx=dec(d);r.b=dec(bb);r.w=dec(w); if(!(bb>0)||(c!=0&&c!=1))return false; r.W=sqr(pt(c)+r.dx)+r.b; r.ze=r.dx+pt(c-1); r.T=sqr(r.ze)+r.b; if(c==1)r.ty=0; else if(hi(r.W)<1)r.ty=1; else if(lo(r.W)>1)r.ty=2; else return false; K.R.push_back(r);} fclose(f); return true; }
struct Par{C3 s,p,q,iq,e,Q,dl,nu;I sd;}; static Par P;
static C3 one(){return cc(pt(1));}
static void setpar(I s){ P.s=lin(s,pt(1)); P.p=lin((s+pt(1))*pt(0.5),pt(0.5)); P.q=lin((pt(3)-s)*pt(0.5),pt(-0.5)); P.iq=cinv(P.q); P.e=lin((pt(3)*s-pt(4))*pt(0.5),pt(1.5)); P.Q=lin(pt(2)-s,pt(-1)); P.dl=lin(pt(1)-s,pt(-1)); P.sd=s-dec(SM); }
static C3 cpw(I x,const C3&e){ return cexp(ilog(x)*e); }
struct Wt{C3 w,wT,wf,wfT,wTq,wd,wdk;};                      // w, wT, wT^-p, wT^(1-p), wT^-q, w|z|^dl, w|z|^dl k(z)
struct Set{vector<Ring> RR;vector<Wt> WW;C3 k0,k1;}; static Set S0_; static vector<Ring>&RR=S0_.RR; static vector<Wt>&WW=S0_.WW; static C3 kT,k0x,Tq,Tq1,ft; static I hK2;
static C3 kat(const Cert&K,const Ring&r){ C3 h=cc(pt(0)); for(const HT_&t:K.H){ I d=(r.c==1&&lo(t.a)<=1&&hi(t.a)>=1)?r.dx:(pt(r.c)-t.a)+r.dx; h=h+t.C*cpw(sqr(d)+r.b+t.t,-P.Q); } return h; }
static void setweights(const Cert&K,Set&S){ S.RR.clear();S.WW.clear(); C3 a2=cc(pt(2))-pt(0.5)*P.s; I h=K.h0; vector<C3> w0,wd0; C3 hd=pt(0.5)*P.dl;
  for(const Ring&r:K.R){ S.RR.push_back(r); C3 w=cc(r.w); if(r.ty)w=w*cpw(r.W,(r.ty==1?pt(-0.25):pt(-0.5))*lin(P.sd,pt(1))); w0.push_back(w); wd0.push_back(w*cpw(r.W,hd)); }
  if(K.tail)for(int k=0;k<=KT;k++){ Ring r; r.c=0;r.dx=pt(0);r.b=sqr(h);r.ze=pt(-1);r.ty=3;r.w=pt(1); C3 w=K.wa*cpw(h,a2),wd=K.wa*cpw(h,a2+P.dl); if(k==KT){ hK2=r.b=iv(0,hi(r.b)); w=w*cinv(one()-cpw(K.rr,a2)); wd=wd*cinv(one()-cpw(K.rr,a2+P.dl)); } r.W=r.b; r.T=pt(1)+r.b; S.RR.push_back(r); w0.push_back(w); wd0.push_back(wd); h=h*K.rr; }
  S.k0=S.k1=cc(pt(0)); for(size_t i=0;i<S.RR.size();i++){ const Ring&r=S.RR[i]; Wt t; t.w=w0[i]; C3 f=cpw(r.T,-P.p); t.wT=r.T*t.w; t.wf=t.w*f; t.wfT=r.T*t.wf; t.wTq=t.w*cpw(r.T,-P.q); t.wd=wd0[i]; t.wdk=t.wd*kat(K,r); S.k0=S.k0+t.wTq; S.k1=S.k1+t.wf; S.WW.push_back(t); } }
static void setall(){ setweights(CC,S0_); P.nu=CC.pos1?pt(0.25)*P.s:pt(0.5)*(P.s-one()); Tq=cpw(CC.T,-P.q); Tq1=inv(CC.T)*cinv(Tq); kT=k0x=cc(pt(0)); for(const HT_&t:CC.H){ I d=sqr(pt(1)-t.a); kT=kT+t.C*cpw(d+CC.T+t.t,-P.Q); k0x=k0x+t.C*cpw(d+t.t,-P.Q); } ft=cpw(pt(1)+CC.T,pt(0.5)*P.dl); }
static J quad(I e,I lam,I a){ J r=jc(sqr(e)+a); if(QQ>=1){r.c[idx(1,0)]=pt(2)*lam*e; r.c[idx(0,1)]=lam*lam;} if(QQ>=2)r.c[idx(2,0)]=lam*lam; return r; }
static J quadS(I al,I be,I lam){ J r=jc(lam*lam*(sqr(al)+be)); if(QQ>=1){r.c[idx(1,0)]=pt(2)*lam*lam*al; r.c[idx(0,1)]=lam*lam;} if(QQ>=2)r.c[idx(2,0)]=lam*lam; return r; }
static J log2(const J&f){ int q=QQ,k=KK; setqk(q,0); J l=jlog(f); setqk(q,k); J r=jc(pt(0)); for(int i=0;i<NB;i++)r.c[i]=l.c[i]; return r; }
static J jp(const J&L,const C3&e){ return jexp(e*L); }
static J mulD(const J&D,const J&E){ J Dq=D.c[0]*E; for(int k=0;k<=KK;k++)for(int d=1;d<=QQ;d++)for(int j=0;j<=d;j++){ int ii=d-j; I&x=Dq.c[k*NB+idx(ii,j)]; if(ii>=1)mac(x,D.c[idx(1,0)],E.c[k*NB+idx(ii-1,j)]); if(j>=1)mac(x,D.c[idx(0,1)],E.c[k*NB+idx(ii,j-1)]); if(ii>=2)mac(x,D.c[idx(2,0)],E.c[k*NB+idx(ii-2,j)]); } return Dq; }
static bool NEAR0; static double EXTRA,EXTRA1; static const double LAM0=1.0/32;
static J Sn(int c,I lam,I al,I be){ const I half=pt(0.5); I a=lam*lam*be, xi=c?lam*al:lam*al+pt(-1), y1=c?pt(1)+lam*al:lam*al; J X=c?quadS(al,be,lam):quad(xi,lam,a), W=c?quad(y1,lam,a):quadS(al,be,lam); J lX=log2(X),lW=log2(W); J W1=W; W1.c[0]=W1.c[0]+pt(1); J l1=log2(W1);
  J S1=jc(pt(0)),S2=S1,S4=S1,S5=S1,S0=S1,S3=S1,U0=S1,U1=S1,P0=S1; C3 mq=-(P.q+one()),mQ=-P.Q; NEAR0=(c==0&&hi(lam)<LAM0); C3 ex=cc(pt(0));
  for(size_t i=0;i<RR.size();i++){ const Ring&r=RR[i]; const Wt&t=WW[i]; I e=(c==r.c)?lam*al-r.dx:(c==0?lam*al-pt(1)-r.dx:pt(1)+lam*al-r.dx); J D=quad(e,lam,a+r.b),LD=log2(D); J E=jp(LD,mq),EQ=jp(LD,mQ),Dq=mulD(D,E);
    if(NEAR0&&r.ty==3){ // f_y-f_z = -p(X-T)[M^(-p-1)+(Dl^2/24)(p+1)(p+2)zz^(-p-3)], Dl = X-T, M = (X+T)/2, zz between X and T
      J Dl=W; Dl.c[0]=Dl.c[0]-pt(2)*y1-r.b; if(QQ>=1)Dl.c[idx(1,0)]=Dl.c[idx(1,0)]-pt(2)*lam; J M=half*addC(X,cc(r.T)); J t1=(Dl*Dl)*(jp(log2(M),-(P.p+one()))*E); axpy(P0,pt(-0.5)*(P.p*t.w),t1);
      I h={mx(X.c[0].n,r.T.n),mx(X.c[0].h,r.T.h)}, d2=sqr(Dl.c[0]); C3 p1=P.p+one(),p2=P.p+cc(pt(2)),p3=P.p+cc(pt(3)),E0=cpw(D.c[0],mq); C3 z=(pt(0.5)*d2*(d2*inv(pt(24))))*(P.p*(p1*(p2*(cpw(h,-p3)*(t.w*E0))))); for(int k=0;k<3;k++)ex.c[k]=ex.c[k]+pt(mag(z.c[k])); }
    else { axpy(S1,t.w,E);axpy(S2,t.wT,E);axpy(S4,t.wf,E);axpy(S5,t.wfT,E); }
    axpy(S0,t.w,Dq);axpy(S3,t.wf,Dq);axpy(U0,t.wd,EQ);axpy(U1,t.wdk,EQ); }
  C3 i2q=half*P.iq,pq=P.p*i2q,g2=(one()-P.q)*i2q,wq=CC.wT*P.iq,hd=half*P.dl; I T=CC.T; J XT=X; XT.c[0]=XT.c[0]+T; J lXT=log2(XT),XTq=jp(lXT,-P.q);
  J B=half*(X*S1-S2)+pq*S0; B=addC(B,-(pt(2)*(g2*S0_.k0))); { J t=addC(pt(-1)*XTq,Tq); B=B-(T*wq)*t; } if(!isz(CC.g0)){ J t=jp(lW,half*P.e); t.c[0]=t.c[0]-pt(1); B=B-(CC.g0*(P.s-one()))*t; }
  J ky=jc(pt(0)); for(const HT_&t:CC.H){ J Xh=quad(c?(pt(1)-t.a)+lam*al:lam*al-t.a,lam,a+t.t); axpy(ky,cc(t.C),jp(log2(Xh),mQ)); }
  C3 oQ=one()-P.Q; J JQ=(lo(X.c[0])>100*hi(T))?T*jp(log2(addC(X,cc(iv(0,hi(T))))),mQ):cinv(oQ)*(jp(lXT,oQ)-jp(lX,oQ)); bool wp=lo(CC.wT)>=0; C3 kt=wp?kT:k0x, f=wp?ft:one();
  J Pt=ky*U0+U1+(CC.wT*f)*(addC(ky,kt)*JQ); J Q=P0+half*(S5-X*S4)+pq*S3-(wq*Tq1)*XTq+jp(lW,hd)*Pt;
  if(CC.pos1)for(const HT_&t:CC.H){ I g=(hi(t.a)>=1&&lo(t.a)<=1)?-xi:pt(1)-t.a*y1,aa=sqr(t.a); J U=t.t*W; U.c[0]=U.c[0]+sqr(g)+aa*a; if(QQ>=1){U.c[idx(1,0)]=U.c[idx(1,0)]-pt(2)*t.a*lam*g; U.c[idx(0,1)]=U.c[idx(0,1)]+aa*lam*lam;} if(QQ>=2)U.c[idx(2,0)]=U.c[idx(2,0)]+aa*lam*lam; Q=Q-(CC.g1*t.C)*jexp(mQ*log2(U)-(pt(0.25)*P.s)*lW); }
  C3 K1=wq*Tq1-pt(2)*(g2*S0_.k1)-CC.kp1*i2q; J Z=jp(lX,P.q-P.p)*B+jp(lX,P.q)*Q-CC.kp2*jexp(hd*lW+(P.q-P.Q)*lX); Z=addC(Z,K1); J Nw=jp(lW-l1,P.nu);
  EXTRA=EXTRA1=0; if(NEAR0){ C3 nn=cpw(X.c[0],P.q)*cpw(W.c[0]*inv(W1.c[0]),P.nu); I e0=ex.c[0]*pt(mag(nn.c[0])),e1=ex.c[0]*pt(mag(nn.c[1]))+ex.c[1]*pt(mag(nn.c[0])); EXTRA=hi(e0); EXTRA1=hi(e1); } return Nw*Z; }
static C3 omp(I v,const C3&q){ I w=pt(1)+v,z={mx(w.n,-1.0),mx(w.h,1.0)}; return v*(q*cpw(z,-(q+one()))); } // 1-(1+v)^(-q)
static I hul(I a,I b){return {mx(a.n,b.n),mx(a.h,b.h)};}
static C3 Sbox(int c,I lam,I al,I be){ const I half=pt(0.5); I a=lam*lam*be,xi=c?lam*al:lam*al+pt(-1),y1=c?pt(1)+lam*al:lam*al,X,W,WY; if(c){X=lam*lam*(sqr(al)+be);W=sqr(y1)+a;WY=pt(0);} else {W=lam*lam*(sqr(al)+be);X=sqr(xi)+a;WY=W-pt(2)*y1;}
  C3 i2q=half*P.iq,pq=P.p*i2q,g2=(one()-P.q)*i2q,g22=pt(2)*g2,fy=cpw(X,-P.p),Xq=cpw(X,-P.q),hd=half*P.dl,Wd=cpw(W,hd); I iX=inv(X); C3 ky=cc(pt(0)); for(const HT_&t:CC.H)ky=ky+t.C*cpw(sqr(c?(pt(1)-t.a)+lam*al:lam*al-t.a)+a+t.t,-P.Q); C3 S=cc(pt(0)),SP=S;
  for(size_t i=0;i<RR.size();i++){ const Ring&r=RR[i]; const Wt&t=WW[i]; I e=(c==r.c)?lam*al-r.dx:(c==0?lam*al-pt(1)-r.dx:pt(1)+lam*al-r.dx); I D=sqr(e)+a+r.b,iD=inv(D); C3 Dq=cpw(D,-P.q),fz=cpw(r.T,-P.p),Tqk=cpw(r.T,-P.q),K; I iT=inv(r.T),h=hul(X,r.T); I Dl=(c==0&&r.c==0)?WY-(r.W-pt(2)*r.dx):X-r.T; bool near=hi(h)<1.5*lo(h)&&hi(D)<0.75*lo(h);
    if(near) K=(pt(-0.5)*sqr(Dl)*iD)*((P.p*cpw(h,-(P.p+one())))*Dq)+pq*((fy+fz)*Dq)-g22*(fy*Tqk+fz*Xq);
    else { I ex=c==1&&r.c==1?X-pt(2)*xi*r.dx:X-pt(2)*xi*r.ze,u=ex*iT,ex2=r.T-pt(2)*xi*r.ze,u2=ex2*iX; C3 b,b2; if(mag(u)<0.5) b=Tqk*((half*(X+ex)*iD)*cpw(pt(1)+u,-P.q)-g22*omp(u,P.q)); else b=(half*(X-r.T)*iD)*Dq+pq*Dq-g22*Tqk; if(mag(u2)<0.5) b2=Xq*((half*(r.T+ex2)*iD)*cpw(pt(1)+u2,-P.q)-g22*omp(u2,P.q)); else b2=(half*(r.T-X)*iD)*Dq+pq*Dq-g22*Xq; K=fy*b+fz*b2; }
    S=S+t.w*K; C3 DQ=cpw(D,-P.Q); SP=SP+(ky*t.wd+t.wdk)*DQ; }
  I T=CC.T; C3 wq=CC.wT*P.iq,XTq=cpw(X+T,-P.q),d1,d2,JQ; if(lo(X)>=lo(T)){ d1=Xq*omp(T*iX,P.q); d2=Tq-XTq; JQ=T*cpw(X+iv(0,hi(T)),-P.Q); } else { d1=Xq-XTq; d2=Tq*omp(X*inv(T),P.q); C3 om=one()-P.Q; JQ=cinv(om)*(cpw(X+T,om)-cpw(X,om)); } bool wp=lo(CC.wT)>=0; C3 kt=wp?kT:k0x,f=wp?ft:one();
  S=S+wq*(Tq1*d1-T*(fy*d2)); SP=SP+(CC.wT*f)*((ky+kt)*JQ)-CC.kp2*cpw(X,-P.Q); S=S+Wd*SP; if(!isz(CC.g0)){ C3 ew=cexp((half*ilog(W))*P.e); ew.c[0]=ew.c[0]-pt(1); S=S-(CC.g0*(P.s-one()))*(ew*fy); }
  if(CC.pos1){ C3 Hs=cc(pt(0)); for(const HT_&t:CC.H){ I g=(hi(t.a)>=1&&lo(t.a)<=1)?-xi:pt(1)-t.a*y1; Hs=Hs+t.C*cpw(sqr(g)+sqr(t.a)*a+t.t*W,-P.Q); } S=S-CC.g1*(Hs*cpw(W,pt(-0.25)*P.s)); }
  S=S-CC.kp1*(i2q*Xq); return S*cpw(X,P.q)*cpw(W*inv(W+pt(1)),P.nu); }
// ---------- boxes (as in verify_A.cpp)
static int NQ=6; static double S0c,ETA; static long nev=0,nbox=0; static double minlow=1e9; static int maxdep=0;
struct Bx{int c,m;double a0,ha,b0,hb;}; struct Pol{I p0[NXY],p1[NXY];double r0,r1,c2;int q;};
static void mkpol(const Bx&B,Pol&O){ I lam=pt(ldexp(1.0,B.m)); I A=iv(B.a0-B.ha,B.a0+B.ha),Be=iv(B.b0-B.hb,B.b0+B.hb);
  setpar(pt(S0c)); setqk(NQ,1); setall(); J j1=Sn(B.c,lam,pt(B.a0),pt(B.b0)); O.q=NQ; for(int i=0;i<NB;i++){O.p0[i]=j1.c[i];O.p1[i]=j1.c[NB+i];}
  setqk(NQ+1,1); J j2=Sn(B.c,lam,A,Be); double ex_=EXTRA,ex1_=EXTRA1; double R[2]={0,0}; for(int k=0;k<2;k++)for(int j=0;j<=NQ+1;j++){ double t=mag(j2.c[k*NB+idx(NQ+1-j,j)]); for(int i=0;i<NQ+1-j;i++)t=t*B.ha; for(int i=0;i<j;i++)t=t*B.hb; R[k]=R[k]+t; } O.r0=R[0]+ex_;O.r1=R[1]+ex1_;
  setpar(iv(-((-S0c)+ETA),S0c+ETA)); setqk(0,2); setall(); C3 j3=Sbox(B.c,lam,A,Be); O.c2=lo(j3.c[2]); nev+=3; }
static I pev(const I*p,int q,I u,I v){ I r=pt(0); for(int j=q;j>=0;j--){ I t=pt(0); for(int i=q-j;i>=0;i--)t=t*u+p[idx(i,j)]; r=r*v+t; } return r; }
static double lowpoly(const Pol&O,double uc,double hu,double vc,double hv,double tgt,int dep){ I u=iv(-((-uc)+hu),uc+hu),v=iv(-((-vc)+hv),vc+hv); I c0=pev(O.p0,O.q,pt(uc),pt(vc)),c1=pev(O.p1,O.q,pt(uc),pt(vc)); int q=O.q; I d[2][NXY]; double g[2]={0,0};
  for(int w=0;w<2;w++){ const I*p=w?O.p1:O.p0; for(int dd=0;dd<q;dd++)for(int j=0;j<=dd;j++){ d[0][idx(dd-j,j)]=pt(dd-j+1)*p[idx(dd-j+1,j)]; d[1][idx(dd-j,j)]=pt(j+1)*p[idx(dd-j,j+1)]; } g[w]=mag(pev(d[0],q-1,u,v))*hu+mag(pev(d[1],q-1,u,v))*hv; }
  I val=iv(lo(c0),lo(c0))-pt(mag(c1))*pt(ETA)-pt(g[0])-pt(g[1])*pt(ETA); double best=lo(val); if(best>tgt||dep>=5)return best; double b=1e9; for(int i=-1;i<=1;i+=2)for(int j=-1;j<=1;j+=2){ double t=lowpoly(O,uc+i*hu/2,hu/2,vc+j*hv/2,hv/2,tgt,dep+1); if(t<b)b=t; if(b<=tgt)break; } return b; }
static bool inX(const Bx&B,bool&cut){ cut=false; if(B.c==1||B.m<-1||B.m>0)return false; double l=ldexp(1.0,B.m),y0=l*(B.a0-B.ha),y1=l*(B.a0+B.ha),a0=l*l*(B.b0-B.hb),a1=l*l*(B.b0+B.hb); if(y0>=0.5&&y1<=1.5&&a1<=0.25)return true; if(y1<=0.5||y0>=1.5||a0>=0.25)return false; cut=true; return false; }
static bool rec(const Bx&B,int dep){ bool cut; if(inX(B,cut))return true; if(dep>maxdep)maxdep=dep; if(dep>40){printf("FAIL depth c %d m %d a %.6g +- %.2g b %.6g +- %.2g s %.5f\n",B.c,B.m,B.a0,B.ha,B.b0,B.hb,S0c);return false;} bool splita=true;
  if(!cut){ Pol O; mkpol(B,O); double e2=O.c2<0?-(ETA*ETA*(-O.c2)):0; double sub=O.r0+ETA*O.r1-e2; double b=lowpoly(O,0,B.ha,0,B.hb,sub,0),low=-(sub-b); if(low>0){ nbox++; if(low<minlow)minlow=low; return true; }
    double ga=0,gb=0; for(int j=0;j<=NQ;j++)for(int i=0;i+j<=NQ;i++){ double t=mag(O.p0[idx(i,j)]); for(int k=0;k<i;k++)t*=B.ha; for(int k=0;k<j;k++)t*=B.hb; ga+=i*i*t; gb+=j*j*t; } splita=ga>=gb; }
  else { double l=ldexp(1.0,B.m),y0=l*(B.a0-B.ha),y1=l*(B.a0+B.ha); splita=(y0<0.5||y1>1.5); }
  Bx L=B,H=B; if(splita){L.ha=H.ha=B.ha/2;L.a0=B.a0-B.ha/2;H.a0=B.a0+B.ha/2;} else {L.hb=H.hb=B.hb/2;L.b0=B.b0-B.hb/2;H.b0=B.b0+B.hb/2;} return rec(L,dep+1)&&rec(H,dep+1); }
#include "endsB.h"
int main(int ac,char**av){ fesetround(FE_UPWARD); initjets(); if(ac<4||!load(av[1],CC)){printf("usage or bad certificate\n");return 1;} SM=CC.SM;HW=CC.HW; char md=av[2][0]; bool ok=true;
  if(md=='B'){ int c=atoi(av[3]),m1=atoi(av[4]),m2=atoi(av[5]),ns=atoi(av[6]),i1=atoi(av[7]),i2=atoi(av[8]); if(ac>9)NQ=atoi(av[9]);
    for(int i=i1;i<i2&&ok;i++){ grid(i,ns); for(int m=m1;m<=m2&&ok;m++){ Bx b[8]={{c,m,1.5,.5,1,1},{c,m,1.5,.5,3,1},{c,m,-1.5,.5,1,1},{c,m,-1.5,.5,3,1},{c,m,.5,.5,1.5,.5},{c,m,.5,.5,3,1},{c,m,-.5,.5,1.5,.5},{c,m,-.5,.5,3,1}}; for(int k=0;k<8&&ok;k++)ok=rec(b[k],0); } }
    printf("B centre %d scales 2^%d..2^%d subintervals %d..%d of %d: %s, %ld cells, %ld evaluations, max depth %d, smallest lower bound %.3e\n",c,m1,m2,i1,i2-1,ns,ok?"VERIFIED":"NOT VERIFIED",nbox,nev,maxdep,minlow); }
  else ok=ends(md,ac,av); return ok?0:3; }
