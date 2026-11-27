"""Generate outward-rounded graph constraints for a purity and mean-diagonal cell."""
from fractions import Fraction as Q
from codex_round2_spectral import BASE, LINEAR, CUBIC, sqrt_upper
from codex_rank3_certificate import exp_bounds_nonnegative

B = 128
D = Q(5,4)


def ceil(x):
    return -((-x)//1)


def constraints(s0,s1,a,b):
    # d_i in [1,D], a <= mean(d_i) <= b.
    smallest = max(Q(1),5*a-4*D)
    # sqrt(x*y) >= m + .47*(x+y-2m) for m <= x,y <= 5/4.
    pair = smallest+Q(47,100)*max(Q(0),5*a-3*D-2*smallest)
    rows = (Q(5,2)+sqrt_upper((D/2-Q(1,4))*(s1-25))-smallest)/pair
    total = (s1/2-5*a)/(2*pair)
    v=(s0-25)/100
    fine = BASE*exp_bounds_nonnegative(v*(LINEAR-CUBIC*sqrt_upper(v)),20)[0]
    raw_cap = Q(5,2)+sqrt_upper((D/2-Q(1,4))*(s1-25))
    fine=max(fine,Q(113,10)*exp_bounds_nonnegative(16*v+25*v*v,20)[0])
    return (ceil(rows*B),ceil(total*B), (fine/b**5*B**5)//1,
            ceil(raw_cap*B),ceil(s1/2*B), ((5*a-5)*4096)//1,ceil(B*sqrt_upper(s1-25)/2), (fine*B**5)//1)

def triple_floors():
    n=6
    t=Q(5,2)
    linear=n*n/(2*t)+(4+n)*(n/t)**2/40
    cubic=Q(3,5)*(n**3/(6*t*t)+(4+n)*(n/t)**3/180)
    base=Q(60480)/exp_bounds_nonnegative(Q(11),80)[1]
    assert linear>Q(3,2)*cubic
    out=[]
    for j in range(49):
        x=Q(j,16)
        lower=None
        for k in range(25):
            a=1+Q(k,100); b=a+Q(1,100)
            s=6+4*x+(2+Q(188,100)*max(0,x-1))*3*(a-1)
            v=max(Q(0),s/36-Q(1,4))
            f=base*exp_bounds_nonnegative(v*(linear-cubic*sqrt_upper(v)),18)[0]/b**3
            w=min(v,Q(3,8))
            f=max(f,exp_bounds_nonnegative(8*w+5*w*w,18)[0]/b**3)
            lower=f if lower is None else min(lower,f)
        out.append(int(max(1,lower)*B**3))
    return out


def run():
    from pathlib import Path
    from subprocess import PIPE,Popen,run
    from tempfile import TemporaryDirectory
    import os
    root=Path(__file__).resolve().parent
    with TemporaryDirectory(prefix='.round4-',dir=root) as temp:
        env=dict(os.environ,TMPDIR=temp)
        program=Path(temp)/'check'
        run(['clang++','-O3','-std=c++17',str(root/'codex_round4_graph.cpp'),'-o',program],
            env=env,check=True,timeout=60)
        with Popen([program],stdin=PIPE,stdout=PIPE,text=True,bufsize=1) as proc:
            proc.stdin.write(' '.join(map(str,triple_floors()))+'\n')
            proc.stdin.flush()
            cells=visits=0
            for n in range(200,216):
                left,right=Q(n,8),Q(n+1,8)
                band_boxes=0
                for j in range(10):
                    stack=[(left,right,1+Q(j,40),1+Q(j+1,40),0)]
                    while stack:
                        s0,s1,a,b,k=stack.pop()
                        values=constraints(s0,s1,a,b)
                        proc.stdin.write(' '.join(map(str,(cells,*values)))+'\n')
                        proc.stdin.flush()
                        answer=proc.stdout.readline().split()
                        if not answer:raise RuntimeError('graph checker exited')
                        if answer[-3]=='1':
                            cells+=1;visits+=int(answer[-2]);band_boxes+=int(answer[-2])
                            continue
                        if k>=7:raise ArithmeticError((s0,s1,a,b,answer))
                        if k%2==0:
                            m=(a+b)/2
                            stack.extend([(s0,s1,a,m,k+1),(s0,s1,m,b,k+1)])
                        else:
                            m=(s0+s1)/2
                            stack.extend([(s0,m,a,b,k+1),(m,s1,a,b,k+1)])
                print(f'graph band [{left},{right}] boxes {band_boxes}',flush=True)
            proc.stdin.close()
            assert proc.wait(timeout=10)==0
            print('total parameter cells / graph boxes in accepted cells',cells,visits)


if __name__=='__main__':
    run()
