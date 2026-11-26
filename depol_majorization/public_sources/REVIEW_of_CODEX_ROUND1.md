# CODEX_ROUND1 独立评审

> 公开副本。此评审由 AI 生成。评审中的行号对应原始工作稿。首轮的文献检索结论以后续第二轮评审的归属为准。公开版定理、文献归属与修订见[研究说明](../PUBLIC_NOTE.md)。

**主结论：VALID。** 对 $d=2,n=3$，在 $1/2\le p\le4/3$ 内，纯乘积输入的输出精确主序支配任意输入的输出。这包括 $p=1/2$、混态和全部八个 Ky Fan 秩。对 $0<p<1/2$，下内节点的界也成立。已声明的证明范围内没有发现致命步骤。该段的上内节点仍未由本轮证明。

按 CODEX_ROUND1.md 行号审核，交叉核对 STATEMENT.md 第 5–21 行、STATUS.md 第 7–15 行、轮次引用的 NOVELTY_target.md 和两个脚本。目录内没有找到 PROOF*.md。STATEMENT.md 的 $p$ 与本轮的 $r=1-p$ 一致，比较方向和归一化一致。

## 逐项判定

| 原稿行 | 判定 | 核查 |
| --- | --- | --- |
| 3 | **VALID** | 两个内节点加外端点推出全秩。精确证书覆盖 $0<r\le1/2$，再加零点与负保留率反射。下内节点单独覆盖 $0<r<1$。 |
| 7 | **VALID** | Acín 支撑和单相位约定与脚本一致，局部协变性保存输出谱。三种二分各验 513 个 Schmidt 权重，$31\cdot3\cdot2048=190{,}464$ 个随机点另计。两组校准差值和两类最大差值均复现。 |
| 11 | **VALID** | 正部分的变分式在正谱子空间投影处取等，允许所有 $0\preceq Q\preceq I$。它给出凸性、Loewner 单调性和 $F_0$ 的次可加性。线性通道与纯态分解把每条阈值界传给混态。 |
| 13 | **VALID** | 空子集给出下算子界。其余项系数非负，约化密度矩阵的算子范数至多 1，系数总和为 $(1+r)^3$。两外节点处凭谱界和等迹取等，区间外也一样。节点间取凸函数弦界，再用 $K_k(A)=\min_x(kx+F_x(A))$，方向正确。 |
| 17–23 | **VALID** | $\sigma_yP^T\sigma_y=-P$ 给出 Pauli 权重的奇偶号。重解和式与差式得到 $T_2=4(\rho+\widetilde\rho)-I$、$T_3=4(\rho-\widetilde\rho)-T_1$。四个系数及 $64Y$ 的系数均正确。 |
| 25 | **VALID** | 两站联合成功率在 $1-m_i-m_j$ 与 $1-m_k$ 之间，分别来自可交换投影的并集界和纯态 Schmidt 谱。因此 $m_k\le m_i+m_j$，六个中间本征值在 $[-1,1]$。单站谱简并时任选正交本征基，投影论证仍成立。 |
| 29–33 | **VALID** | $cI+hT_1$ 只有 $e_-$ 可能严格落在 $\ell=c-h$ 下方。正半定更新不能增加该计数，剩余特征值缺口受 $(1-r)^3$ 限制。乘积谱达到缺口上界，等迹恒等式给出 $F_\ell$ 及 $64Y$ 的界 42。 |
| 37 | **VALID** | 上节点目标是 $2h+u$。若 $s\le1$，删除负半定项后得到 $u+v$，而 $2h-v=2r(1-r)^2\ge0$。后续所用 $4h-3v\ge0$ 恰适用于 $0<r\le1/2$。 |
| 39–43 | **VALID** | 丢掉六个非正的对角项得到正确的 Loewner 上界。全站自旋翻转将 $e_+$ 映到 $e_-$ 至相位，故重叠损失 $\delta\le\sum_i m_i=(3-s)/2=L/(2h)$。 |
| 45–53 | **VALID** | $C$ 在 $\widetilde\psi^\perp$ 上非正，故正本征值至多一个。二维块迹为 $v-b$，行列式为 $-bv\delta$。$b=4h-L>2h\ge v$ 保证 $q$ 在非负半轴严格递增。代入 $b=4h-L$ 即得第 51 行恒等式，各项在所声明区间非负。独立复算秩一判据给出 $v[(1-\delta)/(4h)+\delta/L]\le3v/(4h)\le1$。$L=0$ 强制 $\delta=0$，此时 $C=(v-b)P_-\preceq0$。 |
| 55 | **VALID** | 用上界和次可加性得到 $h(s-1)+u+L=2h+u$，在 $p=1/2$ 换算为 $64Y$ 的界 18。乘积谱在两个内节点都取等。 |
| 59 | **VALID** | $r=0$ 全部输出为 $I/8$，$r=1$ 的参考谱纯。反射使用全局转置和酉共轭，保持任意全局密度矩阵为态。Pauli 权重验证通道恒等式，反射后的乘积参考仍是纯乘积态。端点 $p=4/3$ 映到 $r=1/3$，在正保留率证书内。 |
| 63–65 | **VALID** | 精确脚本实际检查 64 个输入矩阵单位的每个输出元素。四个不同 $r$ 值足以决定三次多项式，各变量三点的网格足以决定所核标量恒等式的逐变量二次多项式。八个迹幂由 Newton 恒等式确定八阶特征多项式。脚本的解析覆盖范围依赖第 11–59 行所证不等式。 |
| 66 | **VALID WITH FIXES** | 两次使用的文献归属及总问题的原文表述准确。AIM 条目现已可读，应更新其内容和可访问性，见下文。 |
| 68 | **VALID** | 第 51 行的符号论证在 $r>1/2$ 失效。具体地，放宽后的约束容许 $r=3/4,L=h/2,\delta=1/4$，此时 $q(L)/h^2=-5/14$。这展示该论证的边界，未主张这些标量来自某个实际输入。 |

