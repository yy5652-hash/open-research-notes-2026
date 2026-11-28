"""Replay the nonreciprocal roots with joint orientation and source caps."""
from pathlib import Path
from subprocess import run
from tempfile import TemporaryDirectory

root = Path(__file__).resolve().parent
original = (root / "verify_codex_round9.cpp").read_text()
anchor = "    return 3*(d8+2*std::min(total,unordered))<14*Q;"
assert original.count(anchor) == 1
replacement = r"""
    if (3*(d8+2*std::min(total,unordered))<14*Q) return true;
    I caps[5];
    for (int i=0; i<5; ++i)
        caps[i]=2*up(x[i].h*(data[i].s.h-absmin(v[i])));
    auto row_bound = [&](int i) {
        I first=0, second=0, sum=0;
        for (I w : weight[i]) {
            sum+=w;
            if (w>first) {second=first; first=w;}
            else second=std::max(second,w);
        }
        if (v[i].l>0 || v[i].h<0) sum=first+second;
        return std::min(sum,caps[i]);
    };
    auto closes = [&](auto&& self,int start)->bool {
        I bound=0;
        for (int i=0; i<5; ++i) bound+=row_bound(i);
        if (3*(d8+2*bound)<14*Q) return true;
        for (int k=start; k<25; ++k) {
            int i=k/5, j=k%5;
            if (i>=j || !weight[i][j] || !weight[j][i]) continue;
            I forward=weight[i][j], reverse=weight[j][i];
            weight[i][j]=0;
            bool left=self(self,k+1);
            weight[i][j]=forward;
            if (!left) return false;
            weight[j][i]=0;
            bool right=self(self,k+1);
            weight[j][i]=reverse;
            return right;
        }
        return false;
    };
    return closes(closes,0);
"""
with TemporaryDirectory(dir=root) as work:
    source = Path(work) / "certificate.cpp"
    binary = Path(work) / "certificate"
    source.write_text(original.replace(anchor, replacement))
    run(["c++", "-std=c++17", "-O3", "-fsanitize=undefined",
         "-fno-sanitize-recover=all", str(source), "-o", str(binary)],
        check=True, timeout=120)
    for support in (4, 5):
        print("support", support, flush=True)
        run([str(binary), str(support), "25000000"], check=True, timeout=480)
