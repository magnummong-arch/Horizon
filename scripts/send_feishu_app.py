#!/usr/bin/env python3
"""Send a Horizon daily summary Markdown file as Feishu Card JSON 2.0 collapsible card(s).

Uses a Feishu Open Platform custom app bot (FEISHU_APP_ID / FEISHU_APP_SECRET / FEISHU_CHAT_ID)
without modifying upstream Horizon source files.
"""

from __future__ import annotations

import argparse
import html
import json
import os
import re
import sys
from collections.abc import Callable
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

import httpx

REPO_ROOT = Path(__file__).resolve().parents[1]
if str(REPO_ROOT) not in sys.path:
    sys.path.insert(0, str(REPO_ROOT))

from src.ai.localization import get_labels
from src.ai.markdown_utils import MARKDOWN_BACKSLASH_RE, clean_app_summary_markdown

FEISHU_HOST = "https://open.feishu.cn"
DEFAULT_PAGES_BASE_URL = "https://magnummong-arch.github.io/Horizon"
MAX_CARD_BYTES = 26_000
MAX_CARD_ELEMENTS = 45
MAX_PANEL_TITLE_CHARS = 120

_ENV_REF_RE = re.compile(r"\$\{([A-Za-z_][A-Za-z0-9_]*)\}")
_SUMMARY_FILE_RE = re.compile(r"^horizon-(\d{4}-\d{2}-\d{2})-(.+)\.md$")
_TITLE_DATE_RE = re.compile(r"^#\s+.+?-\s*(\d{4}-\d{2}-\d{2})\s*$")
_ITEM_HEADING_RE = re.compile(
    r"^###\s+(?:\[(.*?)\]\((https?://[^\s)]+)\)|(.+?))(?:\s+(?:⭐️|⭐)\s*([\d.?]+)\s*/\s*10)?\s*$"
)
_ANCHOR_RE = re.compile(r'^\s*<a\s+id="[^"]+"\s*>\s*</a>\s*$', re.IGNORECASE)
_SCORE_RE = re.compile(r"^\d+(?:\.\d+)?$")


@dataclass(frozen=True)
class DigestItem:
    index: int
    title: str
    url: str | None
    score: str
    body_markdown: str


@dataclass(frozen=True)
class DigestGroup:
    name: str
    items: list[DigestItem] = field(default_factory=list)


@dataclass(frozen=True)
class ParsedDigest:
    date: str
    lang: str
    header: str
    overview_lines: list[str]
    groups: list[DigestGroup]
    empty_body: str = ""

    @property
    def item_count(self) -> int:
        return sum(len(group.items) for group in self.groups)


def _strip_optional_quotes(value: str) -> str:
    if len(value) >= 2 and value[0] == value[-1] and value[0] in {"'", '"'}:
        return value[1:-1]
    return value


def _expand_env_references(value: str) -> str:
    return _ENV_REF_RE.sub(lambda m: os.getenv(m.group(1), m.group(0)), value)


def load_env_file(path: Path, *, override: bool = False) -> None:
    """Load key=value pairs from a .env file without clobbering existing env vars by default."""
    if not path.exists():
        return
    for raw_line in path.read_text(encoding="utf-8").splitlines():
        line = raw_line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, value = line.split("=", 1)
        key = key.strip()
        if key.startswith("export "):
            key = key.removeprefix("export ").strip()
        if not key or (key in os.environ and not override):
            continue
        os.environ[key] = _expand_env_references(_strip_optional_quotes(value.strip()))


def _unescape_plain_text(value: str) -> str:
    text = html.unescape(MARKDOWN_BACKSLASH_RE.sub(r"\1", value))
    return re.sub(r"\s+", " ", text).strip()


def _truncate_text(value: str, max_chars: int) -> str:
    if len(value) <= max_chars:
        return value
    return value[: max_chars - 1].rstrip() + "…"


