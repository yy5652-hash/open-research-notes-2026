# Affine chart for the signed routed-row blowup. Run in jl/hcenv.
using HomotopyContinuation, LinearAlgebra, Random
using HomotopyContinuation: ModelKit
const HC = HomotopyContinuation
const mode = get(ARGS,1,"boundary")
@assert mode in ("boundary","inverse","interior","search","all","degrees","vacuum","orbit","sparse")
BLAS.set_num_threads(1)
atexit(() -> println("peak resident bytes ", Sys.maxrss()))
Random.seed!(246971)
const inverse_mode = mode in ("inverse","search")
const boundary_mode = mode == "boundary"
const vacuum_mode = mode == "vacuum"
const orbit_mode = mode == "orbit"
const fixed_s = boundary_mode || vacuum_mode || orbit_mode
const seed_rows = [
    .09702883+.05860141im 1 -.29670780+.14034748im .73793002
    .07924683+.21447568im 1 .09013486+.92100870im -1.52152007+.36555542im
    1 -.27597588+.24272269im .06660164+.50613815im .17301513-.03333483im
    -.14473111-.05063995im -.01797181-.42397559im .00462866-.32440519im .09189482-.06570523im
]
const orbit_seed = [
    .39456842+.00995615im 1 -.57314923-.46469466im 0
    .20150877-.00435629im 1 1.13956470+.91743038im 0
    .26254622+.15983137im -.08740239-.05140576im .01099908+.02469847im 0
    0 0 0 1
]
# Strictly real polynomials, even after complexification of the coordinates.
plus(a,b) = (a[1]+b[1],a[2]+b[2])
times(a,b) = (a[1]*b[1]-a[2]*b[2],a[1]*b[2]+a[2]*b[1])
bar(a) = (a[1],-a[2])
gram(a,b) = reduce(plus,(times(u,bar(v)) for (u,v) in zip(a,b)))
@var x[1:(orbit_mode ? 14 : 25)] s e[1:20] lam[1:(vacuum_mode ? 12 : 6)] d root2 root6
const piv = (2,2,1)
function fixed_entry(i,j)
    if orbit_mode
        (i==4 || j==4) && return (Int(i==j),0)
        i<=2 && j==piv[i] && return (1,0)
    elseif i<=3 && j==piv[i]
        return (1,0)
    end
    nothing
end
function unpack(x)
    k=0
    map(CartesianIndices((4,4))) do I
        i,j=Tuple(I)
        fixed=fixed_entry(i,j)
        isnothing(fixed) || return fixed
        u=x[k+=1]
        i==1 && j==4 && return (u,0)
        (u,x[k+=1])
    end
end
function pack(V)
    out=Float64[]
    for j in 1:4, i in 1:4
        isnothing(fixed_entry(i,j)) || continue
        push!(out,real(V[i,j]))
        i==1 && j==4 && continue
        push!(out,imag(V[i,j]))
    end
    out
