"""HTML generators for Hero, Coordinate System, and Acts 1–4."""
from __future__ import annotations
import re
from html import escape as h
from lean_data import BLOCKS, PHASES, load_verified_source


def highlight_lean(code: str) -> str:
    def repl(m: re.Match) -> str:
        return f'<span class="lk{m.lastindex}">{m.group(0)}</span>'

    pattern = (
        r"\b(public|theorem|let|by|have|rw|at|simpa|apply|using|only|with|obtain|exact|open|in|intro|change|ring|dsimp|filter_upwards|fun)\b"
        r"|(:=|→\+\*|↦|\^|≠|←)"
        r"|(\b(?:Nat|Real|Filter|WeilSheaf|ProEtale|FrobeniusModule|Type|Fact|Finite|Field|[ℂℕℝ])\b)"
    )
    return re.sub(pattern, repl, h(code)).replace(".", ".<wbr>").replace("_", "_<wbr>")


def render_hero() -> str:
    return """
<section class="hero" id="top">
  <div class="wrap hero-grid">
    <div class="hero-copy">
      <div class="kicker"><i></i> WEIL II · 大规模自动形式化工程复盘</div>
      <h1>从一篇论文到<br><em>一个形式化工程</em></h1>
      <p class="hero-sub">以 Dingxin Zhang <i>On an Elementary Proof of Weil II</i> 的自动形式化为例。<br>不从复杂架构讲起——从 <b>1 个人、1 台机器、1 个模型、1 篇论文</b> 出发，每当旧方式撑不住，再长出一层新抽象。</p>
      <div class="hero-cta">
        <a class="btn-primary" href="#act-1">从零开始进入第一幕 ↓</a>
        <a class="btn-ghost" href="#workflow-studio">直达宏观↔微观工作流大图 ↗</a>
        <a class="btn-ghost" href="#act-2-code">看 Theorem 1.1 逐句代码 ↗</a>
      </div>
    </div>
    <div class="hero-card" aria-label="Weil II 工程真实体量速览">
      <div class="hc-head"><span>WEIL II 公开工程快照</span><code>commit 80cf3549</code></div>
      <div class="hc-metrics">
        <div><b>7</b><span>独立数学目标</span></div>
        <div><b>388</b><span>Lean 数学模块</span></div>
        <div><b>790</b><span>模型会话</span></div>
        <div><b>46.59 亿</b><span>已记录 Token</span></div>
        <div><b>297,335</b><span>NanoDa 复验声明</span></div>
        <div><b>37.8–41.4h</b><span>工程总耗时</span></div>
      </div>
      <div class="hc-q">如果明天这 790 个会话归你管，你准备怎么知道它们到底完成了什么？</div>
    </div>
  </div>

  <div class="wrap coord-bar" id="coord-frame">
    <div class="coord-head">
      <div>
        <span class="tag-pill">基本坐标系</span>
        <strong>先统一语言：任何工程问题，都能定位在这 4 层对象 + 1 个贯穿视角里</strong>
      </div>
      <span class="coord-hint">点下方任意一层，看以「编译缓存」为例的视角切换</span>
    </div>
    <div class="coord-tabs" role="tablist" aria-label="四层坐标系与人类视角">
      <button role="tab" aria-selected="true" data-coord="infra"><span>01</span><b>计算基础设施</b><small>Infrastructure</small></button>
      <button role="tab" aria-selected="false" data-coord="proj"><span>02</span><b>形式化工程</b><small>Formalization Project</small></button>
      <button role="tab" aria-selected="false" data-coord="wf"><span>03</span><b>工作流</b><small>Workflow</small></button>
      <button role="tab" aria-selected="false" data-coord="harness"><span>04</span><b>执行与调度</b><small>Harness</small></button>
      <button role="tab" aria-selected="false" data-coord="human" class="coord-human"><span>★</span><b>人类视角</b><small>认识 · 观测 · 干预</small></button>
    </div>
    <div class="coord-panels">
      <div class="coord-panel" data-coord-panel="infra">
        <div><label>它回答什么</label><p>我们拥有怎样的计算、存储与模型供应能力？（服务器、API、文件系统、网络、编译集群、缓存）</p></div>
        <div><label>以「编译缓存」为例</label><p>缓存文件存在哪块盘或对象存储里？机器之间怎么传输？磁盘配额与 I/O 带宽够不够？</p></div>
      </div>
      <div class="coord-panel" data-coord-panel="proj" hidden>
        <div><label>它回答什么</label><p>我们正在构建什么数学对象？（数学对象、Lean 代码、语义对应、多类依赖图、理论库与论文库）</p></div>
        <div><label>以「编译缓存」为例</label><p>哪一批 <code>.olean</code> 构建产物精确对应哪份源码提交、工具链版本与依赖锁（<code>lake-manifest.json</code>）？</p></div>
      </div>
      <div class="coord-panel" data-coord-panel="wf" hidden>
        <div><label>它回答什么</label><p>我们希望这个工程怎样发生变化？（拆解、查库、冻结、试证、审计、剪枝、合并、发布）</p></div>
        <div><label>以「编译缓存」为例</label><p>什么时候生成缓存、什么时候允许复用、上游定义变更后按什么规则失效与重新构建？</p></div>
      </div>
      <div class="coord-panel" data-coord-panel="harness" hidden>
        <div><label>它回答什么</label><p>谁按照什么机制推动这些变化？（CLI、Agent、任务队列、调度器、权限、事件、状态持久化）</p></div>
        <div><label>以「编译缓存」为例</label><p>由哪个进程触发 <code>cache get</code> 或构建？下载超时、校验失败后如何重试、通知谁？</p></div>
      </div>
      <div class="coord-panel" data-coord-panel="human" hidden>
        <div><label>贯穿四层的视角</label><p>人类如何认识、观测和干预上述四者？它不是独立的一章，而是在每一个环节发生的提问。</p></div>
        <div><label>以「编译缓存」为例</label><p>我怎么确认此刻命中的缓存真的对应正确输入？今天突然慢了十倍，是键变了、下载慢了，还是在排队？</p></div>
      </div>
    </div>
  </div>
</section>
"""


