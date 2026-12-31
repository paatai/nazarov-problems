// Curated by Paata Ivanisvili
static void grid(int i,int ns){ // subinterval i of ns: centre S0c, half-length ETA (rounded outwards)
  ETA=HW/ns*(1+1e-9)+1e-12; double w=2*HW/ns; volatile double c=SM-HW; c+=(i+0.5)*w; S0c=c; }
static double lowC(const C3&at,const C3&box){ I v=iv(lo(at.c[0]),lo(at.c[0]))-pt(ETA)*pt(mag(at.c[1]))-pt(ETA)*pt(ETA)*pt(mag(box.c[2])); return lo(v); } // lower bound on [S0c-ETA,S0c+ETA] by Taylor's formula
static I sbox(){ return iv(-((-S0c)+ETA),S0c+ETA); }
static I ab(I a){ return pt(mag(a)); }
static I ipw(I x,I e){ return iexp(ilog(x)*e); }
// ---- energy: kap - A[sigma]
static C3 Kzz(const Ring&a,const Ring&b){ // K(z_a,z_b), rings; for the remainder ring b lies in an interval
  I d=(a.c==b.c)?a.dx-b.dx:(a.ze-b.ze); I D=sqr(d)+a.b+b.b; C3 fa=cpw(a.T,-P.p),fb=cpw(b.T,-P.p),Dq=cpw(D,-P.q); C3 i2q=pt(0.5)*P.iq; C3 h; if(a.ty==3&&b.ty==3){ I u=a.b-b.b, z=iv(1,hi(a.T)>hi(b.T)?hi(a.T):hi(b.T)); h=(pt(-0.25)*sqr(u)*inv(D))*((P.p*cpw(z,-(P.p+cc(pt(1)))))*Dq); } // f_a-f_b = -p z^(-p-1)(T_a-T_b), mean value
  else h=pt(0.25)*((a.T-b.T)*inv(D)*((fa-fb)*Dq));
  h=h+(pt(0.5)*(P.p*i2q))*((fa+fb)*Dq)+(pt(0.5)*i2q)*((Hat(d,a)+Hat(d,b))*Dq)-((cc(pt(1))-P.q)*i2q)*(fa*cpw(b.T,-P.q)+fb*cpw(a.T,-P.q)); return h; }
static C3 energy(){ // upper value; the self energy of the remainder is estimated separately
  int n=RR.size(); C3 A=cc(pt(0)); 
  for(int i=0;i<n;i++){ C3 row=cc(pt(0)); for(int j=0;j<i;j++)row=row+WW[j].w*Kzz(RR[i],RR[j]); row=pt(2)*row; if(i<n-1)row=row+WW[i].w*Kzz(RR[i],RR[i]); A=A+WW[i].w*row; }
  C3 om=cc(pt(1))-P.q,iom=cinv(om); C3 H0=cc(pt(0)); for(const HT_&t:HH)H0=H0+t.C*cpw(sqr(pt(1)-t.a)+t.t,-P.q);
  // the tail at x with the rings: closed form + H-part, HT <= H(tau) <= H0 on the tail
  C3 lT=cc(pt(0)),lo_=cc(pt(0)),hi_=cc(pt(0)); for(int i=0;i<n;i++){ const Ring&r=RR[i]; I XT=r.T+TT_; C3 a=cpw(XT,-P.q); C3 I0=(pt(0.5)*P.iq)*(Tq1*(cpw(r.T,-P.q)-a)-TT_*(cpw(r.T,-P.p)*(Tq-a))); C3 Jt=iom*(cpw(XT,om)-cpw(r.T,om)); C3 q4=pt(0.25)*P.iq; lT=lT+WW[i].w*(I0+q4*(Hat(pt(0),r)*Jt)); C3 v=WW[i].w*(q4*Jt); if(r.ty==3||lo(r.w)>0)hi_=hi_+v; else lo_=lo_+v; }
  // H(tau) <= H0 for positive weights, >= HT for negative weights
  lT=lT+hi_*H0+lo_*HT; A=A+pt(2)*(wT*lT); C3 two=cpw(pt(2),cc(pt(2))-P.q); C3 e0=(cc(pt(3))-two)*(pt(0.5)*P.iq*iom); C3 hq=(pt(0.5)*P.iq)*(H0*(cpw(TT_,cc(pt(2))-P.q)*((two-cc(pt(2)))*(iom*cinv(cc(pt(2))-P.q))))); A=A+(wT*wT)*(e0+hq); return A; }
