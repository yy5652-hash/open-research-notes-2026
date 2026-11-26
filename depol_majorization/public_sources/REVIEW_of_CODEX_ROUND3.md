# CODEX_ROUND3 独立审稿

> 公开副本。此评审由 AI 生成。评审中的行号对应原始工作稿。公开版定理、文献归属与修订见[研究说明](../PUBLIC_NOTE.md)。

**主定理 VALID。** 式 (1) 给出任意有限 $n,d$ 下、完全退极化点两侧的全输入、全秩精确主序。四量子比特区间 $[46/47,46/45]$ 正确。三个三体层充分条件的数学推导均成立。第 92 行的严格性范围须改为到乘积态集合的距离严格为正。新颖性暂定，尤其应补引 GitHub 稿件已包含的 Schmidt 谱分块。

## 逐项判定

行号指 CODEX_ROUND3.md。定义、参数范围和主序方向与 STATEMENT.md 第 5–14 行一致。STATUS.md 记录的三次使用结论、四量子比特两体层先例和本轮部分结论可相容地成立。本目录没有 PROOF*.md。历史交叉核对使用了本轮援引的 ROUND2 符号反射及其审稿记录。

### 先例及主定理

- **第 1–7 行 · VALID。** 三量子比特 $j=1$ 层可分别对单体边缘作纯态凸分解，每个纯态元组给出局部酉等价的参考。$j=2$ 用 Song–Chen Proposition 3，$j=0,3$ 分别用常数算符和纯态谱。所有参考层在激发数 $w$ 的值是 $\binom{3-w}{j}$，共享降序，故 Ky Fan 次可加性给出正确的加权前缀和。全局转置再作自旋翻转保持态的正性，并在权重 $j$ 上乘 $(-1)^j$，因此 ROUND2 第 60 行的负保留率步骤适用。[Song–Chen Proposition 3](https://arxiv.org/html/2603.25410v1#S3)
- **第 9–13 行 · VALID。** 取 $16\rho=I+\sum_{j=1}^4 T_j$。$8(\rho+\widetilde\rho)=I+T_2+T_4$，$8(\rho-\widetilde\rho)=T_1+T_3$。代入 $I+\sum_j r^j T_j$ 给出文中的每个系数。翻转态的系数在 $0<r<1$ 为负，故无法沿用上一轮的正半定更新论证。四体系统的均匀两体层已有原稿证明。[GitHub 四量子比特两体层](https://github.com/Steve11ex/compatible-spin-alignment/blob/83ebc86e8da0b02e2aec902b83914976d8cd87f6/paper/main.tex#L130-L153)
- **第 17–29 行 · VALID。** $n\ge2$ 时 $j=2$ 项保证 $C_{n,d}$ 严格递增，右侧严格递减，故正根唯一。从 $(d^2-1)t\le C_{n,d}(t)\le(1-t)^{n-1}\le1-t$ 得 $t\le d^{-2}$。CPTP 区间的负端在 $x=-1/d$，故证书处于有效范围。$r=0$ 的输出全相等。$n=1$ 的纯态输出谱均相同。等迹时，负倍数用 $K_k(-H)=K_{d^n-k}(H)-\operatorname{Tr}H$，因而所有秩的主序确实在归一化后等价。
- **第 31–36 行 · VALID。** 局部酉协变性允许各单体边缘同时在各自的因子基中对角化。减去 $km$ 后，截断壳层内的投影权重乘零。$f_x$ 的相邻差为 $(1+x)^l>0$，两种符号下均至少为 $g$。对每个 $u$ 分别应用同一个参考前缀再按 $p_u$ 平均，得 $g\Delta$。
- **第 40–47 行 · VALID。** 张量基元在不同因子贡献 $x$，相同因子贡献 $1+x$ 或 $1$，除以 $x$ 后得 $x^{h-1}(1+x)^c$。对固定的 $z,w$ 且 $h=1$，每个共同输入字符串都以单位权重进入边缘的相应非对角元，故先减去单位系数再换求和顺序是合法的。两个 $a_h$ 界对 $x$ 的正负号都成立。
- **第 49–54 行 · VALID。** 高壳分支对 $I-E$ 的 $z,w$ 主子式与 $\rho$ 的 $u,v$ 主子式用 Cauchy–Schwarz，再用 AM–GM。低壳分支对 $E$ 同样操作，交换所用的两个对角元。因为 $c+h\le m$ 且 $h\ge1$，此时 $c<m$。固定有序 $u,v$ 后，每个被收费的坐标在 $S^c$ 上保留共同输出字符串，因此每一侧的映射在两个分支合起来仍是单射。这个计数也覆盖 $\Delta=0$。
- **第 56–64 行 · VALID。** 距离为 $h$ 的选择数是 $\binom nh(d-1)^h$。两侧各有系数 $1/2$，有序计数无需再乘二。二项式展开 $(1+t+(d-1)t)^n$ 后减掉 $h=0$ 项及 $h=1$ 的常数，恰得 $C_{n,d}$。投影上取最大值得归一化后的谱前缀。四量子比特处 $10181<10648$，且 $p=d/(d+x)$，区间两端换算正确。

### 三体层和辅助结果

- **第 66–68 行 · VALID。** $W_n$ 在参考态上的谱为 $n,1^{[n]},0^{[2^n-n-1]}$。其参考前缀为 $\min(n+k-1,2n)$。正部迹给第一个界，正性和等迹给第二个界。与已知各层同序加权即可得到所列四量子比特输入的全参数信道结论。负保留率用全局自旋翻转，嵌入边缘在同一变换下共轭，谱不变。凸性延伸到这些纯态的凸包。
- **第 72–78 行 · VALID。** 最大乘积重叠为正。逐个因子作复一阶变分，令所有单激发振幅消失。丢弃激发位置会消掉交叉项，丢弃未激发位置可恢复共同的 $0$ 或 $1$，由此得到真空及单激发两种耦合。写左、右共轭为 $e^{-\epsilon J} W e^{\epsilon J}$，一阶项为 $C+[W_0,J]=0$，二阶对角项为 $D+\tfrac12[C,J]$ 的相应块，符号正确。第二次旋转仍有固定的非零块间谱隙。有限维单位球上的一致余项和 $2^n$ 的正部迹 Lipschitz 常数均成立。
- **第 80–91 行 · VALID。** 真空系数为 $-n+\sum_w(n-w)^2q_w/n$。直接单激发块为 $Q_2-I$，$G_w^\dagger G_w$ 对角为 $q_w-(D_w)_{ii}$，非对角与 $Q_w$ 同向，复共轭位置正确。$F_2$ 逐列 Cauchy–Schwarz 给 $Q_2\preceq(n-1)D_2$，故 $2(Q_2-D_2)\preceq 2(1-1/(n-1))Q_2$。高权重项可用 $Q_w$ 上界，末权重项非正。逐权重相减给出的最小保证缺口 $4/[n(n-1)]$ 包含 $n=2$，高块在足够小的 $\epsilon$ 下始终低于阈值 $1$。
- **第 92 行 · VALID WITH FIXES；按字面理解的逐点穿孔球断言 INVALID。** 致命步骤是从“不同于指定的中心乘积态”推出 $\epsilon>0$。任意小角度的 $(\cos\theta\,|0\rangle+\sin\theta\,|1\rangle)\otimes|0\rangle^{\otimes(n-1)}$ 都仍是乘积，正部迹精确等于 $n-1$。将严格性写成 $0<\epsilon=\sqrt{1-\max_{\phi\ {\rm product}}|\langle\phi|\psi\rangle|^2}<\epsilon_n$。乘积态本身取等。第 90 行的不等式和局部主序结论保留。
- **第 94–98 行 · VALID。** 真空块、单激发块和双激发块的权重计数正确，$G_1G_1^\dagger$ 与小 Gram 矩阵共享非零谱。在 $v^\perp$ 上，$s>1/2$ 时 $|z_i|^2\le 1-s$，故 $z^\dagger Dz\le(1-s)+(2s-1)(1-s)$。这和 $s\le1/2$ 的直接界都保证 $A$ 至多有一个正本征值，$B$ 同理。$n-3+2s\ge0$，包括 $n=2$。对 $s<1$，加权和中的最大分量是 $s/2$，其余至多 $1/2$，故 $B\preceq 2(1-s)I$；$s=1$ 时 $B=-vv^\dagger$。两块的正部上界之和为 $n-1$。
- **第 100–108 行 · VALID。** 双站 reduction 展开给出 $Z_A=I_A\otimes\rho_B-U_A\rho^{T_A}U_A^\dagger$。Schmidt 块的迹为 $\lambda_i+\lambda_j$，行列式为零，含退化和零 Schmidt 系数时也成立。式 (106) 来自分别减去 $I/2$ 的正部次可加性。三对互补和中 $a+b,a+c$ 必在 $1/2$ 以上或等于阈值，第三项取 $\max(a+e,b+c)$，两分支的总式由此得出。最后加 $2\rho\succeq0$ 使正部迹增加最多 $2$，可由变分式直接得到。该条件未覆盖任意纯态，文末的更强不等式仍只是一项待证条件。

## 脚本复跑与独立精确检查

使用指定的 python 和命令前缀 **nice -n 10**。系统对优先级调整返回 **setpriority: Operation not permitted**，三个 Python 进程仍正常完成并退出 0。实测 NumPy 2.5.5。

- [verify_exact.py](../scripts/verify_exact.py) 的 64 个基元恒等式、旧证书多项式以及乘积、GHZ、Bell 加旁观位的谱校准均通过。按次数确定的有理节点足以校验相应多项式恒等式。
- [check_round2.py](../scripts/check_round2.py) 的 249 个概率向量最大值为 $37/96$，旧放宽的反例值为 $-5/14$。$6148\times8$ 次 Pauli 信道谱比较的最大上结点及全秩超额分别为 $1.78\times10^{-15}$、$1.29\times10^{-14}$。[search_canonical.py](../scripts/search_canonical.py) 是首轮的浮点扫点器，检查了构造与阈值，未复跑该搜索。
- [check_round3.py](../scripts/check_round3.py) 的 50 个有理投影测试通过。每种维数与符号组合、每个秩只用了一个固定的 Householder 投影，满秩处为单位矩阵。复现 320 个二阶方向、1,563 个单激发态、1,024 个 Schmidt 谱比较（81 个满足条件）、8,192 个四量子比特样本以及六组 $(n,d)$ 的归一化。直接搜索及交替优化的最大超额为 $1.24\times10^{-14}$。第 112 行的数量与结果 **VALID**，有限样本不承担全称证明。第 113 行的工具失败、模型贡献及另一路定性推导属于自报过程，在本次可读材料内未核实。

**独立检查 VALID。** 用标准库从零实现矩阵信道和谱证书，没有导入现有脚本，也没有使用壳层亏损公式。取 $x=m/q$，$m=\pm1$。在未归一化的整数 Gram 输入上逐站应用 $m\,\operatorname{id}+q\,(\operatorname{Tr}_i\,\cdot)\otimes I_i$。得到整数实对称矩阵，精确计算其特征多项式，并用移位后系数的符号变化数计算严格大于测试点的根数。特征根全实，Descartes 计数因此精确，零系数跳过。二分得到每个降序特征值的有理上界，再直接比较前缀和。对 $m=+1$ 另用展开中全替换项给出的谱下界收紧尾部，避免舍入上界误判精确相等。满秩用迹恒等式。乘积参考另由同一个信道实现实际生成并逐项校准。

| $n,d$ | $\lvert x\rvert$ | 非满秩精确比较 |
| --- | ---: | ---: |
| 2, 2 | $1/4$ | 18 |
| 4, 2 | $1/23$ | 90 |
| 5, 2 | $1/37$ | 186 |
| 2, 3 | $1/9$ | 48 |
| 3, 3 | $1/28$ | 156 |
| 2, 4 | $1/16$ | 90 |

共 **588 个非满秩比较及 36 个迹等式通过**。两种符号均包含密集纯态、近乘积纯态及秩至多二的混态。四量子比特样本中，非满秩的最小经认证输出前缀差约为 $7.25\times10^{-8}$。实有理样本检验信道和定理的可证伪实例，普适性来自上面的证明。

## 新颖性 · 2026-11-26

- **第 7 行的撤回 VALID。** arXiv:2609.37240v2 仍以式 (2) 提出一般精确主序猜想，已有近似主序及移位行列式结果。三量子比特的非负保留率结论由 Song–Chen Proposition 3 推出，也直接落在 Haoran Wang 的 Zenodo 定理和 GitHub 的三次使用推论内。$7/16$ 是本地直接证书，优先权未建立。AIM 1040 条目仍标 PARTIAL，其审查文字只讨论 v1，版本状态以 arXiv 为准。[arXiv 原问题](https://arxiv.org/html/2609.37240v2#S1) · [Song–Chen](https://arxiv.org/html/2603.25410v1#S3) · [Wang 存档 TeX](https://zenodo.org/api/records/23253915/files/compatible_marginal_spin_alignment.tex/content) · [GitHub 推论](https://github.com/Steve11ex/compatible-spin-alignment/blob/83ebc86e8da0b02e2aec902b83914976d8cd87f6/paper/main.tex#L123-L128) · [AIM 1040](https://raw.githubusercontent.com/MColbrook/AIM/main/problems/1040-exact-majorization-of-depolarizing-channel-outputs.md)
- **第 114–115 行的优先权判断 VALID WITH FIXES。** 简查 arXiv 的编号与精确主序、高噪声关键词，以及 Zenodo、GitHub 的 compatible-marginal spin alignment。所核到的原稿中未找到同一个一般 $n,d$ 的两侧显式证书。Wang 对较大系统给出所有迭代局部 reduction 算符半正定的判据，推得 fully PPT 情形，另覆盖素数局部维数下的局部旋转稳定子纯态凸包。GitHub 已有四量子比特两体层和三体层的双可分及小局部 Bloch 向量情形。Zhang 的公开页面称均匀权重成立，页面未明确均匀权重的支撑，也未展示对 $W_4$ 正部的推导。有限检索仅支持暂定新颖性。[Wang 原稿](https://zenodo.org/api/records/23253915/files/compatible_marginal_spin_alignment.tex/content) · [GitHub 三体层范围](https://github.com/Steve11ex/compatible-spin-alignment/blob/83ebc86e8da0b02e2aec902b83914976d8cd87f6/paper/main.tex#L165-L196) · [Zhang 公开页面](https://yuxuanzhang1995.github.io/agentic-research/songchen-n4/)
- **Schmidt 条件的推导须补引直接前身。** GitHub 固定版本的附录第 292–310 行已将同一 $I-Z_A$ 化为部分转置的 Schmidt 块。其成对块的特征值直接是 $1,1-(\lambda_i+\lambda_j)$，等价于本轮第 102 行的谱数据。本轮该节可定位的增量是将两侧的谱用 $I/2$ 阈值相加，并借此导出最大 Schmidt 权重不超过 $1/2$ 的条件。在所查原稿中也未见本文给出的统一二阶近乘积缺口或一般 $n$ 单激发证书。这些增量的优先权仍待进一步确认。[GitHub 附录的 reduction 与 Schmidt 分块](https://github.com/Steve11ex/compatible-spin-alignment/blob/83ebc86e8da0b02e2aec902b83914976d8cd87f6/paper/main.tex#L292-L311)

<details>
<summary>独立整数检查的可复现代码</summary>

```python
from functools import lru_cache
from itertools import accumulate
from math import comb
from random import Random

def apply_channel(raw, n, d, m, q):
    size, matrix = len(raw), raw
    for place in range(n):
        stride = d**place
        base = [(i // (d * stride)) * (d * stride) + i % stride for i in range(size)]
        digit = [(i // stride) % d for i in range(size)]
        matrix = [[m * matrix[i][j] + (q * sum(
            matrix[base[i] + z * stride][base[j] + z * stride] for z in range(d)
        ) if digit[i] == digit[j] else 0) for j in range(size)] for i in range(size)]
    return matrix

def charpoly(matrix):
    n = len(matrix)
    columns = list(zip(*matrix))
    coefficients = [1]
    aux = [[int(i == j) for j in range(n)] for i in range(n)]
    for k in range(1, n + 1):
        aux = [[sum(a * b for a, b in zip(row, col)) for col in columns] for row in aux]
        c, remainder = divmod(-sum(aux[i][i] for i in range(n)), k)
        assert remainder == 0
        coefficients.append(c)
        for i in range(n):
            aux[i][i] += c
    assert all(not any(row) for row in aux)
    return coefficients

def upper_eigenvalues(matrix, scale):
    n = len(matrix)
    coeff = charpoly(matrix)
    shifted = [[comb(n-j, i-j) * coeff[j] * scale**j for j in range(i+1)]
               for i in range(n+1)]
    @lru_cache(None)
    def above(a):
        powers = [1]
        for _ in range(n):
            powers.append(powers[-1] * a)
        signs = [c > 0 for row in shifted
                 if (c := sum(v*powers[h] for h, v in enumerate(reversed(row))))]
        return sum(u != v for u, v in zip(signs, signs[1:]))

    lower_start = -1
    upper_start = scale * sum(matrix[i][i] for i in range(n))
    assert above(lower_start) == n and above(upper_start) == 0
    upper = []
    for k in range(1, n+1):
        lo, hi = lower_start, upper[-1] if upper else upper_start
        while hi-lo > 1:
            mid = (lo+hi)//2
            if above(mid) >= k:
                lo = mid
            else:
                hi = mid
        upper.append(hi)
    return upper

rng = Random(47821)
total = 0
for n, d, q in [(2, 2, 4), (4, 2, 23), (5, 2, 37), (2, 3, 9), (3, 3, 28), (2, 4, 16)]:
    assert sum(comb(n,j)*(d**j-1)*q**(n-j) for j in range(2,n+1)) <= (q-1)**(n-1)
    size = d**n
    a = [rng.randint(-8, 8) for _ in range(size)]
    b = [rng.randint(-8, 8) for _ in range(size)]
    near = [1000] + [rng.choice((-1, 1)) for _ in range(size-1)]
    states = [(a,), (near,), (a,b)]
    scale = 2**18
    lowest = 1.0
    for m in (-1, 1):
        ref = sorted([(q+m)**(n-w)*q**w for w in range(n+1)
                      for _ in range(comb(n,w)*(d-1)**w)], reverse=True)
        product = apply_channel([[int(i == j == 0) for j in range(size)]
                                 for i in range(size)], n, d, m, q)
        assert sorted((product[i][i] for i in range(size)), reverse=True) == ref
        assert all(product[i][j] == 0 for i in range(size) for j in range(size) if i != j)
        for vectors in states:
            raw = [[sum(v[i]*v[j] for v in vectors) for j in range(size)] for i in range(size)]
            norm = sum(raw[i][i] for i in range(size))
            output = apply_channel(raw, n, d, m, q)
            upper = upper_eigenvalues(output, scale)
            trace = norm*(d*q+m)**n
            assert sum(ref)*norm == trace and sum(output[i][i] for i in range(size)) == trace
            diff = [r*norm*scale - min(stop, (trace - (size-k)*norm*q**n)*scale if m > 0 else stop)
                    for k, (r, stop) in enumerate(zip(accumulate(ref), accumulate(upper)), 1)]
            assert min(diff[:-1]) >= 0 and len(diff) == size and -size < diff[-1] <= 0, (n,d,m,min(diff[:-1]),diff[-1])
            lowest = min(lowest, min(diff[:-1])/(trace*scale))
            total += size-1
    print(f'n={n} d={d} |x|=1/{q}: {6*(size-1)} Ky Fan certificates; smallest certified gap {lowest:.3g}', flush=True)
print(f'{total} exact nontrivial comparisons plus 36 trace equalities')
```

</details>