end
M=unpack(x)
# Read the displayed decimal numbers exactly via a common radix 10^9.
source=read(joinpath(@__DIR__,"candidate_targets.json"),String)
section=match(r"\"B\"\s*:\s*\{(.*?)\"first_pass_best\""s,source).captures[1]
strings=[m.captures[1] for m in eachmatch(r"np\.float64\(([-0-9.]+)\)",section)]
const Bexact = [parse(BigInt,replace(v,"."=>"")) // big(10)^length(split(v,".")[2]) for v in strings]
@assert length(Bexact)==20
function decpoly(str)
    digs=split(str,".")[2]
    @assert length(digs)<=27 && abs(parse(Float64,str))<1
    z=rpad(digs,27,'0')
    a,b,c=[parse(Int,z[k:k+8]) for k in (1,10,19)]
    (startswith(str,"-") ? -1 : 1)*d*(a+d*(b+d*c))
end
target=decpoly.(strings)
basis=[(i,j,3-i-j) for i in 3:-1:0 for j in (3-i):-1:0]
stored_basis=[Tuple(parse.(Int,m.captures)) for m in eachmatch(r"\[\s*(\d+),\s*(\d+),\s*(\d+)\s*\]",section)]
@assert basis==stored_basis
amplitude=Expression[]
for n in basis
    terms=[]
    for cols in Iterators.product(ntuple(_->1:4,4)...)
        count(==(4),cols)==1 && all(count(==(j),cols)==n[j] for j in 1:3) || continue
        push!(terms,foldl(times,(M[i,cols[i]] for i in 1:4)))
    end
    weight=prod(factorial.(n))
    w=weight==1 ? 1 : weight==2 ? root2 : root6
    append!(amplitude,[w*u for u in reduce(plus,terms)])
end
v=[gram(M[i,:],M[4,:]) for i in 1:3]
C=Expression[]
Cs=Expression[]
for (i,j) in ((1,2),(1,3),(2,3))
    normal=times(v[i],bar(v[j]))
    append!(Cs,normal)
    append!(C,plus(gram(M[i,:],M[j,:]),map(y->fixed_s ? 0 : s*y,normal)))
end
if vacuum_mode
    for z in v
        append!(C,z)
    end
end
aux=[10^9*d-1,root2^2-2,root6^2-6]
coords=fixed_s ? x : [x;s]
if inverse_mode
    vars=[coords;d;root2;root6]
    eqs=[amplitude-target;C;aux]
else
    # L = ||A-B||^2/2 + lam' C. Residual lifting avoids expanding squared quartics.
    lag=sum(e.*amplitude)+sum(lam.*C)
    vars=[coords;e;lam;d;root2;root6]
    eqs=[differentiate(lag,coords);amplitude-target-e;C;aux]
end
F=System(eqs;variables=vars)
baseaux=[1e-9,sqrt(2),sqrt(6)]
at(A,vs,vals)=real.(ComplexF64.(evaluate(A,vs=>vals)))
function initial(V,s0)
    z=pack(V)
    point=fixed_s ? z : [z;s0]
    inverse_mode && return [point;baseaux]
    vacuum_mode && return [point;zeros(20+12);baseaux]
    avars=[x;root2;root6]
    aval=[z;baseaux[2:3]]
    err=at(amplitude,avars,aval)-Float64.(Bexact)
    J=at(differentiate(amplitude,x),avars,aval)
    K=at(differentiate(C,x),coords,point)
    mult=transpose(K) \ (-transpose(J)*err)
    [point;err;mult;baseaux]
end
function haarstart()
    sizeU=vacuum_mode ? 4 : 5
    U=Matrix(qr(randn(ComplexF64,sizeU,sizeU)).Q)
    V=copy(U[1:4,1:4])
    for i in 1:3
        V[i,:] ./= V[i,piv[i]]
    end
    V[:,4] .*= cis(-angle(V[1,4]))
    amplitudes=at(amplitude,[x;root2;root6],[pack(V);baseaux[2:3]])
    scale=norm(amplitudes)
    V[4,:] ./= scale
    initial(V,vacuum_mode ? 0.0 : scale^2/abs2(U[4,5]))
end
println("mode=",mode," variables=",length(vars)); flush(stdout)
if mode=="sparse"
    # Each chosen segment lies inside its equation's Newton polytope. Monotonicity
    # of mixed volume bounds the polyhedral start count from below by |det(D)|.
    supports,_=ModelKit.support_coefficients(F)
    function segment_bound(supports)
        n=length(supports)
        supp=[Matrix{Float64}(A) for A in supports]
        best=0.0
        witness=zeros(Int,n,n)
        for attempt in 1:40
            D=zeros(n,n)
            normals=zeros(n,n)
            order=sortperm([log(size(A,2))+.5rand() for A in supp])
            for (k,i) in enumerate(order)
                Q=view(normals,:,1:k-1)
                direction=randn(n)
                direction-=Q*(Q'*direction)
                projections=supp[i]'*direction
                lo,hi=argmin(projections),argmax(projections)
                D[i,:]=supp[i][:,hi]-supp[i][:,lo]
                vec=D[i,:]-Q*(Q'*D[i,:])
                norm(vec)>1e-7 || break
                normals[:,k]=vec/norm(vec)
            end
            rank(D)==n || continue
            for sweep in 1:6, i in randperm(n)
                projections=supp[i]'*inv(D)[:,i]
                lo,hi=argmin(projections),argmax(projections)
                if projections[hi]-projections[lo]>1.000001
                    D[i,:]=supp[i][:,hi]-supp[i][:,lo]
                end
            end
            score=abs(det(D))
            if score>best
                best=score
                witness=round.(Int,D)
            end
        end
        # Only the choice of segments used floating arithmetic.
        for (i,A) in enumerate(supports)
            points=Set(Tuple(p) for p in eachcol(A))
            @assert any(Tuple(Int.(p)+witness[i,:]) in points for p in eachcol(A))
        end
        abs(det(Rational{BigInt}.(witness)))
    end
    println("certified binomial segment determinant ",segment_bound(supports))
    exit()
end
if mode=="degrees"
    # Fix the coefficient field, then group the four rows, s, and the linear
    # KKT variables. Read partial degrees from the symbolic monomial supports.
    groups=[Int[] for _ in 1:4]
    for j in 1:4, i in 1:4, part in M[i,j]
        part isa Variable || continue
        push!(groups[i],only(findall(==(part),vars)))
    end
    push!(groups,[26],collect(27:52))
    caps=Tuple(length.(groups))
    @assert sum(caps)==52
    supports,_=ModelKit.support_coefficients(F)
    coeff=Dict(ntuple(_->0,6)=>big(1))
    for support in supports[1:52]
        ds=[maximum(vec(sum(support[idx,:],dims=1))) for idx in groups]
        updated=empty(coeff)
        for (powers,val) in coeff, k in eachindex(groups)
            (ds[k]==0 || powers[k]==caps[k]) && continue
            nxt=Base.setindex(powers,powers[k]+1,k)
            updated[nxt]=get(updated,nxt,big(0))+val*ds[k]
        end
        empty!(coeff);merge!(coeff,updated)
    end
    println("group dimensions ",caps," multihomogeneous coefficient ",coeff[caps])
    exit()
end
if mode=="all"
    # Includes all finite isolated endpoints accessible using the chosen affine chart.
    # Positive-dimensional components, base locus and chart boundaries require separate analysis.
    degrees=HC.ModelKit.degree.(eqs)
    count=prod(big.(degrees))
    println("total degrees ",degrees,"\nclassical paths ",count); flush(stdout)
    # BigInt indices permit reproducible batches even when length overflows Int64.
    # j=0,...,count-1 enumerates every start. No finite batch implies completeness.
    offset=parse(BigInt,get(ARGS,2,"0"))
    batch=parse(Int,get(ARGS,3,"0"))
    @assert batch>=0 && 0<=offset && offset+batch<=count
    batch==0 && exit()
    G=System([vars[k]^degrees[k]-1 for k in eachindex(vars)];variables=vars)
    function start_at(index)
        tuple=ComplexF64[]
        for degree in degrees
            index,remainder=divrem(index,degree)
            push!(tuple,cispi(2*Int(remainder)/degree))
        end
        tuple
    end
    starts=[start_at(offset+i) for i in 0:batch-1]
    R=solve(G,F,starts;gamma=cis(0.7381),seed=UInt32(76193),threading=false,compile=false,show_progress=false)
    println(R)
    for pr in path_results(R)
        println("index ",offset+path_number(pr)-1," return=",pr.return_code)
    end
    S=solutions(R)
    if !isempty(S)
        cc=certify(F,S;threading=false,extended_certificate=true,show_progress=false)
        println(cc)
        for sc in certificates(cc)
            is_certified(sc) && is_real(sc) || continue
            z=certified_solution_interval_after_krawczyk(sc)
            println("signed s=",real(z[26])," sqrt2=",real(z[end-1])," sqrt6=",real(z[end]))
        end
    end
    exit()
end
@var h[1:length(eqs)]
H=System(eqs-h;variables=vars,parameters=h)
FI=HC.ModelKit.InterpretedSystem(F)
n=(mode=="search" || vacuum_mode) ? parse(Int,get(ARGS,2,"16")) : 1

counts=Dict{String,Int}()
record(k)=(counts[k]=get(counts,k,0)+1)
for trial in 1:n
    seed=(mode=="search" || vacuum_mode) ? haarstart() : initial(orbit_mode ? orbit_seed : seed_rows,0.)
    shift=FI(seed)
    # A complex scalar detour for inverse searches avoids real fold collisions.
    p0=ComplexF64.(shift)
    if mode=="search"
        mid=(.48+.29im)*p0
        firstleg=solve(H,[seed];start_parameters=p0,target_parameters=mid,
                         threading=false,compile=false,show_progress=false)
        if isempty(solutions(firstleg))
            record("first leg without simple endpoint");continue
        end
        seed=only(solutions(firstleg));p0=mid
    end
    R=solve(H,[seed];start_parameters=p0,target_parameters=zeros(length(eqs)),
            threading=false,compile=false,show_progress=false)
    n==1 && println("trial ",trial," ",R)
    S=solutions(R)
    if isempty(S)
        record("target "*string(only(path_results(R)).return_code));continue
    end
    # Certify the integer-coefficient system itself, without the path perturbations.
    cert=certify(F,S;threading=false,extended_certificate=true,max_precision=384,show_progress=false)
    sol=only(certificates(cert))
    n==1 && println(cert)
    if !is_certified(sol) || !is_real(sol)
        record(!is_certified(sol) ? "uncertified" : is_complex(sol) ? "certified nonreal" : "unclassified reality")
        continue
    end
    I=certified_solution_interval_after_krawczyk(sol)
    t=[real(I[i,1]) for i in 1:length(vars)]
    @assert t[end-1]>0 && t[end]>0
    if !fixed_s
        side=t[26]>0 ? "positive" : t[26]<0 ? "negative" : "undecided"
        record("certified real s "*side)
        println("trial ",trial," signed s = ",t[26])
    else
        record("certified real")
    end
    if !inverse_mode
        er=t[length(coords)+1:length(coords)+20]
        normB=sum(a^2 for a in Bexact)
        println("trial ",trial," normalized infidelity = ",sum(u^2 for u in er)*denominator(normB)/numerator(normB))
        if boundary_mode
            # Normal derivative from the constrained envelope theorem.
            cs=System(Cs;variables=x)
            terms=HC.ModelKit.evaluate(cs, t[1:25])
            lbs=t[46:51]
            println("inward derivative = ",2sum(lbs.*terms)*denominator(normB)/numerator(normB))
        end
    end
    if (mode!="search" && !vacuum_mode) || (mode=="search" && t[26]>0) || (vacuum_mode && trial==1)
        println("root midpoint = ",solution_approximation(sol))
    end
    flush(stdout)
end
println("paths attempted ",n," outcome counts ",sort(collect(counts);by=first))
