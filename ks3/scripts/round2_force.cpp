// Exact hitting-set search for a graph on a specified triangle skeleton
// in which all marked vertices are 1 in every 010-colouring.
#include <algorithm>
#include <array>
#include <cstdint>
#include <iostream>
#include <set>
#include <sstream>
#include <string>
#include <vector>
using Mask = uint32_t;
using Graph = std::vector<Mask>;
using Pair = std::pair<int,int>;
static std::vector<Graph> obstacles;
static uint64_t calls = 0, hits = 0, survivors = 0;
static std::set<std::string> checked, open_graphs;
static int pop(Mask x) { return __builtin_popcount(x); }
static Mask bit(int i) { return Mask(1) << i; }

static Graph decode(const std::string &g) {
    int n = g.at(0)-63;
    if (n<0 || n>24 || int(g.size()) != 1+(n*(n-1)/2+5)/6)
        throw std::runtime_error("bad graph6");
    Graph adj(n);
    int t=0;
    for (int j=0;j<n;++j) for (int i=0;i<j;++i,++t)
        if ((g.at(1+t/6)-63) & (1 << (5-t%6))) {
            adj[i] |= bit(j); adj[j] |= bit(i);
        }
    return adj;
}

static std::string encode(const Graph &g) {
    int n=g.size(), t=0;
    std::string data(1+(n*(n-1)/2+5)/6,0);
    data[0]=n;
    for(int j=0;j<n;++j) for(int i=0;i<j;++i,++t)
        if(g[i]&bit(j)) data[1+t/6] |= 1 << (5-t%6);
    for(auto &v:data) v+=63;
    return data;
}

static bool map_pattern(const Graph &host, const Graph &pat, Graph dom, Mask todo, Mask free) {
    if (!todo) return true;
    int best=-1, width=100;
    for(int i=0;i<int(pat.size());++i) if(todo & bit(i)) {
        int w=pop(dom[i]&free);
        if(!w) return false;
        if(w<width) { width=w; best=i; }
    }
    Mask choices=dom[best]&free;
    while(choices) {
        int w=__builtin_ctz(choices); choices &= choices-1;
        Graph next=dom;
        for(int j=0;j<int(pat.size());++j) if(pat[best]&bit(j)) next[j]&=host[w];
        if(map_pattern(host,pat,next,todo^bit(best),free^bit(w))) return true;
    }
    return false;
}

static bool obstructed(const Graph &g) {
    for(const auto &pat:obstacles) {
        if(pat.size()>g.size()) continue;
        Graph dom(pat.size());
        for(int i=0;i<int(pat.size());++i) for(int j=0;j<int(g.size());++j)
            if(pop(pat[i]) <= pop(g[j])) dom[i] |= bit(j);
        if(map_pattern(g,pat,dom,bit(pat.size())-1,bit(g.size())-1)) return true;
    }
    return false;
}

static Graph possible(const Graph &g, const Graph &banned) {
    // Endpoints at distance 2 would create a new triangle; at distance 3 a square.
    Graph allowed(g.size());
    for(int i=0;i<int(g.size());++i) {
        Mask reach=bit(i)|g[i];
        for(int step=0;step<2;++step) {
            Mask front=reach;
            while(front) {
                int j=__builtin_ctz(front); front &= front-1; reach |= g[j];
            }
        }
        allowed[i]=(bit(g.size())-1)&~(reach|banned[i]);
    }
    return allowed;
}

static void search(Graph &g, Graph banned, const std::vector<Mask> &bad, Mask roots) {
    ++calls;
    if(bad.empty()) {
        ++hits;
        auto key=encode(g);
        if(!checked.insert(key).second) return;
        if(!obstructed(g)) {
            ++survivors;
            open_graphs.insert(key);
            std::cout<<"OPEN "<<key<<" "<<roots<<"\n";
        }
        return;
    }
    auto allowed=possible(g,banned);
    int best=1000;
    Mask choose=0;
    for(auto x:bad) {
        int cost=0;
        for(Mask u=x;u;u&=u-1) {
            int i=__builtin_ctz(u); cost+=pop(allowed[i] & (u & (u-1)));
            if(cost>=best) break;
        }
        if(!cost) return;
        if(cost<best) { best=cost; choose=x; }
    }
    for(Mask u=choose;u;u&=u-1) {
        int i=__builtin_ctz(u);
        for(Mask v=allowed[i] & (u & (u-1));v;v&=v-1) {
            int j=__builtin_ctz(v);
            Mask pair=bit(i)|bit(j);
            std::vector<Mask> next;
            for(auto x:bad) if((x&pair)!=pair) next.push_back(x);
            g[i]|=bit(j); g[j]|=bit(i);
            search(g,banned,next,roots);
            g[i]^=bit(j); g[j]^=bit(i);
            banned[i]|=bit(j); banned[j]|=bit(i);
        }
    }
}