def find_summary_file(data_dir: Path, lang: str, date: str | None = None) -> tuple[Path, str]:
    """Locate the target daily summary Markdown file and return (path, date)."""
    summaries_dir = data_dir / "summaries"
    if date:
        path = summaries_dir / f"horizon-{date}-{lang}.md"
        if not path.exists():
            raise FileNotFoundError(f"Summary file not found: {path}")
        return path, date

    if not summaries_dir.exists():
        raise FileNotFoundError(f"Summaries directory not found: {summaries_dir}")

    candidates: list[tuple[str, Path]] = []
    for entry in summaries_dir.glob(f"horizon-*-{lang}.md"):
        match = _SUMMARY_FILE_RE.match(entry.name)
        if match and match.group(2) == lang:
            candidates.append((match.group(1), entry))

    if not candidates:
        raise FileNotFoundError(f"No summary files matching horizon-*-{lang}.md in {summaries_dir}")

    candidates.sort(key=lambda item: item[0], reverse=True)
    return candidates[0][1], candidates[0][0]


def parse_summary_markdown(markdown: str, *, date: str | None = None, lang: str = "zh") -> ParsedDigest:
    """Parse Horizon DailySummarizer Markdown output into structured groups and items."""
    lines = markdown.replace("\r\n", "\n").split("\n")
    labels = get_labels(lang)

    parsed_date = date or ""
    header = f"{labels['header']} - {parsed_date}" if parsed_date else labels["header"]
    overview_lines: list[str] = []
    groups: list[DigestGroup] = []
    empty_lines: list[str] = []

    current_group_name: str | None = None
    current_group_items: list[DigestItem] = []
    current_item_meta: tuple[str, str | None, str] | None = None
    current_item_body: list[str] = []
    in_body = False

    def flush_item() -> None:
        nonlocal current_item_meta, current_item_body
        if current_item_meta is None:
            return
        raw_title, url, score = current_item_meta
        while current_item_body and (
            not current_item_body[-1].strip() or current_item_body[-1].strip() == "---"
        ):
            current_item_body.pop()
        while current_item_body and not current_item_body[0].strip():
            current_item_body.pop(0)
        body = "\n".join(current_item_body).strip()
        current_group_items.append(
            DigestItem(
                index=len(current_group_items) + 1,
                title=_unescape_plain_text(raw_title),
                url=html.unescape(url).strip() if url else None,
                score=score,
                body_markdown=body,
            )
        )
        current_item_meta = None
        current_item_body = []

    def flush_group() -> None:
        nonlocal current_group_name, current_group_items
        flush_item()
        if current_group_name is not None:
            groups.append(DigestGroup(name=_unescape_plain_text(current_group_name), items=current_group_items))
        current_group_name = None
        current_group_items = []

    for line in lines:
        stripped = line.strip()
        if not in_body and stripped.startswith("# ") and not stripped.startswith("## "):
            header = stripped.removeprefix("# ").strip()
            match = _TITLE_DATE_RE.match(stripped)
            if match and not parsed_date:
                parsed_date = match.group(1)
            continue

        if stripped.startswith("## ") and not stripped.startswith("### "):
            in_body = True
            flush_group()
            current_group_name = stripped.removeprefix("## ").strip()
            continue

        if not in_body:
            if stripped.startswith(">"):
                overview_lines.append(stripped.removeprefix(">").strip())
            elif stripped and stripped != "---" and not _ANCHOR_RE.match(stripped):
                # Only treat non-TOC prose as empty-state body; TOC starts after "---"
                empty_lines.append(line)
            if stripped == "---" and overview_lines:
                # Clear anything gathered before the divider; what follows before ## is TOC
                empty_lines.clear()
            continue

        if _ANCHOR_RE.match(stripped):
            flush_item()
            continue

        item_match = _ITEM_HEADING_RE.match(stripped)
        if item_match:
            flush_item()
            link_title, link_url, plain_title, score = item_match.groups()
            title = link_title if link_title is not None else (plain_title or "")
            current_item_meta = (title, link_url, score or "?")
            current_item_body = []
            continue

        if current_item_meta is not None:
            current_item_body.append(line)

    flush_group()

    return ParsedDigest(
        date=parsed_date,
        lang=lang,
        header=header,
        overview_lines=[line for line in overview_lines if line],
        groups=[group for group in groups if group.items],
        empty_body="\n".join(empty_lines).strip() if not groups else "",
    )


def _text(value: str) -> dict[str, str]:
    return {"tag": "plain_text", "content": value}


def _markdown(content: str) -> dict[str, str]:
    return {"tag": "markdown", "content": content}


