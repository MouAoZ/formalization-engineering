"""HTML generators for Acts 5–8 (including Zoomable Macro↔Micro Workflow & Fable 5.2 Epilogue) and Appendix."""
from __future__ import annotations


def render_act5() -> str:
    return """
<section class="act" id="act-5">
  <div class="act-eyebrow"><span>ACT 05</span> 第五幕 · 动态演化（核心交互大图）</div>
  <h2>工作流如何推动这个工程演化？</h2>
  <p class="act-lead">知道了工程静止时长什么样，现在让它动起来。把宏观的七阶段工程演化，与微观的单次 Agent 执行循环放在<b>同一张可缩放的图谱</b>里——点击「放大到微观」，看清每一条实战技巧究竟发生在系统的哪个位置。</p>

  <div class="method-banner">
    <div class="mb-kicker">工程方法论总纲</div>
    <p class="mb-motto">自顶向下拆解，自底向上声明，从目标向下追索证明义务，按就绪条件并行尝试证明，自底向上确认依赖闭合。</p>
    <div class="prop-chips">
      <span><b>↓</b> 数学拆解（主目标→基建）</span>
      <span><b>↑</b> 定义与声明（基建→主目标）</span>
      <span><b>↓</b> 证明需求（必交项→引理）</span>
      <span><b>∥</b> 并行试证（声明就绪即开工）</span>
      <span><b>↑</b> 闭合确认（依赖→最终目标）</span>
      <span><b>↖</b> 反向剪枝（目标→实际使用）</span>
      <span><b>→</b> 接口影响（变更→所有下游）</span>
    </div>
  </div>

  <!-- UNIFIED ZOOMABLE MACRO <-> MICRO WORKFLOW STUDIO -->
  <div class="workflow-studio" id="workflow-studio" data-zoom="macro">
    <div class="ws-topbar">
      <div class="ws-breadcrumb">
        <span class="ws-badge">交互对象 05 · 宏观 ↔ 微观一体工作流</span>
        <div class="ws-minimap" aria-label="宏观阶段定位条">
          <button data-wf-jump="A">A</button><i>›</i>
          <button data-wf-jump="B">B</button><i>›</i>
          <button data-wf-jump="C">C</button><i>›</i>
          <button data-wf-jump="D">D</button><i>›</i>
          <button data-wf-jump="E" class="mm-hot">E</button><i>›</i>
          <button data-wf-jump="F">F</button><i>›</i>
          <button data-wf-jump="G">G</button>
        </div>
      </div>
      <div class="ws-zoom-ctrl" role="tablist" aria-label="缩放视图切换">
        <button role="tab" aria-selected="true" data-zoom-btn="macro">宏观全景（A → G）</button>
        <button role="tab" aria-selected="false" data-zoom-btn="micro-e">🔍 放大到微观：阶段 E 执行循环</button>
        <button role="tab" aria-selected="false" data-zoom-btn="micro-c">🔍 放大到阶段 C：查库与适配</button>
      </div>
    </div>

    <div class="ws-viewport">
      <!-- LAYER 1: MACRO VIEW -->
      <div class="ws-layer ws-macro" data-layer="macro">
        <div class="macro-flow">
          <button class="mf-node" data-stage="A" aria-pressed="false">
            <span class="mf-id">阶段 A</span>
            <b>项目初始化</b>
            <small>8 项开工基线</small>
          </button>
          <span class="mf-arr">→</span>
          <button class="mf-node" data-stage="B" aria-pressed="false">
            <span class="mf-id">阶段 B</span>
            <b>顶层设计</b>
            <small>路线选型与基建评估</small>
          </button>
          <span class="mf-arr">→</span>
          <div class="mf-zoomable">
            <button class="mf-node" data-stage="C" aria-pressed="false">
              <span class="mf-id">阶段 C</span>
              <b>拆分与查库适配</b>
              <small>复用 / 桥接 / 建库</small>
            </button>
            <button class="mf-lens-btn" data-zoom-btn="micro-c" title="放大查看阶段 C 查库决策树">🔍 放大查库流</button>
          </div>
          <span class="mf-arr">→</span>
          <button class="mf-node" data-stage="D" aria-pressed="false">
            <span class="mf-id">阶段 D</span>
            <b>陈述与三重冻结</b>
            <small>工具链 / 依赖 / 目标</small>
          </button>
          <span class="mf-arr">→</span>
          <div class="mf-zoomable mf-hero-stage">
            <button class="mf-node mf-node-e" data-stage="E" aria-pressed="true">
              <span class="mf-id">阶段 E · 微观入口</span>
              <b>任务执行与试证</b>
              <small>隔离 · 工作集 · 编译 · 审计</small>
            </button>
            <button class="mf-lens-btn mf-lens-primary" data-zoom-btn="micro-e">🔍 点击放大进入微观循环</button>
          </div>
          <span class="mf-arr">→</span>
          <button class="mf-node" data-stage="F" aria-pressed="false">
            <span class="mf-id">阶段 F</span>
            <b>动态重排与重构</b>
            <small>剪枝 · 合并 · 子树替换</small>
          </button>
          <span class="mf-arr">→</span>
          <button class="mf-node" data-stage="G" aria-pressed="false">
            <span class="mf-id">阶段 G</span>
            <b>三线验收与发布</b>
            <small>论文库 / 理论库 / 复用</small>
          </button>
        </div>

        <div class="macro-feedback">
          <span>↺ 动态反馈闭环（阶段 F 会直接改写上游任务图，而非执行写死的静态 DAG）：</span>
          <em>证明成功 → 更新实际依赖 &amp; 剪枝</em>
          <em>重复失败 → 重切任务</em>
          <em>缺基础理论 → 派生理论建设（回 B/C）</em>
          <em>陈述有误 → 语义重审出新版本（回 D）</em>
          <em>路线成本失控 → 节点子树替换（回 B）</em>
        </div>

        <div class="stage-inspector" id="macro-inspector" aria-live="polite">
          <div class="si-panel" data-stage-panel="A" hidden>
            <div class="si-head"><b>阶段 A · 项目初始化（八项必交说明）</b><span>产出：新成员可直接上手的项目宪法</span></div>
            <div class="si-8">
              <span><b>1. 原料准备</b>论文版本、TeX、勘误</span>
              <span><b>2. 委托界定</b>必交结论与外部前提</span>
              <span><b>3. 信任策略</b>公理、检查器与未完边界</span>
              <span><b>4. 已有调查</b>Mathlib / 上游 / 历史尝试</span>
              <span><b>5. 环境基线</b>工具链、依赖锁、缓存源</span>
              <span><b>6. 架构设计</b>表示约定、模块边界</span>
              <span><b>7. 协作安排</b>负责人、审阅人、写权限</span>
              <span><b>8. 资源预算</b>时间、费用、并发与停点</span>
            </div>
          </div>
          <div class="si-panel" data-stage-panel="B" hidden>
            <div class="si-head"><b>阶段 B · 顶层设计</b><span>架构决策决定十万行级成本</span></div>
            <p>确定主要数学目标与候选证明路线。关键在于提前评估每条路线会牵出多少缺失的基础理论——例如在 CFSG 或 Poincaré 级别工程中，一次正确的顶层路线选择节约的成本，远超任何局部 tactic 优化。此阶段可直接派生独立的理论建设项目。</p>
          </div>
          <div class="si-panel" data-stage-panel="C" hidden>
            <div class="si-head"><b>阶段 C · 拆分依赖与查库适配</b><span>严格区分「查不到」与「不存在」</span></div>
            <p>遇到需要的数学结果时，先在固定库版本中检索：能用则直接复用，表示不同则写最小桥接，确实缺失则权衡局部实现、独立建库还是改换证明路线。所有路线最终都必须经过<b>最小调用验证</b>。<button class="inline-zoom" data-zoom-btn="micro-c">放大查看查库决策树 🔍</button></p>
          </div>
          <div class="si-panel" data-stage-panel="D" hidden>
            <div class="si-head"><b>阶段 D · 形式陈述与三重冻结</b><span>动态发展的公共库 + 可复现的单篇论文</span></div>
            <div class="si-3">
              <div><b>① 工具链基线</b><p>锁 <code>lean-toolchain</code>，确保编译环境完全可复现。</p></div>
              <div><b>② 依赖快照</b><p>锁 <code>lake-manifest.json</code>，公共库可继续演进，本次执行绑定固定快照；升级是带回归检查的独立操作。</p></div>
              <div><b>③ 数学目标</b><p>锁声明签名，防止执行者在试证时无意改弱或偷换命题。</p></div>
            </div>
          </div>
          <div class="si-panel" data-stage-panel="E">
            <div class="si-head"><b>阶段 E · 任务执行（宏观大图中的「微观执行舱」）</b><span>所有 Agent 实战技巧都在这里发生</span></div>
            <p>当声明与冻结快照就绪，任务进入隔离工作区执行循环：构造工作集、试证、编译、读首错、分流提交或交回失败现场。上下文压缩、Prompt Caching、Worktree 隔离、编译加速、Stop Hook、角色交接——每一项经验都有精确的发生位置。<button class="inline-zoom" data-zoom-btn="micro-e">点击放大进入阶段 E 微观循环 🔍</button></p>
          </div>
          <div class="si-panel" data-stage-panel="F" hidden>
            <div class="si-head"><b>阶段 F · 动态重排与工程重构（节点子树替换）</b><span>任务图本身在运行中被改写</span></div>
            <p>我们并非预先知道整篇论文需要哪些引理。证明成功会刷新实际依赖并触发剪枝；发现等价实现就合并桥接；重复失败就重切任务；路线失控则保留父节点接口，用新子树替换整个旧分支——这直接决定了<b>只跑静态 DAG 的调度器无法满足自主形式化需求</b>。</p>
          </div>
          <div class="si-panel" data-stage-panel="G" hidden>
            <div class="si-head"><b>阶段 G · 三线独立验收与双库发布</b><span>分别对三类读者负责</span></div>
            <div class="si-3">
              <div><b>论文主目标验收</b><p>证明是否闭合、公理是否合规、原文语义是否忠实 → 发布至论文形式化库。</p></div>
              <div><b>理论基建验收</b><p>接口是否一般、是否引入不必要依赖、是否值得长期维护 → 发布至理论基础库。</p></div>
              <div><b>复用关系验收</b><p>真实下游调用方能否在自己的环境中顺利消费这些新设施。</p></div>
            </div>
          </div>
        </div>
      </div>

      <!-- LAYER 2: MICRO VIEW — STAGE E EXECUTION LOOP -->
      <div class="ws-layer ws-micro" data-layer="micro-e" hidden>
        <div class="micro-head">
          <div>
            <span class="mh-pill">已放大：宏观 阶段 E 内部结构</span>
            <h4>单次任务执行与反馈循环 —— 每一条 Agent 工程经验的发生位置</h4>
          </div>
          <button class="btn-back-macro" data-zoom-btn="macro">← 缩小回宏观全景</button>
        </div>

        <div class="micro-loop">
          <div class="ml-rail">
            <div class="ml-step">
              <span class="ms-num">E1</span>
              <b>领取任务与冻结快照</b>
              <p>绑定任务号、尝试号、工具链、依赖锁与冻结目标</p>
            </div>
            <span class="ml-arr">→</span>
            <div class="ml-step">
              <span class="ms-num">E2</span>
              <b>建立隔离工作区</b>
              <p>从冻结提交分出独立目录，避免并发候选互相踩踏</p>
              <button class="eng-pin" data-pin="worktree" aria-pressed="true">📌 Worktree 隔离</button>
            </div>
            <span class="ml-arr">→</span>
            <div class="ml-step">
              <span class="ms-num">E3</span>
              <b>拉取依赖、索引与缓存</b>
              <p>核对输入指纹恢复 <code>.olean</code> 与声明索引</p>
              <button class="eng-pin" data-pin="cache" aria-pressed="false">📌 缓存局域性</button>
            </div>
            <span class="ml-arr">→</span>
            <div class="ml-step ml-loop-node">
              <span class="ms-num">E4</span>
              <b>构造模型工作集</b>
              <p>装入目标、邻近声明、首错、已排除路线与禁改项</p>
              <div class="pin-row">
                <button class="eng-pin" data-pin="compact" aria-pressed="false">📌 上下文压缩</button>
                <button class="eng-pin" data-pin="pcache" aria-pressed="false">📌 Prompt Caching</button>
              </div>
            </div>
            <span class="ml-arr">→</span>
            <div class="ml-step ml-loop-node">
              <span class="ms-num">E5</span>
              <b>形式化试证</b>
              <p>模型生成证明步、调用检索或局部策略</p>
            </div>
            <span class="ml-arr">→</span>
            <div class="ml-step ml-loop-node">
              <span class="ms-num">E6</span>
              <b>编译与获取反馈</b>
              <p>Lean elaboration / Lake 编译，读取第一条精确诊断</p>
              <button class="eng-pin" data-pin="compile" aria-pressed="false">📌 编译加速</button>
            </div>
          </div>

          <div class="ml-gate">
            <div class="mg-head">
              <b>E7 · 本轮退出与分流判定</b>
              <div class="pin-row">
                <button class="eng-pin" data-pin="stophook" aria-pressed="false">📌 Stop Hook 退出判定</button>
                <button class="eng-pin" data-pin="handoff" aria-pressed="false">📌 角色交接（Handoff）</button>
              </div>
            </div>
            <div class="mg-branches">
              <div class="mg-b mg-loop"><b>↺ 可继续（预算内）</b><span>把首错与新线索写回工作集，回到 E4 下一轮迭代</span></div>
              <div class="mg-b mg-ok"><b>✓ 候选完成</b><span>提交补丁、命令与输入摘要 → <b>独立审计</b> → 回写宏观阶段 F</span></div>
              <div class="mg-b mg-warn"><b>✕ 预算耗尽 / 无新信息</b><span>交回可复现失败现场与已排除路径 → 回宏观阶段 F 重调度</span></div>
              <div class="mg-b mg-up"><b>⚠ 发现上游或规格问题</b><span>严禁私改目标！提交依赖/接口变更请求 → 回宏观阶段 D/F</span></div>
            </div>
          </div>
        </div>

        <div class="pin-inspector" id="pin-inspector" aria-live="polite">
          <div class="pi-card" data-pin-panel="worktree">
            <b>📌 Worktree 隔离（发生在 E2 建立工作区）</b>
            <p>同一台机器上并发跑多个候选证明时，<code>git worktree</code> 为每次尝试分配独立磁盘工作区。即便两个 Agent 尝试完全不同的证明路线，也不会相互覆盖未提交的修改或污染构建状态。</p>
          </div>
          <div class="pi-card" data-pin-panel="cache" hidden>
            <b>📌 缓存局域性（发生在 E3 拉取依赖与缓存）</b>
            <p>每次冷编译 Mathlib + 上游库成本极高。只有当缓存键严格绑定工具链、依赖快照与编译参数，且在局域存储就近复用时，微循环才能在秒级/分钟级启动。</p>
          </div>
          <div class="pi-card" data-pin-panel="compact" hidden>
            <b>📌 上下文压缩 Compaction（发生在 E4 维护工作集）</b>
            <p>长对话会迅速塞满上下文并降低推理质量。压缩前必须把<b>禁改项、期望/实际类型差异、已证伪路径</b>落盘到外部文件，防止压缩保住了引理名字却丢掉了适用前提。</p>
          </div>
          <div class="pi-card" data-pin-panel="pcache" hidden>
            <b>📌 Prompt Caching（发生在 E4 构造工作集）</b>
            <p>多轮试证中，稳定的前缀（项目约定、目标签名、只读依赖接口）放在前部、易变的编译报错附在尾部，能成倍降低 46 亿级 Token 消耗中的重复输入费用与首字延迟。</p>
          </div>
          <div class="pi-card" data-pin-panel="compile" hidden>
            <b>📌 编译加速（发生在 E6 编译反馈）</b>
            <p>E4 → E5 → E6 是整个系统频率最高的内循环。编译延迟每缩短一半，单位预算内模型能完成的试错迭代就翻倍——但也要警惕单机并发编译互相拖垮（见第六幕）。</p>
          </div>
          <div class="pi-card" data-pin-panel="stophook" hidden>
            <b>📌 Stop Hook 退出判定（发生在 E7 分流门）</b>
            <p>不能单凭模型口头宣布「我证明完了」就退出。Stop Hook 在会话准备终止时强制触发校验：是否残留 <code>sorry</code>、是否触碰禁改文件、是否通过最小构建，避免虚假完成进入队列。</p>
          </div>
          <div class="pi-card" data-pin-panel="handoff" hidden>
            <b>📌 角色交接 Handoff（发生在一次运行终止 ↔ 下一次运行开始之间）</b>
            <p>当一次尝试因预算耗尽或需切换角色（证明者 → 审阅者）而结束时，交接物不是聊天记录，而是结构化的现场快照：冻结基线、补丁、第一条错误与明确下一步建议。</p>
          </div>
        </div>
      </div>

      <!-- LAYER 3: MICRO VIEW — STAGE C RETRIEVAL & ADAPTATION -->
      <div class="ws-layer ws-micro" data-layer="micro-c" hidden>
        <div class="micro-head">
          <div>
            <span class="mh-pill">已放大：宏观 阶段 C 内部结构</span>
            <h4>拆分依赖与查库适配决策树 —— 严格区分「查不到」与「不存在」</h4>
          </div>
          <button class="btn-back-macro" data-zoom-btn="macro">← 缩小回宏观全景</button>
        </div>
        <div class="c-flow">
          <div class="cf-start"><b>需要一个数学结果</b><span>先写清期望类型、允许前提、当前表示与固定库版本</span></div>
          <div class="cf-cols">
            <div class="cf-branch cf-hit">
              <div class="cfb-head">命中已有实现</div>
              <div class="cfb-opt"><b>可直接复用</b><span>参数与实例对齐 → 直接调用并记录版本</span></div>
              <div class="cfb-opt"><b>表示或接口不同</b><span>写适配与桥接引理，证明转换保性质</span></div>
            </div>
            <div class="cf-branch cf-miss">
              <div class="cfb-head">暂未发现（先核查索引覆盖与术语差异！）</div>
              <div class="cfb-opt"><b>论文专有</b><span>局部实现，留在 <code>Papers/</code>，不污染公共库</span></div>
              <div class="cfb-opt"><b>具有复用价值</b><span>派生独立理论建设任务，走 <code>Theory/</code> 接口审计</span></div>
              <div class="cfb-opt cf-reroute"><b>建设成本过高</b><span>回到宏观阶段 B 调整证明路线！</span></div>
            </div>
          </div>
          <div class="cf-end"><b>必经关口：最小调用验证（Minimal Call Check）</b><span>在同版模块中把真实参数喂给候选，记录第一处无法统一的参数——区分缺实例、表示差异与数学缺口。</span></div>
        </div>
      </div>
    </div>
  </div>

  <!-- REAL STORY #1: THEOREM 2.4 vs CONSTRUCTION 2.5 -->
  <div class="story-box" id="story-1">
    <div class="st-top">
      <div>
        <span class="st-tag">WEIL II 真实案例 01 · 依附于宏观阶段 F（动态调度与剪枝）</span>
        <h3>Theorem 2.4 究竟是不是 Construction 2.5 的依赖？</h3>
      </div>
      <div class="st-switch" role="tablist" aria-label="切换计划依赖与实际闭包">
        <button role="tab" aria-selected="true" data-s1="planned">① 原文与注释中的计划图</button>
        <button role="tab" aria-selected="false" data-s1="actual">② Lean 成品追踪的实际图</button>
      </div>
    </div>

    <div class="s1-body">
      <div class="s1-view" data-s1-panel="planned">
        <div class="s1-chain">
          <div class="s1-n s1-n-block"><b>Theorem 2.4</b><span>一般超平面弱 Lefschetz</span></div>
          <span class="s1-a">⟶ 注释写着 “Apply Theorem 2.4” ⟶</span>
          <div class="s1-n"><b>Construction 2.5</b><span>链式截面构造</span></div>
          <span class="s1-a">⟶</span>
          <div class="s1-n"><b>Proposition 1.5</b><span>外张量幂权重界</span></div>
          <span class="s1-a">⟶</span>
          <div class="s1-n s1-n-main"><b>Theorem 1.1</b><span>主定理</span></div>
        </div>
        <p><code>Construction25.lean</code> 第 36 行的证明注释明确写着 “Apply Theorem 2.4 to this graph …”。如果调度器照着论文注释建硬依赖，Worker 就会卡在那里干等 2.4 完成——<b>应该让它继续等吗？</b> 点右上角切换到「实际图」看看真相。</p>
      </div>

      <div class="s1-view" data-s1-panel="actual" hidden>
        <div class="s1-actual-grid">
          <div class="s1-root"><b>Katz 比较定理</b><code>exists_denseOpen_isIso_hyperplaneCohomologyComparison</code></div>
          <div class="s1-fork">
            <div class="s1-branch">
              <span>分支 A：</span>
              <em>一般超平面零延拓消没</em> → <b>Theorem 2.4</b>
              <small>传递闭包 264,567 声明 · 独立目标</small>
            </div>
            <div class="s1-branch s1-branch-hit">
              <span>分支 B：</span>
              <em>链式截面基本开集</em> → <em>一般 lisse 层截面构造</em> → <b>Construction 2.5</b> &amp; <b>Prop 1.5</b> → <b>Theorem 1.1</b>
              <small>2.5 闭包 264,638 声明 · <b>不含一般 Theorem 2.4！</b>（1.1 闭包 295,247 声明亦不含 2.4）</small>
            </div>
          </div>
        </div>
        <div class="s1-table-wrap">
          <table>
            <thead><tr><th>已发布单根追踪（80cf3549）</th><th>可达声明数</th><th>含一般 Thm 2.4</th><th>含 Katz 比较</th><th>命中 96 个排除名</th></tr></thead>
            <tbody>
              <tr><td>Theorem 2.4</td><td>264,567</td><td>是</td><td>是</td><td>0</td></tr>
              <tr><td>Construction 2.5</td><td>264,638</td><td><strong>否</strong></td><td>是</td><td>0</td></tr>
              <tr><td>Theorem 1.1</td><td>295,247</td><td><strong>否</strong>（含 1.5 与通用构造）</td><td>是</td><td>0</td></tr>
            </tbody>
          </table>
        </div>
      </div>

      <div class="s1-punch">
        <div class="s1-q"><b>追问：</b>既然 Construction 2.5 和 Theorem 1.1 的实际证明都没用到 Theorem 2.4，那调度器是不是可以把 Theorem 2.4 直接剪枝删掉？</div>
        <button class="btn-reveal" id="btn-s1-reveal">揭晓答案</button>
        <div class="s1-ans" id="s1-ans" hidden>
          <b>答案：不能！</b>因为项目委托清单本身包含 7 个独立交付目标，Theorem 2.4 是显式合同交付项。你可以<b>撤掉「2.5 等待 2.4」的调度阻塞边</b>，却不能删除 2.4 的交付责任——这就是<b>需求分析直接决定自动化调度与剪枝边界</b>的活教材。
        </div>
      </div>
    </div>
  </div>
</section>
"""