def render_act1() -> str:
    return """
<section class="act" id="act-1">
  <div class="act-eyebrow"><span>ACT 01</span> 第一幕 · 起步现场</div>
  <h2>你现在拥有了什么？</h2>
  <p class="act-lead">先忘掉复杂的调度系统。项目第一天，摆在你面前的只有六样非常具体的东西——点一下工作台上的每一个对象，看它立刻逼出什么问题。</p>

  <div class="object-stage" id="workbench-obj">
    <div class="stage-bar">
      <span class="stage-title">交互对象 01 · 初始工作台拓扑</span>
      <span class="stage-tip">点击任意节点查看「最先解决的问题」与「紧接着冒出的坑」</span>
    </div>
    <div class="wb-layout">
      <div class="wb-diagram" role="tablist" aria-label="六项初始资源">
        <button class="wb-node wb-laptop" data-wb="laptop" aria-selected="false">
          <em>01</em><b>自己的电脑</b><span>编辑器 / SSH 入口</span>
        </button>
        <div class="wb-link">SSH · tmux</div>
        <button class="wb-node wb-server" data-wb="server" aria-selected="true">
          <em>02</em><b>远端开发机</b><span>128 vCPU · 512 GB · 10 TB</span>
        </button>
        <div class="wb-link">HTTPS · API</div>
        <button class="wb-node wb-api" data-wb="api" aria-selected="false">
          <em>03</em><b>API Key 与 URL</b><span>模型供应端点</span>
        </button>

        <button class="wb-node wb-harness" data-wb="harness" aria-selected="false">
          <em>04</em><b>会话型 Harness</b><span>CLI / 文件 / Shell / Subagent</span>
        </button>
        <button class="wb-node wb-paper" data-wb="paper" aria-selected="false">
          <em>05</em><b>论文清单</b><span>Weil II · 7 项目标</span>
        </button>
        <button class="wb-node wb-friend" data-wb="friend" aria-selected="false">
          <em>06</em><b>你的朋友</b><span>6 人协作成员</span>
        </button>
      </div>

      <div class="wb-inspector" aria-live="polite">
        <div class="wb-detail" data-wb-panel="server">
          <div class="wbd-head"><b>远端开发机</b><span>128 vCPU · 512 GB RAM · ~10 TB 数据盘</span></div>
          <div class="wbd-pair"><div><label>最先要解决</label><p>怎样在远端稳定地执行程序、挂载数据盘、跑通 Lean 工具链？</p></div><div><label>进一步产生</label><p>环境隔离、多人并发资源竞争、存储配额、断线与重启恢复。</p></div></div>
          <ul class="wbd-checks">
            <li><b>身份</b>：独立 Unix 账号、SSH 公钥、目录权限</li>
            <li><b>存储</b>：数据盘挂载点、工作目录、缓存目录、配额</li>
            <li><b>环境</b>：Git、rg/fd、Python、Node、elan/Lean 工具链</li>
            <li><b>网络 &amp; 持久</b>：API/GitHub/缓存源连通；<code>tmux</code>、日志、远端 Git 备份</li>
          </ul>
        </div>
        <div class="wb-detail" data-wb-panel="api" hidden>
          <div class="wbd-head"><b>API Key 与 URL</b><span>模型供应不是「拿到 key 就能跑」</span></div>
          <div class="wbd-pair"><div><label>最先要解决</label><p>怎样正确调用模型并验证供应可用？</p></div><div><label>进一步产生</label><p>模型能力差异、计费与缓存策略、并发限流、可靠性与密钥安全。</p></div></div>
          <ul class="wbd-checks">
            <li>分清三个独立配置项：<b>API Endpoint</b>、<b>认证方式</b>、<b>Model ID</b></li>
            <li>先拉取账户可见模型列表，并用一次真实最小请求 + 工具调用验证</li>
            <li><b>协议兼容 ≠ 行为一致</b>：上下文长度、最大输出、工具参数、Prompt Cache 规则各家不同</li>
            <li>开工前确认：去哪里查请求 ID、报错码、消耗与剩余额度</li>
          </ul>
        </div>
        <div class="wb-detail" data-wb-panel="harness" hidden>
          <div class="wbd-head"><b>会话型 Harness</b><span>给模型装上手脚的执行壳</span></div>
          <div class="wbd-pair"><div><label>最先要解决</label><p>怎样让模型真正读文件、跑 Shell、看编译器报错？</p></div><div><label>进一步产生</label><p>上下文窗口耗尽、工具写权限失控、跨会话任务连续性断裂。</p></div></div>
          <ul class="wbd-checks">
            <li>核心能力：读写文件、Shell 执行、代码检索、上下文压缩、Subagent、Hooks / Skills / <code>AGENTS.md</code></li>
            <li>核心认知：<b>模型</b>、<b>会话</b>、<b>Harness</b>、<b>工作区</b>是四个完全不同的对象</li>
            <li>开两个终端窗口，即使模型与会话独立，仍可能同时改写同一份磁盘文件</li>
          </ul>
        </div>
        <div class="wb-detail" data-wb-panel="laptop" hidden>
          <div class="wbd-head"><b>自己的电脑</b><span>控制远端环境的驾驶舱</span></div>
          <div class="wbd-pair"><div><label>最先要解决</label><p>编辑器改的是本地还是远端？终端连在哪台机器的哪个目录？</p></div><div><label>进一步产生</label><p>SSH 断线丢进程、本地与远端文件不同步、编辑器跳转与远端构建产物错位。</p></div></div>
          <ul class="wbd-checks">
            <li>统一开发流：Remote SSH 直接编辑远端副本，或本地严格按 Git commit 同步</li>
            <li>长耗时任务放进 <code>tmux</code> 与落盘日志，避免合上笔记本导致进程中断</li>
          </ul>
        </div>
        <div class="wb-detail" data-wb-panel="paper" hidden>
          <div class="wbd-head"><b>论文清单</b><span>究竟要形式化什么？</span></div>
          <div class="wbd-pair"><div><label>最先要解决</label><p>把「做完这篇论文」拆成可核对的具体定理清单。</p></div><div><label>进一步产生</label><p>数学忠实性、允许依赖哪些外部定理、最终凭什么验收。</p></div></div>
          <ul class="wbd-checks">
            <li>以 Weil II 为例：公开工程锁定 <b>7 项独立交付目标</b>（Thm 1.1, Prop 1.5, Lem 2.1/2.2/2.6, Thm 2.4, Const 2.5）</li>
            <li>第一天先缩到最小闭环：只挑 <b>Theorem 1.1</b>，一人保管原文与规格，另一人带 Agent 交付</li>
          </ul>
        </div>
        <div class="wb-detail" data-wb-panel="friend" hidden>
          <div class="wbd-head"><b>你的朋友</b><span>多人协作是工程复杂度的真正起点</span></div>
          <div class="wbd-pair"><div><label>最先要解决</label><p>今天结束时，你的朋友凭什么在另一台机器上复验你的成果？</p></div><div><label>进一步产生</label><p>分工边界、信息交接、共享定义冲突、验收责任与权限隔离。</p></div></div>
          <ul class="wbd-checks">
            <li>一个人干活时，进度和上下文可以存在脑子里；交给朋友的那一刻，它们第一次必须外化为工程对象</li>
            <li>预先明确：谁保管原文要求？谁写证明？谁有权改共享定义？谁签字验收？</li>
          </ul>
        </div>
      </div>
    </div>

    <div class="act1-triad">
      <div class="tri-card">
        <div class="tri-tag">概念分离</div>
        <h4>务必分清四个对象</h4>
        <div class="four-obj">
          <span><b>模型</b>推理生成</span>
          <span><b>会话</b>对话上下文</span>
          <span><b>Harness</b>工具与权限</span>
          <span><b>工作区</b>真实代码目录</span>
        </div>
        <p>后面的绝大多数工程故障（改错分支、上下文丢失、权限越界）都源于把这四者混为一谈。</p>
      </div>

      <div class="tri-card tri-warn">
        <div class="tri-tag">安全边界</div>
        <h4>共用 <code>bimsa</code> 用户的陷阱</h4>
        <p>若 6 人共享同一个 Linux Unix 用户，即便给 <code>.secrets/*.key</code> 设 <code>chmod 600</code>，同一 UID 下依然完全互相可见；环境变量也会经子进程继承和 <code>/proc/&lt;pid&gt;/environ</code> 泄露。</p>
        <p class="tri-punch"><b>模型有权访问什么信息，取决于它所处的执行环境。</b> → 独立 OS 身份 + 密钥不入 Git / 日志 / Prompt。</p>
      </div>

      <div class="tri-card tri-bomb">
        <div class="tri-tag">先埋下一颗炸弹</div>
        <h4>资源竞争：6 人 × 8 个 Agent</h4>
        <div class="bomb-calc">
          <div class="bomb-row">
            <label>每人并发 Agent 数：<b id="bomb-agents-val">8</b></label>
            <input type="range" id="bomb-agents" min="1" max="12" value="8" aria-label="每人并发 Agent 数">
          </div>
          <div class="bomb-out">
            <span>6 人 × <b id="b-a">8</b> 会话 × 8 路 Lake 编译 =</span>
            <strong id="b-jobs">384</strong> <span>个并发编译任务撞向 128 vCPU</span>
          </div>
        </div>
        <p>每个 Agent 都以为自己独占整台 128 核机器时，会发生什么？<b>先让这个问题悬在这里，第六幕再正面拆解。</b></p>
      </div>
    </div>
  </div>
</section>
"""


