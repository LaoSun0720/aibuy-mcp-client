#!/usr/bin/env python3
"""AIBuy Open-Source Local Read-Only MCP Server (stdio).

Provides 6 zero-auth, read-only MCP tools powered by AIBuy's 6-hour denoised
public dataset (`data/latest.json`) and static procurement guide index (`llms.txt`).
For the full 75-tool interactive MCP server (live per-merchant offers, supply/demand
posts, DMs, bookmarks, and risk reports), connect via Streamable HTTP + OAuth 2.1 at:
https://mcp.aibuy.top/v1
"""
from __future__ import annotations

import json
import re
import sys
import time
import urllib.request
from typing import Any

LATEST_JSON_URL = "https://raw.githubusercontent.com/LaoSun0720/AI-Price-And-Blacklist-CN/main/data/latest.json"
LLMS_TXT_URL = "https://aibuy.top/llms.txt"
USER_AGENT = "aibuy-public-mcp/1.2.0 (+https://github.com/LaoSun0720/aibuy-mcp-client)"
CACHE_TTL_SECONDS = 300.0

_CACHE: dict[str, tuple[float, Any]] = {}


def _http_get_text(url: str, timeout: float = 12.0) -> str:
    now = time.monotonic()
    hit = _CACHE.get(url)
    if hit and (now - hit[0]) < CACHE_TTL_SECONDS:
        return hit[1]
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT, "Accept": "application/json, text/plain, */*"})
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        text = resp.read(8 * 1024 * 1024).decode("utf-8", errors="replace")
    _CACHE[url] = (now, text)
    return text


def _load_snapshot() -> dict[str, Any]:
    raw = _http_get_text(LATEST_JSON_URL)
    data = json.loads(raw)
    return data if isinstance(data, dict) else {}


def _match_tokens(blob: str, query: str) -> bool:
    q = (query or "").strip().casefold()
    if not q:
        return True
    hay = (blob or "").casefold()
    return all(tok in hay for tok in q.split())


def search_clean_prices_impl(query: str = "", category: str = "", limit: int = 15) -> dict[str, Any]:
    snap = _load_snapshot()
    specs = snap.get("priceSpecs") or snap.get("specs") or []
    cat_q = (category or "").strip().casefold()
    lim = max(1, min(int(limit or 15), 65))
    matched = []
    for sp in specs:
        cat = str(sp.get("category") or "")
        if cat_q and cat_q not in cat.casefold():
            continue
        blob = f"{sp.get('name', '')} {cat} {sp.get('cleanLowestMerchant', '')}"
        if not _match_tokens(blob, query):
            continue
        matched.append({
            "id": sp.get("id"),
            "category": cat,
            "name": sp.get("name"),
            "cleanMinPrice": sp.get("cleanMinPrice"),
            "cleanMinPriceText": sp.get("cleanMinPriceText"),
            "medianPriceText": sp.get("medianPriceText"),
            "rawMinPrice": sp.get("minPrice"),
            "availableCount": sp.get("availableCount"),
            "cleanLowestMerchant": sp.get("cleanLowestMerchant"),
            "syncedAt": sp.get("syncedAt") or snap.get("updatedAt"),
            "shareUrl": sp.get("shareUrl") or sp.get("url") or (f"https://aibuy.top/share/price/{sp.get('id')}" if sp.get("id") else "https://aibuy.top/?view=deals"),
        })
    return {
        "updatedAt": snap.get("updatedAt") or snap.get("generatedAt"),
        "totalMatched": len(matched),
        "note": "cleanMinPrice excludes short-trial/1-day-rental/deposit/unverified-stock outliers; verify live terms before checkout.",
        "items": matched[:lim],
    }


def get_daily_top_deals_impl(limit: int = 20) -> dict[str, Any]:
    snap = _load_snapshot()
    specs = list(snap.get("hotSpecs") or snap.get("priceSpecs") or snap.get("specs") or [])
    lim = max(1, min(int(limit or 20), 40))
    specs.sort(key=lambda s: (-int(s.get("availableCount") or 0), float(s.get("cleanMinPrice") or 1e9)))
    return {
        "updatedAt": snap.get("updatedAt") or snap.get("generatedAt"),
        "count": min(len(specs), lim),
        "dealsUrl": "https://aibuy.top/?view=deals",
        "items": [
            {
                "name": s.get("name"),
                "category": s.get("category"),
                "cleanMinPriceText": s.get("cleanMinPriceText"),
                "medianPriceText": s.get("medianPriceText"),
                "availableCount": s.get("availableCount"),
                "cleanLowestMerchant": s.get("cleanLowestMerchant"),
                "shareUrl": s.get("shareUrl"),
            }
            for s in specs[:lim]
        ],
    }


def list_relay_channels_impl(model: str = "", limit: int = 25) -> dict[str, Any]:
    snap = _load_snapshot()
    channels = snap.get("paofuPlatforms") or snap.get("paofu") or []
    mq = (model or "").strip().casefold()
    lim = max(1, min(int(limit or 25), 50))
    out = []
    for ch in channels:
        blob = json.dumps(ch, ensure_ascii=False)
        if mq and mq not in blob.casefold():
            continue
        out.append(ch)
    return {
        "updatedAt": snap.get("updatedAt") or snap.get("generatedAt"),
        "totalMatched": len(out),
        "boardUrl": "https://aibuy.top/?view=paofu",
        "items": out[:lim],
    }


