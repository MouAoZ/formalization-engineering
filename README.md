# 从一篇论文到一个形式化工程

以 [WeilII-Formalization](https://github.com/MouAoZ/WeilII-Formalization)（Dingxin Zhang, *On an Elementary Proof of Weil II*）为例，讨论大规模自动形式化中的工程结构、工作流、外层调度 Harness、基础设施与人类观测控制。

## 在线浏览与离线打开

- 根目录的 `index.html` 为**零外链、单文件离线 HTML**，可直接用浏览器双击打开，也可开启 GitHub Pages（Deploy from branch → `main` / `/ (root)`）直接发布。
- 讲台快捷键：`← / →` 切换章节，`Z` 在第 05 幕宏观/微观工作流间缩放，`Esc` 缩小回宏观，`/` 全文搜索，`F` 全屏，右上角 `A+ 投屏` 切换大字模式。

## 内容主线

1. **起步现场**：六项初始资源、四层对象分离（模型/会话/Harness/工作区）、安全边界与并发资源竞争。
2. **最小闭环实战**：`AffineLineWeightBound.lean`（Theorem 1.1）完整 38 行代码向逐句翻译、上游 `X.finitePoints` 语义审计、示意目录与 WeilII 实际目录对照。
3. **规模冲击**：Weil II 实测体量（46.59 亿已记录 Token、790 会话、388 模块、297,335 独立复验声明、9.02 GB 导出）与三个现场失控实验。
4. **静态工程解剖**：8 类物理对象、$L_0 \to L_\infty$ 多对多精化层次、7 种可切换工程关系滤镜（含论文依赖 vs Lean 实际证明依赖对照）与双库循环。
5. **宏观 ↔ 微观一体工作流**：阶段 A–G 全景可缩放进入阶段 E 执行微循环与阶段 C 查库决策树；案例 01（Theorem 2.4 vs Construction 2.5 依赖与交付责任）。
6. **系统落地**：外层调度 Harness 架构倾向与 11 项职责图谱（SHEAF / dsh-superagent-prototype / Claude Agent Teams / Orca / Multica / OpenAI Symphony / Gas City / Paperclip）、12 项基础设施与案例 02（49.76 倍总耗时 vs 1.80 倍执行耗时）。
7. **观测、干预与元认知**：0 接收却 CPU 空闲 51.3% 异常诊断、Theorem 1.1 八层验收阶梯、元认知六问与高阶只读调查委托范本。
8. **尾声（Claude Fable 5.2）**：以 1,000 Agent 自主复现费马大定理架构（重绘 Fig. 1）为例，区分被淘汰的脚手架、模型重建的工具、仍需人类提供的底座与持续管理的核心信息。

## 重新编译与校验

仅依赖 Python 3 标准库（校验 JS 语法可选 Node.js）：

```bash
python3 site_src/build.py
python3 site_src/verify.py
```
