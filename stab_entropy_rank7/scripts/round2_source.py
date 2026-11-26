"""Read the pinned public archive in memory. No remote code is executed."""
from fractions import Fraction
from hashlib import sha256
from io import BytesIO
from pathlib import Path
import re
from urllib.request import urlopen
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]
COPY = ROOT/'prior_claim_github'
REV = (COPY/'HEAD_SHA.txt').read_text().strip()
ARCHIVE = 'reproduction/rank-seven-reproduction-v5.zip'
MANIFEST = {name: digest for digest, name in
            (line.split(maxsplit=1) for line in (COPY/'SHA256SUMS_remote.txt').read_text().splitlines())}


def digest(b):
    return sha256(b).hexdigest()


if __name__ == '__main__':
    url = f'https://raw.githubusercontent.com/heming-xiao/rank-seven-stabilizer-entropy/{REV}/{ARCHIVE}'
    with urlopen(url, timeout=30) as response:
        data = response.read()
    assert digest(data) == MANIFEST[ARCHIVE]
    outer = ZipFile(BytesIO(data))
    for entry in outer.read('SHA256SUMS.txt').decode().splitlines():
        expected, name = entry.split(maxsplit=1)
        assert digest(outer.read(name)) == expected
    assert outer.read('paper/rank7_submission.tex') == (COPY/'rank7_submission.tex').read_bytes()
    lean = ZipFile(BytesIO(outer.read('lean-v5.zip')))
    for name, term in [('Rank7FullLocalUnitaryOrbit', 'theorem localUnitaryRepresentative'),
                       ('Rank7CertifiedSchmidtOrbit', 'theorem normalizedLocalUnitaryMinimum'),
                       ('Rank7FullSpectrumCertified', 'ofUpper UpperPointFrozen.proved'),
                       ('Rank7PhysicalPairedReduction', 'def purity'),
                       ('Rank7RectangularPairedReduction', 'def computationalFrame')]:
        lines = lean.read('src/'+name+'.lean').decode().splitlines()
        print(name, next(i for i, line in enumerate(lines, 1) if term in line), term)
    ex = ZipFile(BytesIO(outer.read('external/rank-seven-reproduction-v1.zip')))
    cells = []
    for name in ex.namelist():
        match = re.search(r'/upper_fifth_(\d+)_(\d+)_of_(\d+)\.log$', name)
        if not match:
            continue
        lo, hi, den = map(int, match.groups())
        log = ex.read(name)
        assert digest(log) == MANIFEST[name]
        match = re.search(rb'Verified (\d+) exact leaves at depth \d+: old domain (\d+), weighted (\d+), bilinear (\d+)', log)
        n, *parts = map(int, match.groups())
        assert sum(parts) == n and log.strip().endswith(b'exit 0')
        cells.append((Fraction(lo, den), Fraction(hi, den), n))
    cells.sort()
    assert len(cells) == 13 and cells[0][0] == Fraction(9,16) and cells[-1][1] == Fraction(3,4)
    assert all(x[1] == y[0] for x,y in zip(cells,cells[1:]))
    count = sum(c[2] for c in cells)
    assert count == 127384781
    print('upper band: 13 contiguous closed cells; recorded leaves', count)
    print('bundle SHA-256', digest(data), 'lean-v5 SHA-256', digest(outer.read('lean-v5.zip')))
