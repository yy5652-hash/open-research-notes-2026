// Adaptive amplitude boxes with dyadic coordinates and outward slack from Arb tables.
#include <algorithm>
#include <array>
#include <cmath>
#include <cfenv>
#include <cstdio>
#include <limits>
#include <unordered_map>
#include <vector>
using Point=std::array<int,10>;
using Real=std::array<double,10>;
using Scalar=std::array<double,25>;
constexpr int scale=1<<24;
constexpr double eps=0.000001;
constexpr double fact[5]={1,1,2,6,24};
struct Hash {
    size_t operator()(const Point& p) const {
        size_t h=0xcbf29ce484222325ULL;
        for(int x:p) h=(h^static_cast<unsigned>(x))*0x100000001b3ULL;
        return h;
    }
};
struct Grid {
    int n,b;
    const double *w,*h;
    std::unordered_map<Point,double,Hash> cache;
    std::vector<std::pair<int,const double*>> carriers;
    std::vector<double> absw,pad;
    double upper(const Point& p) {
        auto found=cache.find(p);
        if(found!=cache.end())return found->second;
        Real x;
        for(int i=0;i<10;++i)x[i]=static_cast<double>(p[i])/scale;
        Scalar q{};
        int k=0;double norm=0;
        for(int j=0;j<5;++j)for(int i=0;i<=j;++i) {
            double re=x[2*i]*x[2*j]+x[2*i+1]*x[2*j+1];
            if(i==j) {q[k++]=re;norm+=fact[i]*re;}
            else {
                q[k++]=2*re;
                q[k++]=-2*(x[2*i]*x[2*j+1]-x[2*i+1]*x[2*j]);
            }
        }
        std::vector<double> row(n,0.);
        for(int j=0;j<25;++j) if(q[j]!=0.) {
            const double *col=w+j*n;
            for(int i=0;i<n;++i) row[i]+=q[j]*col[i];
        }
        double neg=0;
        for(double v:row)neg+=std::max(0.,-v);
        double total=norm+2*neg+3*eps;
        if(cache.size()>500000)cache.clear();
        cache.emplace(p,total);
        return total;
    }
    Real plane(const Real &x) const {
        Real g{};
        int num=b;
        const double *table=h;
        if(!carriers.empty() && (std::abs(x[8])+std::abs(x[9])<.15 && std::abs(x[6])+std::abs(x[7])<.35)) {
            int j=std::clamp(static_cast<int>(std::round(x[2]*(carriers.size()-1))),0,
                             static_cast<int>(carriers.size())-1);
            num=carriers[j].first;table=carriers[j].second;
        }
        for(int i=0;i<num;++i) {
            const double *s=table+10*i;
            double u=0,v=0;
            for(int j=0;j<10;j+=2) {
                u+=x[j]*s[j]-x[j+1]*s[j+1];
                v+=x[j]*s[j+1]+x[j+1]*s[j];
            }
            double mag=std::hypot(u,v);
            if(!(mag>0))continue;
            u=(1.-1e-12)*(u/mag);v=(1.-1e-12)*(v/mag);
            if(!(u*u+v*v<1.-1e-14))continue;
            for(int j=0;j<10;j+=2) {
                g[j]+=u*s[j]+v*s[j+1];
                g[j+1]+=v*s[j]-u*s[j+1];
            }
        }
        return g;
    }
};
static std::vector<Grid> grids;
extern "C" void register_grid(int n,const double*w,int b,const double*h) {
    grids.push_back({n,b,w,h,{},{},{},{}});
    auto &g=grids.back();g.absw.resize(25*n);g.pad.assign(n,1e-100);
    for(int j=0;j<25;++j)for(int i=0;i<n;++i) {
        double a=std::abs(w[j*n+i]);g.absw[j*n+i]=a;g.pad[i]+=a*4e-13;
    }
}
extern "C" void register_plane(int n,const double* table) {
    grids.back().carriers.emplace_back(n,table);
}
using Vac=int (*)(const int*,const int*);
static Vac vacuum=nullptr;
extern "C" void register_vacuum(Vac f){vacuum=f;}
struct Box {Point lo,hi;};
static double dot(const Real&a,const Real&b) {
    double t=0;for(int j=0;j<10;++j)t+=a[j]*b[j];return t;
}
static std::pair<double,double> product_range(double a,double b,double c,double d) {
    return {std::min({a*c,a*d,b*c,b*d}),std::max({a*c,a*d,b*c,b*d})};
}
// A chord for the negative part of each reconstructed signed row gives a
// single quadratic majorant on the full parameter box, including its faces.
static double chord_gap(Grid &g,const Box &box,const Real &center,const Real &plane,
                        double scale_h,const int *axes,int nvar) {
    Real lo,hi,half;
    for(int j=0;j<10;++j) {
        lo[j]=static_cast<double>(box.lo[j])/scale;hi[j]=static_cast<double>(box.hi[j])/scale;
        half[j]=(hi[j]-lo[j])/2;
    }
    Scalar mid{},rad{},matrix{};int diag[5],k=0;
    for(int j=0;j<5;++j)for(int i=0;i<=j;++i) {
        auto mul=[&](int a,int b){return product_range(lo[a],hi[a],lo[b],hi[b]);};
        auto set=[&](double l,double h){mid[k]=(l+h)/2;rad[k]=(h-l)/2;++k;};
        int a=2*i,b=2*j;
        if(i==j){
            auto near=[&](int t){return std::max({0.,lo[t],-hi[t]});};
            auto far=[&](int t){return std::max(std::abs(lo[t]),std::abs(hi[t]));};
            diag[i]=k;set(near(a)*near(a)+near(a+1)*near(a+1),far(a)*far(a)+far(a+1)*far(a+1));
        }else {
            auto ac=mul(a,b),bd=mul(a+1,b+1),ad=mul(a,b+1),bc=mul(a+1,b);
            set(2*(ac.first+bd.first),2*(ac.second+bd.second));
            set(2*(bc.first-ad.second),2*(bc.second-ad.first));
        }
    }
    std::vector<double> c(g.n,0.),r(g.pad),slope(g.n);
    for(int j=0;j<25;++j){
        const double *w=g.w+j*g.n,*aw=g.absw.data()+j*g.n;
        for(int u=0;u<g.n;++u){c[u]+=mid[j]*w[u];r[u]+=rad[j]*aw[u];}
    }
    double intercept=0.;
    for(int u=0;u<g.n;++u){
        double l=c[u]-r[u],h=c[u]+r[u],t=0.;
        if(h<=0)t=1.;
        else if(l<0)t=std::clamp(-l/(h-l),0.,1.);
        slope[u]=t;
        intercept+=std::max({0.,(1.-t)*(-l),t*h});
    }
    for(int j=0;j<25;++j) {
        double sum=0;const double *w=g.w+j*g.n;
        for(int u=0;u<g.n;++u)sum+=slope[u]*w[u];
        matrix[j]=2*sum;
    }
    double penalty=0;
    for(int j=0;j<5;++j){
        matrix[diag[j]]-=fact[j];
        penalty+=std::max(0.,matrix[diag[j]])*(half[2*j]*half[2*j]+half[2*j+1]*half[2*j+1]);
    }
    double base=-scale_h*scale_h-2*intercept-penalty-2*scale_h*eps-80*eps;
    double smallest=1e100;Real x=lo;
    for(int mask=0;mask<(1<<nvar);++mask){
        for(int j=0;j<nvar;++j)x[axes[j]]=(mask&(1<<j))?hi[axes[j]]:lo[axes[j]];
        double gap=base+2*scale_h*dot(plane,x);
        int h=0;
        for(int j=0;j<5;++j)for(int i=0;i<=j;++i){
            double re=x[2*i]*x[2*j]+x[2*i+1]*x[2*j+1];
            gap+=matrix[h++]*(i==j?re:2*re);
            if(i!=j)gap+=matrix[h++]*2*(x[2*i+1]*x[2*j]-x[2*i]*x[2*j+1]);
        }
        if(!(gap>0))return -1;
        smallest=std::min(smallest,gap);
    }
    return smallest;
}
static int slab_axis=-1,slab_index=0,slab_count=1;
extern "C" void set_slab(int axis,int index,int count){
    slab_axis=axis;slab_index=index;slab_count=count;
}
extern "C" int solve_chart(int chart,double width,long long limit,int part) {
    if(std::fegetround()!=FE_TONEAREST || !std::numeric_limits<double>::is_iec559) return -1;
    Point zero{};
    double costs[5];
    for(int j=0;j<5;++j) {Point e=zero;e[j*2]=scale;costs[j]=grids.back().upper(e)+eps;}
    Box start{};int real=(chart==0?(part==4?4:(part==3?3:(part==5?2:1))):((chart==1 && part>=2)?part:0)),w=static_cast<int>(width*scale);
    for(int j=0;j<5;++j) {
        if(chart==j)start.lo[2*j]=start.hi[2*j]=scale;
        else {
            start.hi[2*j]=w;
            if(real!=j) {start.lo[2*j]=-w;start.hi[2*j+1]=w;start.lo[2*j+1]=-w;}
        }
    }
    // First free complex coefficient can have nonnegative imaginary part by conjugation.
    // If p0 is real and chart >=2, the remaining rotation also puts p1 in the first quadrant.
    for(int j=0;j<5;++j)if(start.lo[2*j+1]<0) {start.lo[2*j+1]=0;break;}
    if(chart>=2)start.lo[2]=0;
    if(chart==1 && part>=3)start.lo[0]=0;
    std::array<int,5> radii{w,w,w,w,w};
    if(chart==1 && (part==2 || part==3)) {
        radii[4]=scale/16;
        if(part==3)start.lo[6]=scale/8;
        if(part==2)radii[3]=scale/8;
        for(int j=3;j<=4;++j)for(int k=2*j;k<=2*j+1;++k) {
            start.lo[k]=std::max(start.lo[k],-radii[j]);
            start.hi[k]=std::min(start.hi[k],radii[j]);
        }
    }
    if(chart==0 && (part==5 || part==6)) {
        radii[3]=scale/8;radii[4]=scale/32;
        if(part==5){start.lo[2]=0;start.lo[4]=scale/8;}
        else radii[2]=scale/8;
        for(int j=2;j<=4;++j)for(int k=2*j;k<=2*j+1;++k){
            start.lo[k]=std::max(start.lo[k],-radii[j]);start.hi[k]=std::min(start.hi[k],radii[j]);
        }
    }
    if(chart==0 && part==2) {
        // p0=1, p1=p3=0. Rotation makes p2 real; conjugation makes Im(p4)>=0.
        for(int j:{2,3,6,7,5})start.lo[j]=start.hi[j]=0;
        start.lo[4]=start.lo[9]=0;
    }
    if(chart==0 && (part==1 || part==3 || part==4)) {
        if(part==4)start.lo[8]=scale/32;
        if(part==3)start.lo[6]=scale/8;
        if(part>=3)start.lo[2]=0;
        if(part<4)radii[4]=scale/32;
        if(part<3)radii[3]=scale/8;
        for(int j=1;j<5;++j)for(int k=2*j;k<=2*j+1;++k){
            start.lo[k]=std::max(start.lo[k],-radii[j]);start.hi[k]=std::min(start.hi[k],radii[j]);
        }
    }
    if(slab_axis>=0) {
        if(slab_axis>=10 || slab_index<0 || slab_index>=slab_count || slab_count<1)return -1;
        int a=start.lo[slab_axis];
        long long len=start.hi[slab_axis]-a;
        start.lo[slab_axis]=a+len*slab_index/slab_count;
        start.hi[slab_axis]=a+len*(slab_index+1)/slab_count;
    }
    std::vector<Box> todo{start};
    long long visited=0,out=0,accepted[3]={};
    long long local[5]={};double worst=1e100;
    while(!todo.empty()) {
        if(++visited>limit) {
            std::printf("INCOMPLETE nodes %lld pending %zu; next dyadic box",visited-1,todo.size());
            for(int j=0;j<10;++j)std::printf(" [%d,%d]",todo.back().lo[j],todo.back().hi[j]);
            std::puts("");std::fflush(stdout);
            return 0;
        }
        if(visited%250000==0){std::printf("chart %d visited %lld pending %zu\n",chart,visited,todo.size());std::fflush(stdout);}
        Box b=todo.back();todo.pop_back();
        bool outside=false;
        for(int j=0;j<5;++j)if(j!=chart) {
            long long a=std::max({0,b.lo[2*j],-b.hi[2*j]});
            long long t=std::max({0,b.lo[2*j+1],-b.hi[2*j+1]});
            if(a*a+t*t>static_cast<long long>(radii[j])*radii[j])outside=true;
        }
        if(chart==0 && part==4 && b.lo[3]>b.hi[2])outside=true;
        // With a third-root residual symmetry the sector angle is at most pi/3.
        int wedge=(chart==1 && part==4)?0:-1;
        if(wedge>=0 && static_cast<long long>(b.lo[wedge+1])*b.lo[wedge+1]>
            3LL*b.hi[wedge]*b.hi[wedge])outside=true;
        if(outside){++out;continue;}
        if(chart==0 && part==6) {
            bool near=true;
            for(int j=1;j<5;++j) {
                long long x=std::max(std::abs(b.lo[2*j]),std::abs(b.hi[2*j]));
                long long y=std::max(std::abs(b.lo[2*j+1]),std::abs(b.hi[2*j+1]));
                long long allowed=scale>>(5*j);
                if(x*x+y*y>allowed*allowed)near=false;
            }
            if(near){++local[1];continue;}
        }
        Real center{};double penalty=0,largest=-1;int split=-1,nvar=0;int axes[10];
        for(int j=0;j<10;++j) {
            center[j]=static_cast<double>(b.lo[j]+b.hi[j])/(2*scale);
            int widthj=b.hi[j]-b.lo[j];
            if(!widthj)continue;
            axes[nvar++]=j;
            double h=static_cast<double>(widthj)/(2*scale);
            double term=costs[j/2]*h*h;
            penalty+=term;
            if(term>largest && widthj>=2){largest=term;split=j;}
        }
        bool ok=false;
        for(size_t l=0;l<grids.size();++l) {
            if(l && penalty>1.5/(l*l))break;
            Grid &g=grids[l];Real plane=g.plane(center);double t=dot(plane,center);
            if(!(t>0 && t<100))continue;
            bool chord_candidate=penalty<14 && ((chart==0 && part!=3) || (chart==1 && part==4));
            if((chart==0 && part!=3 && part!=4) || (chart==1 && part==4)) {
                // An affine Husimi plane minus the signed norm is separable
                // and concave. A bad vertex rules out this plane before any
                // expensive negative-part evaluation. This only skips tests.
                double budget=-t*t-2*t*eps;
                for(int j=0;j<10;++j) {
                    double a=static_cast<double>(b.lo[j])/scale,bx=static_cast<double>(b.hi[j])/scale;
                    auto term=[&](double u){return 2*t*plane[j]*u-fact[j/2]*u*u;};
                    budget+=std::min(term(a),term(bx));
                }
                if(budget<=(chord_candidate?0.:penalty))continue;
            }
            bool defer_chord=chart==0 && part>=5;
            if(chord_candidate && !defer_chord) {
                double v=chord_gap(g,b,center,plane,t,axes,nvar);
                if(v>0){++accepted[l];worst=std::min(worst,v);ok=true;break;}
            }
            double margin=1e100;Point p=b.lo;
            for(int mask=0;mask<(1<<nvar);++mask) {
                for(int k=0;k<nvar;++k)p[axes[k]]=(mask&(1<<k))?b.hi[axes[k]]:b.lo[axes[k]];
                double ell=0;for(int k=0;k<10;++k)ell+=plane[k]*(static_cast<double>(p[k])/scale);
                double bound=2*t*(ell-eps)-t*t-penalty;
                // Avoid a kernel evaluation if even the signed norm exceeds the budget.
                double norm=0;for(int k=0;k<10;++k){double v=static_cast<double>(p[k])/scale;norm+=fact[k/2]*v*v;}
                if(bound<=norm+eps){margin=-1;break;}
                double gap=bound-g.upper(p)-eps;
                if(!(gap>0)){margin=-1;break;}
                margin=std::min(margin,gap);
            }
            if(margin>0){++accepted[l];worst=std::min(worst,margin);ok=true;break;}
            if(chord_candidate && defer_chord && l<2) {
                double v=chord_gap(g,b,center,plane,t,axes,nvar);
                if(v>0){++accepted[l];worst=std::min(worst,v);ok=true;break;}
            }
        }
        if(ok)continue;
        if(vacuum && chart==0 && penalty<.006 &&
           std::max(std::abs(center[4]),std::abs(center[5]))<.5 &&
           std::max(std::abs(center[6]),std::abs(center[7]))<.23 &&
           std::max(std::abs(center[8]),std::abs(center[9]))<.11) {
            int k=vacuum(b.lo.data(),b.hi.data());
            if(k<0 || k>4)return 0;
            if(k){++local[k];continue;}
        }
        // At the vacuum the gap vanishes. For the boxes touching it, balance
        // the sides in the weighted coordinates of the analytic vacuum test.
        if(chart==0 && (part==1 || part==2 || part==6)) {
            bool contains_vacuum=true;
            for(int j=2;j<10;++j)if(b.lo[j]>0 || b.hi[j]<0)contains_vacuum=false;
            if(contains_vacuum) {
                double widest=0;
                for(int j=2;j<10;++j) {
                    int widthj=b.hi[j]-b.lo[j];
                    double size=std::ldexp(static_cast<double>(widthj),5*(j/2));
                    if(widthj>=2 && size>widest){widest=size;split=j;}
                }
            }
        }
        if(split<0){std::printf("unresolved chart %d",chart);for(double x:center)std::printf(" %.9g",x);std::puts("");return 0;}
        int mid=(b.lo[split]+b.hi[split])/2;
        Box right=b;right.lo[split]=mid;b.hi[split]=mid;
        todo.push_back(right);todo.push_back(b);
    }
    std::printf("PASS chart %d width %.5g nodes %lld leaves %lld/%lld/%lld exterior %lld lower %.12g\n",
            chart,width,visited,accepted[0],accepted[1],accepted[2],out,worst);
    std::printf("analytic leaves %lld/%lld/%lld/%lld\n",local[1],local[2],local[3],local[4]);
    std::fflush(stdout);
    return 2*(out+accepted[0]+accepted[1]+accepted[2]+local[1]+local[2]+local[3]+local[4])==visited+1;
}

