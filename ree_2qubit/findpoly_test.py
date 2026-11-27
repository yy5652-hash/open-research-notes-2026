"""Evidence test for Theorem 3 (converse) and Theorem 1: search integer polynomials for CSS entries.
Class (b) state (certify_out_chen.json): CSS entries should be algebraic (expect a low-degree polynomial).
rho_ex (certificate_rho_ex.json): Theorem 1+Cor 3 say some entry is transcendental (expect no polynomial found)."""
import json, mpmath as mp
mp.mp.dps = 55
for f in ['certify_out_chen.json', 'certificate_rho_ex.json']:
    S = json.load(open(f))['sigmaA']
    print(f)
    for (i, j) in [(0, 0), (1, 1), (1, 2)]:
        x = mp.mpf(S[i][j])
        found = None
        for deg in range(1, 7):
            pol = mp.findpoly(x, deg, maxcoeff=10**6)
            if pol: found = (deg, pol); break
        print('  entry', (i, j), mp.nstr(x, 20), '->', found)