def _pages_post_url(pages_base_url: str, date: str, lang: str) -> str:
    base = pages_base_url.rstrip("/")
    parts = date.split("-")
    if len(parts) == 3:
        yyyy, mm, dd = parts
        return f"{base}/{yyyy}/{mm}/{dd}/summary-{lang}.html"
    return f"{base}/"


def _build_panel_title(item: DigestItem) -> str:
    score_suffix = ""
    if item.score and item.score != "?" and _SCORE_RE.match(item.score):
        score_suffix = f" ⭐️ {item.score}/10"
    prefix = f"{item.index}. "
    available = max(20, MAX_PANEL_TITLE_CHARS - len(prefix) - len(score_suffix))
    return f"{prefix}{_truncate_text(item.title, available)}{score_suffix}"


def _build_panel_body(item: DigestItem, *, lang: str, max_body_chars: int | None = None) -> str:
    cleaned = clean_app_summary_markdown(item.body_markdown).strip()
    if max_body_chars is not None and len(cleaned) > max_body_chars:
        cleaned = cleaned[:max_body_chars].rstrip() + "\n\n…"

    link_label = "阅读原文" if lang == "zh" else "Original article"
    parts: list[str] = []
    if item.url:
        parts.append(f"**[{link_label}]({item.url})**")
    if cleaned:
        parts.append(cleaned)
    return "\n\n".join(parts) if parts else item.title


def _collapsible_panel(item: DigestItem, *, lang: str, max_body_chars: int | None = None) -> dict[str, Any]:
    return {
        "tag": "collapsible_panel",
        "expanded": False,
        "header": {
            "title": _text(_build_panel_title(item)),
            "icon": {
                "tag": "standard_icon",
                "token": "down-small-ccm_outlined",
                "size": "16px 16px",
            },
            "icon_position": "right",
            "icon_expanded_angle": -180,
        },
        "border": {"color": "grey", "corner_radius": "5px"},
        "elements": [_markdown(_build_panel_body(item, lang=lang, max_body_chars=max_body_chars))],
    }


def _card_envelope(title: str, elements: list[dict[str, Any]]) -> dict[str, Any]:
    return {
        "schema": "2.0",
        "config": {"wide_screen_mode": True, "update_multi": True},
        "header": {"title": _text(title), "template": "blue"},
        "body": {"elements": elements},
    }


def _card_byte_size(card: dict[str, Any]) -> int:
    return len(json.dumps(card, ensure_ascii=False).encode("utf-8"))


def _fit_single_panel(item: DigestItem, *, lang: str, title: str, lead: dict[str, Any], max_bytes: int) -> dict[str, Any]:
    """Shrink an unusually large single item body until its card fits within max_bytes."""
    for limit in (4000, 2500, 1500, 800, 400, 150):
        panel = _collapsible_panel(item, lang=lang, max_body_chars=limit)
        if _card_byte_size(_card_envelope(title, [lead, panel])) <= max_bytes:
            return panel
    return _collapsible_panel(item, lang=lang, max_body_chars=80)


