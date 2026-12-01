#include <algorithm>
#include <cstdint>
#include <iostream>
#include <vector>
#include <chrono>
using U = uint64_t;
constexpr U LO=100000000ULL, HI=1000000000000ULL;
bool prime(int n){if(n<2)return false;for(int i=2;i*i<=n;++i)if(n%i==0)return false;return true;}
struct Filter{int p; std::vector<unsigned char> allowed;};
int main(int argc,char**argv){
 int wheelEnd=argc>1?std::stoi(argv[1]):23; bool support=argc<=2||std::stoi(argv[2])!=0;
 std::vector<Filter> filters; for(int p=3;p<=131;p+=2) if(prime(p)){
  Filter f{p,std::vector<unsigned char>(p,1)};
  for(int r=1;r<p;++r)f.allowed[(p-r*r%p)%p]=0;
  if(support && p%8!=1 && p%8!=3) f.allowed[0]=0;
  filters.push_back(f);
 }
 U mod=8; std::vector<U> residues{3}; size_t start=0;
 for(;start<filters.size()&&filters[start].p<=wheelEnd;++start){auto &f=filters[start];std::vector<U> next;for(U a:residues)for(int k=0;k<f.p;++k){U b=a+mod*k;if(f.allowed[b%f.p]) next.push_back(b);}mod*=f.p;residues.swap(next);}
 std::vector<U> count(filters.size()+1); U before=0, after=0; std::vector<U> survive;
 auto t=std::chrono::steady_clock::now();
 // For each residue a, unique integer k range for a+mod*k in [LO,HI).
 for(U a:residues){U k0=a>=LO?0:(LO-a+mod-1)/mod; U n=a+mod*k0;if(n>=HI)continue;before+=(HI-1-n)/mod+1;
  for(;n<HI;n+=mod){size_t i=start;for(;i<filters.size();++i){auto &f=filters[i];if(!f.allowed[n%f.p])break;++count[i];}if(i==filters.size()){++after;survive.push_back(n);}}
 }
 std::cout<<"domain="<<LO<<","<<HI<<" support="<<support<<" wheel_end="<<wheelEnd<<" modulus="<<mod<<" residues="<<residues.size()<<" wheel_survivors="<<before<<"\n";
 for(size_t i=start;i<filters.size();++i)std::cout<<filters[i].p<<","<<count[i]<<"\n";
 std::cout<<"survivors="<<after<<" elapsed="<<std::chrono::duration<double>(std::chrono::steady_clock::now()-t).count()<<"s\n";for(U n:survive)std::cout<<"survivor="<<n<<"\n";
 return 0;
}
