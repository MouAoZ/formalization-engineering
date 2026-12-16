"""Code-oriented Lean 4 phrase-by-phrase translation for Theorem 1.1 (AffineLineWeightBound.lean L38–75)."""
from __future__ import annotations
import hashlib
from pathlib import Path

LEAN_SOURCE_PATH = Path(__file__).resolve().parent / "AffineLineWeightBound.lean"
EXPECTED_SHA256 = "8558294f0795b9c8024b23f6e1e28220ae526ab74dca6b6d206ab8c4079b48ce"

PHASES = [
    ("01", "声明签名：显式参数、类型类实例与结论类型", [38, 40, 41, 43]),
    ("02", "局部绑定与滤子极限：把不等式归约为充分大的 n", [47, 52, 54, 57]),
    ("03", "张量幂构造：Künneth 单射嵌入 + 命题 1.5 上界", [58, 60, 62, 63]),
    ("04", "实数幂改写与指数代数：用 hexp 和 hpow 闭合目标", [66, 69, 74]),
]

# Each entry: (start_line, end_line, short_summary, pairs[(lean_clause, code_oriented_zh)], extra_note_or_None)
BLOCKS = {
    38: (
        38,
        39,
        "公开定理名 + 基域 k、素数 ℓ（带类型类约束）与复嵌入 ι",
        [
            (
                "public theorem affineLine_h1c_hasWeightsAtMost",
                "公开定理声明（位于 namespace WeilII 内，全名 WeilII.affineLine_h1c_hasWeightsAtMost）；h1c 即 H¹_c",
            ),
            (
                "(k : Type*) [Field k] [Finite k]",
                "k 是一个宇宙多态类型（Type* 即隐式宇宙参数 Type u，这里指基域的底集合）；[...] 触发类型类搜索，Lean 自动在环境中寻找实例：k 有域结构，k 作为集合有限",
            ),
            (
                "(ℓ : ℕ) [Fact ℓ.Prime] [Fact (ringChar k ≠ ℓ)]",
                "ℓ 是类型为 ℕ 的显式参数；Lean 自动在环境中寻找两个 Fact 实例：ℓ 是素数，ℓ 不同于基域 k 的特征",
            ),
            (
                "(ι : PadicAlgCl ℓ →+* ℂ)",
                "ι 是显式参数，类型为保单位环同态（→+*），把 ℓ 进数域的代数闭包嵌入复数域 ℂ（域同态自动单射）",
            ),
        ],
        "语法边界：圆括号 (...) 为显式参数，方括号 [...] 为类型类实例参数（调用时由 Lean 自动合成）。缺失 Fact (ringChar k ≠ ℓ) 会改变定理适用范围。",
    ),
    40: (
        40,
        40,
        "仿射直线上的 ℓ 进层 E、lisse 证明项 hE 与实数权重界 w",
        [
            (
                "(E : ProEtale.AdicSheaf ℓ (affineLine k))",
                "E 是显式参数，类型为 k 上仿射直线 affineLine k 的 pro-étale 站点上的 ℓ 进层",
            ),
            (
                "(hE : ProEtale.IsAdicLisseSheaf E)",
                "hE 是显式证明项参数，类型是命题「E 是 lisse 层」，调用方必须显式传入该证明",
            ),
            (
                "(w : ℝ)",
                "w 是类型为 ℝ 的显式实数参数（不要求非负或为整数），作为逐点权重的上界",
            ),
        ],
        "类型说明：IsAdicLisseSheaf E 是 Prop，hE 是该命题的项；下游构造 geometricFiberPullback 通过 hE 的类型隐式推断出层 E。",
    ),
    41: (
        41,
        42,
        "逐点权重假设 hw（作用于 E 的几何纤维拉回）",
        [
            (
                "(hw : WeilSheaf.HasWeightsAtMost ι",
                "hw 是显式证明项参数，命题为：在嵌入 ι 下，下方 Weil 层满足逐点权重上界条件",
            ),
            (
                "(WeilSheaf.geometricFiberPullback hE : WeilSheaf k ℓ (affineLine k))",
                "由 hE 构造 E 到几何纤维上的拉回（自带几何 Frobenius 作用）；括号内 `: WeilSheaf k ℓ (affineLine k)` 是类型标注，用于钉死隐式参数推断",
            ),
            (
                "w) :",
                "逐点权重上界取 w（展开定义即：对每个闭点 x，茎上每个特征值 γ 满足 |ι(γ)| ≤ (q_x)^(w/2)）；右括号结束 hw，末尾 `:` 引出定理结论类型",
            ),
        ],
        "上游定义（WeilSheaf/Stalk.lean L336–338）：∀ x : X.finitePoints, (F.stalk x).HasWeightsAtMost ι (residueCard x.1) w；若闭点次数为 d，则底数 q_x = q^d。",
    ),
    43: (
        43,
        46,
        "定理结论：H¹_c 的权重至多为 w + 1；进入 Filter 局部命名空间与 tactic 证明",
        [
            (
                "FrobeniusModule.HasWeightsAtMostOver k ι",
                "结论谓词：下方 Frobenius 模在基域 k（底数 q = Nat.card k）与嵌入 ι 下具有权重上界",
            ),
            (
                "(WeilSheaf.compactlySupportedCohomology (WeilSheaf.geometricFiberPullback hE : WeilSheaf k ℓ (affineLine k)) 1)",
                "对 E 的几何纤维拉回取紧支撑上同调，末尾参数 `1` 指定上同调次数，返回 H¹_c 对应的 FrobeniusModule",
            ),
            (
                "(w + 1) :=",
                "权重上界为 w + 1（展开即 ∀ 特征值 α, ‖ι α‖ ≤ q^((w+1)/2)）；`:=` 之后开始构造该结论类型的证明项",
            ),
            (
                "open Filter in by",
                "局部打开 Filter 命名空间（使 Tendsto、atTop、nhds 可无前缀书写）；`by` 切换到 tactic 证明模式",
            ),
        ],
        "上游定义（FrobeniusModule.lean L124–125, L209–211）：HasWeightsAtMostOver k ι M s 展开为 ∀ α, M.frobeniusEnd.HasEigenvalue α → ‖ι α‖ ≤ (Nat.card k : ℝ)^(s/2)。",
    ),
    47: (
        47,
        51,
        "let 局部定义 F、V、q、b，并用 have 建立正性证明项 hq : 0 < q",
        [
            (
                "let F := WeilSheaf.geometricFiberPullback (k₀ := k) hE",
                "局部定义 F 为 E 的几何纤维拉回；`(k₀ := k)` 用命名参数显式传入基域 k，E 由 hE 类型自动推断",
            ),
            (
                "let V := WeilSheaf.compactlySupportedCohomology F 1",
                "局部定义 V 为 F 的一阶紧支撑上同调 H¹_c（带 Frobenius 作用）",
            ),
            (
                "let q : ℝ := Nat.card k",
                "局部定义实数 q，类型为 ℝ；右侧 Nat.card k : ℕ，Lean 自动插入自然数到实数的强制转换（coercion）",
            ),
            (
                "have hq : 0 < q := Nat.cast_pos.mpr Nat.card_pos",
                "建立局部事实 hq : 0 < q；Nat.card_pos 给出 (0 : ℕ) < Nat.card k，用等价引理 Nat.cast_pos 的反向 `.mpr` 转为 ℝ 中的正性",
            ),
            (
                "let b := (w + 1) / 2",
                "局部定义目标指数 b := (w + 1) / 2，待证上界即 q ^ b",
            ),
        ],
        "hq 在后文复用两次：hq.ne'（q ≠ 0）用于实数幂连续性，hq.le（0 ≤ q）用于幂非负与合并指数。",
    ),
    52: (
        52,
        53,
        "change 按定义归约目标，intro 引入任意特征值 α 及其证明 hα",
        [
            (
                "change V.HasWeightsAtMost ι (Nat.card k) (w + 1)",
                "用定义等价（defeq）的新形式替换当前目标：点记法 `V.HasWeightsAtMost` 将 V 填入模参数，并显式展开底数 Nat.card k",
            ),
            (
                "intro α hα",
                "引入全称量词变量 α 与蕴含前提 `hα : V.frobeniusEnd.HasEigenvalue α`；剩余目标变为 `‖ι α‖ ≤ q ^ b`",
            ),
        ],
        None,
    ),
    54: (
        54,
        56,
        "构造极限证明项 hlim：b + (3/2)/n → b",
        [
            (
                "have hlim : Tendsto (fun n : ℕ ↦ b + (3 / 2 : ℝ) / n) atTop (nhds b) := by",
                "声明局部极限事实 hlim：函数 `fun n : ℕ ↦ b + (3 / 2 : ℝ) / n`（显式标 `: ℝ` 防止 ℕ 整除截断）在 n → +∞（atTop）时趋于 b 的邻域滤子 nhds b",
            ),
            (
                "simpa only [add_zero] using",
                "以仅含规则 `add_zero`（b + 0 = b）的化简器匹配目标，并用 `using` 后的证明项闭合",
            ),
            (
                "(tendsto_const_nhds (x := b)).add",
                "常数序列收敛 `b → b`（显式命名参数 `x := b`），通过点记法 `.add` 与下一项极限相加",
            ),
            (
                "(tendsto_const_div_atTop_nhds_zero_nat (3 / 2 : ℝ))",
                "Mathlib 引理：实常数 (3/2 : ℝ) 除以自然数 n 在 atTop 下趋于 0；相加得极限 b + 0，由上行 simpa 化为 b",
            ),
        ],
        None,
    ),
    57: (
        57,
        57,
        "apply ge_of_tendsto + 复合连续性：将目标归约为最终不等式",
        [
            (
                "apply ge_of_tendsto",
                "反向应用引理 ge_of_tendsto：欲证 `‖ι α‖ ≤ q ^ b`，只需给出收敛到 q ^ b 的序列，并证明它最终 ≥ ‖ι α‖",
            ),
            (
                "((Real.continuous_const_rpow hq.ne').continuousAt.tendsto.comp hlim)",
                "点记法链：由 `hq.ne'` (q ≠ 0) 得 x ↦ q ^ x 全局连续 → `.continuousAt` 取 b 处连续 → `.tendsto` 转为滤子极限 → `.comp hlim` 与指数序列复合，证得 q^(b + 3/(2n)) → q^b",
            ),
        ],
        "apply 执行后，极限前提已由括号内证明项满足，唯一剩余目标是滤子事件 `∀ᶠ n in atTop, ‖ι α‖ ≤ q ^ (b + (3/2)/n)`。",
    ),
    58: (
        58,
        59,
        "filter_upwards 取 n ≥ 2 尾部，并推导正性证明项 hn₀ : 0 < n",
        [
            (
                "filter_upwards [eventually_ge_atTop 2] with n hn",
                "在 atTop 滤子下引入已知最终成立的事件 `eventually_ge_atTop 2`（n 充分大则 2 ≤ n），用 `with n hn` 引入固定 `n : ℕ` 与 `hn : 2 ≤ n`，剥去最终量词",
            ),
            (
                "have hn₀ : 0 < n := lt_of_lt_of_le Nat.zero_lt_two hn",
                "串联 `Nat.zero_lt_two` (0 < 2) 与 `hn` (2 ≤ n)，构造局部事实 `hn₀ : 0 < n`（供后文 positiveTensorPower 及 `hn₀.ne'` 使用）",
            ),
        ],
        None,
    ),
    60: (
        60,
        61,
        "obtain 解构 Künneth 嵌入定理，取出线性单射 u 与交换性 hcomm",
        [
            (
                "obtain ⟨u, hu, hcomm⟩ :=",
                "解构右侧返回的存在与合取命题（∃ u, Injective u ∧ Commutes），绑定线性映射 u、单射证明 hu、与 Frobenius 可交换证明 hcomm",
            ),
            (
                "affineLineCompactSupportKunnethInjection F",
                "调用本项目引理：将 V 的 n 次张量幂嵌入 F 的 n 次外张量幂的第 n 阶紧支撑上同调 W",
            ),
            (
                "(WeilSheaf.isLisse_geometricFiberPullback hE) n hn",
                "依次传入三个显式参数：由 hE 推出的「F 仍为 lisse」证明项、次数 n、以及 `hn : 2 ≤ n`",
            ),
        ],
        "接口设计要点：下游证明只需要单射 hu 与交换性 hcomm，无需展开整个 Künneth 分解。",
    ),
    62: (
        62,
        62,
        "调用命题 1.5，取得外张量幂上同调 W 的权重界 hW",
        [
            (
                "have hW := affineLineExternalTensorPower_hnc_hasWeightsAtMost",
                "调用命题 1.5（ExternalTensorPowerWeightBound.lean），将结果绑定为 hW：W 的权重至多为 n(w + 1) + 3",
            ),
            (
                "k ℓ ι",
                "传入显式参数 k、ℓ、ι；对应的 [Field k] [Finite k] [Fact ℓ.Prime] [Fact (ringChar k ≠ ℓ)] 由 Lean 从当前上下文实例自动合成",
            ),
            (
                "E hE w hw",
                "原样透传算术层 E、lisse 证明 hE、权重界 w 及逐点界证明 hw",
            ),
            (
                "n hn",
                "传入张量次数 n 与 `hn : 2 ≤ n`（注意命题 1.5 要求 2 ≤ n，仅有 0 < n 不够）",
            ),
        ],
        None,
    ),
    63: (
        63,
        65,
        "沿单射 u 将 W 的权重界拉回 V^⊗n，并特化到特征值 α^n 得 hpow",
        [
            (
                "have hpow := FrobeniusModule.HasWeightsAtMost.of_injective",
                "调用单射保权重界引理，并立即特化到特征值 α^n，结果绑定为 `hpow : ‖ι (α ^ n)‖ ≤ q ^ ((n(w+1)+3)/2)`",
            ),
            (
                "(M := V.positiveTensorPower n hn₀)",
                "用命名参数显式指定源模 M 为 V 的正次数张量幂（构造时必须传入 `hn₀ : 0 < n`）",
            ),
            (
                "u hcomm hu hW",
                "依次传入线性映射 u、Frobenius 交换证明 hcomm、单射证明 hu、以及目标空间 W 的权重界 hW",
            ),
            (
                "(α ^ n)",
                "将全称权重界特化到具体标量 `α ^ n`",
            ),
            (
                "(FrobeniusModule.hasEigenvalue_positiveTensorPower hα n hn₀)",
                "传入证明项：由 `hα` 与 `hn₀ : 0 < n` 证明 `α ^ n` 确为 `V.positiveTensorPower n hn₀` 上 Frobenius 的特征值",
            ),
        ],
        None,
    ),
    66: (
        66,
        68,
        "改写 hpow 的幂与范数，并将待证目标转为 n 次幂比较",
        [
            (
                "rw [map_pow, norm_pow] at hpow",
                "`at hpow` 指定只改写假设 hpow：先后用环同态保幂 `map_pow` 与范数保幂 `norm_pow`，把 `‖ι (α ^ n)‖` 改写为 `‖ι α‖ ^ n`",
            ),
            (
                "apply le_of_pow_le_pow_left₀ hn₀.ne' (Real.rpow_nonneg hq.le _)",
                "反向归约目标 `A ≤ B` 为 `A ^ n ≤ B ^ n`：传入 `hn₀.ne'` (n ≠ 0) 与右侧非负证明 `Real.rpow_nonneg hq.le _`（`_` 占位符让 Lean 从目标自动推断指数）",
            ),
            (
                "rw [← Real.rpow_mul_natCast hq.le]",
                "无 `at` 默认改写待证目标；`←` 表示从右向左应用恒等式 `q^(x * n) = (q^x)^n`，将右侧 `(q^(b + (3/2)/n))^n` 合并为 `q^((b + (3/2)/n) * n)`",
            ),
        ],
        None,
    ),
    69: (
        69,
        73,
        "推导实数非零 hnR，并用 rw / dsimp / ring 证明两边指数相等 hexp",
        [
            (
                "have hnR : (n : ℝ) ≠ 0 := Nat.cast_ne_zero.mpr hn₀.ne'",
                "将自然数非零 `hn₀.ne'` 通过 `Nat.cast_ne_zero.mpr` 转换为实数非零证明 `hnR : (n : ℝ) ≠ 0`（供实数约分使用）",
            ),
            (
                "have hexp : (b + (3 / 2 : ℝ) / n) * n = ((n : ℝ) * (w + 1) + 3) / 2 := by",
                "声明局部指数等式 `hexp`，进入子 tactic 块证明",
            ),
            (
                "rw [add_mul, div_mul_cancel₀ _ hnR]",
                "`add_mul` 分配乘法得 `b * n + (3/2)/n * n`；`div_mul_cancel₀ _ hnR` 凭 `hnR` 消去实数分母 n（`_` 自动推断分子）",
            ),
            (
                "dsimp [b]",
                "仅展开局部 let 定义 `b` 为 `(w + 1) / 2`（不展开其余定义）",
            ),
            (
                "ring",
                "调用交换环算术决策程序，自动规范化并闭合两边代数恒等式",
            ),
        ],
        None,
    ),
    74: (
        74,
        75,
        "用 hexp 改写目标指数，以 exact hpow 闭合证明",
        [
            (
                "rw [hexp]",
                "用刚刚证出的等式 `hexp` 改写待证目标的指数，使目标与第 66 行改写后的 `hpow` 类型完全一致",
            ),
            (
                "exact hpow",
                "直接交付证明项 `hpow` 闭合当前目标；沿前面的 `apply` 与 `intro` 自动回推，完成全称定理的证明",
            ),
        ],
        None,
    ),
}