static bool energymode(int ns){ bool ok=true; double worst=1e9; for(int i=0;i<ns;i++){ grid(i,ns); setpar(pt(S0c)); setqk(0,1); setweights(); C3 a=energy(); setpar(sbox()); setqk(0,2); setweights(); C3 b=energy();
    I s=sbox(),a0=pt(3)-pt(1.5)*s,th=pt(3)-pt(2)*s; I rem=pt(4)*sqr(wa)*ipw(iv(sqrt(hi(hK2))*0.999999,sqrt(hi(hK2))*1.000001),th)*inv((pt(1)-ipw(rr,a0))*(pt(1)-ipw(rr,th))); // self energy of the remainder of the tail at 0
    double v=lowC(cc(kap)-a,cc(kap)-b); I w=pt(v)-rem; double l=lo(w); printf("E subinterval %d s0 %.6f eta %.2e: A in [%.8f %.8f], dA/ds %.4f, c2 %.2f, remainder %.1e, kap-A >= %.6f\n",i,S0c,ETA,lo(a.c[0]),hi(a.c[0]),mag(a.c[1]),mag(b.c[2]),hi(rem),l); if(l<worst)worst=l; if(!(l>0))ok=false; }
  printf("E %s, smallest value of kap-A[sigma] >= %.6f\n",ok?"VERIFIED":"NOT VERIFIED",worst); return ok; }
// ---- the end x: 0 < max(|xi|,r) <= 2^m
static bool xend(int m,int ns){ bool ok=true; double worst=1e9; for(int i=0;i<ns;i++){ grid(i,ns); C3 K1[2]; for(int w=0;w<2;w++){ setpar(w?sbox():pt(S0c)); setqk(0,2); setweights(); C3 i2q=pt(0.5)*P.iq,g2=(cc(pt(1))-P.q)*i2q; K1[w]=wT*(P.iq*Tq1)-pt(2)*(g2*k1)-kap*i2q; }
    double k1l=lowC(K1[0],K1[1]); setqk(1,0); I lam=pt(ldexp(1.0,m)),al=iv(-1,1),be=iv(0,1),a=lam*lam*be,xi=lam*al,y1=pt(1)+xi; J X=quadS(al,be,lam); X.c[0]=iv(0,hi(X.c[0])); J W=quad(y1,lam,a); const I half=pt(0.5);
    J S1=jc(pt(0)),S2=S1,S4=S1,S5=S1,S0=S1,S3=S1,S6=S1; C3 mq=-(P.q+cc(pt(1))); for(size_t k=0;k<RR.size();k++){ const Ring&r=RR[k]; const Wt&t=WW[k]; I e=(r.c==1)?xi-r.dx:y1-r.dx; J D=quad(e,lam,a+r.b); J E=jp(log2(D),mq),Dq=D*E; axpy(S1,t.w,E);axpy(S2,t.wT,E);axpy(S4,t.wf,E);axpy(S5,t.wfT,E);axpy(S0,t.w,Dq);axpy(S3,t.wf,Dq);axpy(S6,t.wH,Dq); }
    C3 i2q=half*P.iq,pq=P.p*i2q; C3 wq=wT*P.iq; J XT=X; XT.c[0]=XT.c[0]+TT_; J XTq=jp(log2(XT),-P.q); J B=half*(X*S1-S2)+pq*S0+(TT_*wq)*XTq; J We=jp(log2(W),half*P.e); B=B-(P.s-cc(pt(1)))*We; I il=inv(lam); I G1=ab(B.c[idx(1,0)]*il),G2=ab(B.c[idx(0,1)]*il*il);
    I H=pt(0); for(const HT_&t:HH)H=H+t.C*ipw(sqr((pt(1)-t.a)+xi)+a+t.t,-P.q.c[0]); I om=pt(1)-P.q.c[0]; I Jm=iv(0,hi(ipw(XT.c[0],om)*inv(om))); I Hs=pt(0); for(const HT_&t:HH)Hs=Hs+t.C*ipw(sqr(pt(1)-t.a*y1)+sqr(t.a)*a+t.t*W.c[0],-P.q.c[0]); Hs=Hs*ipw(W.c[0],pt(-0.25)*P.s.c[0]);
    I Q=half*(S5.c[0]-X.c[0]*S4.c[0])+pq.c[0]*S3.c[0]+i2q.c[0]*(H*S0.c[0]+S6.c[0])-(wq*Tq1).c[0]*XTq.c[0]+wT*i2q.c[0]*(H+HT.c[0])*Jm-Hs; I rho=pt(1.4142135623730952)*lam; I s=sbox(); setpar(s); I e1=pt(3)-pt(2)*s;
    I sub=ipw(rho,e1)*(G1+rho*G2)+ipw(rho,pt(3)-s)*ab(Q); double l=lo(pt(k1l)-iv(0,hi(sub))); printf("X subinterval %d s0 %.6f: K1 >= %.6f, |dB/dxi| <= %.4f, |dB/da| <= %.3f, |Q| <= %.3f, X^q S >= %.6f for max(|xi|,r) <= 2^%d\n",i,S0c,k1l,hi(G1),hi(G2),mag(Q),l,m); if(l<worst)worst=l; if(!(l>0))ok=false; }
  printf("X %s, X^q S >= %.6f\n",ok?"VERIFIED":"NOT VERIFIED",worst); return ok; }
