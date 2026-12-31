// Curated by Paata Ivanisvili : C interface for tests
#include "ilev.hpp"
extern "C" double ilev(int n,const double*L,const double*G,int i){ return lev_up(n,L,G,i); }