def search_scam_blacklist_impl(query: str = "", limit: int = 15) -> dict[str, Any]:
    snap = _load_snapshot()
    reports = snap.get("riskReports") or snap.get("blacklist") or []
    lim = max(1, min(int(limit or 15), 50))
    out = [r for r in reports if _match_tokens(json.dumps(r, ensure_ascii=False), query)]
    return {
        "updatedAt": snap.get("updatedAt") or snap.get("generatedAt"),
        "totalMatched": len(out),
        "riskBoardUrl": "https://aibuy.top/?view=risk",
        "disclaimer": "Community-submitted historical risk records; no match does not guarantee merchant safety.",
        "items": out[:lim],
    }


def search_matching_posts_impl(query: str = "", post_type: str = "", limit: int = 15) -> dict[str, Any]:
    snap = _load_snapshot()
    posts = snap.get("recentPosts") or snap.get("matchingPosts") or []
    pt = (post_type or "").strip().casefold()
    lim = max(1, min(int(limit or 15), 50))
    out = []
    for p in posts:
        if pt and pt not in str(p.get("type") or p.get("postType") or "").casefold():
            continue
        if not _match_tokens(json.dumps(p, ensure_ascii=False), query):
            continue
        out.append(p)
    return {
        "updatedAt": snap.get("updatedAt") or snap.get("generatedAt"),
        "totalMatched": len(out),
        "matchingBoardUrl": "https://aibuy.top/?view=matching",
        "items": out[:lim],
    }


def list_buying_guides_impl(query: str = "") -> dict[str, Any]:
    txt = _http_get_text(LLMS_TXT_URL)
    guides = []
    for m in re.finditer(r"^\s*-\s+([^:\n]+):\s+(https://aibuy\.top/guides/[a-z0-9-]+\.html)\s*$", txt, re.M):
        title, url = m.group(1).strip(), m.group(2).strip()
        if _match_tokens(f"{title} {url}", query):
            guides.append({"title": title, "url": url})
    return {
        "hubUrl": "https://aibuy.top/guides/",
        "totalMatched": len(guides),
        "items": guides,
    }


def build_mcp_server():
    from mcp.server.fastmcp import FastMCP

    mcp = FastMCP(
        "aibuy",
        instructions=(
            "AIBuy public read-only MCP server for Chinese AI subscription price comparison, "
            "upstream API relay channel benchmarks, anti-scam blacklist checks, and procurement guides."
        ),
    )

    @mcp.tool()
    def aibuy_search_clean_prices(query: str = "", category: str = "", limit: int = 15) -> str:
        """Search denoised real-time AI subscription & account floor prices across 61 specs (ChatGPT Plus/Pro, Claude Pro/Max, Cursor, Gemini, Grok, Codex)."""
        return json.dumps(search_clean_prices_impl(query=query, category=category, limit=limit), ensure_ascii=False, indent=2)

    @mcp.tool()
    def aibuy_get_daily_top_deals(limit: int = 20) -> str:
        """List top active AI subscription specs ranked by merchant coverage and denoised floor price."""
        return json.dumps(get_daily_top_deals_impl(limit=limit), ensure_ascii=False, indent=2)

    @mcp.tool()
    def aibuy_list_relay_channels(model: str = "", limit: int = 25) -> str:
        """List upstream AI relay / Paofu channel rate cards (Claude / Gemini / GPT) and community stability feedback."""
        return json.dumps(list_relay_channels_impl(model=model, limit=limit), ensure_ascii=False, indent=2)

    @mcp.tool()
    def aibuy_search_scam_blacklist(query: str = "", limit: int = 15) -> str:
        """Search historical AI merchant & API relay scam reports by domain, brand name, WeChat, QQ, or Telegram handle."""
        return json.dumps(search_scam_blacklist_impl(query=query, limit=limit), ensure_ascii=False, indent=2)

    @mcp.tool()
    def aibuy_search_matching_posts(query: str = "", post_type: str = "", limit: int = 15) -> str:
        """Search recent public AI resource supply-and-demand listings (API tokens, enterprise channels, GPU compute)."""
        return json.dumps(search_matching_posts_impl(query=query, post_type=post_type, limit=limit), ensure_ascii=False, indent=2)

    @mcp.tool()
    def aibuy_list_buying_guides(query: str = "") -> str:
        """List and filter AIBuy's 27 static technical guides on AI subscription delivery verification, API billing multipliers, and model blind tests."""
        return json.dumps(list_buying_guides_impl(query=query), ensure_ascii=False, indent=2)

    return mcp


def main() -> None:
    if "--self-test" in sys.argv:
        p = search_clean_prices_impl("claude", limit=3)
        g = list_buying_guides_impl("api")
        print(json.dumps({"pricesMatched": p["totalMatched"], "samplePrice": p["items"][:1], "guidesMatched": g["totalMatched"]}, ensure_ascii=False, indent=2))
        return
    server = build_mcp_server()
    server.run()


if __name__ == "__main__":
    main()