// ---- the end infinity: max(|y1|,r) >= 2^m
static bool iend(int m,int ns){ bool ok=true; double worst=1e9; for(int i=0;i<ns;i++){ grid(i,ns); C3 K[2]; for(int w=0;w<2;w++){ setpar(w?sbox():pt(S0c)); setqk(0,2); setweights(); C3 t=wT*(TT_*HT)-cc(kap); for(size_t k=0;k<RR.size();k++)t=t+WW[k].wH; K[w]=(pt(0.5)*P.iq)*t; }
    double kl=lowC(K[0],K[1]); I ep=pt(ldexp(1.0,-m)),s=sbox(),p=P.p.c[0],q=P.q.c[0],i2q=pt(0.5)*inv(q),g2=(pt(1)-q)*i2q,n0=s-pt(1),e2n=ipw(ep,pt(2)*n0),e2q=ipw(ep,pt(2)*q),es=ipw(ep,pt(0.5)*s),one1=pt(1.1); I R1=pt(0),R2=pt(0),R3=pt(0),R4=pt(0); I SC=pt(0),SCt=pt(0); for(const HT_&t:HH){SC=SC+t.C;SCt=SCt+t.C*ipw(t.t,-q); if(!(hi(ep*(ab(t.a)+pt(1)))<1e-3))return false;}
    for(size_t k=0;k<RR.size();k++){ const Ring&r=RR[k]; I w=ab(WW[k].w.c[0]),z=pt(hi(ipw(iv(1e-300,hi(r.W)),pt(0.5)))),u=ep*z; if(!(hi(u)<1e-3)){printf("infinity: scale too small\n");return false;} I d=pt(2)*u+u*u,x=pt(2)*ep+ep*ep,t1=(x+d+sqr(u+ep))*one1,t2=q*(d+x)*one1; R1=R1+w*ipw(r.T,-p)*(pt(0.5)*one1*t1+pt(2)*g2*t2); R2=R2+w*e2n*one1*((pt(0.6)+p*i2q)*one1*e2q+pt(2)*g2*ipw(r.T,-q)); R3=R3+w; R4=R4+w*Hat(pt(0),r).c[0]*q*d*one1; }
    R3=i2q*one1*SC*one1*e2q*R3; R4=i2q*R4; I R5=wT*inv(q)*ipw(TT_,pt(1)-q)*e2n*one1+wT*i2q*HT.c[0]*TT_*pt(3)*ep, R6=n0*one1*es+es*SCt, R7=kap*i2q*q*pt(2.1)*ep; I sub=R1+R2+R3+R4+R5+R6+R7; double l=lo(pt(kl)-iv(0,hi(sub)));
    printf("I subinterval %d s0 %.6f: K_inf >= %.6f, error <= %.2e, W^q S >= %.6f for max(|y1|,r) >= 2^%d\n",i,S0c,kl,hi(sub),l,m); if(l<worst)worst=l; if(!(l>0))ok=false; }
  printf("I %s, W^q S >= %.6f\n",ok?"VERIFIED":"NOT VERIFIED",worst); return ok; }
