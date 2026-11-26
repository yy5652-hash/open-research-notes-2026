"""Replay the round-eight chain in dependency order, using the round-seven inputs."""
from fractions import Fraction as F
from codex_round8_certify import cover,lower_root
from codex_round8_exchange import bands
from codex_round7_surplus import test as floor_test
from codex_round7_induct import check_rank
from codex_round7_contactgrid import factor
from codex_round8_box import Q,verify
from codex_round8_transfer import interval

def pure(n,t,cut,base,refs):
    t,cut,base=map(F,(t,cut,base))
    floor_test(n,cut,t)
    upper=F('.878' if n==5 else '.995')
    if n==5:
        assert 1-upper**2<=F('.23')
    else:
        w=1-upper**2;small=2*(1-w)/(2+w);r=F(refs[0][1])
        assert t<=r*small and (1-t/small)*(1-w+(1-r)*w/3)>=1-r
    cover(str(n)+' rays',lower_root(1-cut),upper,t,refs,base)

def induct(n,t,previous,sub):
    ok,counts=bands(n,t,previous,True,sub)
    assert ok,(n,t,counts)
    print('EXACT contact induction',n,t,counts,flush=True)

def main():
    pure(5,'.769','.482','.7243',[(0,'.846'),('.51','.769')])
    floor_test(6,F('.375'),F('.737'))
    assert F('.769')*factor(F('.375'))>=F('.737')
    check_rank(6,F('31.5'),F('.7214'),F('.052038'))
    check_rank(7,F('30.5'),F('.7178'),F('.03795'))
    assert min(F('.737')*factor(F('.315')),F('.769')*factor(F('.45')),
               F('.7214')*factor(F('.16')),F('.7178'))>=F('.717')
    verify(Q(103,100),Q(24,25),t=Q(39,50))
    pure(5,'.775','.50','.737',[('.04','.78','1.03'),('.51','.775')])
    floor_test(6,F('.387'),F('.7405'))
    assert F('.775')*factor(F('.387'))>=F('.7405')
    pure(6,'.737','.375','.717',[(0,'.771'),('.39','.737')])
    induct(7,'.71933','.737',300)
    pure(6,'.739','.382','.71933',[(0,'.775'),('.40','.739')])
    prev='.739'
    for n,t in [(7,'.72033'),(8,'.70862'),(9,'.7008')]:
        induct(n,t,prev,600);prev=t
    floor_test(5,F('.5545'),F('.7932'))
    floor_test(5,F('.585'),F('.8035'))
    interval(Q(171,200),Q(439,500),Q(7,10),Q(2,5))
    cover('tube','.632','.878','.7932',[(0,'.865'),('.5904','.8035'),('.23','.7932')],'.7243')
    cover('equal endpoint','.632','.878','.7932',
          [(0,'.853'),('.6',F(67975,84006)),('.23','.7932')],'.7243',F(2,3))

if __name__=='__main__':main()