## 本地复跑与独立检查

- 用指定的 python 和 nice -n 10 运行 scripts/verify_exact.py。断言启用，三个精确检查组均通过，退出码 0。用同一命令前缀运行 scripts/search_canonical.py，复现乘积 $(0,0)$、Bell 乘积 $(-2,-6)$、真子支撑最大差 $(5.68\cdot10^{-14},4.26\cdot10^{-14})$ 和全支撑最大差 $(-3.45\cdot10^{-9},-1.04\cdot10^{-8})$。系统两次均报告 setpriority 不允许，实测 niceness 保持继承值 15，所以优先级调整未生效。
- 从头实现了逐站 Pauli 共轭混合，直接对输出求谱。每个 $p$ 检查 12,292 个输入，包括全复纯态、旋转后的乘积态与近乘积扰动、秩 $2,4,8$ 的混态及四个对照。声明区间内取 12 个参数点，共 147,504 个状态–参数组合。七个非平凡秩、下内节点、上内节点的最大超额依次为 $1.3115\cdot10^{-15},1.3323\cdot10^{-15},1.1935\cdot10^{-15}$，第八秩检查等迹。另在 $p=0.125,0.25,0.499$ 检查下内节点，最大超额为 $1.2213\cdot10^{-15}$。这些是双精度数值检验。附录使用 NumPy 2.5.5，Context7 配额已满，批量本征值接口按官方手册核对。[NumPy 2.5 手册](https://numpy.org/doc/2.5/reference/generated/numpy.linalg.eigvalsh.html)

## 新颖性

- **arXiv。** Song 等人的 v2 在式 (2) 仍提出一般精确主序猜想，并明确归功于 Fujiwara–Hashizumé 的 $n=2,\,0\le p\le1$ 结果。King 的 Schatten 范数结果及 Song 等人的移位对数行列式与近似主序结果均未给出这里的三次使用全秩界。Song–Chen 的强自旋对齐反例使用不兼容边缘态。按原文编号及“三量子比特、精确输出主序”检索，未找到覆盖同一参数范围和量词的证明。[原文 §1](https://arxiv.org/html/2609.37240v2#S1) · [Fujiwara–Hashizumé](https://doi.org/10.1016/S0375-9601(02)00735-1) · [King](https://arxiv.org/abs/quant-ph/0204172) · [Song–Chen](https://arxiv.org/abs/2603.25410)
- **GitHub。** 原文编号的仓库与 README 搜索返回 0。直接读到 AIM 1040 的原始正文。它以 **PARTIAL** 标示同一总问题，正文只记录一般猜想、近似主序、移位行列式与相关范围，未给出本轮三量子比特区间或节点证书。该仓库搜索只覆盖已索引的元数据与 README。[GitHub 查询](https://api.github.com/search/repositories?q=%222609.37240%22+in%3Aname%2Cdescription%2Creadme) · [AIM 1040 原文](https://raw.githubusercontent.com/MColbrook/AIM/main/problems/1040-exact-majorization-of-depolarizing-channel-outputs.md)
- **Zenodo。** 公开索引未找到同范围结果。记录 API 本次可访问，精确编号和关键词交集分别返回 0。综合判断是本轮给出一个在此次有限检索中未见重合的三量子比特部分结果。首创时间未建立。负保留率部分是正保留率证书的反射推论。[编号查询](https://zenodo.org/api/records?q=%222609.37240%22) · [关键词查询](https://zenodo.org/api/records?q=%22depolarizing%22%20AND%20%22majorization%22)

## 附录 · 可复算的独立数值检验

用上述 Python 运行下方代码即可复算。通道按 $X$ 的位翻转、$Z$ 的符号和 $Y$ 共轭的乘积作用在密度矩阵上。

```python
import numpy as np

def gaussian(shape):
    return rng.normal(size=shape) + 1j * rng.normal(size=shape)

def normalize(state):
    return state / np.linalg.norm(state, axis=-1, keepdims=True)

def density(state):
    return state[..., :, None] * state[..., None, :].conj()

def transmit(state, retention):
    # D_r = [(1+3r) id + (1-r)(Ad_X+Ad_Y+Ad_Z)] / 4.
    identity_weight = (1 + 3 * retention) / 4
    pauli_weight = (1 - retention) / 4
    index = np.arange(8)
    for bit in (1, 2, 4):
        flipped = index ^ bit
        x_state = state[:, flipped[:, None], flipped]
        z_sign = 1 - 2 * ((index & bit) != 0)
        z_factor = z_sign[:, None] * z_sign
        state = identity_weight * state + pauli_weight * (
            x_state * (1 + z_factor) + state * z_factor
        )
    return state

rng = np.random.default_rng(732916)
product = np.eye(8)[0]
w = (np.eye(8)[1] + np.eye(8)[2] + np.eye(8)[4]) / np.sqrt(3)
controls = density(np.stack([product, (product + np.eye(8)[7])/np.sqrt(2),
                             (product + np.eye(8)[3])/np.sqrt(2), w]))
pure = density(normalize(gaussian((4096, 8))))
local = normalize(gaussian((1024, 3, 2)))
rotated = np.einsum("ni,nj,nk->nijk", *local.transpose(1, 0, 2)).reshape(-1, 8)
directions = normalize(gaussian((4096, 7)))
epsilon = np.repeat(10.0 ** -np.arange(1, 9), 512)
near = np.column_stack((np.sqrt(1 - epsilon**2), epsilon[:, None] * directions))
near = near.reshape(4, 1024, 2, 2, 2)
for site in range(3):
    a, b = local[:, site].T
    rotation = np.stack((np.stack((a, b), axis=-1),
                         np.stack((-b.conj(), a.conj()), axis=-1)), axis=-1)
    state_axis = site + 2
    near = np.moveaxis(np.einsum("nij,bn...j->bn...i", rotation,
                                np.moveaxis(near, state_axis, -1)), -1, state_axis)
mixed = []
for rank in (2, 4, 8):
    matrix = gaussian((1024, 8, rank))
    gram = matrix @ matrix.swapaxes(-2, -1).conj()
    mixed.append(gram / np.trace(gram, axis1=-2, axis2=-1).real[:, None, None])
samples = np.concatenate([controls, pure, density(rotated),
                          density(near.reshape(-1, 8)), *mixed])

known = np.array([[27,9,9,9,3,3,3,1], [18,10,6,6,6,6,6,6],
                  [21,9,9,9,7,3,3,3]])
np.testing.assert_allclose(
    64*np.linalg.eigvalsh(transmit(controls[:3], .5))[:, ::-1], known,
    atol=3e-14, rtol=0,
)
claimed_p = (.5, .50000001, .55, .6, 2/3, .75, 1-1e-8, 1, 1+1e-8, 7/6, 1.25, 4/3)
reported = []
for p in (*claimed_p, 0, .125, .25, .499):
    r = 1 - p
    out = transmit(samples, r)
    np.testing.assert_allclose(out, out.swapaxes(-2, -1).conj(), atol=2e-14, rtol=0)
    eig = np.linalg.eigvalsh(out)[:, ::-1]
    a, b = (1 + r) / 2, (1 - r) / 2
    reference = np.sort([a**3, *([a*a*b]*3), *([a*b*b]*3), b**3])[::-1]
    gaps = np.cumsum(eig - reference, axis=1)
    np.testing.assert_allclose(gaps[:, -1], 0, atol=2e-14, rtol=0)
    knots = reference[[4, 1]]
    knot_gap = np.maximum(eig[:, :, None] - knots, 0).sum(axis=1)
    knot_gap -= np.maximum(reference[:, None] - knots, 0).sum(axis=0)
    ranks = gaps[:, :-1].max()
    lower, upper = knot_gap.max(axis=0)
    if p in claimed_p:
        assert max(ranks, lower, upper) < 2e-14
        reported.append((ranks, lower, upper))
    elif 0 < p < .5:
        assert lower < 2e-14
    if p == .5:
        strict_pure = gaps[4:4100, :-1].max(axis=0)
        strict_mixed = gaps[-3072:, :-1].max(axis=0)
        print("p=.5 Haar rank maxima", strict_pure)
        print("p=.5 mixed rank maxima", strict_mixed)
    print(f"p={p:.9g} max ranks={ranks:+.3e}, lower={lower:+.3e}, upper={upper:+.3e}")

print("per p", len(samples), "claimed state-parameter pairs", len(samples)*len(claimed_p))
print("claimed overall maxima", np.max(reported, axis=0))
```