// ---- the end 0: log-periodic limit function F0 on the annulus 1/2 <= max(|Y1|,r) <= 1, and the error for max(|y1|,r) <= 2^m
static const int K1_=70,K2_=45; static double F0ERR;
static J F0j(I al,I be){ I lam=pt(0.5),a=lam*lam*be,y=lam*al; J W=quadS(al,be,lam); J S=jc(pt(0)); C3 a0=pt(2)*P.q-pt(0.5)*P.s; C3 H0=cc(pt(0)); for(const HT_&t:HH)H0=H0+t.C*cpw(sqr(t.a)+t.t,-P.q); C3 cA=(P.p+H0)*P.iq,cB=pt(2)*P.p; I lr=ilog(rr); J y2=jc(sqr(y)); if(QQ>=1)y2.c[idx(1,0)]=pt(2)*lam*y; if(QQ>=2)y2.c[idx(2,0)]=lam*lam;
  for(int k=-K1_;k<=K2_;k++){ C3 w=cexp((pt(k)*lr)*a0); I h2=iexp(pt(2*k)*lr); J D=W; D.c[0]=D.c[0]+h2; J E=jp(log2(D),-(P.q+cc(pt(1)))); axpy(S,w,cA*(D*E)-cB*(y2*E)); }
  C3 SC=cc(pt(0)); for(const HT_&t:HH)SC=SC+cc(t.C); J F=wa*(jp(log2(W),pt(0.25)*P.s)*S); return addC(F,-SC); }
static void mkpol0(const Bx&B,Pol&O){ I A=iv(B.a0-B.ha,B.a0+B.ha),Be=iv(B.b0-B.hb,B.b0+B.hb); setpar(pt(S0c)); setqk(NQ,1); J j1=F0j(pt(B.a0),pt(B.b0)); O.q=NQ; for(int i=0;i<NB;i++){O.p0[i]=j1.c[i];O.p1[i]=j1.c[NB+i];}
  setqk(NQ+1,1); J j2=F0j(A,Be); double R[2]={0,0}; for(int k=0;k<2;k++)for(int j=0;j<=NQ+1;j++){ double t=mag(j2.c[k*NB+idx(NQ+1-j,j)]); for(int i=0;i<NQ+1-j;i++)t=t*B.ha; for(int i=0;i<j;i++)t=t*B.hb; R[k]=R[k]+t; } O.r0=R[0]+F0ERR;O.r1=R[1]; setpar(sbox()); setqk(0,2); J j3=F0j(A,Be); O.c2=lo(j3.c[2]); nev+=3; }
static bool rec0(const Bx&B,int dep){ if(dep>40){printf("FAIL F0 a %.6g +- %.2g b %.6g +- %.2g\n",B.a0,B.ha,B.b0,B.hb);return false;} Pol O; mkpol0(B,O); double e2=O.c2<0?-(ETA*ETA*(-O.c2)):0; double sub=O.r0+ETA*O.r1-e2; double b=lowpoly(O,0,B.ha,0,B.hb,sub,0),low=-(sub-b); if(low>0){nbox++; if(low<minlow)minlow=low; return true;}
  double ga=0,gb=0; for(int j=0;j<=NQ;j++)for(int i=0;i+j<=NQ;i++){ double t=mag(O.p0[idx(i,j)]); for(int k=0;k<i;k++)t*=B.ha; for(int k=0;k<j;k++)t*=B.hb; ga+=i*i*t; gb+=j*j*t; } Bx L=B,H=B; if(ga>=gb){L.ha=H.ha=B.ha/2;L.a0=B.a0-B.ha/2;H.a0=B.a0+B.ha/2;} else {L.hb=H.hb=B.hb/2;L.b0=B.b0-B.hb/2;H.b0=B.b0+B.hb/2;} return rec0(L,dep+1)&&rec0(H,dep+1); }