def render_act6() -> str:
    return """
<section class="act" id="act-6">
  <div class="act-eyebrow"><span>ACT 06</span> 第六幕 · 系统落地</div>
  <h2>为了实现这些工作流，我们需要什么样的系统？</h2>
  <p class="act-lead">直到现在，才轮到讨论外层 Harness 和工程基础设施。有了第五幕这份清晰的需求单，你终于可以按<b>职责</b>评估任何现有工具，而不是被新名词牵着走。</p>

  <div class="object-stage" id="act-6-harness">
    <div class="stage-bar">
      <span class="stage-title">交互对象 06 · 外层调度 Harness 的 11 项职责 &amp; 架构倾向图谱</span>
      <span class="stage-tip">点击不同调度 Harness，对比它的拓扑倾向、核心解决的问题，以及覆盖的职责区域</span>
    </div>

    <div class="topo-intro">
      <b>没有「万能调度器」——每个外层 Harness 都有鲜明的拓扑设计倾向：</b>
      <span><i>Lead-Worker</i>（主控会话直管）</span>
      <span><i>Router-Worker</i>（只路由鉴权不写代码）</span>
      <span><i>侧道 Coordinator-Leader-Worker</i>（监控/合并队列分离）</span>
      <span><i>蜂群 + 看板 / 工单池</i>（去中心拉取认领）</span>
      <span><i>依赖图驱动</i>（按数学前置自动解锁）</span>
    </div>

    <div class="tool-pills" role="tablist" aria-label="外层 Harness 工具映射">
      <button role="tab" aria-selected="true" data-tool="all">全部 11 项职责</button>
      <button role="tab" aria-selected="false" data-tool="sheaf">SHEAF</button>
      <button role="tab" aria-selected="false" data-tool="superagent">dsh-superagent-prototype</button>
      <button role="tab" aria-selected="false" data-tool="teams">Claude Agent Teams</button>
      <button role="tab" aria-selected="false" data-tool="orca">Orca</button>
      <button role="tab" aria-selected="false" data-tool="multica">Multica</button>
      <button role="tab" aria-selected="false" data-tool="symphony">OpenAI Symphony</button>
      <button role="tab" aria-selected="false" data-tool="gascity">Gas Town / Gas City</button>
      <button role="tab" aria-selected="false" data-tool="paperclip">Paperclip</button>
    </div>

    <div class="tool-card" id="tool-card" aria-live="polite">
      <div class="tc-top">
        <span class="tc-topo" id="tc-topo">总览 · 11 项通用职责</span>
        <b id="tc-name">按职责与拓扑选型，而不是被工具名牵着走</b>
      </div>
      <div class="tc-cols">
        <div><label>主要解决什么问题</label><p id="tc-problem">把第五幕的工作流规则交给长期运行的程序执行，解决并发领取、状态持久化、预算止损与异常升级问题。</p></div>
        <div><label>架构机制与替换底线</label><p id="tc-mech">外层 Harness 可以随生态演进随时替换；无论换哪一种拓扑，都必须接回底层的数学就绪条件、独立审计与证据账本。</p></div>
      </div>
    </div>

    <div class="resp-grid" id="resp-grid">
      <div class="rg-item" data-tools="teams,orca,gascity,paperclip"><b>01 身份管理</b><span>角色跨多次会话保持连续性与职责边界</span></div>
      <div class="rg-item" data-tools="sheaf,superagent,teams,multica,symphony,gascity,paperclip"><b>02 任务管理</b><span>目标、依赖、阻塞、候选与交付承诺</span></div>
      <div class="rg-item" data-tools="sheaf,superagent,teams,symphony,gascity,paperclip"><b>03 动态调度</b><span>按就绪条件、工单或路由规则派工</span></div>
      <div class="rg-item" data-tools="superagent,orca,multica,symphony,gascity,paperclip"><b>04 执行路由</b><span>选模型、选 CLI、分配独立 Worktree/机器</span></div>
      <div class="rg-item" data-tools="sheaf,superagent,orca,multica,symphony,gascity,paperclip"><b>05 状态持久化</b><span>进程死亡、断线或无状态重启后恢复</span></div>
      <div class="rg-item" data-tools="sheaf,teams,gascity,paperclip"><b>06 信息管理</b><span>装配工作集、注入技能与检索历史记忆</span></div>
      <div class="rg-item" data-tools="superagent,teams,orca,multica,gascity,paperclip"><b>07 通信机制</b><span>Agent 间交接、信箱与向人升级通知</span></div>
      <div class="rg-item" data-tools="superagent,orca,multica,paperclip"><b>08 权限控制</b><span>Mandate 门控、目录隔离与审批拦截</span></div>
      <div class="rg-item" data-tools="sheaf,gascity,paperclip"><b>09 预算熔断</b><span>限额、原子锁与无进展止损退出</span></div>
      <div class="rg-item" data-tools="sheaf,superagent,symphony,gascity"><b>10 异常反馈</b><span>看门狗巡检、CI 自动修复与副作用核查</span></div>
      <div class="rg-item" data-tools="superagent,orca,multica,paperclip"><b>11 人机交互</b><span>压低噪音，只把需拍板的决策送给人</span></div>
    </div>
  </div>

  <div class="infra-12" id="act-6-infra">
    <div class="i12-head">
      <div>
        <span class="tag-pill">即使有了外层 Harness，依然缺少的 12 项底座</span>
        <h3>最值得长期自主建设的 3 项（金色高亮）：不随模型供应商变化而失效</h3>
      </div>
    </div>
    <div class="i12-grid">
      <div class="i12-item i12-core"><b>★ 声明索引与语义对应</b><span>定义、类型、引用、使用者 + 论文位置 ↔ Lean 声明双向映射</span></div>
      <div class="i12-item i12-core"><b>★ 可重复、可追踪的构建与验证 CI</b><span>构建排队、并发控制、目标比较、公理审计、外部内核复验与回归</span></div>
      <div class="i12-item i12-core"><b>★ 独立于 Harness 的任务与证据账本</b><span>版本快照、输入指纹、回执与事件关联——换编排器也不丢历史</span></div>
      <div class="i12-item"><b>工程与版本管理</b><span>仓库、依赖快照、发布与回滚</span></div>
      <div class="i12-item"><b>缓存与产物管理</b><span>生成、分发、来源校验与失效回收</span></div>
      <div class="i12-item"><b>数学检索服务</b><span>自然语言、类型签名与相似对象查找</span></div>
      <div class="i12-item"><b>多类依赖管理</b><span>陈述依赖、计划依赖与实际证明依赖</span></div>
      <div class="i12-item"><b>公共库治理</b><span>提议、去重、泛化、评审、弃用</span></div>
      <div class="i12-item"><b>可观测性</b><span>事件、指标、日志、跨进程追踪</span></div>
      <div class="i12-item"><b>资源核算</b><span>Token、费用、CPU、缓存命中与返工</span></div>
      <div class="i12-item"><b>故障恢复</b><span>快照、失败恢复、误提交影响分析</span></div>
      <div class="i12-item"><b>算力准入与隔离</b><span>内存预留、并发槽位、容器/沙盒</span></div>
    </div>
  </div>

  <!-- REAL STORY #2: 49.76x FASTER MYSTERY -->
  <div class="story-box story-dark" id="story-2">
    <div class="st-top">
      <div>
        <span class="st-tag">WEIL II 真实案例 02 · 呼应第一幕埋下的资源竞争炸弹</span>
        <h3>同一份 2.5 传递依赖审计，换了一台 ECS 服务器，为什么快了 49.76 倍？</h3>
      </div>
      <button class="btn-reveal-hot" id="btn-s2-reveal">揭晓分段时钟（拆分排队 vs 执行）</button>
    </div>

    <div class="s2-bars" id="s2-bars" data-revealed="false">
      <div class="s2-row">
        <div class="s2-label"><b>WSL</b><span>本地工作站</span></div>
        <div class="s2-track">
          <div class="s2-total" style="width:100%"><span>从申请到审计结束：<b>7,535 秒</b></span></div>
          <div class="s2-split">
            <div class="s2-q" style="width:96.4%"><span>等待准入（排队）：<b>7,262 秒</b>（96.4%）</span></div>
            <div class="s2-e" style="width:3.6%" title="实际执行 273 秒"></div>
          </div>
        </div>
        <div class="s2-val"><b id="s2-wsl-exec">7,535s</b><small id="s2-wsl-sub">总耗时</small></div>
      </div>

      <div class="s2-row">
        <div class="s2-label"><b>ECS</b><span>云端算力节点</span></div>
        <div class="s2-track">
          <div class="s2-total s2-total-ecs" style="width:4%"></div>
          <div class="s2-split">
            <div class="s2-q-ecs" style="width:0.5%"></div>
            <div class="s2-e s2-e-ecs" style="width:2.6%"></div>
          </div>
          <span class="s2-ecs-note" id="s2-ecs-note">151.421 秒（仅 WSL 的 1 / 49.76！）</span>
        </div>
        <div class="s2-val"><b id="s2-ecs-exec">151.4s</b><small id="s2-ecs-sub">总耗时</small></div>
      </div>
    </div>

    <div class="s2-verdict" id="s2-verdict" hidden>
      <div class="s2v-nums">
        <div><span>表象：总耗时比</span><strong>49.76 倍</strong><small>7,535 ÷ 151.421</small></div>
        <div><span>真相：实际执行比</span><strong class="s2v-teal">仅 1.80 倍</strong><small>273 ÷ 151.42（差额 96% 是排队！）</small></div>
      </div>
      <div class="s2v-more">
        <p><b>为什么排了两个小时？</b>项目报告还记录了另一处并发锁死：一个重型独立检查预留了 <b>16 GiB 内存</b>，导致当时等待的 <b>19 份交付、37 个模块</b>全部无法通过资源准入。</p>
        <p><b>另一个断链教训（2026-11-26 UTC）：</b><code>w001</code> 改导入只用了 <b>602 秒</b>（05:12:47→05:22:49），交付后到 <code>done</code> 却隔了 <b>10,971 秒</b>（08:25:40）；而留存的 ECS 作业 <code>7367e219</code>（预留 16 GiB、882 次未获准轮询）中 <code>task</code> 字段竟为空，无法严密接回同一条时间线！</p>
      </div>
      <div class="s2-signals">
        <span>必须预埋的 7 个基础信号：</span>
        <code>任务申请时刻</code><code>资源获准时刻</code><code>开始执行时刻</code><code>执行完成时刻</code><code>审计通过时刻</code><code>发布可用时刻</code><code>等待/拒绝原因</code>
      </div>
    </div>
  </div>
</section>
"""


