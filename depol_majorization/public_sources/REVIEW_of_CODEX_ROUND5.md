# CODEX_ROUND5 独立审稿

> 公开副本。此评审由 AI 生成。评审中的行号对应原始工作稿。公开版定理、文献归属与修订见[研究说明](../PUBLIC_NOTE.md)。

**总评：VALID WITH FIXES。** 四量子比特主定理成立。对所有混合或纯输入，产品参考在 $19/29\le p\le 4/3$ 的每个 Ky Fan 秩给出上界。没有发现致命推导错误。原稿需修复公式转义、消除记号重名，并补上三体估计的先前文献和适用范围。下文引用的行号以原文件的 LF 换行为准。按 `STATEMENT.md` 核对了噪声约定及 CPTP 端点，并用 `STATUS.md` 定位前轮的结论，再核对所引 Round 4 证明及审稿。目录中无 `PROOF*.md`。

## 逐项判定

### 第 5–11 行 · Round 4 修正及归属 · VALID

Round 4 式 (4) 须对给定 $x>0$ 及 $k$ 的每个秩 $k$ 投影成立。固定 $E$ 时，$(1+x)\delta_4$ 在 $\delta_4>0$ 时发散。只有 $\delta_4=0$ 留下有限约束。复核了 $x=2$ 的反例。最后两站的缩放分支块为 $\begin{psmallmatrix}7&\sqrt3\\\sqrt3&3\end{psmallmatrix}$，另外两个本征值都是 $3$。前两站乘积输出的最大缩放本征值是 $9$，所以全系统前两值为 $9(5+\sqrt7)$ 和 $27$。输入的末两站向量在分支块的两个本征方向都有非零分量。较低分支本征值 $5-\sqrt7<3$，因此任何最优秩二投影都遗漏该输入分量。固定提交确实涵盖不同站点维数、两种非负保留率、任意有限无噪声参考，以及纯产品比较态。 [Round 4](CODEX_ROUND4.md#four-qubit-theorem-and-larger-qubit-blocks) · [Round 4 审稿](REVIEW_of_CODEX_ROUND4.md) · [GitHub 两次使用定理](https://github.com/Steve11ex/compatible-spin-alignment/blob/83ebc86e8da0b02e2aec902b83914976d8cd87f6/paper/main.tex#L322-L338)

### 第 13–69 行 · 单体缺口与两体缺口 · VALID WITH FIXES

- **15–26 行。** $\delta_j$ 在固定 $E$ 时对态仿射。三种互补二二划分各给一份 Kronecker 和。若边缘谱为 $a_A=\lambda_1\ge\lambda_2\ge\cdots$，除指定的第一项 $2a_A$ 外，每项至多 $\lambda_1+\lambda_2\le1$，含最大本征值简并的情形。逐划分用 Ky Fan 上界相加得 $\delta_2\ge2\sum_A(1-a_A)$。再由 $1-\operatorname{Tr}\rho_A^2\le1-a_A^2\le2(1-a_A)$ 得式 (1)。产品前缀 $3k+3$ 对 $k=2,3,4$ 正确。
- **28–35 行。** 两份纯态的全交换作用为 $+1$。任一指定位置为负的概率乘二给出该位置的线性熵，故单站和为 $4p_2+8p_4$。每个两负号模式恰在三种划分中的两种给出负号，得划分线性熵和 $4p_2$。四单态的收缩振幅带 $2^{-2}$，平方给 $p_4=\tau/16$。于是 $\delta_2\ge(L-\tau)/2$。约化后的翻转态在任一站有反向 Bloch 向量，迹距离收缩给 $t\le\sqrt{1-\tau}$，即 $\delta_2\ge(3-s)/2$。
- **37–48 行。** $\delta_2\ge1$ 时产品失保真度 $u\le1$。否则 $s>1$，且 $\sum_i r_i(1-r_i)\ge(1-t)\sum_i r_i\ge(1-t)(t+s)\ge1-t^2\ge\tau$。局部最大本征投影可交换，其失败事件的并界给 $u\le\sum_i(1-r_i)/2$。结合上式即得到式 (2)。
- **50–56 行。** 请把标量失保真度写作 $\epsilon=1-f$，余向量写作 $\eta$，分解为 $\psi=\sqrt f\,|0000\rangle+\sqrt\epsilon\,|\eta\rangle$。最近产品存在，且 $f>0$，因为计算基已由产品向量张成。对每站的复坐标做一阶变分，单激发幅度的实部和虚部均为零。产品层在权重 $0,1,2,3,4$ 上的值分别为 $(4,3,2,1,0)$ 和 $(6,3,1,0,0)$。以权重一为基准，逐权重比较给出 $\delta_1^P\le\delta_2^P$ 及 $\delta_2^P\ge2h$。单体层通过独立纯态分解被产品层 majorize，等迹也给出底部 $k$ 和下界 $k-1$，所以 $\delta_1^\eta\le2k+2$。式 (1) 给 $\delta_2^\eta\ge0$。
- **57–69 行。** 单体交叉项全消失。两体交叉项只保留恰好覆盖两个激发的边缘。不同支持的四个矩阵元由行列字符串的差集区分，故 $QC=C$、$\|C\|_F^2=4\sum_{|S|=2}|\eta_S|^2\le4$。$\operatorname{Tr}(EQC)$ 的绝对值至多 $2\sqrt h$，其中 $\|EQ\|_F^2=h$。由线性展开得 $\delta_2\ge z^2-2\sqrt{2\epsilon}\,z$ 及 $\delta_1\le z^2+(2k+2)\epsilon$。二次式的正根为 $\sqrt{2\epsilon}+\sqrt{2\epsilon+\delta_2}$，由 $\epsilon\le\delta_2$ 即得 $c_k=2k+7+2\sqrt6$，也覆盖零缺口。

这里的修订属可读性。第 50–53 行混用标量和向量 $u$，原始文件还包含 50 个嵌入式 CR、22 个 TAB 和 3 个退格字节。应恢复数学定界符和命令，例如第 78 行的 `\tag`、第 86 行的 `\rho`、`\tau` 及第 93 行的 `\tfrac`。

### 第 71–82 行 · 精确信道区间 · VALID

用 $x=2(1-p)/p$ 的展开及产品层的共同 Hamming 顺序，先对同一投影写总缺口 $\sum_{j=1}^4x^j\delta_j$。将 $R_3=I-R_1+R_2+R_4-\widetilde\rho$ 代入，参考前缀避开翻转真空，得到式 (3) 的系数 $x(1-x^2),x^2(1+x),x^3(1+x)$，翻转迹的符号为正。末两项非负，首项与第二项合并后的下界是 $x(1+x)[x-c_k(x-1)]\delta_2$。因此 $1\le x\le c_k/(c_k-1)$ 时可对所有 $E$ 取最大。代 $c_k'=2k+12$ 得 $k=2,3,4$ 的有理端点 $15/23,17/26,19/29$。直接使用 $c_k$ 得 $p_k=2(c_k-1)/(3c_k-2)$，依次约为 $0.6520778,\ 0.6537710,\ 0.6551120$，所以共同左端还能取 $p_4$。

Round 4 第 13–38、53–55 行提供其余覆盖。$0\le x\le1$ 时消去三体层后系数非负，前 15 个产品方向避开翻转真空，秩 16 由迹相等。任意 $x\ge0$ 的秩一在真空同时达到各层范数。秩 $k\ge5$ 时 $R_3(P),R_4(P)$ 已在产品前缀达到全迹，低阶使用单体和两体的完整 majorization。负保留率用全翻转与 $p\mapsto2-p$，把 $1<p\le4/3$ 映到已有的区间。$p=0$ 的参考为秩一。 [Round 4 证明](CODEX_ROUND4.md#four-qubit-theorem-and-larger-qubit-blocks) · [GitHub 两体层全部秩](https://github.com/Steve11ex/compatible-spin-alignment/blob/83ebc86e8da0b02e2aec902b83914976d8cd87f6/paper/main.tex#L130-L153)

### 第 84–97 行 · 三体层二阶矩充分条件 · VALID

互补纯度相等给六个双站纯度和 $2+A_1+\tau$。每个三体项平方多一个被提升的二阶单位矩阵因子，故对角和是 $2\sum_i\operatorname{Tr}\rho_i^2$。有序交叉项对每个公共双站数两次，每次迹为该双站纯度。于是 $\operatorname{Tr}W^2=8+3A_1+2\tau$。对输入向量的 Rayleigh 商为 $2+A_1/2$。保留 $m=\lambda_{\max}(W)\ge2$ 的精确贡献 $m-1$，对其余本征值用 $(z-1)_+\le z^2/4$，恰好扣掉 $(m-2)^2/4$，式 (4) 成立。

例态归一化分母为 $7$。每站约化对角元为 $37/49,12/49$，翻转振幅绝对值为 $24/49$，故 $A_1=2500/2401$，$\tau=576/2401$。式 (4) 的右边约 $2.8331143<3$。任一二二划分的最大平方 Schmidt 系数至少为真空产品的平方重叠 $25/49>1/2$。由第 35 行还可统一取 $\tau\le1-A_1/4$，从而新条件覆盖 $A_1\le5-\sqrt{17}$，包含旧阈值 $4/5$。

### 第 99–103 行 · 图界、锐性及信道推论 · VALID

- 在各自翻转固定的成对基下，二站 reduction map 是该对的部分转置。展开两对的 reduction map 给 $W=2\rho+Z_A+Z_B$，符号和单位矩阵的位置正确。两种转置的交换项互为共轭，相加给 $-2\operatorname{Re}(c_i\bar c_j)$。对角跨度仅有 $2\rho$。每个 $ij$ 块的较小本征值至多 $\lambda_i+\lambda_j\le1$，较大者至多 $(|c_i|+|c_j|)^2$。 [GitHub reduction 恒等式](https://github.com/Steve11ex/compatible-spin-alignment/blob/83ebc86e8da0b02e2aec902b83914976d8cd87f6/paper/main.tex#L292-L311)
- 超阈边的总贡献至多 $\|B_0v\|^2-m_0$，其中 $\|v\|=1$。边 Gram 矩阵对角为 $2$，每个非对角元至多 $1$，所以最大本征值至多 $m_0+1$。空图贡献零。对角跨度贡献一。取 $c_1=c_2=1/\sqrt2$ 时，谱为 $2^{[2]},(1/2)^{[8]},0^{[6]}$，故上界二可达。两个双站边缘是翻转不变投影的混合，单站 Bloch 向量为零。第 101 行的旧信道覆盖来源正确。
- $\operatorname{Tr}(W-I)_+\le3$ 给 $K_k(W)\le k+3$，正性和等迹再给 $K_k(W)\le8$。产品达到逐秩最小值 $\min(k+3,8)$。所有其他层经共同 Hamming 顺序相加。全翻转保留 $A_1,\tau$，也在成对基中只共轭 $c_i$。两类纯态因此各自覆盖整个 CPTP 区间，线性及 Ky Fan 凸性给对应凸包。

### 第 105–111 行 · 脚本证据、开放路线及先前文献 · VALID WITH FIXES

第 109 行的等价式正确，因为 $K_k(R_2(P))-K_k(R_1(P))=2$，而同一投影上 $\delta_1-\delta_2=\operatorname{Tr}[E(R_2-R_1)]-2$。若证明该前缀上界，式 (3) 的括号在 $x\ge1$ 时至少为 $\delta_2$。现有交替搜索只给有限次变分迭代的观察值。剩余参数、秩及无限制三体层依然需要证明。

用指定解释器和 `nice -n 10` 重新运行了 `verify_exact.py` 与 `check_round2.py` 至 `check_round5.py`。五个进程均退出 0，但沙箱对每次调用报告 `nice: setpriority: Operation not permitted`，因此执行完成，优先级调整未生效。Round 5 复现 26 个态上的两项恒等式、156 个有理端点投影比较、64 个图证书，也复现 7,169 个数值态、1,025 个成对基谱、端点超额 $1.42\times10^{-14}$、有理常数缺口超额 0，以及交替搜索的三个记录值。Round 4 的 450 个四量子比特精确非满秩前缀通过。Round 5 的整数部分使用实投影，即使输入态为复数也只需迹中的实部。这里检验的是选定投影，而数值部分才对每个样本用谱最大化。原文应把两项恒等式的计数澄清为各 26 个样本。 [Round 5 检查脚本](../scripts/check_round5.py) · [Round 4 检查脚本](../scripts/check_round4.py)

**新颖性。** arXiv:2609.37240v2 仍把全域精确 majorization 列为猜想，GitHub AIM #1040 标记为 PARTIAL。固定 GitHub 稿已包含四量子比特两体层、全翻转恒等式、三体阈值归约及 $A_1\le4/5$ 的矩估计。Zenodo 23253915 包含三量子比特结果，以及较大系统的全 PPT 和稳定子输入情形。另查了 Zhang 的全文第 2–3 节。其均匀 $\mu$ 的支持及剪裁谱到目标三体算符的推导没有写出，故该文不足以确认无限制三体层已有证明。 [arXiv 原猜想](https://arxiv.org/html/2609.37240v2#S1) · [GitHub AIM #1040](https://github.com/MColbrook/AIM/blob/main/problems/1040-exact-majorization-of-depolarizing-channel-outputs.md) · [GitHub 四站证明](https://github.com/Steve11ex/compatible-spin-alignment/blob/83ebc86e8da0b02e2aec902b83914976d8cd87f6/paper/main.tex#L130-L196) · [Zenodo Wang](https://zenodo.org/records/23253915) · [Zhang 全文](https://yuxuanzhang1995.github.io/assets/pdf/agentic/songchen-n4.pdf)

需明确引用 Gour–Wallach 定理 6 和 Lewis 引理 2。两者已经给出完全相同的三种划分纯度与四-tangle 恒等式。Lewis 附录 B 定理 16 还证明，每个单站均为 $I/2$ 的四量子比特纯态均可在局部酉下写成配对 magic-basis 对角形。该文所用基的向量可统一重定相位为成对翻转固定向量。因此结合协变性，我得到第 101 行的锐界适用于**所有单站边缘均为 $I/2$ 的四量子比特纯态**，按凸性也适用于它们的凸包。此范围内的普通三体 majorization 已由旧矩估计覆盖。 [Gour–Wallach](https://arxiv.org/abs/1006.0036) · [Lewis，引理 2 和附录 B 定理 16](https://arxiv.org/html/2611.05757v2)

在这次有限的 arXiv、Zenodo 和 GitHub 检索范围内，单体对两体缺口的定量比较、导出的四站信道端点、保留最大本征值的矩改进和图界对三体超额的应用，未发现直接重复。优先权仍属暂定。

## 从零写的独立交叉检查

用 Pauli 字符串 $T$ 展开状态，各系数为 $a_T=\operatorname{Tr}(\rho T)$。信道把重量 $w$ 的系数乘以 $(1-p)^w$。第 $j$ 层中同一字符串的系数为 $2^{-j}\binom{4-w}{j-w}a_T$。由此直接组成信道和层算符，代码无边缘规约，也未导入原脚本。包括 1,732 个纯态或混合态、十个参数、277,120 个前缀比较。最大超额 $1.44\times10^{-15}$。三个根式端点在各自秩的最大超额依次为 $2.78,2.78,4.44$ 乘 $10^{-16}$，缺口比较最大超额为 $2.27\times10^{-13}$（未缩放层）。矩残差为 $3.55\times10^{-14}$。888 个样本满足矩条件，其最大三体超额为 $2.29513670399$。图界锐性例的超额为 2。这些是有限抽样复核。Context7 配额已满，数值例程据 NumPy 2.5 文档核对，本地版本为 2.5.5。 [NumPy eigvalsh](https://numpy.org/doc/2.5/reference/generated/numpy.linalg.eigvalsh.html)

```python
from itertools import product
from math import comb
from functools import reduce
import numpy as np

rng = np.random.default_rng(908731)
paulis = (np.eye(2), np.array([[0, 1], [1, 0]]),
          np.array([[0, -1j], [1j, 0]]), np.diag([1, -1]))
words = list(product(range(4), repeat=4))
basis = np.array([reduce(np.kron, (paulis[i] for i in u)) for u in words])
weights = np.array([sum(i != 0 for i in u) for u in words])
flat = basis.reshape(256, 256)
def gaussian(shape):
    return rng.standard_normal(shape) + 1j * rng.standard_normal(shape)
def prefix(m):
    return np.linalg.eigvalsh(m)[..., ::-1].cumsum(axis=-1)

vacuum = np.eye(16)[0]
ghz = vacuum + 1j*np.eye(16)[15]
dicke = np.array([5 if i == 0 else 2 if i.bit_count() == 2 else 0 for i in range(16)])
eye4 = np.eye(4)
e = (eye4[0] - eye4[3])/np.sqrt(2)
f = (eye4[1] + eye4[2])/np.sqrt(2)
sharp = np.kron(e, e) + np.kron(f, f)
local = gaussian((4, 128, 2))
prods = np.einsum("ni,nj,nk,nl->nijkl", *local).reshape(-1, 16)
prods = prods / np.linalg.norm(prods, axis=1, keepdims=True)
vecs = np.vstack([vacuum, ghz, dicke, sharp, prods, gaussian((768, 16)),
                  *(prods + e*gaussian(prods.shape) for e in (1e-7, 1e-4, .01, .13, .43))])
vecs /= np.linalg.norm(vecs, axis=1, keepdims=True)
pure = vecs[:, :, None] * vecs[:, None, :].conj()
g = gaussian((192, 16, 3))
mix = g @ g.conj().transpose(0, 2, 1)
mix /= np.trace(mix, axis1=1, axis2=2).real[:, None, None]
states = np.concatenate([pure, mix])
a = (states.reshape(-1, 256) @ flat.conj().T).real

def assemble(values):
    return (values @ flat).reshape(-1, 16, 16)

def layer(j):
    factors = [comb(4-w, j-w)/2**j if w <= j else 0 for w in weights]
    return assemble(a * factors)

r1, r2, w = (layer(j) for j in (1, 2, 3))
def channel_gap(p):
    single = [1-p/2, p/2]
    ref = np.sort(np.prod(list(product(single, repeat=4)), axis=-1))[::-1].cumsum()
    return prefix(assemble(a*((1-p)**weights)/16)) - ref

p_grid = (19/29, 15/23, 17/26, 2/3, .71, .89, 1, 1.14, 1.31, 4/3)
all_gap = max(channel_gap(p).max() for p in p_grid)
for k in (2, 3, 4):
    c = 2*k + 7 + 2*np.sqrt(6)
    delta_gap = prefix(c*r2-r1)[:, k-1].max() - (c*(3*k+3)-(3*k+1))
    endpoint_gap = channel_gap(2*(c-1)/(3*c-2))[:, k-1].max()
    assert delta_gap < 2e-12 and endpoint_gap < 2e-12
    print(f"k={k}: deficit excess={delta_gap:.3g}; radical endpoint={endpoint_gap:.3g}")
a1 = np.square(a[:len(pure), weights == 1]).sum(axis=1)
tau = (np.square(a[:len(pure)]) @ ((-1.)**weights))/16
lam = np.linalg.eigvalsh(w[:len(pure)])
moment = np.max(abs(np.square(lam).sum(axis=1) - (8 + 3*a1 + 2*tau)))
ok = 3*a1 + 2*tau - a1*a1/4 <= 4
stop = np.maximum(lam-1, 0).sum(axis=1)
assert all_gap < 2e-12 and moment < 2e-12 and stop[ok].max() <= 3 + 2e-12
print(f"{len(states)} states, {len(states)*len(p_grid)*16} channel prefixes: {all_gap:.3g}")
assert np.max(abs(lam[3] - np.repeat([0., .5, 2.], [6, 8, 2]))) < 2e-12
print(f"graph equality stop={stop[3]:.12g}")
print(f"moment residual={moment:.3g}; {sum(ok)} pass criterion; max stop={stop[ok].max():.12g}")
```