static bool oend(int m,int ns){ bool ok=true; if(!(m<=-20)||!(hi(h0)<=0.001)){printf("0-end: needs m <= -20 and h0 <= 0.001\n");return false;} for(int i=0;i<ns&&ok;i++){ grid(i,ns); I s=sbox(); setpar(s); setqk(0,0); setweights(); I p=P.p.c[0],q=P.q.c[0],i2q=pt(0.5)*inv(q),g2=(pt(1)-q)*i2q,a0=pt(3)-pt(1.5)*s,hs=pt(0.5)*s; I ep=pt(1.4142135623730952)*pt(ldexp(1.0,m));
    I H0=pt(0),LH=pt(0),SC=pt(0),dH=pt(0); for(const HT_&t:HH){ I d2=sqr(t.a)+t.t; H0=H0+t.C*ipw(d2,-q); I dm=sqr(iv(-((-mag(t.a))+0.01)>0?-((-mag(t.a))+0.01):0.0,mag(t.a)+0.01))+t.t; LH=LH+pt(2)*q*t.C*ipw(dm,-q-pt(0.5)); SC=SC+t.C; I f=sqr(pt(1)+ab(t.a)*iv(-hi(ep),hi(ep)))+iv(0,hi((sqr(t.a)+t.t)*ep*ep)); dH=dH+t.C*ab(ipw(f,-q)-pt(1)); }
    I C2=pt(13.2)+pt(1.9)+LH*inv(q),C0=pt(2)*p+(p+H0)*inv(q); I C3_=wa*(C2*ipw(h0,pt(1)-hs)*inv(pt(1)-ipw(rr,pt(1)-hs))+pt(4.1)*g2*ipw(h0,a0)*inv(pt(1)-ipw(rr,a0))),C5=wa*C0*ipw(h0,-hs)*ipw(rr,hs)*inv(pt(1)-ipw(rr,hs));
    // M: all other rings, the tail at x and the remaining terms, on the box |y1|,r <= 2^m
    I y=iv(-ldexp(1.0,m),ldexp(1.0,m)),a=iv(0,ldexp(1.0,2*m)),X=sqr(y-pt(1))+a,fy=ipw(X,-p),Xq=ipw(X,-q),Hy=pt(0); for(const HT_&t:HH)Hy=Hy+t.C*ipw(sqr(y-t.a)+a+t.t,-q); I M=pt(0);
    for(size_t k=0;k<RR.size();k++){ const Ring&r=RR[k]; if(r.ty==3)continue; I e=y-(pt(r.c)+r.dx),D=sqr(e)+a+r.b,Dq=ipw(D,-q),fz=ipw(r.T,-p); I v=pt(0.5)*(fy-fz)*(X-r.T)*Dq*inv(D)+(p*i2q*(fy+fz)+i2q*(Hy+Hat(pt(0),r).c[0]))*Dq-pt(2)*g2*(fy*ipw(r.T,-q)+fz*Xq); M=M+WW[k].w.c[0]*v; }
    I XT=ipw(X+TT_,-q); I tl=wT*inv(q)*(Tq1.c[0]*(Xq-XT)-TT_*fy*(Tq.c[0]-XT))+wT*i2q*iv(0,hi((Hy+pt(2)*SC*pt(1e3))*ipw(X+TT_,pt(1)-q)*inv(pt(1)-q))); M=ab(M)+ab(tl)+(s-pt(1))*pt(1.01)+kap*i2q*pt(1.01);
    I err=ipw(ep,hs)*(C3_+C5+M)+dH; I trunc=wa*pt(1.3)*C0*(ipw(rr,pt(K1_+1)*hs)*inv(pt(1)-ipw(rr,hs))+pt(4)*ipw(rr,pt(K2_+1)*a0)*inv(pt(1)-ipw(rr,a0))); F0ERR=hi(err+trunc); minlow=1e9;
    printf("O subinterval %d s0 %.6f: C3 %.2f C5 %.2f M %.2f, error <= %.2e; ",i,S0c,hi(C3_),hi(C5),hi(M),F0ERR); int m0=-1; Bx b[8]={{0,m0,1.5,.5,1,1},{0,m0,1.5,.5,3,1},{0,m0,-1.5,.5,1,1},{0,m0,-1.5,.5,3,1},{0,m0,.5,.5,1.5,.5},{0,m0,.5,.5,3,1},{0,m0,-.5,.5,1.5,.5},{0,m0,-.5,.5,3,1}}; for(int k=0;k<8&&ok;k++)ok=rec0(b[k],0); printf("|y|^(s/2) S >= %.6f: %s (%ld cells)\n",minlow,ok?"ok":"FAIL",nbox); }
  printf("O %s for max(|y1|,r) <= 2^%d\n",ok?"VERIFIED":"NOT VERIFIED",m); return ok; }