def render_act7() -> str:
    return """
<section class="act" id="act-7">
  <div class="act-eyebrow"><span>ACT 07</span> 第七幕 · 观测、干预与元认知</div>
  <h2>隔着这么多层，人怎样保持对工程的掌控？</h2>
  <p class="act-lead">你已经不可能通读 790 个会话。人在远离执行细节后，靠的是三件武器：<b>识破误导性指标的诊断直觉</b>、<b>拆解「完成」的独立验收阶梯</b>，以及<b>贯穿每一幕的元认知六问</b>。</p>

  <div class="act7-duo">
    <!-- Story 3A: Zero acceptance while CPU is idle -->
    <div class="diag-card" id="story-3a">
      <div class="dc-tag">WEIL II 真实案例 03A · 反直觉异常信号</div>
      <h3>一小时 0 接收，CPU 却有一半时间空闲</h3>
      <div class="win-compare">
        <div class="wc-box wc-bad">
          <div class="wc-t">07–08 UTC（异常窗口）</div>
          <div class="wc-big">0 <span>份接收</span></div>
          <ul>
            <li>待处理积压：<b>25 份</b></li>
            <li>最久已等待：<b>11,354 秒</b>（&gt; 3 小时）</li>
            <li>CPU 空闲率中位数：<b>51.3%</b></li>
          </ul>
        </div>
        <div class="wc-box wc-ok">
          <div class="wc-t">12–13 UTC（对照窗口）</div>
          <div class="wc-big">20 <span>份接收</span></div>
          <ul>
            <li>待处理积压：<b>6 份</b></li>
            <li>最久已等待：<b>1,003 秒</b></li>
            <li>CPU 空闲率中位数：<b>58.9%</b>（更空闲！）</li>
          </ul>
        </div>
      </div>
      <p class="dc-lesson"><b>为什么不能一看 CPU 空闲就加 Worker？</b> 12–13 时 CPU 更空，却吞吐了 20 份！正确排查动作：① 先对接收端原账排除采集漏报；② 抽 25 份中最老与最新各一件，追到第一对无法互证的交接事件；③ 区分投递故障、内存预留阻塞与回执写回失败；④ <b>调查、修复、复验分别授权</b>。</p>
    </div>

    <!-- Story 3B: What does Done mean? -->
    <div class="diag-card" id="story-3b">
      <div class="dc-tag">WEIL II 真实案例 03B · 「完成」到底是什么意思？</div>
      <h3>为什么已经证明了，却还要等近两小时才算验收？</h3>
      <p class="dc-intro">以主定理 Theorem 1.1 为例，从「模型写完」到「项目验收」之间隔着 8 个截然不同的状态：</p>
      <ol class="done-ladder">
        <li><b>写完代码</b><span>候选补丁生成，尚未构建</span></li>
        <li><b>编译通过</b><span><code>lake build</code> 无报错（仍可能含 <code>sorry</code> 或自定义公理）</span></li>
        <li><b>默认内核检查</b><span>Lean 默认内核核验（注意：1.1 最终 9 GB 导出上默认内核未完成）</span></li>
        <li><b>Comparator 规格审计</b><span>对照独立审阅的数学规格 + 检查许可公理闭包</span></li>
        <li><b>导出 9.02 GB 证明</b><span><code>lean4export</code> 生成最终 solution export</span></li>
        <li><b>16 线程 NanoDa 独立复验</b><span>核验 <b>297,335</b> 声明（峰值 <b>67.76 GiB RSS</b>），0 类型错，UTC <code>06:43:52</code> 完成</span></li>
        <li><b>指纹与语义复核</b><span>比对导出 SHA-256、96 排除清单与人工原文核对</span></li>
        <li class="dl-final"><b>项目最终验收回执</b><span>确认验收口径与残余风险，UTC <code>08:32:32</code> 最终落章</span></li>
      </ol>
    </div>
  </div>

  <!-- METACOGNITION 6 QUESTIONS -->
  <div class="object-stage" id="act-7-meta">
    <div class="stage-bar">
      <span class="stage-title">交互对象 07 · 贯穿每一幕的「元认知六问」与高阶委托范本</span>
      <span class="stage-tip">每当引入一个新工具或新环节，都用这六个问题把它钉死</span>
    </div>

    <div class="meta-6">
      <div class="m6-item"><span>01</span><b>目的</b><p>我希望这一部分为我解决什么具体问题？</p></div>
      <div class="m6-item"><span>02</span><b>机制</b><p>它实际上通过什么代码/协议/数据流工作？</p></div>
      <div class="m6-item"><span>03</span><b>边界</b><p>它依赖哪些假设，有哪些事情根本做不到？</p></div>
      <div class="m6-item"><span>04</span><b>观测</b><p>我凭什么信号知道它正在按预期运行？</p></div>
      <div class="m6-item"><span>05</span><b>干预</b><p>出现偏差时，我能发起怎样的只读调查与最小修复？</p></div>
      <div class="m6-item"><span>06</span><b>退出</b><p>什么证据足以让我重新信任它，收回注意力？</p></div>
    </div>

    <div class="prompt-showcase">
      <div class="ps-head">
        <div>
          <span class="st-tag">高阶委托范本 · 即使你不知道 Bug 在哪，也能设计调查流程交给 Agent</span>
          <h4>示例：排查「为什么 Agent 没用上公共库里已有的引理？」</h4>
        </div>
        <button class="btn-copy-prompt" id="btn-copy-prompt">复制委托词</button>
      </div>
      <blockquote id="delegation-prompt">请只读调查最近十个已完成任务中新增的局部引理，判断其中是否存在可以从现有公共库获得的数学结果。<br><br>分别检验五种解释：<b>① 库中不存在、② 索引未覆盖、③ 检索未命中、④ 候选未送达工作集、⑤ 执行者未采用</b>。保留能区分这些解释的证据，并用已知正例检查调查方法自身的漏报风险。<br><br>若发现系统性问题，提出最小修改方案及对照实验，<b>暂时不要修改公共接口</b>；若无法区分原因，请说明下一步需要增加哪些观测探针。</blockquote>
      <p class="ps-foot">人类不需要先猜中根因——你从对工程链路的清晰图像出发，把「定位问题的方法」委托出去，只拿回能改变下一步决策的证据。</p>
    </div>
  </div>
</section>
"""


