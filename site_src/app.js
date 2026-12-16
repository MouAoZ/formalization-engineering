'use strict';
(() => {
  const $ = (s, el = document) => el.querySelector(s);
  const $$ = (s, el = document) => [...el.querySelectorAll(s)];
  const root = document.documentElement;
  let toastTimer = null;

  function toast(msg) {
    const el = $('#toast');
    el.textContent = msg;
    clearTimeout(toastTimer);
    toastTimer = setTimeout(() => { el.textContent = ''; }, 2400);
  }

  async function copyText(text, label) {
    try {
      await navigator.clipboard.writeText(text);
      toast('已复制：' + label);
      return;
    } catch {}
    const ta = document.createElement('textarea');
    ta.value = text;
    ta.style.cssText = 'position:fixed;left:-9999px;top:0';
    document.body.appendChild(ta);
    ta.select();
    let ok = false;
    try { ok = document.execCommand('copy'); } catch {}
    ta.remove();
    toast(ok ? '已复制：' + label : '浏览器未授权剪贴板，请手动选中复制');
  }

  /* 1. Coordinate System Tabs */
  $$('[data-coord]').forEach(btn => {
    btn.addEventListener('click', () => {
      const key = btn.dataset.coord;
      $$('[data-coord]').forEach(b => b.setAttribute('aria-selected', String(b === btn)));
      $$('[data-coord-panel]').forEach(p => { p.hidden = p.dataset.coordPanel !== key; });
    });
  });

  /* 2. Act 1 Workbench Nodes + Contention Slider */
  $$('[data-wb]').forEach(btn => {
    btn.addEventListener('click', () => {
      const key = btn.dataset.wb;
      $$('[data-wb]').forEach(b => b.setAttribute('aria-selected', String(b === btn)));
      $$('[data-wb-panel]').forEach(p => { p.hidden = p.dataset.wbPanel !== key; });
    });
  });

  const slider = $('#bomb-agents');
  if (slider) {
    const updateBomb = () => {
      const n = Number(slider.value);
      $('#bomb-agents-val').textContent = n;
      $('#b-a').textContent = n;
      $('#b-jobs').textContent = n * 6 * 8;
    };
    slider.addEventListener('input', updateBomb);
    updateBomb();
  }

  /* 3. Act 2 Lean Code Expand All & Copy */
  const leanBlocks = $$('.lean-block');
  const toggleBtn = $('#btn-toggle-all-lean');
  function syncLeanBtn() {
    if (!toggleBtn) return;
    const allOpen = leanBlocks.every(d => d.open);
    toggleBtn.textContent = allOpen ? '全部收起翻译' : '全部展开逐句翻译';
  }
  leanBlocks.forEach(d => d.addEventListener('toggle', syncLeanBtn));
  toggleBtn?.addEventListener('click', () => {
    const targetOpen = !leanBlocks.every(d => d.open);
    leanBlocks.forEach(d => { d.open = targetOpen; });
    syncLeanBtn();
  });
  $('#btn-copy-lean')?.addEventListener('click', () => {
    const lines = $$('.cline > span').map(s => s.textContent).join('\n');
    copyText(lines, 'AffineLineWeightBound.lean L38–75');
  });

  /* 3b. Act 2 Directory Tree Switch (Schematic vs Real WeilII) */
  $$('[data-dirtab]').forEach(btn => {
    btn.addEventListener('click', () => {
      const k = btn.dataset.dirtab;
      $$('[data-dirtab]').forEach(b => b.setAttribute('aria-selected', String(b === btn)));
      $$('[data-dirtab-panel]').forEach(p => { p.hidden = p.dataset.dirtabPanel !== k; });
    });
  });

  /* 4. Act 3 Failure Experiments */
  $$('[data-exp]').forEach(btn => {
    btn.addEventListener('click', () => {
      const k = btn.dataset.exp;
      $$('[data-exp]').forEach(b => b.setAttribute('aria-selected', String(b === btn)));
      $$('[data-exp-panel]').forEach(p => { p.hidden = p.dataset.expPanel !== k; });
    });
  });

  /* 5. Act 4 Static Engineering Relation Lenses */
  const REL_INFO = {
    refine: ['精化关系（多对多，非同步演进）', '一个大数学主张可以由多条 Lean 声明共同实现，多个原文引理也可能被一条更一般的 Lean 定理统一覆盖；且整个工程同时处于不同精化深度——路线替换后，部分中间节点甚至不再需要实现。'],
    math: ['数学依赖（论文讲述的逻辑顺序）', '回答「数学上为什么可行」。例如论文注释写着 Construction 2.5 引用了一般 Theorem 2.4，但数学使用关系与最终 Lean 证明项未必重合！'],
    stmt: ['陈述依赖（写出类型签名所需的前置）', '写出一条定理的类型声明需要哪些定义与结构。这是 SHEAF 等系统判定「能否先冻结声明、让下游并行开工」的依据。'],
    proof: ['证明依赖（Lean 证明项实际引用的声明闭包）', '只有编译后追踪证明项才能拿到真实集合。在 Weil II 中，2.5 的实际证明闭包包含 264,638 个声明，绕开了 2.4 而直达 Katz 比较定理。'],
    mod: ['模块导入（粗粒度的文件编译依赖）', '一个文件可能 import 了包含数千条声明的模块，实际证明只用了其中两条——这是缓存失效与增量编译放大的常见根源。'],
    sem: ['语义对应（原文数学主张 ↔ Lean 声明）', '横跨 L₀ 与 L∞ 的桥梁。编译通过不等于忠实原文——例如「所有有限扩域上的点」对应「所有闭点」，必须靠人工审阅与双向推导锁定。'],
    ver: ['版本与来源（可复现的输入指纹）', '把 Lean 声明、.olean 产物、追踪文件与独立内核回执钉死在具体的源码提交（80cf3549 / 1d2a35ca）、工具链（4.35.0）与依赖锁（497f33d9 / 56a00585）上。']
  };
  function setRel(rel) {
    $$('[data-rel]').forEach(b => b.setAttribute('aria-selected', String(b.dataset.rel === rel)));
    $$('#lattice-svg .le').forEach(p => {
      const list = (p.dataset.rels || '').split(' ');
      p.classList.toggle('le-active', list.includes(rel));
    });
    const [t, d] = REL_INFO[rel] || REL_INFO.refine;
    $('#rel-title').textContent = t;
    $('#rel-desc').textContent = d;
    const depDiag = $('#rel-dep-diagram');
    if (depDiag) depDiag.hidden = !(rel === 'math' || rel === 'proof');
  }
  $$('[data-rel]').forEach(btn => btn.addEventListener('click', () => setRel(btn.dataset.rel)));
  setRel('refine');

  /* 6. Act 5 Unified Zoomable Macro <-> Micro Workflow Studio */
  const studio = $('#workflow-studio');
  function setWorkflowZoom(mode) {
    if (!studio) return;
    studio.dataset.zoom = mode;
    $$('[data-zoom-btn]', studio).forEach(b => {
      if (b.getAttribute('role') === 'tab') {
        b.setAttribute('aria-selected', String(b.dataset.zoomBtn === mode));
      }
    });
    $$('[data-layer]', studio).forEach(l => {
      l.hidden = l.dataset.layer !== mode;
    });
    const mmMap = { macro: currentMacroStage, 'micro-e': 'E', 'micro-c': 'C' };
    syncMinimap(mmMap[mode] || 'E');
  }

  let currentMacroStage = 'E';
  function syncMinimap(stage) {
    $$('[data-wf-jump]', studio).forEach(b => {
      b.classList.toggle('mm-active', b.dataset.wfJump === stage);
    });
  }
  function selectMacroStage(stage) {
    currentMacroStage = stage;
    $$('[data-stage]', studio).forEach(b => b.setAttribute('aria-pressed', String(b.dataset.stage === stage)));
    $$('[data-stage-panel]', studio).forEach(p => { p.hidden = p.dataset.stagePanel !== stage; });
    syncMinimap(stage);
  }

  $$('[data-zoom-btn]', studio).forEach(btn => {
    btn.addEventListener('click', () => setWorkflowZoom(btn.dataset.zoomBtn));
  });
  $$('[data-stage]', studio).forEach(btn => {
    btn.addEventListener('click', () => selectMacroStage(btn.dataset.stage));
    btn.addEventListener('dblclick', () => {
      if (btn.dataset.stage === 'E') setWorkflowZoom('micro-e');
      else if (btn.dataset.stage === 'C') setWorkflowZoom('micro-c');
    });
  });
  $$('[data-wf-jump]', studio).forEach(btn => {
    btn.addEventListener('click', () => {
      const s = btn.dataset.wfJump;
      selectMacroStage(s);
      if (studio.dataset.zoom !== 'macro') setWorkflowZoom('macro');
    });
  });
  selectMacroStage('E');

  /* Micro Stage E Engineering Pins */
  $$('[data-pin]', studio).forEach(btn => {
    btn.addEventListener('click', () => {
      const k = btn.dataset.pin;
      $$('[data-pin]', studio).forEach(b => b.setAttribute('aria-pressed', String(b === btn)));
      $$('[data-pin-panel]', studio).forEach(p => { p.hidden = p.dataset.pinPanel !== k; });
    });
  });

  /* Story 1: Planned vs Actual Dependency + Punchline Reveal */
  $$('[data-s1]').forEach(btn => {
    btn.addEventListener('click', () => {
      const k = btn.dataset.s1;
      $$('[data-s1]').forEach(b => b.setAttribute('aria-selected', String(b === btn)));
      $$('[data-s1-panel]').forEach(p => { p.hidden = p.dataset.s1Panel !== k; });
    });
  });
  $('#btn-s1-reveal')?.addEventListener('click', e => {
    const ans = $('#s1-ans');
    ans.hidden = !ans.hidden;
    e.currentTarget.textContent = ans.hidden ? '揭晓答案' : '收起答案';
  });

  /* 7. Act 6 Harness Tool Highlighter */
  const TOOL_PROFILES = {
    all: [
      '总览 · 11 项通用职责',
      '按职责与拓扑选型，而不是被工具名牵着走',
      '把第五幕的工作流规则交给长期运行的程序执行，解决并发领取、状态持久化、预算止损与异常升级问题。',
      '外层 Harness 可以随生态演进随时替换；无论换哪一种拓扑，都必须接回底层的数学就绪条件、独立审计与证据账本。'
    ],
    sheaf: [
      '依赖图驱动 · 认领池结构（Lean 专用）',
      'SHEAF（frenzymath/SHEAF）',
      '解决数学形式化中「声明前置 vs 证明前置」的动态就绪计算——避免人工静态拆单，也避免 Worker 死等无关引理。',
      '无重型中心领导，靠声明依赖图自动解锁可领取任务；每次交付后重算就绪集合，并自带预算与异常反馈机制。'
    ],
    superagent: [
      'Router → Worker 授权路由结构',
      'dsh-superagent-prototype（deepseek-ai）',
      '把「人类注意力」当成最稀缺资源：解决仓库级主动 Agent 容易越权乱改、状态不一致或频繁弹窗骚扰人的问题。',
      '中央 Router 绝不自己写代码，只解析事件、按 Mandate 数据规则校验授权并记录事务性副作用表，再派发隔离 Worker；仅在触及权限/安全阈值时升级给人。'
    ],
    teams: [
      'Lead → Worker 团队直管结构',
      'Claude Code Agent Teams',
      '解决强耦合任务需要边做边动态拆解、且不同专长子角色需要直接对话配合的问题。',
      '由一个高能力 Lead 会话统筹并派生多名专职 Teammate，各占独立 Worktree，围绕共享任务清单（tasks）协作并支持队友间直接发消息。'
    ],
    orca: [
      '侧道控制面 · 多 Worktree 并行监督',
      'Orca（orca-cli/orca）',
      '解决开发者本地/远端同时盯多个异构 CLI Agent（Claude / Codex / Gemini）时工作区互相踩踏与终端失控的问题。',
      '侧道桌面/CLI 控制面统一管理隔离 Git Worktree、终端状态、任务 DAG 派工与跨 Agent 提问/交接，人类可随时介入任意子工作区。'
    ],
    multica: [
      '纯蜂群 + 共享看板调度（Board-Driven）',
      'Multica（multica-ai/multica）',
      '解决多人研发团队同时混用 30+ 种不同 Coding Agent 时，进度不透明、并发失控与人机异步审阅断层的问题。',
      '以团队共享 Issue 看板与后台守护进程为中心：人和 Agent 共用同一张任务板认领、限流并发、定时巡检并交接审阅。'
    ],
    symphony: [
      '无中心工单拉取流水线（Tracker-Driven）',
      'OpenAI Symphony（openai/symphony）',
      '让人从「实时盯着对话窗口」退回到「管理工单」：把编码、跑 CI、修报错、提 PR 做成无人值守流水线。',
      '基于 Elixir 守护进程持续轮询 Issue Tracker（如 Linear），自动领单、建隔离 Worktree、运行 Agent 直到 CI 全绿并交出带证据的 PR。'
    ],
    gascity: [
      '侧道 Coordinator-Leader-Worker 工业工厂',
      'Gas Town / Gas City（gastownhall）',
      '解决 10–30+ 并发 Agent 长期自治运行时的上下文退化、僵尸进程卡死与大规模分支合并冲突。',
      '重型工业角色分工：Mayor（协调）+ Polecats（隔离 Worker）+ Witness/Deacon（侧道看门狗监控恢复）+ Refinery（带验证门的合并队列），底层由 Git 持久化记忆 Beads 托底。'
    ],
    paperclip: [
      '多层层级树（Org-Chart）+ 预算熔断',
      'Paperclip（paperclipai/paperclip）',
      '解决无状态 Agent「跨会话失忆」与大规模并行时 API 费用无上限失控的问题。',
      '用公司组织架构树（CEO → 专员）管理目标与汇报线，通过心跳机制恢复上下文，并用原子执行锁、硬预算上限和审批门控兜底。'
    ]
  };
  $$('[data-tool]').forEach(btn => {
    btn.addEventListener('click', () => {
      const t = btn.dataset.tool;
      $$('[data-tool]').forEach(b => b.setAttribute('aria-selected', String(b === btn)));
      $$('#resp-grid .rg-item').forEach(item => {
        if (t === 'all') {
          item.classList.remove('rg-dim', 'rg-hit');
        } else {
          const hit = (item.dataset.tools || '').split(',').includes(t);
          item.classList.toggle('rg-hit', hit);
          item.classList.toggle('rg-dim', !hit);
        }
      });
      const [topo, name, prob, mech] = TOOL_PROFILES[t] || TOOL_PROFILES.all;
      $('#tc-topo').textContent = topo;
      $('#tc-name').textContent = name;
      $('#tc-problem').textContent = prob;
      $('#tc-mech').textContent = mech;
    });
  });

  /* Story 2: 49.76x Breakdown Reveal */
  $('#btn-s2-reveal')?.addEventListener('click', e => {
    const bars = $('#s2-bars');
    const verdict = $('#s2-verdict');
    const revealed = bars.dataset.revealed === 'true';
    const next = !revealed;
    bars.dataset.revealed = String(next);
    verdict.hidden = !next;
    e.currentTarget.textContent = next ? '恢复为仅看总耗时（49.76×）' : '揭晓分段时钟（拆分排队 vs 执行）';
    $('#s2-wsl-exec').textContent = next ? '273s' : '7,535s';
    $('#s2-wsl-sub').textContent = next ? '实际执行（排队 7,262s）' : '总耗时';
    $('#s2-ecs-exec').textContent = next ? '151.4s' : '151.4s';
    $('#s2-ecs-sub').textContent = next ? '实际执行（排队 0.001s）' : '总耗时';
    $('#s2-ecs-note').textContent = next
      ? '排队 0.001s · 实际执行 151.42s（仅为 WSL 执行的 1 / 1.80！）'
      : '151.421 秒（仅 WSL 的 1 / 49.76！）';
  });

  /* 8. Act 7 Copy Delegation Prompt */
  $('#btn-copy-prompt')?.addEventListener('click', () => {
    copyText($('#delegation-prompt').innerText.trim(), '高阶调查委托范本');
  });

  /* 9. Top Bar Tools: Stage Mode, Fullscreen, Search, Scroll Spy & Keyboard */
  const stageBtn = $('#btn-stage');
  stageBtn?.addEventListener('click', () => {
    const on = root.classList.toggle('stage-big');
    stageBtn.setAttribute('aria-pressed', String(on));
    toast(on ? '已开启投屏大字模式' : '已恢复标准字号');
  });

  $('#btn-full')?.addEventListener('click', async () => {
    try {
      if (document.fullscreenElement) await document.exitFullscreen();
      else await root.requestFullscreen();
    } catch {
      toast('请使用浏览器自带全屏快捷键');
    }
  });

  /* Search Index */
  const searchDlg = $('#dlg-search');
  const searchIn = $('#search-input');
  const searchOut = $('#search-results');
  const searchItems = [];
  $$('main section.act').forEach(sec => {
    const head = $('h2', sec)?.textContent || sec.id;
    $$('h3, h4, details.lean-block, .story-box, .fable-box, .workflow-studio', sec).forEach((el, idx) => {
      if (!el.id) el.id = `${sec.id}-item-${idx}`;
      const label = el.matches('details.lean-block')
        ? `${head} · Lean ${el.id.replace('lb-', 'L')} 代码与翻译`
        : `${head} · ${(el.querySelector('h3,h4')?.textContent || el.textContent.slice(0, 26)).trim()}`;
      searchItems.push({ id: el.id, label, text: el.textContent.replace(/\s+/g, ' ').trim() });
    });
  });

  function renderSearch() {
    const q = searchIn.value.trim().toLowerCase();
    searchOut.replaceChildren();
    if (!q) {
      [
        ['#act-2-code', '第二幕 · Theorem 1.1 代码向逐句翻译'],
        ['#act-3-scale', '第三幕 · Weil II 46.59 亿 Token / 790 会话规模墙'],
        ['#workflow-studio', '第五幕 · 宏观 ↔ 微观一体缩放工作流大图'],
        ['#story-1', '第五幕 · 真实案例：2.4 到底是不是 2.5 的依赖？'],
        ['#story-2', '第六幕 · 真实案例：换服务器为何快 49.76 倍？'],
        ['#fable-case', '尾声 · Claude Fable 5.2（1,000 Agent 复现 FLT）']
      ].forEach(([href, txt]) => {
        const a = document.createElement('a');
        a.href = href; a.textContent = txt;
        a.onclick = () => searchDlg.close();
        searchOut.appendChild(a);
      });
      return;
    }
    const hits = searchItems.filter(it => it.text.toLowerCase().includes(q) || it.label.toLowerCase().includes(q)).slice(0, 24);
    if (!hits.length) {
      searchOut.textContent = '无匹配项。试试：hpow、46.59、2.4、49.76、Worktree、Fable、PostgreSQL。';
      return;
    }
    hits.forEach(it => {
      const a = document.createElement('a');
      a.href = '#' + it.id;
      a.textContent = it.label;
      const sm = document.createElement('small');
      const pos = it.text.toLowerCase().indexOf(q);
      if (pos >= 0) {
        const mark = document.createElement('mark');
        mark.textContent = it.text.slice(pos, pos + q.length);
        sm.append(
          (pos > 24 ? '…' : '') + it.text.slice(Math.max(0, pos - 24), pos),
          mark,
          it.text.slice(pos + q.length, pos + q.length + 52) + (pos + q.length + 52 < it.text.length ? '…' : '')
        );
      } else {
        sm.textContent = it.text.slice(0, 72);
      }
      a.appendChild(sm);
      a.onclick = () => {
        searchDlg.close();
        const target = document.getElementById(it.id);
        if (target?.matches('details')) target.open = true;
      };
      searchOut.appendChild(a);
    });
  }

  function openSearch() {
    searchDlg.showModal();
    searchIn.focus();
    searchIn.select();
    renderSearch();
  }
  $('#btn-search')?.addEventListener('click', openSearch);
  searchIn?.addEventListener('input', renderSearch);
  searchIn?.addEventListener('keydown', e => {
    if (e.key === 'Enter') { e.preventDefault(); $('#search-results a')?.click(); }
  });
  $$('dialog .dlg-x').forEach(x => x.addEventListener('click', () => x.closest('dialog').close()));
  $$('dialog').forEach(d => d.addEventListener('click', e => {
    const r = d.getBoundingClientRect();
    if (e.target === d && (e.clientX < r.left || e.clientX > r.right || e.clientY < r.top || e.clientY > r.bottom)) d.close();
  }));

  /* Scroll Spy + Act Keyboard Navigation */
  const actIds = ['top', 'act-1', 'act-2', 'act-3', 'act-4', 'act-5', 'act-6', 'act-7', 'act-8', 'refs'];
  const acts = $$('main > section.act');
  let curActIdx = 0;

  function onScroll() {
    const maxScroll = Math.max(1, root.scrollHeight - innerHeight);
    $('#scroll-progress').style.transform = `scaleX(${Math.max(0, Math.min(1, scrollY / maxScroll))})`;
    let activeId = 'act-1';
    for (let i = 0; i < acts.length; i++) {
      if (acts[i].getBoundingClientRect().top <= innerHeight * 0.34) {
        activeId = acts[i].id;
        curActIdx = actIds.indexOf(activeId);
      }
    }
    if (scrollY < 160) { curActIdx = 0; activeId = ''; }
    $$('#act-pills a').forEach(a => {
      if (a.getAttribute('href') === '#' + activeId) a.setAttribute('aria-current', 'location');
      else a.removeAttribute('aria-current');
    });
  }
  addEventListener('scroll', onScroll, { passive: true });
  onScroll();

  document.addEventListener('keydown', e => {
    if (e.defaultPrevented || e.isComposing) return;
    if (e.target.matches('input,textarea')) return;
    const k = e.key.toLowerCase();
    if (k === '/' || (k === 'k' && (e.metaKey || e.ctrlKey))) {
      e.preventDefault(); openSearch(); return;
    }
    if (e.metaKey || e.ctrlKey || e.altKey) return;
    if (k === 'escape' && studio?.dataset.zoom !== 'macro' && !$('dialog[open]')) {
      setWorkflowZoom('macro'); toast('已缩小回宏观全景'); return;
    }
    if ($('dialog[open]')) return;
    if (k === 'arrowright') {
      e.preventDefault();
      const next = Math.min(actIds.length - 1, curActIdx + 1);
      document.getElementById(actIds[next])?.scrollIntoView({ behavior: 'smooth' });
    } else if (k === 'arrowleft') {
      e.preventDefault();
      const prev = Math.max(0, curActIdx - 1);
      document.getElementById(actIds[prev])?.scrollIntoView({ behavior: 'smooth' });
    } else if (k === 'f') {
      $('#btn-full')?.click();
    } else if (k === 'z') {
      if (studio) {
        const nextMode = studio.dataset.zoom === 'macro' ? 'micro-e' : 'macro';
        setWorkflowZoom(nextMode);
        studio.scrollIntoView({ behavior: 'smooth', block: 'center' });
      }
    }
  });
})();