def build_collapsible_cards(
    digest: ParsedDigest,
    *,
    pages_base_url: str = DEFAULT_PAGES_BASE_URL,
    max_bytes: int = MAX_CARD_BYTES,
    max_elements: int = MAX_CARD_ELEMENTS,
) -> list[dict[str, Any]]:
    """Render a ParsedDigest into one or more Feishu Card JSON 2.0 collapsible cards."""
    labels = get_labels(digest.lang)
    base_title = labels["title_collapsible"].format(date=digest.date or "Daily")
    archive_url = pages_base_url.rstrip("/") + "/"
    post_url = _pages_post_url(pages_base_url, digest.date, digest.lang)

    if digest.lang == "zh":
        links_line = f"[📖 在线网页版（中英双语）]({post_url}) · [🗂️ 历史归档]({archive_url})"
        continuation_text = "续页：点击下方新闻面板即可在飞书内展开阅读全文。"
        empty_fallback = labels["collapsible_empty"].format(total=0)
    else:
        links_line = f"[📖 Full web edition]({post_url}) · [🗂️ Archive]({archive_url})"
        continuation_text = "Continued: expand the panels below to read the remaining items."
        empty_fallback = labels["collapsible_empty"].format(total=0)

    overview_parts = [f"# {digest.header}"]
    if digest.overview_lines:
        overview_parts.append("\n".join(f"> {line}" for line in digest.overview_lines))
    elif digest.item_count == 0:
        overview_parts.append(f"> {empty_fallback}")
    if digest.item_count > 0:
        overview_parts.append(labels["collapsible_details"])
    overview_parts.append(links_line)
    lead_element = _markdown("\n\n".join(overview_parts))

    if digest.item_count == 0:
        elements: list[dict[str, Any]] = [lead_element]
        if digest.empty_body:
            elements.append(_markdown(clean_app_summary_markdown(digest.empty_body)))
        return [_card_envelope(base_title, elements)]

    continuation_lead = _markdown(f"{continuation_text}\n\n{links_line}")

    # Reserve a little headroom in title length for " (99/99)" suffixes.
    sizing_title = f"{base_title} (99/99)"
    chunks: list[list[dict[str, Any]]] = [[lead_element]]
    current_group_emitted: str | None = None

    for group in digest.groups:
        group_heading = _markdown(f"## {group.name}")
        for item in group.items:
            panel = _collapsible_panel(item, lang=digest.lang)
            additions: list[dict[str, Any]] = []
            if current_group_emitted != group.name:
                additions.append(group_heading)
            additions.append(panel)

            candidate_elements = chunks[-1] + additions
            candidate_card = _card_envelope(sizing_title, candidate_elements)
            exceeds_limit = (
                len(candidate_elements) > max_elements or _card_byte_size(candidate_card) > max_bytes
            )

            if exceeds_limit and len(chunks[-1]) > 1:
                chunks.append([continuation_lead, group_heading, panel])
                current_group_emitted = group.name
                # Ensure the newly started card itself isn't oversized because of one huge item.
                if _card_byte_size(_card_envelope(sizing_title, chunks[-1])) > max_bytes:
                    fitted = _fit_single_panel(
                        item, lang=digest.lang, title=sizing_title, lead=continuation_lead, max_bytes=max_bytes
                    )
                    chunks[-1] = [continuation_lead, group_heading, fitted]
            elif exceeds_limit:
                active_lead = chunks[-1][0]
                fitted = _fit_single_panel(
                    item, lang=digest.lang, title=sizing_title, lead=active_lead, max_bytes=max_bytes
                )
                chunks[-1].extend([group_heading, fitted] if current_group_emitted != group.name else [fitted])
                current_group_emitted = group.name
            else:
                chunks[-1].extend(additions)
                current_group_emitted = group.name

    total_cards = len(chunks)
    if total_cards == 1:
        return [_card_envelope(base_title, chunks[0])]
    return [
        _card_envelope(f"{base_title} ({idx}/{total_cards})", elements)
        for idx, elements in enumerate(chunks, start=1)
    ]


def _mask_chat_id(chat_id: str) -> str:
    if len(chat_id) <= 8:
        return "***"
    return f"{chat_id[:6]}...{chat_id[-4:]}"


def _response_json(response: httpx.Response, action: str) -> dict[str, Any]:
    if response.is_error:
        raise RuntimeError(f"Failed to {action}: HTTP {response.status_code}")
    data = response.json()
    if data.get("code") != 0:
        raise RuntimeError(f"Failed to {action}: code={data.get('code')} msg={data.get('msg')}")
    return data