static bool ends(char md,int ac,char**av){
  if(md=='E')return energymode(atoi(av[3])); if(md=='X')return xend(atoi(av[3]),atoi(av[4])); if(md=='I')return iend(atoi(av[3]),atoi(av[4])); if(md=='O'){ if(ac>5)NQ=atoi(av[5]); return oend(atoi(av[3]),atoi(av[4])); }
  if(md=='P'){ // values at points: s c m al be
    FILE*f=fopen(av[3],"r"); double s,al,be;int c,m; while(fscanf(f,"%lf %d %d %lf %lf",&s,&c,&m,&al,&be)==5){ setpar(pt(s)); setqk(2,2); setweights(); J j=Sn(c,pt(ldexp(1.0,m)),pt(al),pt(be)); printf("%.12e %.2e",0.5*(lo(j.c[0])+hi(j.c[0])),hi(j.c[0])-lo(j.c[0])); for(int k=1;k<NC;k++)printf(" %.8e",0.5*(lo(j.c[k])+hi(j.c[k]))); printf("\n"); } return true; }
  if(md=='T'){ // consistency of Sbox with Sn at points: the value, the first and half of the second derivative in s given by Sn lie in the intervals of Sbox
    FILE*f=fopen(av[3],"r"); double s,al,be;int c,m; long n=0,bad=0; double w2=0; while(fscanf(f,"%lf %d %d %lf %lf",&s,&c,&m,&al,&be)==5){ setpar(pt(s)); setqk(0,2); setweights(); I L=pt(ldexp(1.0,m)); J j=Sn(c,L,pt(al),pt(be)); C3 k=Sbox(c,L,pt(al),pt(be)); n++; for(int q=0;q<3;q++)if(hi(j.c[q])<lo(k.c[q])||lo(j.c[q])>hi(k.c[q])){bad++;printf("%d %d %.3f %.3f coefficient %d: [%.9g %.9g] [%.9g %.9g]\n",c,m,al,be,q,lo(j.c[q]),hi(j.c[q]),lo(k.c[q]),hi(k.c[q]));} w2=mx(w2,hi(k.c[2])-lo(k.c[2])); } printf("T %ld points, %ld inconsistencies, largest width of the second coefficient %.2f\n",n,bad,w2); return bad==0; }
  if(md=='D'){ // diagnostics of one cell: c m a0 ha b0 hb ns i
    Bx B={atoi(av[3]),atoi(av[4]),atof(av[5]),atof(av[6]),atof(av[7]),atof(av[8])}; grid(atoi(av[10]),atoi(av[9])); Pol O; mkpol(B,O); printf("p0 [%.6e %.6e] p1 %.3e r0 %.3e r1 %.3e c2 %.3e ETA %.3e EXTRA %.2e %.2e\n",lo(O.p0[0]),hi(O.p0[0]),mag(O.p1[0]),O.r0,O.r1,O.c2,ETA,EXTRA,EXTRA1); return true; }
  return false; }