def render_act2() -> str:
    raw_source, lines = load_verified_source()

    phase_html = []
    for p_num, p_title, block_ids in PHASES:
        blocks_rendered = []
        for bid in block_ids:
            lo, hi, short_desc, pairs, extra = BLOCKS[bid]
            code_lines = []
            for ln in range(lo, hi + 1):
                code_lines.append(
                    f'<span class="cline" data-ln="{ln}"><i>{ln}</i><span>{highlight_lean(lines[ln - 1])}</span></span>'
                )
            rows_html = []
            for clause, zh in pairs:
                rows_html.append(
                    f'<div class="tr-row"><div class="tr-code"><code>{highlight_lean(clause)}</code></div>'
                    f'<div class="tr-zh">{h(zh)}</div></div>'
                )
            extra_html = (
                f'<div class="tr-extra"><span>上游与语法注记</span>{h(extra)}</div>'
                if extra
                else ""
            )
            open_attr = " open" if bid == 38 else ""
            blocks_rendered.append(
                f'<details class="lean-block" id="lb-{lo}"{open_attr}>'
                f'<summary><div class="lb-code">{"".join(code_lines)}</div>'
                f'<div class="lb-sum"><span>{h(short_desc)}</span><b class="lb-toggle" aria-hidden="true"></b></div></summary>'
                f'<div class="tr-table">{"".join(rows_html)}{extra_html}</div>'
                f"</details>"
            )
        phase_html.append(
            f'<div class="lean-phase" id="phase-{p_num}"><div class="lp-head"><span>{p_num}</span>{h(p_title)}</div>'
            f'{"".join(blocks_rendered)}</div>'
        )

    return f"""
<section class="act" id="act-2">
  <div class="act-eyebrow"><span>ACT 02</span> 第二幕 · 最小闭环实战</div>
  <h2>先完成一次最朴素的形式化</h2>
  <p class="act-lead">不引入 SHEAF，不引入多 Agent 编排。目标只有一个：<b>1 个人带 1 个 Agent，在远端服务器上把一条有明确验收条件的真实定理交付给同事复验。</b></p>

  <div class="mini-pipe" id="act-2-env">
    <div class="mp-head">
      <b>最小可用环境 10 步流水线</b>
      <span>技术细节区分：日常 Lean 文件 <b>Elaboration</b> ≠ <b>Lake 并行构建</b> ≠ <b>NanoDa 独立导出复验</b>（三者属于完全不同的计算环节）</span>
    </div>
    <ol class="pipe-steps">
      <li><b>01</b>选定上层工程与依赖</li>
      <li><b>02</b>装 <code>elan</code> 锁 <code>4.35.0</code></li>
      <li><b>03</b>Lake 拉取 <code>manifest</code></li>
      <li><b>04</b><code>lake exe cache get</code></li>
      <li><b>05</b>最小文件验证构建</li>
      <li><b>06</b>启动 Agent 对齐目录</li>
      <li><b>07</b>读原文、查库、定方案</li>
      <li><b>08</b>写正式陈述与试证</li>
      <li><b>09</b><code>#check</code> &amp; <code>#print axioms</code></li>
      <li><b>10</b>提交 Git 交同事复验</li>
    </ol>
  </div>

  <div class="object-stage" id="act-2-code">
    <div class="stage-bar">
      <span class="stage-title">交互对象 02 · 真实交付物：<code>WeilII/Targets/AffineLineWeightBound.lean</code>（Theorem 1.1）</span>
      <div class="stage-actions">
        <button id="btn-toggle-all-lean">全部展开逐句翻译</button>
        <button id="btn-copy-lean">复制 L38–75</button>
      </div>
    </div>

    <div class="math-banner">
      <div class="mb-label">Zhang, <i>On an Elementary Proof of Weil II</i> · Theorem 1.1（数学原意）</div>
      <p>有限域 <i>k</i> 有 <i>q</i> 个元素，素数 ℓ ≠ char(<i>k</i>)。若仿射直线上的 ℓ 进 lisse 层 <i>E</i> 逐点权重至多为 <i>w</i>，则其一阶紧支撑上同调 H¹<sub>c</sub> 的权重至多为 <i>w</i> + 1。</p>
      <div class="mb-formula">
        <span>每个次数为 <i>d</i> 的闭点（<code>hw</code>）</span>
        <code>|ι(γ)| ≤ (q<sup>d</sup>)<sup>w/2</sup></code>
        <b>⟹</b>
        <span>H¹<sub>c</sub> 每个 Frobenius 特征值（结论）</span>
        <code>|ι(α)| ≤ q<sup>(w+1)/2</sup></code>
      </div>
      <div class="mb-idea">证明骨架：取 <i>n</i> 次张量幂，借 Künneth 单射把 α<sup>n</sup> 送入外张量幂上同调（命题 1.5 给出权重界 <i>n</i>(<i>w</i>+1)+3）；转为 <i>n</i> 次幂比较，令 <i>n</i> → ∞ 消去 3/(2<i>n</i>)。</div>
    </div>

    <div class="lean-nav">
      <a href="#phase-01">01 签名与类型类</a>
      <a href="#phase-02">02 局部绑定与极限</a>
      <a href="#phase-03">03 张量幂与命题 1.5</a>
      <a href="#phase-04">04 幂比较与收尾</a>
      <span class="ln-hint">点击任意代码块展开「代码向逐句翻译」</span>
    </div>

    <div class="lean-listing">
      {"".join(phase_html)}
    </div>

    <div class="lean-foot">
      <span>源码指纹：WeilII 公开版 <code>80cf3549</code> · <code>AffineLineWeightBound.lean</code> L38–75 · SHA-256 前缀 <code>8558294f</code></span>
      <details class="raw-src">
        <summary>查看完整模块源文件（含 import 与文档注释）</summary>
        <pre>{h(raw_source)}</pre>
      </details>
    </div>
  </div>

  <div class="act2-bottom">
    <div class="semantic-box" id="act-2-semantic">
      <div class="sb-tag">人必须亲自把关的语义审计</div>
      <h3>为什么原文遍历「所有有限扩域上的点」，代码只查「闭点」就够了？</h3>
      <p>单看定理签名里的 <code>WeilSheaf.HasWeightsAtMost</code> 根本看不出它遍历哪些点；必须展开上游定义（<code>weil-conjectures 497f33d9 · WeilSheaf/Stalk.lean</code> L336–338）：</p>
      <pre class="sem-def">∀ x : X.finitePoints,
  (F.stalk x).HasWeightsAtMost ι ((X ↘ Spec (CommRingCat.of k₀)).residueCard x.1) w</pre>
      <p class="sem-why"><code>X.finitePoints</code> 遍历的是所有剩余域有限的<b>闭点</b>（底数取该闭点的剩余域大小 <code>residueCard x.1</code> = <i>q</i><sup><i>d</i></sup>）。内核只验证「在此定义下证明没错」，不知道它是否忠实原文——若定义漏掉 <i>d</i> ≥ 2 的闭点，编译照样全绿。因此人必须核对双向等价：</p>
      <div class="sem-calc">
        <div><b>正向（闭点 ⇒ 扩域点）</b><p>例：闭点次数 <i>d</i> = 2，在 <i>m</i> = 6 次扩域上给出点，Frobenius 取 <i>m/d</i> = 3 次幂：<br><code>|ι(γ³)| = |ι(γ)|³ ≤ (q²)<sup>3w/2</sup> = q<sup>3w</sup></code></p></div>
        <div><b>反向（扩域点 ⇒ 闭点）</b><p>对每个闭点取它自己的剩余域（令 <i>m</i> = <i>d</i>），指数倍数为 1，直接恢复闭点界。若只查基域 <i>k</i>-有理点（<i>d</i> = 1），就会漏掉高次闭点！</p></div>
      </div>
      <div class="sem-cmd">
        <code>import WeilII.Targets.AffineLineWeightBound</code>
        <code>#check WeilII.affineLine_h1c_hasWeightsAtMost</code>
        <code>#print axioms WeilII.affineLine_h1c_hasWeightsAtMost</code>
      </div>
    </div>

    <div class="doc-life" id="act-2-docs">
      <div class="sb-tag">工程目录与文档生命周期</div>
      <div class="dl-title-row">
        <h3>别按目录死记——按「有效范围与何时失效」管理文档</h3>
        <div class="dir-tabs" role="tablist" aria-label="切换示意目录与 WeilII 实际目录">
          <button role="tab" aria-selected="true" data-dirtab="ideal">通用示意目录</button>
          <button role="tab" aria-selected="false" data-dirtab="weilii">WeilII 实际目录</button>
        </div>
      </div>
      <div class="tree-split">
        <div class="dir-panels">
          <pre class="dir-tree" data-dirtab-panel="ideal"><span class="dt-h"># 通用教学示意（非 WeilII 实际目录）</span>
project/
├── Papers/              <span class="dt-c"># 论文专有实现</span>
├── Theory/              <span class="dt-c"># 可复用理论库</span>
├── docs/
│   ├── blueprint/       <span class="dt-c"># 证明蓝图与依赖</span>
│   ├── semantics/       <span class="dt-c"># 原文 ↔ Lean 映射</span>
│   ├── interfaces/      <span class="dt-c"># 表示约定与接口</span>
│   └── decisions/       <span class="dt-c"># 路线选型记录</span>
├── tasks/               <span class="dt-c"># 任务边界与验收条件</span>
├── runs/                <span class="dt-c"># 单次运行现场与交接</span>
├── AGENTS.md            <span class="dt-c"># 公共规范</span>
├── lean-toolchain       <span class="dt-c"># Lean 4.35.0</span>
└── lake-manifest.json   <span class="dt-c"># 依赖版本锁</span></pre>
          <pre class="dir-tree" data-dirtab-panel="weilii" hidden><span class="dt-h"># WeilII 实际仓库（公开版 80cf3549 + 内部工作区）</span>
WeilII-Formalization/
├── WeilII/
│   ├── Targets/         <span class="dt-c"># 7 个交付目标源码</span>
│   ├── Paper/           <span class="dt-c"># 论文支撑模块（共 388 模块）</span>
│   └── LinearAlgebra/   <span class="dt-c"># 正张量幂等基础引理</span>
├── docs/                <span class="dt-c"># project-report / mathematics</span>
│                        <span class="dt-c"># proof-guide / resources.tsv</span>
├── traces/              <span class="dt-c"># index.json &amp; 压缩依赖闭包</span>
├── lean-toolchain       <span class="dt-c"># Lean 4.35.0</span>
├── lakefile.toml        <span class="dt-c"># 构建配置</span>
├── lake-manifest.json   <span class="dt-c"># Mathlib 56a0 + 上游 497f</span>
└── <span class="dt-c">[仅内部工作区]</span>
    ├── coord/           <span class="dt-c"># tasks / deliveries / audits</span>
    └── tools/           <span class="dt-c"># dispatch / accept / ecs_compute</span></pre>
        </div>
        <div class="life-list">
          <div><b>一次运行</b><span>目标、尝试记录、失败现场、交接摘要</span><em>运行结束或状态改变即失效</em></div>
          <div><b>一个任务</b><span>定理卡片、约束、允许修改范围、验收条件</span><em>任务重新定义时失效</em></div>
          <div><b>一篇论文</b><span>语义地图、证明蓝图、总进度、依赖图</span><em>解释或结构变化时更新</em></div>
          <div><b>一个理论库</b><span>接口说明、表示约定、设计决策、示例</span><em>接口或版本变更时更新</em></div>
          <div><b>整个项目</b><span>公共规范、贡献流程、信任策略、权责</span><em>项目治理规则变更时更新</em></div>
        </div>
      </div>
      <p class="doc-warn"><b>关键原则：</b>目录只是示意，不同工程的命名各异；真正重要的是明确维护者与权威来源——尤其是进度文档必须从实际工程状态（构建、审计回执）自动生成。</p>
    </div>
  </div>
</section>
"""


