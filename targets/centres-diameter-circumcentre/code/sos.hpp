// Curated by Paata Ivanisvili
// Small dense primal-dual interior point method (HKM direction, predictor-corrector) for the point certificates of N121.
#pragma once
#include <Eigen/Dense>
#include <vector>
#include <map>
#include <array>
#include <cmath>
#include <cstdio>
#include <algorithm>
using Eigen::MatrixXd; using Eigen::VectorXd; using std::vector;
typedef std::array<int,4> Mon; typedef std::map<Mon,double> Poly;
struct Ent{int eq,i,j;double v;};
struct Block{int n; vector<vector<std::array<double,3>>> A; MatrixXd C; vector<int> act;};   // A[eq] = list (i,j,v), full symmetric storage
static Mon add(const Mon&a,const Mon&b){Mon c;for(int k=0;k<4;k++)c[k]=a[k]+b[k];return c;}
static vector<Mon> mons(int nv,int n){vector<Mon> r; for(int a=0;a<=n;a++)for(int b=0;b<=(nv>1?n-a:0);b++)for(int c=0;c<=(nv>2?n-a-b:0);c++)for(int d=0;d<=(nv>3?n-a-b-c:0);d++)r.push_back({a,b,c,d}); return r;}
struct Prob{
  int nv,n,nk; bool half; std::map<Mon,int> row; vector<Block> B; VectorXd b; int m=0; vector<std::pair<int,int>> tag; vector<vector<Mon>> basis; vector<int> loctype;
  // identity: M - nu.x = S + sum_k (4 Psi_k + (x-r_k).grad Psi_k); objective M = constant coefficient of the right side
  int eq(const Mon&q){auto it=row.find(q); if(it!=row.end())return it->second; int s=(int)row.size(); row[q]=s; return s;}
  void build(int nv_,int n_,int nk_,bool half_,const vector<std::array<double,4>>&P,const std::array<double,4>&nu){
    nv=nv_;n=n_;nk=nk_;half=half_;row.clear();B.clear();tag.clear();basis.clear();loctype.clear(); Mon z={0,0,0,0};
    Poly one,ball,tau,bt; one[z]=1; ball[z]=1; for(int k=0;k<nv;k++){Mon q=z;q[k]=2;ball[q]=-1;} {Mon q=z;q[nv-1]=1;tau[q]=1; for(auto&p:ball)bt[add(p.first,q)]=p.second;}
    vector<std::pair<Poly,int>> L; auto mk=[&](int k){L.clear(); L.push_back({one,k}); if(k>=1)L.push_back({ball,k-1}); if(half){ if(k>=1)L.push_back({tau,k-1}); if(k>=2)L.push_back({bt,k-2}); }};
    for(auto&q:mons(nv,2*n)) if(q!=z) eq(q);
    m=(int)row.size(); b=VectorXd::Zero(m); for(int k=0;k<nv;k++){Mon q=z;q[k]=1; b(row[q])=-nu[k];}
    for(int f=-1;f<(int)P.size();f++){ mk(f<0?n:nk); int lt=0;
      for(auto&l:L){ auto bs=mons(nv,l.second); Block bl; bl.n=(int)bs.size(); bl.A.resize(m); bl.C=MatrixXd::Zero(bl.n,bl.n);
        for(int i=0;i<bl.n;i++)for(int j=0;j<bl.n;j++){ Mon ij=add(bs[i],bs[j]); std::map<Mon,double> T;
          for(auto&t:l.first){ Mon q=add(ij,t.first); double w=t.second; if(f<0) T[q]+=w; else { int s=q[0]+q[1]+q[2]+q[3]; T[q]+=w*(4+s); for(int k=0;k<nv;k++) if(q[k]&&P[f][k]!=0){Mon e=q;e[k]--;T[e]-=w*q[k]*P[f][k];} } }
          for(auto&t:T){ if(t.second==0)continue; if(t.first==z) bl.C(i,j)+=t.second; else bl.A[row[t.first]].push_back({(double)i,(double)j,t.second}); } }
        for(int e=0;e<m;e++) if(!bl.A[e].empty()) bl.act.push_back(e);
        B.push_back(bl); tag.push_back({f,lt}); basis.push_back(bs); loctype.push_back(lt); lt++; } } }
};
struct Sol{double pobj,dobj,perr,derr;int it;bool ok;vector<MatrixXd> X;VectorXd y;};
static double maxstep(const MatrixXd&L,const MatrixXd&D){ MatrixXd W=L.triangularView<Eigen::Lower>().solve(D); W=L.triangularView<Eigen::Lower>().solve(W.transpose().eval()); W=0.5*(W+W.transpose().eval()); double lm=Eigen::SelfAdjointEigenSolver<MatrixXd>(W,Eigen::EigenvaluesOnly).eigenvalues()(0); return lm<0?-1/lm:1e10; }
static Sol solve(Prob&P,double tol=1e-6,int maxit=60,double x0=1.0,double z0=10.0){
  int nb=(int)P.B.size(),m=P.m; vector<MatrixXd> X(nb),Z(nb),Zi(nb),Rd(nb),dX(nb),dZ(nb),dXa(nb),dZa(nb); VectorXd y=VectorXd::Zero(m); int N=0; for(int b=0;b<nb;b++){int n=P.B[b].n;N+=n;X[b]=x0*MatrixXd::Identity(n,n);Z[b]=z0*MatrixXd::Identity(n,n);}
  Sol S; S.ok=false; double nb1=1+P.b.cwiseAbs().maxCoeff();
  auto Aop=[&](const vector<MatrixXd>&V){VectorXd r=VectorXd::Zero(m); for(int b=0;b<nb;b++)for(int e:P.B[b].act){double s=0;for(auto&t:P.B[b].A[e])s+=t[2]*V[b]((int)t[0],(int)t[1]);r(e)+=s;}return r;};
  auto At=[&](const VectorXd&v,int b){MatrixXd R=MatrixXd::Zero(P.B[b].n,P.B[b].n);for(int e:P.B[b].act){double w=v(e);for(auto&t:P.B[b].A[e])R((int)t[0],(int)t[1])+=w*t[2];}return R;};
  int it=0; double pobj=0,dobj=0,perr=0,derr=0;
  for(;it<maxit;it++){
    VectorXd rp=P.b-Aop(X); derr=0; double mu=0; pobj=0; for(int b=0;b<nb;b++){Rd[b]=P.B[b].C-Z[b]-At(y,b);derr=std::max(derr,Rd[b].cwiseAbs().maxCoeff());mu+=(X[b].cwiseProduct(Z[b])).sum();pobj+=(X[b].cwiseProduct(P.B[b].C)).sum();}
    mu/=N; dobj=P.b.dot(y); perr=rp.cwiseAbs().maxCoeff()/nb1; if(perr<1e-9&&derr<1e-8&&std::abs(pobj-dobj)<tol*(1+std::abs(pobj))){S.ok=true;break;}
    MatrixXd M=MatrixXd::Zero(m,m); vector<MatrixXd> LX(nb),LZ(nb); bool fail=false;
    for(int b=0;b<nb;b++){Eigen::LLT<MatrixXd> l1(X[b]),l2(Z[b]); if(l1.info()!=Eigen::Success||l2.info()!=Eigen::Success){fail=true;break;} LX[b]=l1.matrixL();LZ[b]=l2.matrixL();int n=P.B[b].n;Zi[b]=l2.solve(MatrixXd::Identity(n,n));Zi[b]=0.5*(Zi[b]+Zi[b].transpose().eval());
      for(int e:P.B[b].act){ MatrixXd T=MatrixXd::Zero(n,n); for(auto&t:P.B[b].A[e]) T.col((int)t[1])+=t[2]*X[b].col((int)t[0]); MatrixXd U=T*Zi[b]; for(int g:P.B[b].act){ if(g>e)break; double s=0; for(auto&t:P.B[b].A[g]) s+=t[2]*U((int)t[0],(int)t[1]); M(e,g)+=s; } } }
    if(fail)break;
    M=M.selfadjointView<Eigen::Lower>(); double dm=M.diagonal().maxCoeff(); M.diagonal().array()+=1e-15*dm; Eigen::LLT<MatrixXd> F(M); if(F.info()!=Eigen::Success){M.diagonal().array()+=1e-11*dm;F.compute(M);if(F.info()!=Eigen::Success)break;}
    auto dir=[&](double sm,bool corr){ vector<MatrixXd> W(nb); for(int b=0;b<nb;b++){ W[b]=X[b]*Rd[b]*Zi[b]+X[b]-sm*Zi[b]; if(corr) W[b]+=dXa[b]*dZa[b]*Zi[b]; W[b]=0.5*(W[b]+W[b].transpose().eval()); }
      VectorXd rhs=rp+Aop(W); VectorXd dy=F.solve(rhs); VectorXd rr=rhs-M*dy; dy+=F.solve(rr);
      for(int b=0;b<nb;b++){ dZ[b]=Rd[b]-At(dy,b); MatrixXd V=X[b]*dZ[b]*Zi[b]; if(corr)V+=dXa[b]*dZa[b]*Zi[b]; dX[b]=sm*Zi[b]-X[b]-0.5*(V+V.transpose()); } return dy; };
    dir(0,false); double ap=1,ad=1; for(int b=0;b<nb;b++){ap=std::min(ap,.98*maxstep(LX[b],dX[b]));ad=std::min(ad,.98*maxstep(LZ[b],dZ[b]));}
    double mua=0; for(int b=0;b<nb;b++)mua+=((X[b]+ap*dX[b]).cwiseProduct(Z[b]+ad*dZ[b])).sum(); mua/=N; double sg=std::pow(mua/mu,2.0); sg=std::min(1.0,std::max(sg,1e-6)); if(std::min(ap,ad)<.1)sg=std::max(sg,.3);
    dXa=dX;dZa=dZ; VectorXd dy=dir(sg*mu,true); ap=ad=1e10; for(int b=0;b<nb;b++){ap=std::min(ap,maxstep(LX[b],dX[b]));ad=std::min(ad,maxstep(LZ[b],dZ[b]));} ap=std::min(1.0,.95*ap);ad=std::min(1.0,.95*ad);
    for(int b=0;b<nb;b++){X[b]+=ap*dX[b];Z[b]+=ad*dZ[b];} y+=ad*dy; if(std::max(ap,ad)<1e-6)break; }
  S.pobj=pobj;S.dobj=dobj;S.perr=perr;S.derr=derr;S.it=it;S.X=X;S.y=y;return S; }
