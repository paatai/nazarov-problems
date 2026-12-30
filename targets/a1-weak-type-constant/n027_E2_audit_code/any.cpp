// Curated by Paata Ivanisvili
// Strips that verify.cpp skips: can g be positive on the diagonal there?
#define main main_chk
#include "chk.cpp"
#undef main
int main(int c,char**v){ load(v[1],atof(v[2]),atoi(v[3])); basic(); int sk=0,pr=0,cs=0; R mx=-9,big=-9; for(int j=0;j<n;j++){ bool any=false; for(int i=0;i<=n;i++) if(P(0,i,j)>-1e-15Q||P(0,i,j+1)>-1e-15Q) any=true; R D0=P(0,j,j),D1=P(0,j+1,j+1),c0=Y[0][j]-D0-D1; if(c0>0)cs++; big=max(big,c0); R top=max(D0,D1)+max(c0,(R)0)/4; if(!any){ sk++; mx=max(mx,top); if(top>=0)pr++; } }
 printf("%s: strips %d, skipped %d, of these with possibly g>=0 on the diagonal %d (largest bound for g there %.4f); strips with cc_0>0: %d, largest cc_0 %.3e\n",v[1],n,sk,pr,D(mx),cs,D(big)); }
