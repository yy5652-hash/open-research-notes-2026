// Exact box certificate on sorted ancilla intensities and signed rail imbalances.
#include <algorithm>
#include <array>
#include <cassert>
#include <cstdint>
#include <cstdio>
#include <cstdlib>

using I = std::int64_t;
constexpr I Q = 1LL << 24;
struct Interval { I l, h; };
using Row = std::array<Interval, 5>;
struct Box { Row x, v; };
constexpr Interval one{Q,Q};
Interval operator+(Interval a, Interval b) { return {a.l+b.l, a.h+b.h}; }
Interval operator-(Interval a, Interval b) { return {a.l-b.h, a.h-b.l}; }
Interval times(I k, Interval a) { assert(k>=0); return {k*a.l,k*a.h}; }
I down(I a) { return a>=0 ? a/Q : -((-a+Q-1)/Q); }
I up(I a) { return -down(-a); }
Interval operator*(Interval a, Interval b) {
    I u=a.l*b.l, v=a.l*b.h, w=a.h*b.l, z=a.h*b.h;
    return {down(std::min({u,v,w,z})), up(std::max({u,v,w,z}))};
}
Interval square(Interval a) {
    I u=a.l*a.l,v=a.h*a.h;
    return {a.l<=0 && a.h>=0 ? 0 : down(std::min(u,v)),up(std::max(u,v))};
}
I absmin(Interval a) { return std::max({I(0),a.l,-a.h}); }
bool intersect(Interval& a, I l, I h) {
    a.l=std::max(a.l,l); a.h=std::min(a.h,h); return a.l<=a.h;
}
bool sum_constraint(Row& z, I total) {
    Interval s{0,0}; for (auto a:z) s=s+a;
    if (s.l>total || s.h<total) return false;
    for (auto& a:z) if (!intersect(a,total-s.h+a.h,total-s.l+a.l)) return false;
    return true;
}
bool contract(Box& b) {
    for(int rep=0;rep<2;rep++) {
        for(int i=1;i<5;i++) b.x[i].h=std::min(b.x[i].h,b.x[i-1].h);
        for(int i=3;i>=0;i--) b.x[i].l=std::max(b.x[i].l,b.x[i+1].l);
        if (!sum_constraint(b.x,Q) || !sum_constraint(b.v,0)) return false;
        I pos=0,neg=0;
        for(auto a:b.v) {pos+=std::max(I(0),a.l); neg+=std::max(I(0),-a.h);}
        for(int i=0;i<5;i++) {
            auto& v=b.v[i]; I s=Q-b.x[i].l;
            if(!intersect(v,std::max(-s,-Q/2+neg-std::max(I(0),-v.h)),
                            std::min(s,Q/2-pos+std::max(I(0),v.l)))) return false;
        }
    }
    return true;
}
I collision_term(I x) {
    Interval point{x,x};
    return (square(point)*Interval{5*Q-6*x,5*Q-6*x}).l;
}
struct EdgeData { Interval s, vv, rail, slope, offset; };
bool excluded(const Box& b) {
    const auto& x=b.x; const auto& v=b.v;
    if(625*(x[3].h+x[4].h)<=Q) return true;
    // d8 encloses 8D from above after adding e8. All endpoints are in units of 1/Q.
    I d8=3*Q, e8=0, norm2lo=0, llo=0, thi=0, glo=0;
    std::array<EdgeData,5> data;
    for(int i=0;i<5;i++) {
        auto s=one-x[i], vv=square(v[i]), rail=square(s)-vv;
        rail.l=std::max(I(0),rail.l);
        data[i]={s,vv,rail,times(2,x[i]*v[i]),rail*(one-times(3,x[i]))};
        d8-=std::min(collision_term(x[i].l),collision_term(x[i].h));
        e8+=((one-times(6,x[i]))*vv).h; norm2lo+=vv.l;
        I av=absmin(v[i]); llo+=av;
        if(i<3) {thi+=std::max(-v[i].l,v[i].h);}
        glo+=up(x[i].h*(s.h-av));
    }
    // Each sign has total magnitude <= 1/2, hence sum delta_i^2 <= 1/2.
    e8=std::min(e8,Q/2);
    if(llo>Q || e8<=down(x[2].l*norm2lo)) return true;
    d8+=e8;
    // z = x(1-x) peaks at 1/2. The two subtracted losses are alternatives.
    auto zhi=[](Interval a) {
        if(a.l<=Q/2 && a.h>=Q/2) return Q/4;
        return up(std::max(a.l*(Q-a.l),a.h*(Q-a.h)));
    };
    I f8=d8+4*(zhi(x[0])+zhi(x[1])+up(x[2].h*(x[0].h+x[1].h)));
    I cross=std::max(I(0),absmin(v[3]-v[4])-2*thi);
    if(3*(f8-std::max(down(x[2].l*norm2lo),4*down(std::max(I(0),x[2].l-x[3].h)*cross)))<14*Q) return true;
    if(3*(d8+4*glo)<14*Q) return true;
    // Directed weights use 4p units. A direction stays available whenever its
    // necessary polynomial enclosure contains zero.
    I weight[5][5]{}, out[5]{}, unordered=0;
    int edges=0, sources=0;
    for(int i=0;i<5;i++) {
        for(int j=0;j<5;j++) if(i!=j) {
            const auto& u=data[i]; const auto& w=data[j];
            auto diff=u.s*v[j]-w.s*v[i];
            auto test=u.slope*diff+u.offset*x[j];
            if(test.l>0 || test.h<0 || !x[i].h) continue;
            I cap=std::min(Q-x[i].l-x[j].l,(u.s*w.s-v[i]*v[j]).h-absmin(diff));
            I p4=up(x[i].h*std::max(I(0),cap));
            if(p4) {out[i]+=p4; weight[i][j]=p4;}
        }
        if(out[i]) ++sources;
    }
    // Bound the same total by outgoing source capacities and by unordered pairs.
    I total=0;
    for(int i=0;i<5;i++) {
        total+=std::min(out[i],2*up(x[i].h*(data[i].s.h-absmin(v[i]))));
        for(int j=i+1;j<5;j++) {
            I p=std::max(weight[i][j],weight[j][i]); unordered+=p; edges+=(p>0);
        }
    }
    if(edges<=4 || sources<=2) return true;
    return 3*(d8+2*std::min(total,unordered))<14*Q;
}
I nodes=0, leaves=0, maxdepth=0, budget=0;
bool check(Box b,int depth) {
    nodes++; maxdepth=std::max<I>(maxdepth,depth);
    if(!contract(b) || excluded(b)) {leaves++;return true;}
    if(nodes>=budget || depth>=180) {
        std::printf("unresolved depth %d\n",depth);
        for(auto z:{b.x,b.v}) {for(auto a:z) std::printf("[%lld,%lld] ",(long long)a.l,(long long)a.h);std::puts("");}
        return false;
    }
    // Midpoint children overlap at their shared endpoint, covering real inputs.
    int coord=-1; I widest=0;
    for(int i=0;i<10;i++) {
        auto a=i<5?b.x[i]:b.v[i-5];
        I size=(a.h-a.l)*(i<5?4:1);
        if(size>widest) {widest=size;coord=i;}
    }
    if(widest==0) return false;
    Box right=b;
    auto& a=coord<5?b.x[coord]:b.v[coord-5];
    auto& r=coord<5?right.x[coord]:right.v[coord-5];
    I mid=(a.l+a.h)/2;
    if(mid<=a.l || mid>=a.h) return false;
    a.h=mid; r.l=mid;
    return check(b,depth+1) && check(right,depth+1);
}
int main(int argc,char**argv) {
    if(argc!=3) return 2;
    int support=std::atoi(argv[1]);budget=std::atoll(argv[2]);
    if((support!=4 && support!=5) || budget<=0) return 2;
    Box b;
    for(int i=0;i<5;i++) {b.x[i]={0,(Q+i)/(i+1)}; b.v[i]={-Q/2,Q/2};}
    b.x[0].l=Q/5; b.v[4].l=0; // exchange the two rail groups if necessary
    if(support==4) b.x[4].h=0;
    bool ok=check(b,0);
    std::printf("%s nodes %lld leaves %lld depth %lld\n",ok?"CERTIFIED":"INCOMPLETE",(long long)nodes,(long long)leaves,(long long)maxdepth);
    return ok?0:1;
}
