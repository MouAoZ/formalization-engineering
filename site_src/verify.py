"""Comprehensive automated verification for the compiled offline presentation."""
from __future__ import annotations
import re
from html.parser import HTMLParser
from pathlib import Path

SRC = Path(__file__).resolve().parent
ROOT = SRC.parent

VOID_TAGS = {
    "area", "base", "br", "col", "embed", "hr", "img", "input",
    "link", "meta", "param", "source", "track", "wbr", "path", "rect",
    "circle", "line", "polygon", "polyline", "ellipse", "stop", "use",
}


class IntegrityParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.stack: list[str] = []
        self.ids: list[str] = []
        self.attrs_by_key: dict[str, set[str]] = {}
        self.external_tags: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        adict = dict(attrs)
        if tag not in VOID_TAGS:
            self.stack.append(tag)
        if "id" in adict and adict["id"]:
            self.ids.append(adict["id"])
        for k, v in adict.items():
            if k.startswith("data-") and v is not None:
                self.attrs_by_key.setdefault(k, set()).add(v)
        if tag in ("img", "iframe", "link") or (tag == "script" and "src" in adict):
            self.external_tags.append(tag)

    def handle_startendtag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        adict = dict(attrs)
        if "id" in adict and adict["id"]:
            self.ids.append(adict["id"])
        for k, v in adict.items():
            if k.startswith("data-") and v is not None:
                self.attrs_by_key.setdefault(k, set()).add(v)

    def handle_endtag(self, tag: str) -> None:
        if tag in VOID_TAGS:
            return
        if not self.stack or self.stack[-1] != tag:
            raise AssertionError(f"Mismatched closing tag </{tag}>; stack tail={self.stack[-5:]}")
        self.stack.pop()


def main() -> None:
    root_html = (ROOT / "index.html").read_text(encoding="utf-8")

    parser = IntegrityParser()
    parser.feed(root_html)
    assert not parser.stack, f"Unclosed tags remaining: {parser.stack}"
    assert not parser.external_tags, f"Found external asset tags: {parser.external_tags}"

    id_set = set(parser.ids)
    assert len(id_set) == len(parser.ids), "Duplicate IDs detected!"

    # Check every interactive tab/panel pairing
    a = parser.attrs_by_key
    pairs = [
        ("data-coord", "data-coord-panel"),
        ("data-wb", "data-wb-panel"),
        ("data-dirtab", "data-dirtab-panel"),
        ("data-exp", "data-exp-panel"),
        ("data-stage", "data-stage-panel"),
        ("data-zoom-btn", "data-layer"),
        ("data-pin", "data-pin-panel"),
        ("data-s1", "data-s1-panel"),
    ]
    for trigger, panel in pairs:
        tvals = a.get(trigger, set())
        pvals = a.get(panel, set())
        assert tvals and tvals == pvals, f"Mismatch between {trigger}={tvals} and {panel}={pvals}"

    # Check relation lenses match SVG edge data-rels
    rels = a.get("data-rel", set())
    edge_rels = {r for group in a.get("data-rels", set()) for r in group.split()}
    assert rels == edge_rels, f"Relation lenses {rels} != SVG edge rels {edge_rels}"

    # Check every #id referenced in app.js exists in HTML
    js = (SRC / "app.js").read_text(encoding="utf-8")
    js_ids = set(re.findall(r"""['"]#([a-zA-Z0-9_-]+)['"]""", js))
    missing_js_ids = sorted(js_ids - id_set)
    assert not missing_js_ids, f"app.js references missing HTML IDs: {missing_js_ids}"

    # Check Act 6 tool buttons match grid data-tools and JS TOOL_PROFILES
    tool_btns = a.get("data-tool", set()) - {"all"}
    grid_tools = {t for g in a.get("data-tools", set()) for t in g.split(",")}
    assert tool_btns == grid_tools, f"Tool buttons {tool_btns} != grid tools {grid_tools}"
    for t in tool_btns:
        assert f"{t}:" in js, f"Missing TOOL_PROFILES entry for {t}"
    assert "Agent HQ" not in root_html and "DeepSeek Harness" not in root_html, "Stale harness name found!"

    # Check key required content presence
    for needle in [
        "46.59 亿",
        "790",
        "297,335",
        "388",
        "bimsa",
        "k 是一个宇宙多态类型",
        "ℓ 是类型为 ℕ 的显式参数",
        "49.76 倍",
        "1.80 倍",
        "264,567",
        "264,638",
        "Fable 5.2",
        "PostgreSQL",
        "subtasks",
        "landed",
        "https://claude.dev/blog/safely-scaling-multi-agent-teams-with-fable-5-2/",
    ]:
        assert needle in root_html, f"Required content missing: {needle}"

    print(
        f"ALL CHECKS PASSED: balanced HTML DOM, 0 external assets, "
        f"{len(id_set)} unique IDs, {len(pairs)} interactive pairings verified, "
        f"{len(rels)} SVG relation lenses verified, all key Weil II & Fable 5.2 data verified."
    )


if __name__ == "__main__":
    main()