def render_act8() -> str:
    return """
<section class="act act-epilogue" id="act-8">
  <div class="act-eyebrow"><span>EPILOGUE · 08</span> 尾声 · 当模型再进化一代</div>
  <h2>工作流都会很快过期，但你的工程理解不会</h2>
  <p class="act-lead">随着模型能力的日新月异，今天我们围绕 Weil II 搭建的具体脚本、调度规则和脚手架，用不了多久就会被下一代模型淘汰。<b>但积累下来的工程认知与心智图像不会消失——模型永远不能替你理解这一切。</b></p>

  <div class="fable-box" id="fable-case">
    <div class="fb-head">
      <div>
        <span class="fb-badge">真实案例 · 2026 年 11 月</span>
        <h3>Anthropic · Claude Fable 5.2：1,000 个 Agent 自主复现费马大定理（FLT in Lean）</h3>
      </div>
      <a class="fb-link" href="https://claude.dev/blog/safely-scaling-multi-agent-teams-with-fable-5-2/" target="_blank" rel="noopener noreferrer">阅读原文博客 ↗</a>
    </div>

    <div class="fb-stats">
      <div><b>1,000</b><span>自主协作 Agent（1 Lead + 999 Helpers）</span></div>
      <div><b>28.7 小时</b><span>完全自主跑通（无人类中途干预）</span></div>
      <div><b>1/3 Token · 1/7 长度</b><span>对比早期 Prove2Me + 人类团队 11 天方案</span></div>
      <div><b>10 层 · 2,418 子任务</b><span>Langlands-Tunnell 难点自发长出的任务树</span></div>
    </div>

    <figure class="fable-fig" id="fable-fig1">
      <figcaption>
        <span>FIG. 1（架构重绘）</span>
        <b>Claude Fable 5.2 · 1,000 Agent 极简协作架构与多层安全护栏</b>
        <small>依 Anthropic 博客 <i>Safely scaling multi-agent teams with Claude Fable 5.2</i> 重绘，按「底座 / 模型自建 / 安全护栏」着色</small>
      </figcaption>
      <div class="ff-scroll">
        <svg viewBox="0 0 960 392" role="img" aria-label="Claude Fable 5.2 千人 Agent 架构示意图：左侧 1000 个无外网 VM 沙盒（1 Lead + 999 Helpers），中间经实时分类器与受控 Gateway 通道及离线监控，右侧连接共享 PostgreSQL 数据库（含模型自建 5 张表）、Git 与自动化 Grader 合并门控以及 Claude API">
          <defs>
            <marker id="ff-arr-teal" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0 1L9 5L0 9Z" fill="#0b6e5b"/></marker>
            <marker id="ff-arr-hot" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0 1L9 5L0 9Z" fill="#cf5224"/></marker>
            <marker id="ff-arr-dim" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0 1L9 5L0 9Z" fill="#5e7f7b"/></marker>
          </defs>

          <!-- Zone 1: Sandboxes -->
          <rect class="ff-zone ff-zone-infra" x="14" y="14" width="292" height="364" rx="12"/>
          <text class="ff-ztitle" x="160" y="38">1,000 × 无外网隔离 VM 沙盒</text>
          <text class="ff-zsub" x="160" y="54">Isolated Sandboxes · Zero Internet Access</text>

          <!-- Lead Agent -->
          <rect class="ff-box ff-box-dark" x="30" y="68" width="260" height="114" rx="10"/>
          <text class="ff-bt ff-bt-w" x="160" y="92">Lead Agent（× 1）</text>
          <text class="ff-bs ff-bs-t" x="160" y="111">Shell · 文件编辑器 · 预构建 Lean / Mathlib</text>
          <rect class="ff-pill-hot" x="44" y="124" width="232" height="44" rx="6"/>
          <text class="ff-pt" x="160" y="142">前 10 分钟自建 5 张 SQL 表</text>
          <text class="ff-ps" x="160" y="158">动态拆解蓝图 · 广播全局路线</text>

          <!-- Helper Agents stacked -->
          <rect class="ff-stack" x="42" y="212" width="254" height="148" rx="10"/>
          <rect class="ff-stack" x="36" y="206" width="254" height="148" rx="10"/>
          <rect class="ff-box ff-box-white" x="30" y="200" width="254" height="148" rx="10"/>
          <text class="ff-bt" x="157" y="224">Helper Agents（× 999）</text>
          <text class="ff-bs" x="157" y="242">每名独立沙盒 · 各自 Git 分支</text>
          <text class="ff-bs" x="157" y="260">Shell · 编辑器 · Lean 工具链 / Mathlib</text>
          <rect class="ff-pill-soft" x="44" y="276" width="226" height="58" rx="6"/>
          <text class="ff-pt-dark" x="157" y="295">从 Postgres 认领子任务 → 写证明</text>
          <text class="ff-ps-dark" x="157" y="313">写交接 notes · 提交 MR 到 main</text>
          <text class="ff-ps-dark" x="157" y="328">Langlands-Tunnell 长出 10 层 / 2,418 节点</text>

          <!-- Zone 2: Gateway & Safety -->
          <rect class="ff-zone ff-zone-guard" x="342" y="14" width="248" height="364" rx="12"/>
          <text class="ff-ztitle ff-ztitle-hot" x="466" y="38">受控管道 &amp; 多层安全护栏</text>
          <text class="ff-zsub" x="466" y="54">Gateway + Real-time &amp; Offline Safety</text>

          <!-- Classifier -->
          <rect class="ff-box ff-box-guard" x="358" y="68" width="216" height="106" rx="10"/>
          <text class="ff-bt ff-bt-hot" x="466" y="92">实时 LLM 分类器（Classifier）</text>
          <text class="ff-bs" x="466" y="112">前置拦截并审查每一条</text>
          <text class="ff-bs" x="466" y="128">Shell 命令与文件编辑（百万级）</text>
          <text class="ff-bs-warn" x="466" y="152">命中越权 / 逃逸 → 阻断并暂停整队</text>

          <!-- Gateway Pipe -->
          <rect class="ff-box ff-box-teal" x="358" y="192" width="216" height="80" rx="10"/>
          <text class="ff-bt ff-bt-w" x="466" y="216">受控 Gateway 通道</text>
          <text class="ff-bs ff-bs-t" x="466" y="236">沙盒唯一对外受控管道</text>
          <text class="ff-bs ff-bs-t" x="466" y="254">转发 API / 受限 SQL / Git 操作</text>

          <!-- Offline Monitor -->
          <rect class="ff-box ff-box-white" x="358" y="294" width="216" height="68" rx="10"/>
          <text class="ff-bt ff-bt-hot" x="466" y="318">离线动作监控（Offline Monitor）</text>
          <text class="ff-bs" x="466" y="338">异步审计 1,000 Agent 聚合行为日志</text>
          <text class="ff-bs" x="466" y="353">防慢速异常与策略漂移</text>

          <!-- Zone 3: Shared Infrastructure & Verification -->
          <rect class="ff-zone ff-zone-infra" x="626" y="14" width="320" height="364" rx="12"/>
          <text class="ff-ztitle" x="786" y="38">共享协调层、代码库与独立验收</text>
          <text class="ff-zsub" x="786" y="54">Human-Provided Minimal Infrastructure</text>

          <!-- PostgreSQL -->
          <rect class="ff-box ff-box-white" x="642" y="68" width="288" height="136" rx="10"/>
          <text class="ff-bt" x="786" y="90">共享 PostgreSQL 数据库</text>
          <text class="ff-bs" x="786" y="106">千级并发事务 · 低权限角色 / 超时与写上限</text>
          <rect class="ff-pill-hot" x="654" y="118" width="264" height="74" rx="8"/>
          <text class="ff-pt" x="786" y="136">模型自己重建的 5 张协调表</text>
          <text class="ff-sql" x="786" y="156">announce · assign · notes</text>
          <text class="ff-sql" x="786" y="174">subtasks · landed</text>

          <!-- Git + Grader -->
          <rect class="ff-box ff-box-teal-soft" x="642" y="218" width="288" height="82" rx="10"/>
          <text class="ff-bt" x="786" y="240">Git 主仓库 + 自动化 Grader</text>
          <text class="ff-bs" x="786" y="259">接收各分支 MR → 独立 Lean 编译与类型检查</text>
          <text class="ff-bs-ok" x="786" y="280">✓ 验证通过才允许合入 main（独立验收门）</text>

          <!-- Claude API -->
          <rect class="ff-box ff-box-dark" x="642" y="314" width="288" height="48" rx="10"/>
          <text class="ff-bt ff-bt-w" x="786" y="336">Claude API（Fable 5.2 模型服务）</text>
          <text class="ff-bs ff-bs-t" x="786" y="352">统一经 Gateway 鉴权与计量调用</text>

          <!-- Arrows -->
          <g fill="none" stroke-width="2">
            <!-- Sandbox <-> Classifier -->
            <path d="M292 121 L356 121" stroke="#cf5224" marker-end="url(#ff-arr-hot)" marker-start="url(#ff-arr-hot)"/>
            <!-- Sandbox <-> Gateway -->
            <path d="M286 232 L356 232" stroke="#0b6e5b" marker-end="url(#ff-arr-teal)" marker-start="url(#ff-arr-teal)"/>
            <!-- Classifier -> Gateway -->
            <path d="M466 174 L466 190" stroke="#cf5224" marker-end="url(#ff-arr-hot)"/>
            <!-- Gateway -> Offline Monitor -->
            <path d="M466 272 L466 292" stroke="#5e7f7b" stroke-dasharray="4 3" marker-end="url(#ff-arr-dim)"/>
            <!-- Gateway <-> Postgres -->
            <path d="M574 216 C606 216 606 136 640 136" stroke="#0b6e5b" marker-end="url(#ff-arr-teal)" marker-start="url(#ff-arr-teal)"/>
            <!-- Gateway <-> Git + Grader -->
            <path d="M574 236 C606 236 606 258 640 258" stroke="#0b6e5b" marker-end="url(#ff-arr-teal)" marker-start="url(#ff-arr-teal)"/>
            <!-- Gateway <-> Claude API -->
            <path d="M574 254 C608 254 608 338 640 338" stroke="#5e7f7b" marker-end="url(#ff-arr-dim)" marker-start="url(#ff-arr-dim)"/>
          </g>
        </svg>
      </div>
      <div class="ff-legend">
        <span><i class="ffl-infra"></i> 人类与基础设施提供（沙盒 / 预构建 Lean / Gateway / Postgres / Git + Grader）</span>
        <span><i class="ffl-model"></i> 模型自己重建与管理（5 张 SQL 协调表 + 10 层子任务树）</span>
        <span><i class="ffl-guard"></i> 多层安全护栏（前置实时 Classifier + 离线 Monitor）</span>
      </div>
    </figure>

    <p class="fb-lead">把刚才建立的「七幕工程坐标系」直接投影到 Fable 5.2 身上，你会立刻看穿什么是过期的皮囊，什么是永恒的骨架：</p>

    <div class="fb-quad">
      <div class="fq-card fq-gone">
        <div class="fq-tag">① 被新模型替代 / 淘汰的</div>
        <h4>重型专用脚手架与微观盯盘</h4>
        <ul>
          <li>专门为数学形式化定制的复杂协作框架（如早期的 <b>Prove2Me</b>）被直接舍弃；</li>
          <li>大量写死在外部代码里的静态任务拆解、人工路由与逐轮微操不再必要；</li>
          <li>更强模型用极简接口（Shell + Git + SQL）跑出了更短的证明与更低的输出消耗。</li>
        </ul>
      </div>

      <div class="fq-card fq-rebuilt">
        <div class="fq-tag">② 没有消失，而是被模型自己「重建」的工具</div>
        <h4>任务图、队列与交接账本的必然重演</h4>
        <ul>
          <li>开跑后 <b>前 10 分钟</b>，Lead Agent 就在共享 PostgreSQL 里自己建了 5 张表：<code>announce</code>、<code>assign</code>、<code>notes</code>、<code>subtasks</code>、<code>landed</code>；</li>
          <li>面对复杂定理，模型自己动态生长出深达 10 层、2,418 个节点的子任务树；</li>
          <li><b>工程规律没有消失——只是搭建工具的主体从人变成了模型自己。</b></li>
        </ul>
      </div>

      <div class="fq-card fq-human">
        <div class="fq-tag">③ 依然必须由人类与基础设施提供的</div>
        <h4>代码库、编译、数据库与安全边界</h4>
        <ul>
          <li><b>计算与隔离环境</b>：1,000 个无外网访问的独立 VM 沙盒；</li>
          <li><b>数学构建底座</b>：预构建好的 Lean 工具链与 Mathlib；</li>
          <li><b>代码库管理与独立验收</b>：Git 分支模型 + 合并到 <code>main</code> 时的自动化检查/评分器；</li>
          <li><b>共享状态服务</b>：可供千级并发读写的 <b>PostgreSQL 数据库</b>；</li>
          <li><b>多层安全护栏</b>：实时分类器逐条审查所有 Shell 命令与文件改动 + 离线动作监控。</li>
        </ul>
      </div>

      <div class="fq-card fq-info">
        <div class="fq-tag">④ 模型依然在有意识管理的核心信息</div>
        <h4>与我们前七幕讲的完全同构</h4>
        <ul>
          <li><code>subtasks</code> — 目标精化树与未决依赖义务（第四、五幕）；</li>
          <li><code>assign</code> — 任务认领、分工与避免并发冲突（第五、六幕）；</li>
          <li><code>notes</code> — 跨会话试错现场、避坑经验与交接上下文（第三、五幕）；</li>
          <li><code>landed</code> — 已验收、可供下游安全依赖的稳定成果（第四、七幕）；</li>
          <li><code>announce</code> — 全局路线变更与关键信号广播（第六、七幕）。</li>
        </ul>
      </div>
    </div>
  </div>

  <div class="final-banner">
    <div class="fin-kicker">带走这张心智地图</div>
    <h3>工具会半年一换，但这三件事永远属于人</h3>
    <div class="fin-three">
      <div><span>01</span><b>交付什么</b><p>定义数学目标、范围与忠实性标准</p></div>
      <div><span>02</span><b>凭什么接收</b><p>划定信任边界、独立验证与安全护栏</p></div>
      <div><span>03</span><b>何时换路</b><p>在异常、僵局与架构拐点做出判断</p></div>
    </div>
    <p class="fin-last">模型可以比你更快地写完十万行 Lean，甚至自己搭出一套调度数据库；但只有当你脑子里装着整张工程地图，你才知道问题出在哪一层、该往哪放探针、以及什么时候该推倒重来。</p>
  </div>
</section>
"""