// Rectangular hull of an accelerated one-dimensional parameter interval.
extern "C" double curve_box(const int* lows,const int* highs) {
    Point p{};Real ctr{};int idx[10],nvar=0;double penalty=0;
    for(int i=0;i<10;++i) {
        ctr[i]=static_cast<double>(lows[i]+highs[i])/(2*scale);
        if(lows[i]==highs[i]) continue;
        idx[nvar++]=i;
        Point e{};e[i/2*2]=scale;
        double h=static_cast<double>(highs[i]-lows[i])/(2*scale);
        penalty+=(grids.back().upper(e)+eps)*h*h;
    }
    for(Grid &g:grids) {
        Real a=g.plane(ctr);double t=dot(a,ctr);
        if(!(t>0 && t<100)) continue;
        double worst=1e100;
        for(int u=0;u<(1<<nvar);++u) {
            std::copy(lows,lows+10,p.begin());
            for(int k=0;k<nvar;++k)if(u&(1<<k))p[idx[k]]=highs[idx[k]];
            double ell=0;for(int j=0;j<10;++j)ell+=a[j]*(static_cast<double>(p[j])/scale);
            double v=2*t*(ell-eps)-t*t-penalty-g.upper(p)-eps;
            if(!(v>0)){worst=-1;break;}
            worst=std::min(worst,v);
        }
        if(worst>0)return worst;
    }
    return -1;
}
