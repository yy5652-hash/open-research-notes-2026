"""Interval enclosure of E_R(rho_GH), p=1/2, P=3/10.
The Krawczyk box of krawczyk_gh.py (centre = 80-digit Newton point, radius 1e-40) contains the exact parameters x* of a CSS sigma*.
The saved centres are rounded to 50 digits, so the box [saved centre ± 2e-40] contains the certified box.
E_R = S(rho||sigma*) = -S(rho) - Tr rho ln sigma*, with S(rho) = ln 2 (eigenvalues 1/2, 1/2):
E_R = -ln2 - (1/2) ln R1 - (1/2)[ ln N1 <psi|u1>^2 + ln N2 <psi|u2>^2 ],  u1 = (cos th, sin th), u2 = (-sin th, cos th)."""
import json, mpmath as mp
mp.mp.dps = 80; iv = mp.iv; iv.dps = 80
d = json.load(open('krawczyk_gh_out.json'))
assert d['checks']['krawczyk_contained']
B = {k: iv.mpf([mp.mpf(d['components'][k]['mid']) - mp.mpf('2e-40'), mp.mpf(d['components'][k]['mid']) + mp.mpf('2e-40')])
     for k in ['R1', 'N1', 'N2', 'theta']}
a, b = iv.sqrt(iv.mpf(3) / 10), iv.sqrt(iv.mpf(7) / 10)
c, s = iv.cos(B['theta']), iv.sin(B['theta'])
o1 = (a * c + b * s)**2; o2 = (-a * s + b * c)**2
E = -iv.log(iv.mpf(2)) - iv.log(B['R1']) / 2 - (iv.log(B['N1']) * o1 + iv.log(B['N2']) * o2) / 2
out = dict(ER_lower=mp.nstr(E.a, 45), ER_upper=mp.nstr(E.b, 45), width=mp.nstr(E.delta, 3),
           certified_digits_note='E_R(rho_GH) lies in [ER_lower, ER_upper] rigorously (given correctness of mpmath.iv and of the Krawczyk certificate)')
print(json.dumps(out, indent=1)); json.dump(out, open('ree_interval_gh_out.json', 'w'), indent=1)