def render_act3() -> str:
    return """
<section class="act" id="act-3">
  <div class="act-eyebrow"><span>ACT 03</span> 第三幕 · 第一次大转折：规模冲击</div>
  <h2>为什么刚才这套朴素方法，很快就会彻底失效？</h2>
  <p class="act-lead">一条 38 行的定理，一个人带一个 Agent 还能盯得住。现在把镜头拉远——看看一篇真实的前沿数学论文形式化工程，体量究竟有多大、有多麻烦。</p>

  <div class="scale-wall" id="act-3-scale">
    <div class="sw-header">
      <div>
        <span class="sw-badge">WEIL II 真实工程体量实测</span>
        <h3>当你要交付的不是 38 行，而是整座冰山</h3>
      </div>
      <span class="sw-src">数据来源：WeilII 公开报告 <code>project-report.md</code> 与 <code>resources.tsv</code></span>
    </div>

    <div class="sw-grid">
      <div class="sw-card sw-accent">
        <div class="sw-num">46.59 亿</div>
        <div class="sw-lbl">已记录模型 Token 总量</div>
        <p>注意：这还仅仅是 <b>287 个</b>有正累计读数会话的账单——其余 503 个会话缺测，绝不能补零或盲目外推！</p>
      </div>
      <div class="sw-card">
        <div class="sw-num">790 <span>个会话</span></div>
        <div class="sw-lbl">可识别的 Agent 会话数</div>
        <div class="cov-bar" title="287 / 790 ≈ 36.3% 有正累计读数"><i style="width:36.3%"></i></div>
        <p>有读数 <b>287</b>（36.3%）· 缺记录 <b>503</b>（63.7%）。你打算逐个翻看这 790 段聊天记录吗？</p>
      </div>
      <div class="sw-card">
        <div class="sw-num">297,335</div>
        <div class="sw-lbl">主定理独立内核复验声明数</div>
        <p>主定理 1.1 闭包 <b>295,247</b> 声明；Thm 2.4 为 <b>264,567</b>；Const 2.5 为 <b>264,638</b>。背后是 <b>388 个</b>本项目模块与 <b>7 个</b>独立交付目标。</p>
      </div>
      <div class="sw-card">
        <div class="sw-num">9.02 GB <span>/ 67.76 GiB</span></div>
        <div class="sw-lbl">证明导出体积 / NanoDa 峰值内存</div>
        <p>总项目耗时 <b>37.8–41.4 小时</b>。仅仅把最终证明导出并用 16 线程外部内核复验，就吃掉近 68 GiB 内存。</p>
      </div>
    </div>

    <div class="scale-shift">
      <div class="ss-left">
        <span>手写时代</span>
        <b>~300 行 Lean / 天</b>
        <small>人脑记进度、口头对接口</small>
      </div>
      <div class="ss-arrow">执行能力 ×1000 ⟹</div>
      <div class="ss-right">
        <span>多 Agent 时代</span>
        <b>几十万行 / 天 · 790 会话 · 近 30 万声明</b>
        <small>若管理粒度停留在旧时代，执行越强，工程越快失控！</small>
      </div>
    </div>
  </div>

  <div class="object-stage" id="act-3-experiments">
    <div class="stage-bar">
      <span class="stage-title">交互对象 03 · 三个现场失控实验（点击切换，看朴素工作区哪里先断）</span>
    </div>
    <div class="exp-tabs" role="tablist" aria-label="三个失控实验">
      <button role="tab" aria-selected="true" data-exp="a"><span>实验 A</span><b>关掉当前会话</b></button>
      <button role="tab" aria-selected="false" data-exp="b"><span>实验 B</span><b>换一个同学接手</b></button>
      <button role="tab" aria-selected="false" data-exp="c"><span>实验 C</span><b>把规模放大十倍</b></button>
    </div>

    <div class="exp-body">
      <div class="exp-panel" data-exp-panel="a">
        <div class="exp-scene">
          <div class="es-col">
            <label>操作动作</label>
            <p>直接关掉刚刚工作顺利的 Agent 终端，开一个全新会话继续做同一条定理。</p>
            <label>立刻暴露的故障</label>
            <ul>
              <li>新会话重新花大量 Token 扫目录、翻论文；</li>
              <li>重复尝试上一轮已经证伪的死胡同；</li>
              <li>不知道哪些规格绝对禁止改动（甚至把难命题悄悄改弱以通过编译！）。</li>
            </ul>
          </div>
          <div class="es-col es-out">
            <label>逼出的工程抽象</label>
            <h4>上下文工作集 · 状态持久化 · 角色交接</h4>
            <p>失败记录不能只写「引理不适用」，必须落盘：<b>期望类型、实际类型、触发条件、已排除路线、禁改项</b>。压缩上下文之前，先写回最小反例。</p>
          </div>
        </div>
      </div>

      <div class="exp-panel" data-exp-panel="b" hidden>
        <div class="exp-scene">
          <div class="es-col">
            <label>操作动作</label>
            <p>让另一名同学在自己的工作区接着干：他怎么知道哪些定义已经稳定、哪些只是临时实验、哪条声明漏了原文前提？</p>
            <label>Weil II 真实交接案例（2026-11-25 UTC）</label>
            <p class="case-quote"><code>w002</code> 16:45 交付了适用于任意 lisse 层的通用截面引理；审阅者 <code>w005</code> 指出原文 2.5 承接了逐点权重假设。17:31 开修订单，17:46 交付新入口 <code>Construction25WithWeights.lean</code>：<b>保留通用引理用于复用，同时新增带 <code>_hw</code> 的论文验收入口</b>（<code>_hw</code> 不必传给底层通用证明）。</p>
          </div>
          <div class="es-col es-out">
            <label>逼出的工程抽象</label>
            <h4>版本管理 · 稳定接口契约 · 协作协议</h4>
            <p>任务卡记改了什么、论文地图保原文量词、理论库留最弱前提的通用入口——三者更新时机不同，缺一不可。</p>
          </div>
        </div>
      </div>

      <div class="exp-panel" data-exp-panel="c" hidden>
        <div class="exp-scene">
          <div class="es-col">
            <label>操作动作</label>
            <p>同时启动 10 个（乃至 48 个）并行形式化任务，哪怕每个单任务成功率都很高。</p>
            <label>立刻暴露的故障</label>
            <ul>
              <li>人类完全失去逐条阅读 Agent 回复、手工仲裁路线、手工合并冲突的能力；</li>
              <li>多路候选同时请求修改同一个共享定义，互相踩踏；</li>
              <li>没有预算上限与异常筛选，算力与 Token 悄无声息烧干。</li>
            </ul>
          </div>
          <div class="es-col es-out">
            <label>逼出的工程抽象</label>
            <h4>动态调度 · 资源预算 · 异常驱动的可观测性</h4>
            <p>常规成功沉入账本，人类注意力只留给<b>目标变更、共享接口冲突、无新信息的重复失败、预算临界与队列积压</b>。</p>
          </div>
        </div>
      </div>
    </div>

    <blockquote class="thesis-quote">
      <p>「AI 正在降低代码实现的门槛，却没有消除需求分析、技术判断、质量管理和成本控制的重要性。」</p>
      <strong>执行能力的增长，会制造出更多需要管理的工作。</strong>
      <span>—— 于是，我们必须先停下来，重新看清自己到底在构建一个怎样的工程对象。</span>
    </blockquote>
  </div>
</section>
"""


