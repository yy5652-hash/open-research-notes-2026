#include <algorithm>
#include <array>
#include <map>
#include <string>
#include <cstdint>
#include <iostream>
#include <stdexcept>
#include <vector>

using Mask = uint32_t;
struct Plane {
    int a, b;
    std::array<Mask, 4> fibers{};
};
using Planes = std::vector<Plane>;
int value(int x, int a, int b) {
    return __builtin_parity(x & a) + 2 * __builtin_parity(x & b);
}
Plane plane(int d, int a, int b) {
    Plane p{a, b, {}};
    for (int x = 0; x < (1 << d); ++x)
        p.fibers[value(x, a, b)] |= Mask{1} << x;
    return p;
}
Planes all_planes(int d) {
    Planes out;
    for (int a = 1; a < (1 << d); ++a)
        for (int b = a+1; b < (1 << d); ++b)
            if (b < (a^b)) out.push_back(plane(d,a,b));
    return out;
}
// Starting assignments modulo simultaneous translation of every chosen fiber.
std::vector<Mask> start(int d, const Planes& fixed) {
    int count = 1 << (2*fixed.size());
    std::vector<bool> seen(count);
    std::vector<Mask> states;
    for (int word = 0; word < count; ++word) {
        if (seen[word]) continue;
        Mask left = d == 5 ? ~Mask{0} : (Mask{1} << (1 << d))-1;
        for (size_t j=0; j<fixed.size(); ++j)
            left &= ~fixed[j].fibers[(word >> (2*j)) & 3];
        states.push_back(left);
        for (int x=0; x<(1<<d); ++x) {
            int offset=0;
            for (size_t j=0; j<fixed.size(); ++j)
                offset |= value(x,fixed[j].a,fixed[j].b) << (2*j);
            seen[word^offset]=true;
        }
    }
    return states;
}
std::vector<Mask> advance(const std::vector<Mask>& states, const Plane& next) {
    std::vector<Mask> result;
    result.reserve(states.size()*4);
    for (Mask s:states)
        for (Mask f:next.fibers) result.push_back(s & ~f);
    return result;
}
int best(const std::vector<Mask>& states) {
    int n=32;
    for (Mask s:states) n=std::min(n,__builtin_popcount(s));
    return n;
}
struct Census {
    const Planes choices;
    int length, goal;
    uint64_t cases=0;
    int worst=0;
    void visit(const std::vector<Mask>& states, int depth, size_t lo) {
        if (depth==length) {
            ++cases;
            worst=std::max(worst,best(states));
            if(worst>goal) throw std::runtime_error("small fiber bound failed");
            return;
        }
        for (size_t i=lo; i<choices.size(); ++i)
            visit(advance(states,choices[i]),depth+1,i);
    }
};
void check(int d, const Planes& seed, const Planes& choices, int length, int goal) {
    Census c{choices,length,goal};
    c.visit(start(d,seed),seed.size(),0);
    std::cout << d << " bits: " << c.cases << " cases, worst " << c.worst << '\n';
}
// Dual automorphisms fixing the seed as an unordered collection.
using VectorMap = std::array<int,32>;
std::vector<std::vector<int>> automorphisms(const Planes& seed, const Planes& choices) {
    int index[32][32]{};
    for (size_t i=0; i<choices.size(); ++i) {
        const auto& t=choices[i];
        for (int a:{t.a,t.b,t.a^t.b}) for (int b:{t.a,t.b,t.a^t.b})
            if (a!=b) index[a][b]=i;
    }
    std::vector<int> perm;
    for (size_t j=0; j<seed.size(); ++j) perm.push_back(j);
    std::vector<std::vector<int>> out;
    do {
        std::vector<VectorMap> partial(1);
        partial[0].fill(-1); partial[0][0]=0;
        for (size_t j=0; j<seed.size(); ++j) {
            std::vector<VectorMap> next;
            const auto& t=seed[perm[j]];
            for (const auto& old:partial)
                for (int a:{t.a,t.b,t.a^t.b}) for (int b:{t.a,t.b,t.a^t.b}) {
                    if (a==b) continue;
                    auto table=old;
                    bool valid=true;
                    for (auto kv:{std::pair<int,int>{seed[j].a,a},{seed[j].b,b}}) {
                        auto before=table;
                        for (int x=0;x<32;++x) if (before[x]>=0) {
                            int &v=table[x^kv.first], y=before[x]^kv.second;
                            if (v>=0 && v!=y) valid=false;
                            v=y;
                        }
                    }
                    if (valid) next.push_back(table);
                }
            partial=std::move(next);
        }
        for (const auto& g:partial) {
            auto verify=g; std::sort(verify.begin(),verify.end());
            for(int x=0;x<32;++x) if(verify[x]!=x) throw std::runtime_error("singular map");
            std::vector<int> action;
            for(const auto& t:choices) action.push_back(index[g[t.a]][g[t.b]]);
            out.push_back(action);
        }
    } while(std::next_permutation(perm.begin(),perm.end()));
    return out;
}
bool cover(const std::vector<Mask>& states,const Plane& last) {
    for(Mask f:last.fibers) for(Mask s:states) if(!(s & ~f)) return true;
    return false;
}
int local_syndrome(const Plane& p,int v) {
    return ((v&1)?p.b:0) ^ ((v&2)?p.a:0);
}
void unique_centers(const Planes& ps,int j,Mask survivors,int word,int syndrome,
                    std::vector<int>& centers,Mask& syndromes) {
    if(j==8) {
        if(survivors==1) {
            centers.push_back(word);
            syndromes |= Mask{1}<<syndrome;
        }
        return;
    }
    for(int v=1;v<=3;++v)
        unique_centers(ps,j+1,survivors & ~ps[j].fibers[v],word|(v<<(2*j)),
                       syndrome^local_syndrome(ps[j],v),centers,syndromes);
}
int check_exception(const Planes& ps,bool emit,std::map<int,int>& sizes) {
    std::vector<int> centers;
    Mask sigma=0;
    unique_centers(ps,0,~Mask{0},0,0,centers,sigma);
    if(centers.empty()) throw std::runtime_error("no unique zero survivor");
    std::array<int,16> basis{};
    for(int x:centers) {
        int v=x^centers[0];
        for(int j=15;j>=0;--j) if(v & (1<<j)) {
            if(!basis[j]) {basis[j]=v; break;}
            v^=basis[j];
        }
    }
    if(std::count(basis.begin(),basis.end(),0)) throw std::runtime_error("affine span");
    ++sizes[centers.size()];
    int tests=0;
    const auto all=all_planes(5);
    std::array<int,32> gram{};
    for(int x=0;x<32;++x) for(const auto& p:ps)
        gram[x]^=local_syndrome(p,value(x,p.a,p.b));
    for(const auto& ninth:all) {
        auto in_null=[&](int x) {
            return gram[x]==local_syndrome(ninth,value(x,ninth.a,ninth.b));
        };
        for(const auto& u:all) {
            if(!in_null(u.a) || !in_null(u.b)) continue;
            if(!value(u.a,ninth.a,ninth.b) || !value(u.b,ninth.a,ninth.b)
                || !value(u.a^u.b,ninth.a,ninth.b)) continue;
            int attained=0;
            for(int z=0;z<32;++z) if((sigma>>z)&1)
                attained|=1<<value(z,u.a,u.b);
            if(attained!=15) throw std::runtime_error("missing radical syndrome");
            ++tests;
        }
    }
    if(emit) {
        std::cout<<"profile";
        for(auto p:ps) std::cout<<" "<<p.a<<" "<<p.b;
        std::cout<<'\n';
    }
    return tests;
}
void eight(const Planes& seed,const Planes& choices,bool emit) {
    auto group=automorphisms(seed,choices);
    int n=choices.size(), extra=6-seed.size();
    std::vector<bool> seen(extra==3?n*n*n:n*n);
    uint64_t reps=0, hard7=0, fails=0, tests=0;
    std::map<int,int> sizes;
    auto initial=start(5,seed);
    for(int i=0;i<n;++i) for(int j=i;j<n;++j)
    for(int k=(extra==3?j:0); k<(extra==3?n:1);++k) {
        int id=extra==3?(i*n+j)*n+k:i*n+j;
        if(seen[id]) continue;
        ++reps;
        for(const auto& g:group) {
            std::array<int,3> v{g[i],g[j],g[k]};
            std::sort(v.begin(),v.begin()+extra);
            seen[extra==3?(v[0]*n+v[1])*n+v[2]:v[0]*n+v[1]]=true;
        }
        auto s=advance(advance(initial,choices[i]),choices[j]);
        if(extra==3) s=advance(s,choices[k]);
        if(best(s)<=2) continue;
        for(int a=0;a<n;++a) {
            auto t=advance(s,choices[a]);
            if(best(t)<=1) continue;
            ++hard7;
            for(int b=a;b<n;++b) if(!cover(t,choices[b])) {
                ++fails;
                Planes bad=seed;
                for(int h:{i,j}) bad.push_back(choices[h]);
                if(extra==3) bad.push_back(choices[k]);
                bad.push_back(choices[a]); bad.push_back(choices[b]);
                tests+=check_exception(bad,emit,sizes);
            }
        }
    }
    std::cout<<"seed group "<<group.size()<<", six representatives "<<reps
             <<", hard seventh "<<hard7<<", eight exceptions "<<fails<<", radical checks "<<tests;
    for(auto kv:sizes) std::cout<<", J["<<kv.first<<"]="<<kv.second;
    std::cout<<'\n';
}
int main(int argc,char** argv) {
    bool emit=argc==2 && std::string(argv[1])=="--profiles";
    check(3,{},all_planes(3),5,0);
    check(4,{plane(4,1,2)},all_planes(4),5,2);
    auto p=all_planes(5);
    Planes star;
    for (int b=2; b<32; b+=2) star.push_back(plane(5,1,b));
    eight({plane(5,1,2),plane(5,1,4),plane(5,8,16)},p,emit);
    eight({plane(5,1,2),plane(5,4,8),plane(5,5,16)},p,emit);
    eight({plane(5,1,2),plane(5,1,4),plane(5,1,8),plane(5,1,16)},star,emit);
}