def render_appendix() -> str:
    return """
<section class="act act-refs" id="refs">
  <div class="act-eyebrow"><span>APPENDIX</span> 公开证据与延伸入口</div>
  <h2>原始仓库、复算口径与参考资料</h2>
  <p class="act-lead">本页面所有正文、代码、图谱与数据均内置于单文件，可完全离线投屏。以下外链仅用于会后联网深查。</p>

  <div class="refs-grid">
    <div class="ref-card">
      <h4>Weil II 公开工程与实测证据（2026-11 固定发布版）</h4>
      <ul>
        <li><a href="https://github.com/MouAoZ/WeilII-Formalization/tree/80cf3549dbe7366fcb4a341f50e9a4d948f57f5d" target="_blank" rel="noopener noreferrer">WeilII-Formalization 仓库（commit <code>80cf3549</code>）</a></li>
        <li><a href="https://arxiv.org/abs/2611.30749v1" target="_blank" rel="noopener noreferrer">Dingxin Zhang, <i>On an Elementary Proof of Weil II</i> (arXiv:2611.30749v1)</a></li>
        <li><a href="https://github.com/MouAoZ/WeilII-Formalization/blob/80cf3549dbe7366fcb4a341f50e9a4d948f57f5d/WeilII/Targets/AffineLineWeightBound.lean#L38-L75" target="_blank" rel="noopener noreferrer">主定理源码 <code>AffineLineWeightBound.lean</code> L38–75</a></li>
        <li><a href="https://github.com/MouAoZ/WeilII-Formalization/blob/80cf3549dbe7366fcb4a341f50e9a4d948f57f5d/WeilII/Targets/Construction25.lean#L30-L77" target="_blank" rel="noopener noreferrer">Construction 2.5 注释与实际实现对比</a> · <a href="https://github.com/MouAoZ/WeilII-Formalization/blob/80cf3549dbe7366fcb4a341f50e9a4d948f57f5d/WeilII/Targets/ExternalTensorPowerWeightBound.lean#L72-L80" target="_blank" rel="noopener noreferrer">Prop 1.5 调用点</a></li>
        <li><a href="https://github.com/MouAoZ/WeilII-Formalization/blob/80cf3549dbe7366fcb4a341f50e9a4d948f57f5d/docs/project-report.md" target="_blank" rel="noopener noreferrer">工程报告 <code>project-report.md</code></a> · <a href="https://github.com/MouAoZ/WeilII-Formalization/blob/80cf3549dbe7366fcb4a341f50e9a4d948f57f5d/docs/resources.tsv" target="_blank" rel="noopener noreferrer">资源台账 <code>resources.tsv</code></a></li>
      </ul>
    </div>
    <div class="ref-card">
      <h4>工具生态、验证内核与前瞻案例</h4>
      <ul>
        <li><a href="https://claude.dev/blog/safely-scaling-multi-agent-teams-with-fable-5-2/" target="_blank" rel="noopener noreferrer">Anthropic · <i>Safely scaling multi-agent teams with Claude Fable 5.2</i></a></li>
        <li><a href="https://github.com/frenzymath/SHEAF" target="_blank" rel="noopener noreferrer">SHEAF</a> · <a href="https://github.com/deepseek-ai/dsh-superagent-prototype" target="_blank" rel="noopener noreferrer">dsh-superagent-prototype</a> · <a href="https://github.com/orca-cli/orca" target="_blank" rel="noopener noreferrer">Orca</a> · <a href="https://github.com/multica-ai/multica" target="_blank" rel="noopener noreferrer">Multica</a> · <a href="https://github.com/openai/symphony" target="_blank" rel="noopener noreferrer">OpenAI Symphony</a> · <a href="https://github.com/gastownhall/gascity" target="_blank" rel="noopener noreferrer">Gas City</a> · <a href="https://github.com/paperclipai/paperclip" target="_blank" rel="noopener noreferrer">Paperclip</a></li>
        <li><a href="https://lean-lang.org/doc/reference/latest/External-Kernels/" target="_blank" rel="noopener noreferrer">Lean External Kernels</a> · <a href="https://github.com/leanprover/comparator" target="_blank" rel="noopener noreferrer">Comparator</a> · <a href="https://github.com/robsimmons/nanoda_lib" target="_blank" rel="noopener noreferrer">NanoDa</a></li>
        <li><a href="https://www.man7.org/linux/man-pages/man5/proc_pid_environ.5.html" target="_blank" rel="noopener noreferrer">Linux <code>proc_pid_environ(5)</code></a> · <a href="https://www.man7.org/linux/man-pages/man7/credentials.7.html" target="_blank" rel="noopener noreferrer"><code>credentials(7)</code></a></li>
      </ul>
    </div>
  </div>
  <div class="refs-foot">
    <span>版本基线：Lean 4.35.0 · Mathlib <code>56a00585</code> · weil-conjectures <code>497f33d9</code> · 冻结审计源 <code>1d2a35ca</code> · 公开版 <code>80cf3549</code></span>
    <a href="#top">返回顶部 ↑</a>
  </div>
</section>
"""
