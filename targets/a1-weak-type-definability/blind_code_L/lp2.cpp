// Curated by Paata Ivanisvili
// Rigorous lower bound (up to double rounding, covered by explicit margins) for P[lim S_out](theta), 2^theta = th.
// Input: lattice lower bounds of h (outer.cpp, 11 levels). K_rho(t) >= a_k + S_k rho for all rho >= 0 and every node k.
// On a step [tau,T] the strategy of node k is a constant eta = eta_e; a_k, S_k solve linear ODEs; all remainders are bounded.
// Usage: lp2 N hfile th nu m R [FS LW]   (at most T/nu per step; m phases per octave; R rho-nodes per octave for rho < 64;
// full search for the best eta every FS steps (10), otherwise in a window of +-LW indices (m/4))
#include <cstdio>
#include <cstdlib>
#include <cmath>
#include <vector>
#include <algorithm>
using namespace std; typedef vector<double> V;
int main(int c,char**v){ int N=atoi(v[1]); double th=atof(v[3]),nu=atof(v[4]); int m=atoi(v[5]),R=atoi(v[6]);
  const int LV=11; const size_t SZ=(size_t)(N+1)*(N+1); V hh(SZ*LV); FILE*f=fopen(v[2],"rb"); if(!f||fread(hh.data(),8,hh.size(),f)!=hh.size())return 1; fclose(f);
  const int FS=c>7?atoi(v[7]):10,LW=c>8?atoi(v[8]):max(4,m/4); int lev=0; double*h=hh.data(); double sc=1; const double tend=5e-4; const int lg=(int)round(log2(double(N)/m)), nmin=-24+lg, nmax=26+lg;
  int E=(nmax-nmin)*m; V eta(E),Nn(E); double lth=log2(th);
  for(int e=0;e<E;e++){int n=nmin+e/m,p=e%m; eta[e]=double(m+p)/N*th*pow(2.,n); Nn[e]=lth+n;}
  V rho(1,0.); for(double r=ldexp(1.,-34);r<ldexp(1.,29);){rho.push_back(r); r*=pow(2.,1./(r<64?R:R/8));} int I=rho.size();
  V a(I,0.),S(I,0.),al(I,-40.),sg(I,-1.),ap(I,-40.),an(I),sn(I),a1(I),S1(I),DT(E),Dt(E),cc(E),jT(E),jt(E),jv(E),hT(m),hs(m); vector<int> pol(I,E/2);
  for(int i=0;i<I;i++){double z=1+rho[i]; int e=(int)((log2(z/(th*m/N))-nmin)*m); pol[i]=min(E-1,max(0,e)); sg[i]=-2/z;}
  auto A=[](double t){return t*(1-t);}; double T=1; long steps=0,redos=0; int cell=N-1; const double g=sqrt(.6);
  while(T>tend){ double lo=sc*cell/N, tau=T*(1-1/nu); bool endc=false; if(tau<=lo*(1+1e-13)){tau=lo;endc=true;} if(tau<tend)tau=tend; double D=T-tau, D2=D*D;
    double wT=T*N/sc-cell,wt=tau*N/sc-cell,AT=A(T),At=A(tau),qT=.5*T*T*AT,qt=.5*tau*tau*At,TT=T*T;
    for(int p=0;p<m;p++){double h0=h[(size_t)cell*(N+1)+m+p],h1=h[(size_t)(cell+1)*(N+1)+m+p],vv=sc*(m+p)/N*(1+1e-12); hT[p]=((1-wT)*h0+wT*h1)/vv-1e-12; hs[p]=((1-wt)*h0+wt*h1)/vv-1e-12;}
    int e0=0; for(int e=E-1;e>=0;e--)if(eta[e]<TT/4*(1+1e-10)){e0=e+1;break;}
    // guesses for the lower rates: last verified rate minus twice its last change
    V ag(I),sgg(I); for(int i=0;i<I;i++){ag[i]=al[i]-2*fabs(al[i]-ap[i])-1e-7*(1+fabs(al[i]));sgg[i]=sg[i]*(1+3/nu)-1e-12;}
    bool full=(steps%FS==0||steps<20),redo=true,polished=false; int tries=0; vector<int> pn=pol;
    while(redo){ redo=false; tries++; if(tries>60){printf("no convergence at t=%g\n",T);return 2;}
      int k=I-2;
      for(int e=E-1;e>=e0;e--){ double et=eta[e];
        if(e+m>=E){double C=4.2+log2(1+et); DT[e]=-qT-AT*C; Dt[e]=-qt-At*C; cc[e]=D2/8*(3*T+6*TT+2*C);}
        else { double BT=TT*(2*et-TT/2),Bt=tau*tau*(2*et-tau*tau/2),r=.5*(BT/T+Bt/tau); while(k>0&&rho[k]>r)k--;
          double z0=a[k]+S[k]*r,z1=a[k+1]+S[k+1]*r; int q=z1>z0?k+1:k; double as=fabs(S[q])+D*fabs(sgg[q]);
          DT[e]=.5*DT[e+m]+.5*(T*a[q]+S[q]*BT-qT); Dt[e]=.5*Dt[e+m]+.5*(tau*(a[q]+D*ag[q])+(S[q]+D*sgg[q])*Bt-qt);
          cc[e]=.5*cc[e+m]+D2/16*(2*fabs(ag[q])+(4*et+6*TT)*as+2*(4*et*T+2*T*TT)*fabs(sgg[q])+3*T+6*TT); }
        double x=Nn[e]+lev; int p=e%m; jT[e]=(DT[e]-cc[e])/et+hT[p]-x*AT; jt[e]=(Dt[e]-cc[e])/et+hs[p]-x*At; jv[e]=.5*(jT[e]+jt[e])-x*D2/6; }
      for(int i=0;i<I;i++){ double tm=.5*(T+tau),ci=rho[i]*(1-tm)+tm*(a[i]+.5*D*ag[i]+(S[i]+.5*D*sgg[i])*rho[i]); /* only for the choice of eta */ int b=max(pn[i],e0); double best=jv[b]-ci/eta[b]; int l=full?e0:max(e0,b-LW),u=full?E-1:min(E-1,b+LW); if(tries>1){l=1;u=0;}
        for(int e=l;e<=u;e++){double z=jv[e]-ci/eta[e]; if(z>best){best=z;b=e;}} pn[i]=b;
        double et=eta[b],x=Nn[b]+lev,X=(TT-tau*tau)/(2*et),ex=exp(-X),Ia=0,Is=0;
        for(int s=-1;s<=1;s++){double w=s?5./18:8./18,t=.5*(T+tau)+.5*D*g*s,y=(t*t-tau*tau)/(2*et),j=jT[b]+(jt[b]-jT[b])*(T-t)/D-x*(t-tau)*(T-t); Ia+=w*j*(1-y);Is+=w*(1-t)*(1-y);}
        double jm=max(fabs(jT[b]),fabs(jt[b]))+fabs(x)*D2; a1[i]=a[i]*ex+D*Ia-jm*X*X*D/2-4e-15*(1+fabs(a[i])); S1[i]=S[i]*ex-D*Is/et-X*X*D/(2*et)-1e-15*(1+fabs(S[i]));
        // verified lower bounds of the rates on the whole step
        double rT=jT[b]-T/et*a[i],Rm=2*fabs(rT)+.01,j1=(jT[b]-jt[b])/D; for(int q=0;q<50;q++){double Q=fabs(j1)+fabs(x)*D+(fabs(a[i])+D*Rm)/et+T/et*Rm; if(fabs(rT)+D*Q<=Rm)break; Rm*=1.5; if(q==49)return 3;}
        double sup=j1+fabs(x)*D-(a[i]-D*Rm)/et+T/et*max(0.,min(Rm,rT+Rm)); an[i]=rT-D*max(0.,sup)-1e-13*(1+fabs(rT))-1e-14*T/et*fabs(a[i]); double br=(1-tau)+tau*S[i]; sn[i]=br>0?-br/et*(1+1e-14):0;
        if(ag[i]>an[i]){redo=true;ag[i]=an[i]-(ag[i]-an[i])-1e-9;} if(sgg[i]>sn[i]){redo=true;sgg[i]=sn[i]*(1+1/nu)-1e-12;} }
      if(redo)redos++; else if(!polished){polished=true;redo=true;ag=an;sgg=sn; for(int i=0;i<I;i++){ag[i]-=1e-13*(1+fabs(ag[i]));sgg[i]*=1+1e-13;}} }
    ap=al; al=an; sg=sn; a=a1; S=S1; pol=pn;
    if(steps%10==0)for(int i=0;i<I;i++)for(int k=max(0,i-1);k<=min(I-1,i+1);k++)if(a[k]+S[k]*rho[i]>a[i]+S[i]*rho[i]+1e-15){a[i]=a[k];S[i]=S[k];pol[i]=pol[k];al[i]=al[k];ap[i]=ap[k];sg[i]=sg[k];}
    steps++; T=tau; if(endc){cell--; if(cell==N/2-1&&lev<LV-1){printf("t=%.5f K0>=%.8f steps %ld redos %ld\n",T,a[0],steps,redos);fflush(stdout); lev++; sc/=2; h+=SZ; cell=N-1; T=sc;}} }
  double loss=(6.3+max(a[0],0.))*tend*tend/2; printf("th=%.2f N=%d nu=%g m=%d R=%d nodes %d steps %ld redos %ld: K_0(t_end)>=%.8f loss %.1e P >= %.8f\n",th,N,nu,m,R,I,steps,redos,a[0],loss,6*(a[0]-loss)-1e-9);
}