def render_act4() -> str:
    return """
<section class="act" id="act-4">
  <div class="act-eyebrow"><span>ACT 04</span> 第四幕 · 静态解剖</div>
  <h2>关掉所有 Agent 后，形式化工程究竟长什么样？</h2>
  <p class="act-lead">假设现在暂停所有模型、关掉调度器。打开仓库，我们维护的不是一堆零散的 <code>.lean</code> 文件，而是叠加在一起的三个静态视角：<b>物理对象</b>、<b>精化层次</b>、<b>七种关系图</b>，以及<b>两种公共库</b>。</p>

  <div class="phys-strip">
    <div class="ps-label">视角 1 · 物理结构（8 类持久化对象）</div>
    <div class="phys-grid">
      <div><b>原始资料</b><span>PDF / TeX / 引用 / 勘误</span></div>
      <div><b>自然语言知识</b><span>蓝图 / 语义对应 / 设计决策</span></div>
      <div><b>Lean 数学对象</b><span>定义 / 类型类 / 实例 / 命题 / 证明项</span></div>
      <div><b>元编程设施</b><span>Tactic / Elaborator / Macro</span></div>
      <div><b>工程对象</b><span>文件 / 模块 / Package / 分支</span></div>
      <div><b>构建产物</b><span><code>.olean</code> / 目标文件 / 索引 / 缓存</span></div>
      <div><b>验证证据</b><span>日志 / 公理报告 / 比较与内核回执</span></div>
      <div><b>管理状态</b><span>任务 / 依赖 / 负责人 / 阻塞原因</span></div>
    </div>
  </div>

  <div class="object-stage" id="act-4-lattice">
    <div class="stage-bar">
      <span class="stage-title">交互对象 04 · 精化层次（L₀ → L∞）叠加七种工程关系</span>
      <span class="stage-tip">切换下方关系滤镜：同一张工程对象图上，不同问题走的是完全不同的边！</span>
    </div>

    <div class="lens-bar" role="tablist" aria-label="七种工程关系滤镜">
      <button role="tab" aria-selected="true" data-rel="refine">精化关系</button>
      <button role="tab" aria-selected="false" data-rel="math">数学依赖</button>
      <button role="tab" aria-selected="false" data-rel="stmt">陈述依赖</button>
      <button role="tab" aria-selected="false" data-rel="proof">证明依赖</button>
      <button role="tab" aria-selected="false" data-rel="mod">模块导入</button>
      <button role="tab" aria-selected="false" data-rel="sem">语义对应</button>
      <button role="tab" aria-selected="false" data-rel="ver">版本与来源</button>
    </div>

    <div class="lattice-wrap">
      <svg id="lattice-svg" viewBox="0 0 960 390" role="img" aria-label="从 L0 原文到 L∞ 形式化实现的多对多精化与关系图">
        <defs>
          <marker id="arr-dim" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0 1L9 5L0 9Z" fill="#7d9a96"/></marker>
          <marker id="arr-hot" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0 1L9 5L0 9Z" fill="#e06733"/></marker>
          <marker id="arr-teal" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse"><path d="M0 1L9 5L0 9Z" fill="#2cc29c"/></marker>
        </defs>
        <!-- Layer columns -->
        <g class="lat-cols">
          <rect x="14" y="16" width="166" height="324" rx="10"/>
          <rect x="198" y="16" width="166" height="324" rx="10"/>
          <rect x="382" y="16" width="236" height="324" rx="10"/>
          <rect x="636" y="16" width="310" height="324" rx="10"/>
          <text x="97" y="42">L₀ 原始数学世界</text>
          <text x="281" y="42">L₁ 总体数学蓝图</text>
          <text x="500" y="42">L₂ … Lₙ 逐层精化（多对多 · 异步深度）</text>
          <text x="791" y="42">L∞ 可验证的形式化实现</text>
        </g>

        <!-- Relation edges (toggled by JS via data-rels) -->
        <g class="lat-edges">
          <!-- Refine edges (L0 -> L1 -> L2..Ln -> L∞) -->
          <path class="le" data-rels="refine" d="M162 152 L212 118"/>
          <path class="le" data-rels="refine" d="M162 174 L212 240"/>
          <path class="le" data-rels="refine" d="M348 112 L402 96"/>
          <path class="le" data-rels="refine" d="M348 128 L402 182"/>
          <path class="le" data-rels="refine" d="M348 234 L402 198"/>
          <path class="le" data-rels="refine" d="M348 250 L402 284"/>
          <path class="le" data-rels="refine" d="M598 96 L654 94"/>
          <path class="le" data-rels="refine" d="M598 182 L654 108"/>
          <path class="le" data-rels="refine" d="M598 198 L654 196"/>
          <path class="le" data-rels="refine" d="M598 284 L654 286"/>
          <!-- Math dependency (paper narrative logic between concepts) -->
          <path class="le le-dash" data-rels="math" d="M500 258 L500 220"/>
          <path class="le le-dash" data-rels="math" d="M500 162 L500 126"/>
          <path class="le le-dash" data-rels="math" d="M281 214 L281 148"/>
          <!-- Statement dependency (types & defs upward from Theory/Conventions to Target statement) -->
          <path class="le" data-rels="stmt" d="M750 168 L750 126"/>
          <path class="le" data-rels="stmt" d="M598 272 C628 245 628 145 654 114"/>
          <!-- Proof dependency (actual Lean proof term closure) -->
          <path class="le" data-rels="proof" d="M830 168 L830 126"/>
          <path class="le" data-rels="proof" d="M598 188 C625 188 625 102 654 102"/>
          <!-- Module import (coarse file-level compilation graph along right margin) -->
          <path class="le le-wide" data-rels="mod" d="M924 196 C948 164 948 130 924 98"/>
          <path class="le le-wide" data-rels="mod" d="M790 168 L790 126"/>
          <!-- Semantic correspondence (L0 <-> L∞ via dedicated clean bottom corridor) -->
          <path class="le le-sem" data-rels="sem" d="M97 196 C97 368 622 368 654 116"/>
          <path class="le le-sem" data-rels="sem" d="M97 196 C97 378 632 378 654 206"/>
          <!-- Version / provenance (artifacts & receipts anchored to Theory + Paper) -->
          <path class="le" data-rels="ver" d="M790 260 L790 226"/>
          <path class="le" data-rels="ver" d="M924 288 C954 232 954 152 924 98"/>
        </g>

        <!-- Nodes -->
        <g class="lat-nodes">
          <g class="lnode" transform="translate(32,126)">
            <rect width="130" height="70" rx="8"/><text x="65" y="28">Zhang 原文</text><text class="sub" x="65" y="48">PDF / 引用 / 背景</text>
          </g>
          <g class="lnode" transform="translate(214,88)">
            <rect width="134" height="58" rx="8"/><text x="67" y="25">路线与主定理</text><text class="sub" x="67" y="44">Thm 1.1 / Prop 1.5</text>
          </g>
          <g class="lnode" transform="translate(214,214)">
            <rect width="134" height="58" rx="8"/><text x="67" y="25">关键构造与路线</text><text class="sub" x="67" y="44">架构决定十万行成本</text>
          </g>

          <g class="lnode" transform="translate(404,70)">
            <rect width="194" height="54" rx="8"/><text x="97" y="23">主目标子引理（L₂…）</text><text class="sub" x="97" y="42">张量幂 · 极限 · 误差 3/(2n)</text>
          </g>
          <g class="lnode lnode-shared" transform="translate(404,162)">
            <rect width="194" height="56" rx="8"/><text x="97" y="23">共享中间设施</text><text class="sub" x="97" y="42">一般 lisse 截面 · Katz 比较</text>
          </g>
          <g class="lnode" transform="translate(404,258)">
            <rect width="194" height="54" rx="8"/><text x="97" y="23">表示约定与显式前提</text><text class="sub" x="97" y="42">闭点权重 · 独立目标 2.4</text>
          </g>

          <g class="lnode lnode-end" transform="translate(656,70)">
            <rect width="268" height="54" rx="8"/><text x="134" y="23">论文专有实现（Papers/）</text><text class="sub" x="134" y="42">388 模块 · 7 目标 · 语义映射</text>
          </g>
          <g class="lnode lnode-end" transform="translate(656,168)">
            <rect width="268" height="56" rx="8"/><text x="134" y="23">公共理论库（Theory / Mathlib）</text><text class="sub" x="134" y="42">weil-conjectures 497f · Mathlib 56a0</text>
          </g>
          <g class="lnode lnode-ver" transform="translate(656,260)">
            <rect width="268" height="56" rx="8"/><text x="134" y="23">构建产物与验证证据</text><text class="sub" x="134" y="42">.olean · 297k 追踪 · Comparator / NanoDa</text>
          </g>
        </g>
      </svg>
    </div>

    <div class="rel-explain" id="rel-explain" aria-live="polite">
      <b id="rel-title">精化关系（多对多，非同步演进）</b>
      <p id="rel-desc">一个大数学主张可以由多条 Lean 声明共同实现，多个原文引理也可能被一条更一般的 Lean 定理统一覆盖；且整个工程同时处于不同精化深度——不必同步从 Lᵢ 跨到 Lᵢ₊₁，路线替换后部分中间节点甚至不再需要实现。</p>
      <div class="rel-compare" id="rel-dep-diagram" hidden>
        <div class="rc-card rc-paper">
          <div class="rc-head"><span>论文讲述中的数学依赖</span><small>按原文与注释直觉</small></div>
          <svg viewBox="0 0 420 116" role="img" aria-label="论文中的线性依赖：Theorem 2.4 指向 Construction 2.5 指向 Proposition 1.5 指向 Theorem 1.1">
            <defs><marker id="rc-a1" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 1L9 5L0 9Z" fill="#cf5224"/></marker></defs>
            <g class="rc-n rc-n-hot" transform="translate(8,36)"><rect width="84" height="44" rx="7"/><text x="42" y="19">Thm 2.4</text><text class="rc-s" x="42" y="34">一般超平面</text></g>
            <path class="rc-e rc-e-hot" d="M92 58 L114 58" marker-end="url(#rc-a1)"/>
            <g class="rc-n" transform="translate(116,36)"><rect width="86" height="44" rx="7"/><text x="43" y="19">Const 2.5</text><text class="rc-s" x="43" y="34">注释提 2.4</text></g>
            <path class="rc-e rc-e-hot" d="M202 58 L224 58" marker-end="url(#rc-a1)"/>
            <g class="rc-n" transform="translate(226,36)"><rect width="84" height="44" rx="7"/><text x="42" y="19">Prop 1.5</text><text class="rc-s" x="42" y="34">外张量幂界</text></g>
            <path class="rc-e rc-e-hot" d="M310 58 L330 58" marker-end="url(#rc-a1)"/>
            <g class="rc-n rc-n-dark" transform="translate(332,36)"><rect width="80" height="44" rx="7"/><text x="40" y="19">Thm 1.1</text><text class="rc-s" x="40" y="34">主定理</text></g>
            <text class="rc-note" x="210" y="104">直觉上看是一条单链：2.5 似乎必须等待 2.4</text>
          </svg>
        </div>
        <div class="rc-card rc-lean">
          <div class="rc-head"><span>真实 Lean 项目的证明依赖</span><small>80cf3549 实际追踪闭包</small></div>
          <svg viewBox="0 0 460 116" role="img" aria-label="真实 Lean 项目的分叉依赖：Katz 比较分别通向 Theorem 2.4 与一般 lisse 截面，后者供 Construction 2.5 与 Proposition 1.5 使用，2.5 与 1.1 均不依赖 2.4">
            <defs><marker id="rc-a2" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 1L9 5L0 9Z" fill="#0b6e5b"/></marker></defs>
            <g class="rc-n rc-n-dark" transform="translate(6,36)"><rect width="78" height="44" rx="7"/><text x="39" y="19">Katz 比较</text><text class="rc-s" x="39" y="34">共享底层</text></g>
            <!-- Top branch to 2.4 -->
            <path class="rc-e rc-e-dim" d="M84 48 C102 48 102 24 118 24" marker-end="url(#rc-a2)"/>
            <g class="rc-n" transform="translate(120,6)"><rect width="102" height="36" rx="7"/><text x="51" y="22">超平面零延拓消没</text></g>
            <path class="rc-e rc-e-dim" d="M222 24 L250 24" marker-end="url(#rc-a2)"/>
            <g class="rc-n rc-n-hot" transform="translate(252,6)"><rect width="92" height="36" rx="7"/><text x="46" y="16">Thm 2.4</text><text class="rc-s" x="46" y="30">独立交付目标</text></g>
            <!-- Bottom branch to 2.5 & 1.5 -> 1.1 -->
            <path class="rc-e rc-e-teal" d="M84 68 C102 68 102 82 118 82" marker-end="url(#rc-a2)"/>
            <g class="rc-n rc-n-teal" transform="translate(120,62)"><rect width="102" height="40" rx="7"/><text x="51" y="18">一般 lisse 截面</text><text class="rc-s" x="51" y="33">经链式基本开集</text></g>
            <path class="rc-e rc-e-teal" d="M222 72 L250 64" marker-end="url(#rc-a2)"/>
            <path class="rc-e rc-e-teal" d="M222 90 L250 94" marker-end="url(#rc-a2)"/>
            <g class="rc-n" transform="translate(252,48)"><rect width="78" height="28" rx="6"/><text x="39" y="18">Const 2.5</text></g>
            <g class="rc-n" transform="translate(252,82)"><rect width="78" height="28" rx="6"/><text x="39" y="18">Prop 1.5</text></g>
            <path class="rc-e rc-e-teal" d="M330 96 L360 96" marker-end="url(#rc-a2)"/>
            <g class="rc-n rc-n-dark" transform="translate(362,78)"><rect width="90" height="34" rx="7"/><text x="45" y="21">Thm 1.1</text></g>
            <text class="rc-note rc-note-teal" x="398" y="32">2.5 与 1.1 均</text>
            <text class="rc-note rc-note-teal" x="398" y="46">不依赖 2.4！</text>
          </svg>
        </div>
      </div>
    </div>
  </div>

  <div class="dual-libs" id="act-4-libs">
    <div class="dl-head">
      <span class="tag-pill">长期资产划分</span>
      <h3>两种公共库：一篇论文做完了，绝不等于全部代码都该进理论基础库</h3>
    </div>
    <div class="dl-grid">
      <div class="dl-card dl-theory">
        <div class="dlc-top"><b>理论基础库</b><span>Mathlib / PaperLib</span></div>
        <ul>
          <li><b>组织单元</b>：数学概念与一般理论</li>
          <li><b>质量标准</b>：一般性、最弱前提、可组合性、长期稳定</li>
          <li><b>维护方式</b>：长期演进、接口迁移、严格审查</li>
        </ul>
      </div>
      <div class="dl-flow">
        <div><span>提供定义 / 定理 / 工具 ⟶</span></div>
        <div><span>⟵ 发现缺失设施 / 多论文重复模式</span></div>
        <div class="dlf-gate">独立理论建设 + 接口审计</div>
      </div>
      <div class="dl-card dl-paper">
        <div class="dlc-top"><b>论文形式化库</b><span>Formal Papers / WeilII</span></div>
        <ul>
          <li><b>组织单元</b>：文献、定理编号与版本</li>
          <li><b>质量标准</b>：忠实性、完整性、可复现性</li>
          <li><b>维护方式</b>：允许保留论文专有表示，固定版本按需复验</li>
        </ul>
      </div>
    </div>
  </div>
</section>
"""
