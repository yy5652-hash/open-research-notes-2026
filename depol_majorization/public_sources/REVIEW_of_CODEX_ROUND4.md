# CODEX_ROUND4 独立审稿

> 公开副本。此评审由 AI 生成。评审中的行号对应原始工作稿。公开版定理、文献归属与修订见[研究说明](../PUBLIC_NOTE.md)。

**主定理 VALID。** 四量子比特全输入、全秩区间 $[2/3,4/3]$、五和六量子比特的指定秩、任意维数两次使用的完整 CPTP 区间，以及局部正交分支定理均成立。式（4）成立。第 60 行关于“最难投影”的说法须限定为逐个固定投影的渐近陈述。新颖性暂定。

## 逐行判定

行号指 [CODEX_ROUND4.md](CODEX_ROUND4.md)。[原问题](../PUBLIC_NOTE.md#problem) 与稿件的信道、参数和降序前缀约定一致。原工作记录 第 47–51 行的结果范围与下列判定一致。本目录没有 `PROOF*.md`。旧稿核对限于本轮引用的第三轮结论及审稿。

- **第 1–9 行 · VALID。** 第三轮严格性须取 $0<\epsilon<\epsilon_n$，其中距离由最大乘积重叠定义。乘积态的 $W_n$ 谱为 $n,1^{[n]},0^{[2^n-n-1]}$，正部迹取等 $n-1$。第三轮的二阶上界仍适用于这个定义。GitHub 附录的 Schmidt 小块先给出 $I-Z_A$ 的特征值 $1,1-\lambda_i-\lambda_j$，等价于第三轮使用的 $Z_A$ 谱。两侧联合做 $I/2$ 阈值比较是第三轮所述增量。三次使用的旧新颖性撤回正确。 [第三轮审稿](REVIEW_of_CODEX_ROUND3.md) · [GitHub 固定版本附录](https://github.com/Steve11ex/compatible-spin-alignment/blob/83ebc86e8da0b02e2aec902b83914976d8cd87f6/paper/main.tex#L292-L311) · [Song–Chen Proposition 3](https://arxiv.org/html/2603.25410v1#S3)
- **第 13–22 行 · VALID。** 缩放后单站映射为 $\operatorname{Tr}(\cdot)I+x\,\operatorname{id}$，张量展开给出 $R_j$。乘积字符串有 $n-w$ 个零，故层值为 $\binom{n-w}{j}$。单站边缘的独立纯态凸分解使每个纯态元组的嵌入和与参考局部酉等谱。对每个四站边缘施加的是整个四站的转置与酉共轭，故正性成立。展开中的每个 $j$ 站项有符号 $(-1)^j$、重数 $\binom{n-j}{4-j}$。乘积参考上的翻转和计数四个指定一位，给出 $\binom w4$。亦复核了 GitHub 两体层的关键步骤。三种配对给 $K_k\le3k+3$，四站翻转及单站 Pauli 平均给 $R_2\ge R_1-I$，有序谱截断给 $\operatorname{Tr}(I-R_2)_+\le5$。总迹 24 再给 $K_k\le k+13$，三界的最小值恰是参考前缀。 [GitHub 两体层引理](https://github.com/Steve11ex/compatible-spin-alignment/blob/83ebc86e8da0b02e2aec902b83914976d8cd87f6/paper/main.tex#L130-L153)
- **第 24–38 行 · VALID。** $s=x^3/(n-3)$ 消去 $R_3$，唯一可能变负的系数为 $x[1-x^2(n-1)(n-2)/6]$。在指定区间内，式（2）的各参考层共享 Hamming 权重降序，故各层 Ky Fan 上界可在同一产品前缀相加。四站时 $F_4(P)$ 仅在 $1111$ 非零，参考的前 15 项避开这一项，包括 $x=0$ 的并列情形。满秩直接用信道保迹。对 $L(B)=\operatorname{Tr}(B)I-B$，逐项代入得 $D_{2-p,2}L=D_{p,2}$。$L^{\otimes n}$ 是全局转置加酉共轭，任何混合态仍为态，任意纯乘积参考翻转后仍有相同输出谱。因此两侧端点均包含。
- **第 42–49 行 · VALID。** 式（3）的下界包含 $R_j(P)$ 对 $j\ge4$ 的全部非零支撑，上界避开 $F_4(P)$，故只需所选秩的 $R_2$ 界。这个充分条件在 $n\ge8$ 没有可用秩。五站中每对出现 $\binom32=3$ 次，四站提升到五站把每个特征值重数加倍。第 6、16 前缀为 24、42，乘 $5/3$ 分别为 $40=10+5\cdot6$ 和 $70=40+10\cdot3$。秩 16 已包含三体及以上所有参考支撑，故原展开在 $p\le1$ 即可使用，随后用翻转覆盖 $p>1$。$p=0$ 时输出就是输入，纯参考显然主序它。
- **第 50–51 行 · VALID。** 六站的 15 个完美匹配中每条边出现三次。每个纯化后的匹配由三个不交叠的二站投影组成，单个投影的重数是 1 和 3，故谱和秩 22 前缀分别为 $3^{[1]},2^{[9]},1^{[27]},0^{[27]}$ 与 $3+18+12=33$。乘五恰好给 $15+6\cdot10+15\cdot6=165$。分成两个三站块有 $\binom63/2=10$ 种，固定边与其块内第三站有四种选择。两块均满足 Song–Chen 的等权三站界。若两谱分别由 $B,C$ 双随机作用得到，则 $(B\otimes C)(a_*\otimes\mathbf1+\mathbf1\otimes b_*)=a\otimes\mathbf1+\mathbf1\otimes b$。参考和谱的秩 42 前缀为 $6+24+24+18+18=90$，乘 $10/4$ 得 $225=165+20\cdot3$。秩 42 包含三体及以上所有参考支撑，端点理由与五站相同。 [Song–Chen Proposition 3](https://arxiv.org/html/2603.25410v1#S3)
- **第 53–55 行 · VALID。** 非负保留率下任意 $d,n$ 的各边缘算符范数至多一，产品真空同时达到层范数。$p=0$ 由秩一参考直接得到。四站秩 $k\ge5$ 已包含三体和四体参考的正支撑，对这些层可直接用迹。这里真正剩余的是 $0<p<2/3$ 的 $k=2,3,4$，以及独立的均匀三体层问题。
- **第 55–60 行 · VALID WITH FIXES。** 式（4）是正确的充要形式，须对给定 $x,k$ 的所有秩 $k$ 投影成立。三项缺口的系数除以 $x^3$ 后恰为 $x^{-2}-1,\ 1+x^{-1},\ 1+x$，并带正号的翻转迹。把第 60 行改为“对固定 $E$，若 $\delta_4>0$，右端随 $x$ 发散，因此只有 $\delta_4=0$ 的固定投影留下非平凡极限约束”。若把原句理解成有限 $x$ 可只检查含输入向量的投影，该推论 **INVALID**。致命步骤是先固定 $E$ 取极限，再用它缩减有限 $x$ 的投影优化。取 $x=2,\ k=2$，输入 $|00\rangle\otimes(\sqrt3|00\rangle+|11\rangle)/2$。后两站缩放后的分支块为 $\left(\begin{smallmatrix}7&\sqrt3\\ \sqrt3&3\end{smallmatrix}\right)$，补块特征值为 $3,3$。前两站的输出谱为 $9,3,3,1$。四站前两级特征值是 $9(5+\sqrt7)$ 与 27。每个最大化投影都漏掉分支块的低特征方向，而输入在该方向上有非零分量。
- **第 64–72 行 · VALID。** 不同分支字符串每站都不同，交叉基元因迹为零仅乘 $x^n$。分支块对角线为 $1+c|v_a|^2$，因而式中 $\Delta$ 的迹和非对角线正确。正 $x$ 时 $c\ge x^n$。负 $x=-t$ 时 $a_0=1-(1-t)^n\ge t\ge t^n$。偶数 $n$ 用 $vv^\dagger\preceq L\Lambda$ 和 $(L-1)t^{n-1}\le(d-1)/d$ 得 $-\Delta\succeq0$；奇数 $n$ 的两个项直接半正定。半定符号与等迹给出分支块相对单分支的主序，负 $c$ 时单分支的最低特征值为 $1+c$。补块是等谱产品补块的凸组合，直和的前缀变分式合并两块。协变性与凸性处理局部换基和混合。$p=0$ 的纯态比较取等。
- **第 74 行 · VALID。** 纯两站输入总有 Schmidt 分解，两个局部正交基可以分别变换，凸性随即覆盖混合态。对于任意正交分支纯态，每个真子集边缘与退相干分支混合相同。$x\ge0$ 时这些层合在一起就是对应产品层之和的凸组合，全体层 $x^n\rho$ 由秩一主序，产品分支上的两个贡献共享降序基，故末句的替代论证成立。

## 精确复跑与独立数值检查

**第 78 行 · VALID。** 使用 `nice -n 10 python -B` 调用四个精确检查脚本，均以退出码 0 完成。系统返回 `nice: setpriority: Operation not permitted`，因此要求的优先级调整没有生效。独立检查进程观测到继承的 nice 值为 15。

| 脚本 | 复跑结果 |
|---|---|
| `verify_exact.py` | 64 个基元恒等式、标量多项式和校准谱通过 |
| `check_round2.py` | 249 个有理权重通过；49,184 个数值配对的最大秩超额 $1.29\times10^{-14}$ |
| `check_round3.py` | 50 个有理带符号秩检查及该脚本的数值批次通过 |
| `check_round4.py` | 135 个 Pauli 系数检查，450 个四站、6 个五站、6 个六站、150 个两次使用非满秩检查，15 个分块检查通过。四站循环另含 15 个负保留率翻转矩阵恒等式 |

四站脚本的矩阵为整数实对称矩阵。移位特征多项式全实根，去掉零根后 Descartes 符号变号数等于正实根数，常数端连续零系数记录移位点的根重数。二分得到逐根上、下界，前缀上界同时可用总迹减尾部下界收紧。此处的精确性针对有限样本。四站符号恒等式仅用实输入，五、六站各只用一个固定纯态，且较大块的精确网格未命中 $p_n$ 的非有理端点。

独立检查从 Weyl 随机酉表示构造信道，单站单位酉权重 $1-p+p/d^2$，其余酉权重 $p/d^2$。逐站收缩算符张量，用 Hermitian 对角化比较排序后的输出前缀。产品参考也经同一信道计算，并与显式张量谱交叉校准。脚本使用复稠密纯态、近乘积纯态、混合态和不等权复分支。总计 185,432 个非满秩比较，最大超额 $3.26\times10^{-15}$，最大校准残差 $1.44\times10^{-15}$。其中四站主区间及已证区间外各秩合计 74,520 次，最大超额 $1.17\times10^{-15}$。测试包含主区间两端和 $p=1$、五六站的 $p_n,2-p_n$ 数值端点，以及两次使用 $d=2,3,4,5,7$ 的 CPTP 端点。这是浮点交叉核验。Context7 配额用尽，NumPy 2.5.5 的调用以本机版本和官方 2.5 文档核对。 [NumPy eigvalsh](https://numpy.org/doc/stable/reference/generated/numpy.linalg.eigvalsh.html) · [NumPy einsum](https://numpy.org/doc/stable/reference/generated/numpy.einsum.html)

## 新颖性

**第 80 行 · VALID WITH FIXES。** 本次简查核到的原始材料支持“暂未见同一明确结果”。建议在先例段落补列 GitHub 固定版本第 322–338 行，其中已证明非负保留率下带任意无噪参考、不同维数与参数的两次使用主序。四站翻转恒等式、两体层，以及剩余的三体层归约也都已在该稿明确出现。四站可主张的暂定增量是将正翻转项加到实际信道、在所有非满秩产品前缀上使其消失，并得到明确区间。五、六站可主张的暂定增量是所列分组前缀及信道秩界。 [GitHub 四站结果](https://github.com/Steve11ex/compatible-spin-alignment/blob/83ebc86e8da0b02e2aec902b83914976d8cd87f6/paper/main.tex#L130-L196) · [GitHub 两次使用附录](https://github.com/Steve11ex/compatible-spin-alignment/blob/83ebc86e8da0b02e2aec902b83914976d8cd87f6/paper/main.tex#L322-L338)

arXiv:2609.37240v2 仍将全参数、全块长的精确结论列为猜想，证明了近似主序和移位行列式排序。AIM 1040 当前标记 PARTIAL。Zenodo 的 Wang 原稿已证三量子比特兼容边缘结论；较大系统给出可同时实现边缘替换的判据、fully PPT 情形和素数维局部旋转稳定子态。Zhang PDF 第 3 节称四站均匀权重成立，未指明均匀测度的支撑，也未给出该段尾界如何推出任意态的 $W_4$ 比较。无法从该文本确认它覆盖本轮信道区间或解决均匀三体层。 [arXiv 原问题](https://arxiv.org/html/2609.37240v2#S1) · [AIM 1040](https://github.com/MColbrook/AIM/blob/main/problems/1040-exact-majorization-of-depolarizing-channel-outputs.md) · [Wang Zenodo 原稿](https://zenodo.org/records/23253915) · [Zhang 原稿](https://yuxuanzhang1995.github.io/assets/pdf/agentic/songchen-n4.pdf)

Fujiwara–Hashizumé 已用主序处理正保留率的两次使用。Datta–Ruskai 明确将其引用范围写为正保留系数，另将含负系数的 Schatten 范数结果归于 King。量子比特的负保留率由已知正保留率加全局翻转得到。此次未核到 $d\ge3$ 的负保留率两次使用全秩结论，或一般局部正交分支的负保留率分块证明，优先权仍待确认。 [Fujiwara–Hashizumé](https://doi.org/10.1016/S0375-9601(02)00735-1) · [Datta–Ruskai 第 2.2 节](https://arxiv.org/abs/quant-ph/0505048) · [King](https://arxiv.org/abs/quant-ph/0204172)

<details>
<summary>独立检查的可复跑代码</summary>

```python
import os
import numpy as np

rng = np.random.default_rng(482094)

def normal(shape):
    return rng.standard_normal(shape) + 1j * rng.standard_normal(shape)

def densities(vectors):
    vectors = vectors / np.linalg.norm(vectors, axis=1, keepdims=True)
    return vectors[:, :, None] * vectors[:, None, :].conj()

def generic(d, n, count):
    size = d**n
    dense = densities(normal((count, size)))
    near = normal((32, size)) * np.repeat([1e-2, 1e-5], 16)[:, None]
    near[:, 0] = 1
    factors = normal((24, size, 5))
    mixed = factors @ factors.swapaxes(-1, -2).conj()
    mixed /= np.trace(mixed, axis1=1, axis2=2)[:, None, None]
    return np.concatenate([dense, densities(near), mixed])

def channel(states, p, d, n):
    digits = np.arange(d)
    weyl = np.array([np.roll(np.eye(d), a, axis=0) *
                     np.exp(2j * np.pi * b * digits / d)
                     for a in digits for b in digits])
    weights = np.full(d*d, p/(d*d))
    weights[0] += 1-p
    assert min(weights) >= -1e-15
    superop = np.einsum("m,mik,mjl->ijkl", weights, weyl, weyl.conj())
    tensor = states.reshape((-1,) + (d,)*(2*n))
    for site in range(n):
        axes = (1+site, 1+n+site)
        moved = np.moveaxis(tensor, axes, (-2, -1))
        updated = np.einsum("ijkl,...kl->...ij", superop, moved)
        tensor = np.moveaxis(updated, (-2, -1), axes)
    return tensor.reshape(states.shape)

def check(states, d, n, scenarios):
    size = d**n
    product = np.zeros((1, size), complex)
    product[0, 0] = 1
    states = np.concatenate([densities(product), states])
    checks = 0
    worst = -np.inf
    residual = 0.0
    for p, ranks in scenarios:
        output = channel(states, p, d, n)
        eigs = np.linalg.eigvalsh(output)[:, ::-1]
        local = np.r_[1-p+p/d, np.full(d-1, p/d)]
        analytic = local
        for _ in range(n-1):
            analytic = np.kron(analytic, local)
        residual = max(residual, np.max(abs(eigs[0] - np.sort(analytic)[::-1])),
                       np.max(abs(output - output.swapaxes(-1,-2).conj())),
                       np.max(abs(np.trace(output, axis1=1, axis2=2)-1)),
                       max(0, -eigs.min()))
        indices = np.asarray(ranks) - 1
        gaps = np.cumsum(eigs[1:] - eigs[:1], axis=1)[:, indices]
        checks += gaps.size
        worst = max(worst, gaps.max())
    assert residual < 2e-13 and worst < 2e-13
    print(f"d={d} n={n} states={len(states)-1} cases={len(scenarios)} prefixes={checks} "
          f"worst={worst:.3g} calibration={residual:.3g}")

print("priority", os.getpriority(os.PRIO_PROCESS, 0))
n4_grid = np.unique(np.r_[np.linspace(2/3, 4/3, 21), np.nextafter(2/3, 1),
                         np.nextafter(4/3, 1)])
check(generic(2, 4, 128), 2, 4,
      [(p, range(1, 16)) for p in n4_grid] +
      [(p, [1, *range(5, 16)]) for p in (0, 0.01, 0.2, 0.57, 2/3-1e-8)])
for n, pair in [(5, (6,16)), (6, (22,42))]:
    left = 2 / (2 + np.sqrt(6/((n-1)*(n-2))))
    check(generic(2, n, 40), 2, n,
          [(p, pair) for p in (left, 0.95, 1, 1.1, 2-left)] +
          [(p, pair[1:]) for p in (0, 0.01, 0.3, 0.65, 4/3)])
for d in (2,3,4,5,7):
    end = d*d/(d*d-1)
    check(generic(d, 2, 48), d, 2,
          [(p, range(1, d*d)) for p in (0, 0.03, 0.45, 0.9, 1,
                                        1+0.2*(end-1), 1+0.7*(end-1), end)])
for d, n in ((2,4), (3,3), (3,4), (4,3)):
    end = d*d/(d*d-1)
    vectors = np.zeros((24, d**n), complex)
    words = np.arange(d)*(d**n-1)//(d-1)
    vectors[:, words] = normal((24, d))
    vectors[::3, words[-1]] = 0
    check(densities(vectors), d, n,
          [(p, range(1,d**n)) for p in (0, 0.15, 0.61, 1, (1+end)/2, end)])
```

</details>
