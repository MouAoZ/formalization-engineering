"""Compile the self-contained offline presentation site into index.html."""
from __future__ import annotations
import re
from pathlib import Path

from sections_a import render_act1, render_act2, render_act3, render_act4, render_hero
from sections_b import render_act5, render_act6, render_act7, render_act8, render_appendix

SRC = Path(__file__).resolve().parent
ROOT = SRC.parent

TEMPLATE = """<!doctype html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta http-equiv="Content-Security-Policy" content="default-src 'none'; script-src 'unsafe-inline'; style-src 'unsafe-inline'; base-uri 'none'; form-action 'none'; connect-src 'none'">
<meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="color-scheme" content="light">
<title>从一篇论文到一个形式化工程 · Weil II 多 Agent 工程复盘</title>
<style>
%%CSS%%
</style>
</head>
<body>
<header id="topbar">
  <div class="wrap tb-inner">
    <a class="brand" href="#top">
      <span class="brand-mark">L4</span>
      <b>Weil II</b>
      <span>大规模自动形式化工程</span>
    </a>
    <nav class="act-pills" id="act-pills" aria-label="章节快速导航">
      <a href="#act-1">01 起步</a>
      <a href="#act-2">02 首证</a>
      <a href="#act-3">03 规模墙</a>
      <a href="#act-4">04 静态图</a>
      <a href="#act-5">05 工作流</a>
      <a href="#act-6">06 系统</a>
      <a href="#act-7">07 掌控</a>
      <a href="#act-8">08 Fable</a>
    </nav>
    <div class="tb-tools">
      <button id="btn-search" title="全文搜索 /">搜索<kbd>/</kbd></button>
      <button id="btn-stage" aria-pressed="false" title="切换投屏大字模式">A+ 投屏</button>
      <button id="btn-full" title="全屏 F">全屏</button>
    </div>
  </div>
  <div id="scroll-progress"></div>
</header>

%%HERO%%

<main class="wrap">
%%BODY%%
</main>

<dialog id="dlg-search" aria-label="搜索全文">
  <div class="dlg-head"><b>搜索全文与核心对象</b><button class="dlg-x" aria-label="关闭">×</button></div>
  <input type="search" id="search-input" autocomplete="off" placeholder="输入关键词：hpow / 46.59 / 2.4 / 49.76 / Worktree / Fable / PostgreSQL">
  <div id="search-results"></div>
</dialog>

<div id="toast" role="status" aria-live="polite"></div>

<script>
%%JS%%
</script>
</body>
</html>
"""


def build() -> str:
    css = (SRC / "style.css").read_text(encoding="utf-8")
    js = (SRC / "app.js").read_text(encoding="utf-8")
    hero = render_hero()
    body = "\n".join(
        [
            render_act1(),
            render_act2(),
            render_act3(),
            render_act4(),
            render_act5(),
            render_act6(),
            render_act7(),
            render_act8(),
            render_appendix(),
        ]
    )
    html = (
        TEMPLATE.replace("%%CSS%%", css)
        .replace("%%JS%%", js)
        .replace("%%HERO%%", hero)
        .replace("%%BODY%%", body)
    )
    assert "%%" not in html, "Unreplaced template placeholder!"

    # Static sanity checks
    ids = re.findall(r'\bid="([^"]+)"', html)
    dupes = sorted({x for x in ids if ids.count(x) > 1})
    assert not dupes, f"Duplicate element IDs found: {dupes}"

    hrefs = re.findall(r'href="#([^"]+)"', html)
    id_set = set(ids)
    missing = sorted({x for x in hrefs if x not in id_set})
    assert not missing, f"Broken hash links: {missing}"

    ext_links = re.findall(r'<a[^>]+href="https://[^"]+"[^>]*>', html)
    for tag in ext_links:
        assert "noopener" in tag and "noreferrer" in tag, f"External link missing rel: {tag}"

    return html


def main() -> None:
    html = build()
    root_out = ROOT / "index.html"
    root_out.write_text(html, encoding="utf-8")
    print(f"Built self-contained offline index.html ({len(html.encode('utf-8')):,} bytes) -> {root_out}")


if __name__ == "__main__":
    main()
