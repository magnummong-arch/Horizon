"""Tests for scripts/send_feishu_app.py."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

import httpx
import pytest

from scripts.send_feishu_app import (
    FeishuAppClient,
    MAX_CARD_BYTES,
    build_collapsible_cards,
    find_summary_file,
    main,
    parse_summary_markdown,
)


SAMPLE_DIGEST_ZH = """# Horizon 每日速递 - 2026-12-29

> 从 120 条内容中筛选出 3 条重要资讯。

---

**科技新闻**
1. [DeepSeek 发布新模型](#item-tech-news-1) ⭐️ 9.0/10
2. [vLLM 推理吞吐翻倍](#item-tech-news-2) ⭐️ 8.2/10

**财经新闻**
1. [英伟达财报超预期](#item-finance-news-1) ⭐️ 8.0/10

---

## 科技新闻

<a id="item-tech-news-1"></a>
### [DeepSeek 发布新模型](https://example.com/deepseek) ⭐️ 9.0/10

这是摘要内容，说明核心亮点与影响。

rss · 量子位 · 12月29日 08:00 · [社区讨论](https://news.ycombinator.com/item?id=12345)

**「背景」** 此前 Flash 系列已在推理成本上具备优势。

<details><summary>参考链接</summary>
<ul>
<li><a href="https://example.com/ref1">官方文档</a></li>
</ul>
</details>

**标签**: `#LLM`, `#DeepSeek`

---

<a id="item-tech-news-2"></a>
### [vLLM 推理吞吐翻倍](https://example.com/vllm) ⭐️ 8.2/10

vLLM 新版本优化了注意力内核。

github · vllm-project/vllm · 12月29日 06:30

---

## 财经新闻

<a id="item-finance-news-1"></a>
### [英伟达财报超预期](https://example.com/nvda) ⭐️ 8.0/10

数据中心营收同比增长显著。

rss · CNBC Finance · 12月29日 05:00

---
"""


EMPTY_DIGEST_ZH = """# Horizon 每日速递 - 2026-12-29

> 已分析 42 条内容，但没有达到重要性阈值的条目。

今日暂无重要动态，可能原因：
- 今天关注的信息源较平静
"""


def test_parse_and_build_collapsible_card() -> None:
    digest = parse_summary_markdown(SAMPLE_DIGEST_ZH, date="2026-12-29", lang="zh")
    assert digest.date == "2026-12-29"
    assert digest.item_count == 3
    assert [g.name for g in digest.groups] == ["科技新闻", "财经新闻"]

    cards = build_collapsible_cards(digest, pages_base_url="https://magnummong-arch.github.io/Horizon")
    assert len(cards) == 1
    card = cards[0]
    assert card["schema"] == "2.0"
    assert card["config"]["wide_screen_mode"] is True
    assert card["header"]["template"] == "blue"
    assert card["header"]["title"]["content"] == "Horizon 2026-12-29 折叠日报"

    elements = card["body"]["elements"]
    lead = elements[0]["content"]
    assert "https://magnummong-arch.github.io/Horizon/2026/12/29/summary-zh.html" in lead
    assert "https://magnummong-arch.github.io/Horizon/" in lead

    panels = [e for e in elements if e["tag"] == "collapsible_panel"]
    assert len(panels) == 3
    assert panels[0]["expanded"] is False
    assert panels[0]["header"]["title"]["content"] == "1. DeepSeek 发布新模型 ⭐️ 9.0/10"
    panel_body = panels[0]["elements"][0]["content"]
    assert "https://example.com/deepseek" in panel_body
    assert "https://news.ycombinator.com/item?id=12345" in panel_body
    assert "<details>" not in panel_body
    assert "[官方文档](https://example.com/ref1)" in panel_body


def test_empty_digest_card() -> None:
    digest = parse_summary_markdown(EMPTY_DIGEST_ZH, date="2026-12-29", lang="zh")
    assert digest.item_count == 0

    cards = build_collapsible_cards(digest, pages_base_url="https://magnummong-arch.github.io/Horizon")
    assert len(cards) == 1
    elements = cards[0]["body"]["elements"]
    assert not any(e["tag"] == "collapsible_panel" for e in elements)
    assert "https://magnummong-arch.github.io/Horizon/2026/12/29/summary-zh.html" in elements[0]["content"]


def test_oversized_digest_splits_into_multiple_cards() -> None:
    items_md = []
    for idx in range(1, 16):
        filler = f"第 {idx} 条详细分析内容。" * 120
        items_md.append(
            f'<a id="item-tech-news-{idx}"></a>\n'
            f"### [测试条目 {idx}](https://example.com/{idx}) ⭐️ 8.0/10\n\n"
            f"{filler}\n\n"
            "---\n"
        )
    huge_md = (
        "# Horizon 每日速递 - 2026-12-29\n\n"
        "> 从 200 条内容中筛选出 15 条重要资讯。\n\n---\n\n"
        "## 科技新闻\n\n" + "\n".join(items_md)
    )
    digest = parse_summary_markdown(huge_md, date="2026-12-29", lang="zh")
    cards = build_collapsible_cards(digest, max_bytes=MAX_CARD_BYTES)
    assert len(cards) >= 2
    total_panels = 0
    for idx, card in enumerate(cards, start=1):
        assert card["header"]["title"]["content"].endswith(f"({idx}/{len(cards)})")
        assert len(json.dumps(card, ensure_ascii=False).encode("utf-8")) <= MAX_CARD_BYTES
        total_panels += sum(1 for e in card["body"]["elements"] if e["tag"] == "collapsible_panel")
    assert total_panels == 15


def test_feishu_app_client_send_cards_and_errors() -> None:
    calls: list[dict[str, Any]] = []

    def fake_post(url: str, **kwargs: Any) -> httpx.Response:
        calls.append({"url": url, **kwargs})
        if "tenant_access_token" in url:
            return httpx.Response(200, json={"code": 0, "tenant_access_token": "tok_test"})
        return httpx.Response(200, json={"code": 0, "data": {"message_id": "om_12345"}})

    client = FeishuAppClient(app_id="cli_test", app_secret="sec_test", chat_id="oc_test", post=fake_post)
    digest = parse_summary_markdown(SAMPLE_DIGEST_ZH, date="2026-12-29", lang="zh")
    cards = build_collapsible_cards(digest)
    ids = client.send_cards(cards)

    assert ids == ["om_12345"]
    assert len(calls) == 2
    msg_call = calls[1]
    assert msg_call["params"] == {"receive_id_type": "chat_id"}
    assert msg_call["headers"]["Authorization"] == "Bearer tok_test"
    payload = msg_call["json"]
    assert payload["receive_id"] == "oc_test"
    assert payload["msg_type"] == "interactive"
    assert json.loads(payload["content"])["schema"] == "2.0"

    def fail_post(url: str, **kwargs: Any) -> httpx.Response:
        if "tenant_access_token" in url:
            return httpx.Response(200, json={"code": 0, "tenant_access_token": "tok_test"})
        return httpx.Response(200, json={"code": 230002, "msg": "bot not in chat"})

    bad_client = FeishuAppClient(app_id="cli_test", app_secret="sec_test", chat_id="oc_test", post=fail_post)
    with pytest.raises(RuntimeError, match="230002"):
        bad_client.send_cards(cards)


def test_find_summary_and_dry_run_cli(tmp_path: Path, capsys: pytest.CaptureFixture[str]) -> None:
    summaries_dir = tmp_path / "summaries"
    summaries_dir.mkdir(parents=True)
    (summaries_dir / "horizon-2026-12-28-zh.md").write_text(EMPTY_DIGEST_ZH, encoding="utf-8")
    (summaries_dir / "horizon-2026-12-29-zh.md").write_text(SAMPLE_DIGEST_ZH, encoding="utf-8")

    found_path, found_date = find_summary_file(tmp_path, "zh")
    assert found_date == "2026-12-29"
    assert found_path.name == "horizon-2026-12-29-zh.md"

    rc = main(["--data-dir", str(tmp_path), "--lang", "zh", "--dry-run"])
    assert rc == 0
    output = json.loads(capsys.readouterr().out)
    assert output["mode"] == "dry-run"
    assert output["date"] == "2026-12-29"
    assert output["total_items"] == 3
    assert output["card_count"] == 1