class FeishuAppClient:
    """Minimal Feishu Open Platform custom app bot client for Card JSON 2.0 delivery."""

    def __init__(
        self,
        app_id: str,
        app_secret: str,
        chat_id: str,
        post: Callable[..., httpx.Response] = httpx.post,
    ) -> None:
        self.app_id = app_id
        self.app_secret = app_secret
        self.chat_id = chat_id
        self._post = post

    @classmethod
    def from_env(cls) -> "FeishuAppClient":
        app_id = (os.getenv("FEISHU_APP_ID") or os.getenv("MAGNUM_FEISHU_APP_ID") or "").strip()
        app_secret = (os.getenv("FEISHU_APP_SECRET") or os.getenv("MAGNUM_FEISHU_APP_SECRET") or "").strip()
        chat_id = (os.getenv("FEISHU_CHAT_ID") or "").strip()
        missing = [
            name
            for name, val in (
                ("FEISHU_APP_ID", app_id),
                ("FEISHU_APP_SECRET", app_secret),
                ("FEISHU_CHAT_ID", chat_id),
            )
            if not val
        ]
        if missing:
            raise RuntimeError(f"Missing required Feishu environment variable(s): {', '.join(missing)}")
        return cls(app_id=app_id, app_secret=app_secret, chat_id=chat_id)

    def get_tenant_access_token(self) -> str:
        response = self._post(
            f"{FEISHU_HOST}/open-apis/auth/v3/tenant_access_token/internal",
            json={"app_id": self.app_id, "app_secret": self.app_secret},
            headers={"Content-Type": "application/json; charset=utf-8"},
            timeout=20,
        )
        data = _response_json(response, "get Feishu tenant_access_token")
        token = data.get("tenant_access_token")
        if not token:
            raise RuntimeError("Feishu tenant_access_token response did not include a token.")
        return str(token)

    def send_cards(self, cards: list[dict[str, Any]]) -> list[str]:
        token = self.get_tenant_access_token()
        message_ids: list[str] = []
        for card in cards:
            response = self._post(
                f"{FEISHU_HOST}/open-apis/im/v1/messages",
                params={"receive_id_type": "chat_id"},
                headers={
                    "Authorization": f"Bearer {token}",
                    "Content-Type": "application/json; charset=utf-8",
                },
                json={
                    "receive_id": self.chat_id,
                    "msg_type": "interactive",
                    "content": json.dumps(card, ensure_ascii=False),
                },
                timeout=30,
            )
            data = _response_json(response, "send Feishu interactive card")
            message_id = data.get("data", {}).get("message_id")
            if message_id:
                message_ids.append(str(message_id))
        return message_ids


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Send Horizon daily summary as Feishu collapsible card(s).")
    parser.add_argument("--date", default=None, help="Summary date YYYY-MM-DD (defaults to latest available).")
    parser.add_argument("--lang", default="zh", help="Summary language code (default: zh).")
    parser.add_argument("--data-dir", default="data", help="Horizon data directory (default: data).")
    parser.add_argument(
        "--pages-base-url",
        default=DEFAULT_PAGES_BASE_URL,
        help="GitHub Pages base URL used for online reading links.",
    )
    parser.add_argument("--dry-run", action="store_true", help="Render cards and print metadata without sending.")
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    load_env_file(REPO_ROOT / ".env", override=False)
    args = parse_args(argv)

    data_dir = Path(args.data_dir)
    if not data_dir.is_absolute():
        data_dir = REPO_ROOT / data_dir

    summary_path, date = find_summary_file(data_dir, args.lang, args.date)
    markdown = summary_path.read_text(encoding="utf-8")
    digest = parse_summary_markdown(markdown, date=date, lang=args.lang)
    cards = build_collapsible_cards(digest, pages_base_url=args.pages_base_url)

    chat_id_env = (os.getenv("FEISHU_CHAT_ID") or "").strip()
    if args.dry_run:
        preview = {
            "mode": "dry-run",
            "date": digest.date,
            "lang": digest.lang,
            "summary_path": str(summary_path),
            "chat_id_masked": _mask_chat_id(chat_id_env) if chat_id_env else "(unset)",
            "pages_url": _pages_post_url(args.pages_base_url, digest.date, digest.lang),
            "total_items": digest.item_count,
            "groups": [{"name": g.name, "items": len(g.items)} for g in digest.groups],
            "card_count": len(cards),
            "cards": [
                {
                    "title": card["header"]["title"]["content"],
                    "byte_size": _card_byte_size(card),
                    "element_count": len(card["body"]["elements"]),
                    "panel_count": sum(1 for e in card["body"]["elements"] if e.get("tag") == "collapsible_panel"),
                }
                for card in cards
            ],
        }
        print(json.dumps(preview, ensure_ascii=False, indent=2))
        return 0

    client = FeishuAppClient.from_env()
    message_ids = client.send_cards(cards)
    print(
        json.dumps(
            {
                "mode": "sent",
                "date": digest.date,
                "lang": digest.lang,
                "chat_id_masked": _mask_chat_id(client.chat_id),
                "total_items": digest.item_count,
                "card_count": len(cards),
                "message_ids": message_ids,
            },
            ensure_ascii=False,
            indent=2,
        )
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