def load_verified_source() -> tuple[str, list[str]]:
    raw = LEAN_SOURCE_PATH.read_text(encoding="utf-8")
    digest = hashlib.sha256(raw.encode("utf-8")).hexdigest()
    assert digest == EXPECTED_SHA256, f"Unexpected Lean source digest: {digest}"
    lines = raw.splitlines()
    # Verify exact partition of every block against lines 38..75
    covered = []
    for _, _, block_ids in PHASES:
        for bid in block_ids:
            lo, hi, _, pairs, _ = BLOCKS[bid]
            expected = " ".join(l.strip() for l in lines[lo - 1 : hi])
            actual = " ".join(k for k, _ in pairs)
            assert actual == expected, (
                f"Lean clause mismatch at L{lo}-L{hi}:\n"
                f"  actual:   {actual}\n"
                f"  expected: {expected}"
            )
            covered.extend(range(lo, hi + 1))
    assert covered == list(range(38, 76)), f"Coverage mismatch: {covered}"
    return raw, lines


if __name__ == "__main__":
    raw, lines = load_verified_source()
    total_pairs = sum(len(b[3]) for b in BLOCKS.values())
    print(f"Verified AffineLineWeightBound.lean ({len(lines)} lines, 38 target lines, {len(BLOCKS)} blocks, {total_pairs} code-oriented clauses).")
