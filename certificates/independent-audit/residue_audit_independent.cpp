#include <algorithm>
#include <cstdint>
#include <iostream>
#include <vector>
#include <numeric>
#include <chrono>
using U=uint64_t;
constexpr U LO=100000000ULL, HI=1000000000000ULL;
// Independent Eratosthenes prime list and Euler-criterion residue test.
int modpow(int a,int e,int p){int r=1;for(;e;e>>=1,a=a*a%p)if(e&1)r=r*a%p;return r;}
struct Test{int p;std::vector<uint8_t> mask;};
int main(){
 std::vector<uint8_t> composite(132);std::vector<Test> tests;
 for(int p=2;p<=131;++p)if(!composite[p]){for(int k=p*p;k<=131;k+=p)composite[k]=1;if(p==2)continue;
  Test t{p,std::vector<uint8_t>(p)};
  for(int a=0;a<p;++a)t.mask[a]=(a==0)?(p%8==1||p%8==3):(modpow(p-a,(p-1)/2,p)==p-1);
  tests.push_back(std::move(t));
 }
 // Different wheel: combine the independently computed allowed classes using explicit CRT.
 U mod=8;std::vector<U> v{3};std::vector<Test> tail;
 for(auto &t:tests){int p=t.p;if(p>29||p==19){tail.push_back(t);continue;}
  int inv=modpow(mod%p,p-2,p);std::vector<U> next;std::vector<int> allowed;
  for(int a=0;a<p;++a)if(t.mask[a])allowed.push_back(a);
  for(U a:v)for(int b:allowed){int k=((b-int(a%p)+p)*inv)%p;next.push_back(a+mod*k);}
  mod*=p;v.swap(next);
 }
 std::sort(v.begin(),v.end());std::vector<U> out;U checked=0;
 auto t=std::chrono::steady_clock::now();
 for(U base=0;base<HI;base+=mod){
  auto from=std::lower_bound(v.begin(),v.end(),LO>base?LO-base:0);
  auto to=std::lower_bound(from,v.end(),HI-base);
  checked+=to-from;
  for(auto j=from;j!=to;++j){U n=base+*j;bool ok=true;
    for(auto &f:tail)if(!f.mask[n%f.p]){ok=false;break;}
    if(ok)out.push_back(n);
  }
 }
 std::cout<<"domain="<<LO<<","<<HI<<" modulus="<<mod<<" residues="<<v.size()<<" tested="<<checked<<"\n";
 std::cout<<"survivors="<<out.size()<<" elapsed="<<std::chrono::duration<double>(std::chrono::steady_clock::now()-t).count()<<"s\n";
 for(U d:out)std::cout<<"survivor="<<d<<"\n";
}
