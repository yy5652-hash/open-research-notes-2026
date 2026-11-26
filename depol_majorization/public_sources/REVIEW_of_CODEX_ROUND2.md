# CODEX_ROUND2 独立评审

> 公开副本。此评审由 AI 生成。评审中的行号对应原始工作稿。公开版定理、文献归属与修订见[研究说明](../PUBLIC_NOTE.md)。

**定理 VALID。定理的新颖性 INVALID。** 对任意三量子比特输入，纯乘积输入的输出在 $0\le p\le4/3$ 上精确主序支配其输出。本轮上内节点证书填补了 STATUS.md 所记的本地证明缺口，未发现致命数学步骤。新颖性判断的致命遗漏是 Song–Chen 的两体层定理。按子集大小分层即可推出同一个三次使用结论。Zenodo 和 GitHub 也有直接覆盖该结论的稿件。

## 逐项判定

按 [CODEX_ROUND2.md](CODEX_ROUND2.md) 行号。核对了 [原问题](../PUBLIC_NOTE.md#problem) 第 5–21 行、原工作记录 第 7–23 行、原稿引用的[首轮评审](REVIEW_of_CODEX_ROUND1.md)和三个脚本。本目录没有 PROOF*.md。

| 原稿行 | 判定 | 核查 |
| --- | --- | --- |
| 1–3 | **VALID** | 定理范围为 $d=2,n=3$ 的整个 CPTP 区间，新增本地证明范围为 $0<p<1/2$ 的上内节点。$r=1-p$ 与比较方向均同 STATEMENT.md。 |
| 7 | **VALID** | 正谱投影使 $\max_{0\preceq E\preceq I}\operatorname{Tr}(EB)$ 取到 $\operatorname{Tr}B_+$。变分式给出凸性、单调性和次可加性。通道线性，所以可先证纯态。 |
| 9–13 | **VALID** | 单站 $\sigma_y P^T\sigma_y$ 保留单位阵并反转三种 Pauli。对偶数、奇数权重分别相加、相减得到 $T_2,T_3$。代回 $I+rT_1+r^2T_2+r^3T_3$ 给出四个系数。 |
| 14 | **VALID** | $\Pr(00_{ij})\ge1-m_i-m_j$，而 $\Pr(00_{ij})\le\lambda_{\max}(\rho_{ij})=1-m_k$。因此 $m_k\le m_i+m_j$。$a_i+a_j-a_k\le1$，下界为 $-1$，取相反数给出另外三个条目。简并本征基同样成立。 |
| 18 | **VALID** | $H=c+h$，参考正部迹为 $(1+r)^3-H=2h+u$。$s\le1$ 时可删去非正对角项，$v/h=4r/(1+r)<2$。$s=3$ 意味三个边缘均纯，逐次 Schmidt 分解给出乘积态。 |
| 20–24 | **VALID** | 当 $1<s<3$，$T_1-I$ 恰在 $000$ 处严格为正。拆分保留全部负项。任何二维子空间都与 $\widetilde\psi^\perp$ 非平凡相交，故 $C$ 最多有一个正本征值。$C\preceq LI$ 足以得到所需迹界。 |
| 26–35 | **VALID** | 单站翻转互换一组正交本征矢至相位，故对应互补位串的概率保持。用 $t_x=3-2M-2\lvert S(x)\rvert+4\sum_{i\in S(x)}m_i$ 展开 $2M+(1+t_x)_+$，四个分母逐个成立。$M>0$ 保证 $B\succ0$，含零边缘值时也成立。 |
| 36–45 | **VALID** | 单点与双点分别由 $(b+d)(1/b+1/d)\ge4$ 得到，单点常数 $1/8$ 还可放宽为 $1/4$。三点用 $M\sum_i m_i^{-1}\ge9$，且 $1/18\le1/16$。每个 $m_i>0$ 用边缘求和恰贡献 $1/16$。零概率项可略去。 |
| 46–52 | **VALID** | 以 $B^{-1/2}\widetilde\psi,B^{1/2}z$ 用 Cauchy–Schwarz。系数上界为 $(v/h)(7/16)<7/8$。因此 $v\widetilde\rho\preceq B$ 并关闭上内节点。 |
| 56 | **VALID** | 子集展开中的空项和各边缘 $\preceq I$ 分别给出两端谱界。下节点以下的本征值至多一个，因正半定更新只使有序本征值上升。参考下尾缺口为 $\ell-(1-r)^3$。用 $\operatorname{Tr}(A-\ell I)=8-8\ell$ 转回上尾。 |
| 58 | **VALID** | 四个参考点的间隔上参考正部迹为仿射函数，待比较函数由凸性落在端点连线之下。外部由谱界与等迹取等。Ky Fan 最小化公式的比较方向正确，全秩由迹处理。 |
| 60 | **VALID** | $r=0$ 为常值通道，$r=1$ 的参考为纯态。对 $r<0$ 使用全局转置加酉共轭，任意混态仍是态，反射后的纯乘积参考由局部协变性处理。$r=-1/3$ 映到 $+1/3$。 |
| 64 | **VALID** | 首轮放宽式取 $b/h=7/2$、$v/h=12/7$，代入得到 $q(L)/h^2=-5/14$。此组参数只说明旧估计失效。这里 $\delta=M=1/4$ 会迫使输入仅支撑于 $000$ 和单激发位串。由于 $q_{000}>0$，任何非零单激发振幅都会产生非零边缘非对角元，与边缘本征基条件矛盾。 |
| 65 | **VALID** | 两组输出、样本规模和 NumPy 2.5.5 均复现。有限分母网格只核查受边缘约束的概率表。连续覆盖来自第 36–52 行。 |
| 69 | **VALID WITH FIXES** | arXiv v2 日期、一般猜想的状态、两次使用的归属、近似结果和不兼容边缘反例均有依据。须改写三次使用的文献判断。该段漏掉 Song–Chen 的 Proposition 3 及其对本定理的直接推论。 |
| 70 | **VALID** | 此次读取的 AIM 1040 条目仍标为 PARTIAL，讨论一般猜想、近似主序和移位行列式。该条目未给三量子比特结论或本轮证书。[AIM 1040](https://raw.githubusercontent.com/MColbrook/AIM/main/problems/1040-exact-majorization-of-depolarizing-channel-outputs.md) |
| 71 | **INVALID**（新颖性判断） | GitHub 的 arXiv 编号查询和 Zenodo 的 depolarizing / majorization 查询均为零。致命遗漏是没有沿 compatible-marginal spin alignment 检索语义等价结果。用这一主题查到了下述 Zenodo 定理和 GitHub 推论。 |
| 73 | **VALID WITH FIXES** | 四量子比特的 $T_3,T_4$ 可由奇偶分拆消去，$T_2$ 剩余。还须处理翻转态的系数 $8(r^4-r^3)<0$，所以第 56 行的正半定更新论证不能照搬。四量子比特的全参数定理在本次核对的来源中仍未解决。GitHub 稿件已处理四量子比特的均匀两体层。[GitHub 稿件定理 2](https://github.com/Steve11ex/compatible-spin-alignment/blob/83ebc86e8da0b02e2aec902b83914976d8cd87f6/paper/main.tex#L36-L42) |

另对上节点最紧的一步作了精确核对。取 $\psi=\sqrt{1-\epsilon}\lvert000\rangle+\sqrt{\epsilon/3}(\lvert011\rangle+\lvert101\rangle+\lvert110\rangle)$，$0<\epsilon<1/2$。边缘本身对角且 $m_i=2\epsilon/3$。三个双点项的分母均为 $16\epsilon/3$，因此第 43 行在该族上恰为 $7/16-\epsilon/4$。$7/16$ 是该标量界的上确界。

## 脚本复跑和独立数值核查

用指定解释器 python 和 nice -n 10 前缀复跑。系统返回 “nice: setpriority: Operation not permitted”，但三条命令均执行完毕，退出码均为 0。请求的优先级调整未生效。

- [verify_exact.py](../scripts/verify_exact.py) 的 64 个矩阵单位在四个有理保留率下通过，足以核定三次通道恒等式。首轮标量多项式及乘积、GHZ、三种 Bell × 纯态切分的迹幂校准也通过。
- [check_round2.py](../scripts/check_round2.py) 核查了 249 张有理概率表，最高分 $37/96$，复现首轮障碍值 $-5/14$。Pauli 共轭测试复现 6,148 态 × 8 个保留率。按原脚本口径，最大上节点超差为 $1.78\times10^{-15}$，含迹秩的最大累计超差为 $1.29\times10^{-14}$。
- 补跑 [search_canonical.py](../scripts/search_canonical.py)，复现 190,464 个首轮 Acín 点。按 $64Y$ 的尺度，两个节点在真子支撑上的最大超差分别为 $5.68\times10^{-14},4.26\times10^{-14}$。
- 独立实现只用 STATEMENT.md 的局部通道定义，逐站直接做偏迹并回填单位阵。用 3,589 个输入和包含两端点的 74 个保留率，共 265,586 对。128 个随机局部旋转的乘积态校准通过。对 $8Y$，秩 1–7、上节点、下节点的最大超差分别为 $1.191,1.066,1.421$ 乘 $10^{-14}$。最小本征值为 $-3.974\times10^{-15}$，与舍入一致。对 $.55\le r\le .95$ 的 Haar 态，最大秩差为 $-2.216\times10^{-3}$。此为抽样核查，定理依据上面的解析步骤。Context7 返回配额错误，谱求解接口据 NumPy 官方手册核对。[NumPy 2.5 eigvalsh](https://numpy.org/doc/2.5/reference/generated/numpy.linalg.eigvalsh.html)

独立脚本通过标准输入执行，复现代码如下。

```python
import numpy as np

def sample(shape):
    return rng.normal(size=shape) + 1j * rng.normal(size=shape)

def unit(x):
    return x / np.linalg.norm(x, axis=-1, keepdims=True)

def density(x):
    return x[..., :, None] * x[..., None, :].conj()

def channel(rho, r):
    result = rho.reshape(-1, *([2] * 6))
    for a in (1, 2, 3):
        axes = (a, a + 3)
        blocks = np.moveaxis(result, axes, (-2, -1))
        reduced = np.trace(blocks, axis1=-2, axis2=-1)
        blocks = r * blocks + ((1 - r) / 2) * reduced[..., None, None] * np.eye(2)
        result = np.moveaxis(blocks, (-2, -1), axes)
    return result.reshape(-1, 8, 8)

rng = np.random.default_rng(27416)
factors = unit(sample((3, 128, 2)))
products = np.einsum("na,nb,nc->nabc", *factors).reshape(-1, 8)
near = unit(np.tile(products, (8, 1)) + np.repeat(np.geomspace(1e-9, .1, 8), 128)[:, None]
            * unit(sample((1024, 8))))
e = np.eye(8, dtype=complex)
special = unit(np.array([e[0] + 1j * e[7], e[1] + 1j * e[2] - e[4],
                         e[0] + 1j * e[3], e[0] + 1j * e[5], e[0] + 1j * e[6]]))
haar = unit(sample((2048, 8)))
rho = density(np.vstack((products, haar, near, special)))
for rank in (2, 5, 8):
    f = sample((128, 8, rank))
    mixed = f @ f.conj().swapaxes(-1, -2)
    rho = np.concatenate((rho, mixed / np.trace(mixed, axis1=1, axis2=2)[:, None, None]))

retentions = np.unique(np.r_[np.linspace(-1/3, 1, 65), -1/3 + 1e-9, -1e-6, 1e-6,
                             .5, .50000001, .55, .75, .95, .99, 1 - 1e-9])
max_rank = max_upper = max_lower = max_haar = -np.inf
min_eigenvalue = np.inf
for r in retentions:
    s = abs(r)
    ref = np.repeat([(1+s)**3, (1+s)**2*(1-s), (1+s)*(1-s)**2, (1-s)**3], [1, 3, 3, 1])
    out = 8 * channel(rho, r)
    assert np.max(np.abs(out - out.conj().swapaxes(-1, -2))) < 1e-12
    vals = np.linalg.eigvalsh(out)[:, ::-1]
    assert np.max(np.abs(vals[:128] - ref)) < 1e-12
    assert np.max(np.abs(vals.sum(axis=1) - 8)) < 1e-12
    min_eigenvalue = min(min_eigenvalue, vals.min())
    gap = np.cumsum(vals - ref, axis=1)[:, :7]
    max_rank = max(max_rank, gap.max())
    if .55 <= r <= .95:
        max_haar = max(max_haar, gap[128:2176].max())
    for t, upper in ((ref[1], True), (ref[4], False)):
        gap = (np.maximum(vals - t, 0).sum(axis=1) - np.maximum(ref - t, 0).sum()).max()
        if upper:
            max_upper = max(max_upper, gap)
        else:
            max_lower = max(max_lower, gap)
assert max(max_rank, max_upper, max_lower, -min_eigenvalue) < 1e-12
print(f"{len(rho)} states x {len(retentions)} retentions = {len(rho)*len(retentions)} pairs")
print(f"rank {max_rank:.3e}, upper {max_upper:.3e}, lower {max_lower:.3e}, min eigenvalue {min_eigenvalue:.3e}")
print(f"Haar rank gap for .55 <= r <= .95: {max_haar:.3e}")
```

## 新颖性

- **arXiv。** Song、Wang、Tomamichel、Fang 的 2609.37240v2 仍把一般全秩结果列为猜想。Song–Chen 的 2603.25410v1 Proposition 3 已证明兼容两体层的完整主序。它直接推出本定理的非负保留率部分。令 $R_j(\rho)=\sum_{\lvert S\rvert=j}\rho_S\otimes I_{S^c}$。对 $j=0,3$，分层比较分别由常数项和纯态参考给出。对 $j=1$，将三个边缘分别分解为纯态，纯态元组对应的单体层都与参考层酉等价，再用 Ky Fan 凸性。对 $j=2$，用 Proposition 3 的等权情形。每个参考层在汉明重量为 $w$ 的坐标上的值都是 $\binom{3-w}{j}$，所以可以按同一个坐标顺序实现每个层的前 $k$ 项。对这些层按 $r^j((1-r)/2)^{3-j}\ge0$ 加权，Ky Fan 次可加性给出精确的乘积参考前缀。再用第 60 行的符号反射即得整个 CPTP 区间。[一般猜想 §1](https://arxiv.org/html/2609.37240v2#S1) · [Song–Chen Proposition 3](https://arxiv.org/html/2603.25410v1#S3)
- **Zenodo。** Haoran Wang 的 *Compatible-Marginal Spin Alignment for Three Qubits*，记录日期 2026-10-09，DOI 10.5281/zenodo.23253915。核对了存档 TeX 的主定理和信道展开。取 $Q=I/2$、$\mu_S=r^{\lvert S\rvert}(1-r)^{3-\lvert S\rvert}$，该定理就给出 $0\le r\le1$ 的同一全秩结论。其权重锥分解也覆盖任意非负子集权重。[Zenodo 存档](https://doi.org/10.5281/zenodo.23253915) · [原始 TeX](https://zenodo.org/api/records/23253915/files/compatible_marginal_spin_alignment.tex/content)
- **GitHub。** 关键词搜索找到 compatible-spin-alignment。核对了 2026-11-26 11:12:59 UTC 提交的稿件第 123–128 行和 Lean 源码。取 $Q=I/2$、$q_1=q_2=q_3=r$，稿件推论涵盖本题。仓库另有同保留率的 Lean 定理声明和证明体，附录日志记录了该项检查。本评审核对了声明的数学范围。[工作稿推论](https://github.com/Steve11ex/compatible-spin-alignment/blob/83ebc86e8da0b02e2aec902b83914976d8cd87f6/paper/main.tex#L123-L128) · [Lean 定理](https://github.com/Steve11ex/compatible-spin-alignment/blob/83ebc86e8da0b02e2aec902b83914976d8cd87f6/lean/ThreeQubitMajorization/PaperStatements.lean#L159-L168)

本轮可定位的贡献是对三次同保留率退极化通道的直接上节点证明，尤其是 $7/16$ 秩一证书。所核对的先前推导按谱前缀和子集层加总。证书本身的优先权仍待查证。
