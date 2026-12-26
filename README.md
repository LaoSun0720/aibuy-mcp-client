# AIBuy MCP Server & Client Kit

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![MCP Transport](https://img.shields.io/badge/MCP-Streamable_HTTP_%7C_stdio-0284c7)](https://mcp.aibuy.top/download)
[![OAuth 2.1](https://img.shields.io/badge/Auth-OAuth_2.1_%2B_PKCE_%7C_Zero--Auth_stdio-16a34a)](https://mcp.aibuy.top/v1)
[![Indexed on TensorBlock MCP Index](https://mcp-index.tensorblock.co/v1/servers/github-laosun0720-aibuy-mcp-client-39e22fb9/badge.svg)](https://www.tensorblock.co/mcp/servers/github-laosun0720-aibuy-mcp-client-39e22fb9)


**AIBuy MCP** connects Claude Code, Codex CLI, Cursor, Windsurf, and other Model Context Protocol (MCP) clients to [AIBuy (aibuy.top)](https://aibuy.top) — a real-time Chinese AI subscription price comparison engine (61 active specs across ChatGPT Plus/Pro, Claude Pro/Max, Cursor, Gemini, Grok, Codex), upstream API relay & channel rate tracker, 480+ AI tools directory, and community anti-scam blacklist.

Two connection modes are provided in this repository:

1. **Hosted Remote MCP Server (`https://mcp.aibuy.top/v1`)** — Streamable HTTP transport with **OAuth 2.1 + Dynamic Client Registration (RFC 7591) + PKCE (`S256`)**, providing **75 tools** (40 read-only tools + 35 fine-grained OAuth-scoped write tools).
2. **Open-Source Local `stdio` MCP Server ([`aibuy_public_mcp_server.py`](aibuy_public_mcp_server.py))** — MIT-licensed Python `FastMCP` server providing **6 read-only tools** over AIBuy's 6-hour denoised public snapshot and 27 technical procurement guides. **No API key or login required.**

---

## Quick Start (快速接入)

### Mode A: Hosted Remote MCP (`https://mcp.aibuy.top/v1` · 75 Tools · OAuth 2.1)

#### Claude Code
```bash
claude mcp add --transport http aibuy https://mcp.aibuy.top/v1
```

#### OpenAI Codex CLI
```bash
codex mcp add aibuy --url https://mcp.aibuy.top/v1
codex mcp login aibuy --oauth-client-registration dcr
```

#### Cursor / Windsurf / Generic JSON Config
Add to `~/.cursor/mcp.json` (see [`aibuy-mcp-cursor.json`](aibuy-mcp-cursor.json) or [`aibuy-mcp-windsurf.json`](aibuy-mcp-windsurf.json)):
```json
{
  "mcpServers": {
    "aibuy": {
      "url": "https://mcp.aibuy.top/v1"
    }
  }
}
```
When your client initiates connection, a browser consent window opens on AIBuy where you choose exact read/write scopes. No plain-text password, cookie, or long-lived API key is ever pasted into a config file.

---

### Mode B: Local Zero-Auth `stdio` MCP ([`aibuy_public_mcp_server.py`](aibuy_public_mcp_server.py) · 6 Read-Only Tools · No Login)

Requires Python 3.10+ and the official [`mcp`](https://pypi.org/project/mcp/) SDK:

```bash
# Quick verify without MCP host:
python3 aibuy_public_mcp_server.py --self-test

# Run with uv (zero manual install):
uv run --with mcp python3 aibuy_public_mcp_server.py

# Or install locally:
python3 -m pip install -e .
aibuy-mcp
```

Add to Claude Code (`stdio` mode, no login required):
```bash
claude mcp add aibuy-public -- uv run --with mcp python3 /path/to/aibuy_public_mcp_server.py
```

---

## Available Tools (工具能力一览)

### 1. Local Zero-Auth `stdio` Tools (6 Read-Only Tools in `aibuy_public_mcp_server.py`)

| Tool Name | Description |
| :--- | :--- |
| `aibuy_search_clean_prices` | Search denoised floor prices (`cleanMinPrice`), median prices, stock counts, and lowest merchants across 61 AI subscription & account specs (ChatGPT Plus/Pro, Claude Pro/Max, Cursor, Gemini, SuperGrok, Codex). |
| `aibuy_get_daily_top_deals` | Get top active AI subscription specs ranked by merchant coverage and denoised floor price. |
| `aibuy_list_relay_channels` | Query upstream AI API relay / channel (`跑付`) rate cards, USD settlement tiers, and community stability votes. |
| `aibuy_search_scam_blacklist` | Search verified historical AI merchant & API relay scam reports by domain, merchant name, WeChat, QQ, or Telegram handle. |
| `aibuy_search_matching_posts` | Search recent AI API token, enterprise channel, and GPU compute supply-and-demand listings. |
| `aibuy_list_buying_guides` | Search 27 static technical buying guides ([`aibuy.top/guides/`](https://aibuy.top/guides/)) covering delivery verification, API billing multipliers, prompt-cache math, and model blind tests. |

### 2. Hosted Remote Streamable HTTP Tools (`https://mcp.aibuy.top/v1`, 75 Tools Total)

- **AI Subscription Price Comparison (`prices:read`)**: `aibuy_search_price_products`, `aibuy_list_price_offers` (live per-merchant inventory, delivery terms, refresh timestamps).
- **480+ AI Tools & Model Verification Directory (`resources:read`, `submissions:write`)**: `aibuy_list_categories`, `aibuy_search_resources`, `aibuy_list_favorites`, `aibuy_submit_resource`.
- **Supply & Demand Matching Board (`posts:read`, `posts:write`, `comments:*`)**: `aibuy_list_posts`, `aibuy_get_post`, `aibuy_create_post`, `aibuy_list_comments`, `aibuy_create_comment`, `aibuy_list_post_bookmarks`.
- **Anti-Scam Risk Verification (`risk:read`, `risk:write`)**: `aibuy_list_risk_reports`, `aibuy_get_risk_report`, `aibuy_submit_risk_report`, `aibuy_list_my_risk_disputes`.
- **Messaging, Profile & Connection Security (`dm:*`, `account:*`, `security:read`)**: `aibuy_list_dm_conversations`, `aibuy_get_account_security`, `aibuy_list_connections`, `aibuy_list_authorization_events`, `aibuy_revoke_connection`.

---

## Repository Contents (文件清单)

- [`aibuy_public_mcp_server.py`](aibuy_public_mcp_server.py) — Open-source zero-auth Python `FastMCP` server (`stdio`).
- [`pyproject.toml`](pyproject.toml) — Python package manifest (`pip install -e .` / `uv run`).
- [`aibuy_mcp_local_audit.py`](aibuy_mcp_local_audit.py) — Optional local Fernet-encrypted MCP operation audit log helper (`~/.config/aibuy-mcp/`).
- [`aibuy-mcp-claude-code.json`](aibuy-mcp-claude-code.json) / [`aibuy-mcp-cursor.json`](aibuy-mcp-cursor.json) / [`aibuy-mcp-windsurf.json`](aibuy-mcp-windsurf.json) / [`aibuy-mcp-codex.toml`](aibuy-mcp-codex.toml) — Ready-to-use client configuration templates.
- [`MCP_CLIENT_GUIDE.md`](MCP_CLIENT_GUIDE.md) — Detailed Chinese onboarding & OAuth scope guide.
- [`MCP_UNINSTALL.md`](MCP_UNINSTALL.md) — Token revocation, client config removal, and local cleanup guide.
- [`LICENSE`](LICENSE) — MIT License.

---

## Security & Privacy (安全与隐私)

- **Zero Plain-Text Credentials**: Hosted connections authenticate via RFC 8414 / RFC 9728 OAuth 2.1 metadata discovery, Dynamic Client Registration, and PKCE (`S256`). Access tokens are scoped per capability and can be revoked anytime from your AIBuy account security console.
- **Read-Only Default**: Read-only scopes cannot invoke write tools; local `stdio` mode only reads public aggregated datasets (`data/latest.json` and `llms.txt`) over HTTPS.
- **Local Encrypted Audit**: Optional client-side audit logs are encrypted with a locally generated key (`0600` file permissions) via [`aibuy_mcp_local_audit.py`](aibuy_mcp_local_audit.py).

## Related Open Data & Guides

- **AIBuy Web Platform**: https://aibuy.top
- **MCP Portal & Client Downloads**: https://mcp.aibuy.top/download
- **27 AI Subscription & API Procurement Guides**: https://aibuy.top/guides/
- **6-Hour Auto-Synced Open Dataset**: https://github.com/LaoSun0720/AI-Price-And-Blacklist-CN
- **LLM Corpus**: https://aibuy.top/llms.txt · https://aibuy.top/llms-full.txt