static void inspect(Graph g,int mode) {
    const int roots_count = mode == 1 ? 1 : 2;
    std::vector<Mask> triangles, colors;
    int n=g.size();
    for(int a=0;a<n;++a) for(int b=a+1;b<n;++b) if(g[a]&bit(b))
        for(int c=b+1;c<n;++c) if(g[a]&g[b]&bit(c))
            triangles.push_back(bit(a)|bit(b)|bit(c));
    for(Mask x=0;x<bit(n);++x) {
        bool ok=true;
        for(auto t:triangles) if(pop(x&t)!=1) { ok=false; break; }
        if(ok) colors.push_back(x);
    }
    std::sort(colors.begin(),colors.end(),[](Mask a,Mask b) {
        return pop(a)==pop(b) ? a<b : pop(a)<pop(b);
    });
    for(int a=0;a<n;++a) for(int b=(roots_count==1?a:a+1);b<n;++b) {
        Mask roots=bit(a)|bit(b);
        std::vector<Mask> bad;
        for(auto x:colors) if(mode==0 ? (x&roots)==0 : (x&roots)!=roots) bad.push_back(x);
        search(g,Graph(n),bad,roots);
        if(roots_count==1) break;
    }
}

// Complete the five designated ports of a residual 12-moved-vertex core.
struct Residual { Graph core; Mask bad; };
static uint64_t injections=0, incompatible=0, squarefree_hosts=0;

static void fixed_twelve(const Graph &f,const std::vector<Residual> &cores) {
    if(f.size()!=12) throw std::runtime_error("expected 12 fixed vertices");
    Mask deficit=0, needs_triangle=0;
    std::vector<Mask> tri,colors;
    for(int i=0;i<12;++i) {
        bool covered=false;
        for(int j=0;j<12;++j) if(f[i]&bit(j)) {
            if(f[i]&f[j]) covered=true;
            if(i<j) for(int k=j+1;k<12;++k) if(f[i]&f[j]&bit(k))
                tri.push_back(bit(i)|bit(j)|bit(k));
        }
        if(!covered) needs_triangle|=bit(i);
        if(!covered || pop(f[i])<3) deficit|=bit(i);
    }
    if(pop(deficit)>5) return;
    for(Mask x=0;x<bit(12);++x) {
        bool ok=true;
        for(Mask v=x;v;v&=v-1) if(f[__builtin_ctz(v)]&x) { ok=false; break; }
        if(ok) for(auto t:tri) if(!(x&t)) { ok=false; break; }
        if(ok) colors.push_back(x);
    }
    for(auto &res:cores) {
        const auto &g=res.core;
        std::array<bool,5> already{};
        for(int i=0;i<5;++i) for(int v=0;v<12;++v)
            if((g[i+12]&bit(v)) && (g[i+12]&g[v])) already[i]=true;
        for(Mask ports=0;ports<bit(12);++ports) {
            if(pop(ports)!=5 || (ports&deficit)!=deficit) continue;
            std::array<int,5> label;
            int used=0;
            for(int i=0;i<12;++i) if(ports&bit(i)) label[used++]=i;
            do {
                bool ok=true;
                for(int i=0;i<5;++i) {
                    if((needs_triangle&bit(label[i])) && !already[i]) ok=false;
                    if(pop(f[label[i]])+pop(g[i+12])<3) ok=false;
                }
                if(!ok) continue;
                ++injections;
                bool extends=false;
                for(auto x:colors) {
                    int projection=0;
                    for(int i=0;i<5;++i) if(x & bit(label[i])) projection|=bit(i);
                    if(!(res.bad&bit(projection))) { extends=true; break; }
                }
                if(extends) continue;
                ++incompatible;
                Graph host(24);
                for(int i=0;i<12;++i) {
                    host[i]=g[i]&(bit(12)-1);
                    host[i+12]=f[i]<<12;
                }
                for(int i=0;i<5;++i) for(int j=0;j<12;++j) if(g[i+12]&bit(j)) {
                    host[j]|=bit(12+label[i]); host[12+label[i]]|=bit(j);
                }
                for(int i=0;i<24 && ok;++i) for(int j=0;j<i;++j)
                    if(pop(host[i]&host[j])>1) { ok=false; break; }
                if(!ok) continue;
                ++squarefree_hosts;
                if(!obstructed(host)) {
                    if(survivors<5) std::cout<<"OPEN "<<encode(host)<<"\n";
                    ++survivors;
                }
            } while(std::next_permutation(label.begin(),label.end()));
        }
    }
}

int main(int argc,char **argv) {
    if(argc!=2) return 2;
    int roots=std::stoi(argv[1]), count=0;
    if(roots!=6 && (roots<0 || roots>2)) return 2;
    std::string line;
    while(std::getline(std::cin,line) && line!="--") obstacles.push_back(decode(line));
    if(obstacles.size()!=180) return 3;
    if(roots==6) {
        std::vector<Residual> cores;
        while(std::getline(std::cin,line) && line!="--") {
            std::istringstream input(line);
            std::string g; Mask bad;
            if(!(input>>g>>bad)) return 4;
            auto graph=decode(g);
            if(graph.size()!=17) return 4;
            cores.push_back({graph,bad});
        }
        while(std::getline(std::cin,line)) { fixed_twelve(decode(line),cores); ++count; }
        std::cout<<"fixed_graphs "<<count<<" cores "<<cores.size()<<" injections "<<injections
                 <<" incompatible "<<incompatible<<" squarefree "<<squarefree_hosts<<" open "<<survivors<<"\n";
        return survivors?1:0;
    }
    while(std::getline(std::cin,line)) {
        checked.clear(); open_graphs.clear();
        inspect(decode(line),roots); ++count;
    }
    std::cout<<"skeletons "<<count<<" nodes "<<calls<<" terminal_hits "<<hits
             <<" unobstructed_graphs "<<survivors<<"\n";
}
