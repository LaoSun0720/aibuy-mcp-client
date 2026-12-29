# AIBuy MCP Server & Client Kit

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![MCP Transport](https://img.shields.io/badge/MCP-Streamable_HTTP_%7C_stdio-0284c7)](https://mcp.aibuy.top/download)
[![OAuth 2.1](https://img.shields.io/badge/Auth-OAuth_2.1_%2B_PKCE_%7C_Zero--Auth_stdio-16a34a)](https://mcp.aibuy.top/v1)
[![Tools](https://img.shields.io/badge/Tools-102_Full--Site_Read_%26_Write-7c3aed)](https://mcp.aibuy.top/)
[![LaoSun0720/aibuy-mcp-client MCP server](https://glama.ai/mcp/servers/LaoSun0720/aibuy-mcp-client/badges/score.svg)](https://glama.ai/mcp/servers/LaoSun0720/aibuy-mcp-client)

**AIBuy MCP** connects Claude Code, Claude Desktop, Codex CLI, Cursor, Windsurf, ChatGPT, and any Model Context Protocol (MCP) client to [AIBuy (aibuy.top)](https://aibuy.top) — allowing AI agents to operate **every user-facing feature of AIBuy without opening a browser**, just like the official GitHub MCP: Google-style cross-module Omnibox search, 89-spec AI subscription price comparison, 24+ upstream Paofu (`跑付`) pools & voting, supply-and-demand matching posts, 520+ AI tools, model verification reports, anti-scam blacklist submissions & checks, cross-module likes/bookmarks/comments, direct messaging (with edit history), and 33 full-text Markdown procurement guides.

Two connection modes are provided in this repository:

1. **Hosted Remote MCP Server (`https://mcp.aibuy.top/v1`)** — Streamable HTTP transport with **OAuth 2.1 + Dynamic Client Registration (RFC 7591) + PKCE (`S256`)**, providing **102 official tools** across 14 fine-grained permission groups (full read + write control over the entire platform, with safe public read scopes pre-selected and write/DM/security scopes opt-in on the browser consent screen).
2. **Open-Source Local `stdio` MCP Server ([`aibuy_public_mcp_server.py`](aibuy_public_mcp_server.py))** — MIT-licensed Python `FastMCP` server providing **6 read-only tools** over AIBuy's 6-hour denoised public snapshot and 33 technical procurement guides. **No API key or login required.**

---

## Quick Start (快速接入)

### Mode A: Hosted Remote MCP (`https://mcp.aibuy.top/v1` · 102 Tools · OAuth 2.1 Full Read & Write)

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
When your client connects, a browser consent window opens on `mcp.aibuy.top/oauth/consent` where you can stick to read-only scopes (`仅选只读`), pick individual categories, or select all 37 permissions (`全选`) to grant full read-and-write platform control. No plain-text password, cookie, or long-lived API key is ever pasted into a config file.

---

### Mode B: Local Zero-Auth `stdio` MCP ([`aibuy_public_mcp_server.py`](aibuy_public_mcp_server.py) · 6 Read-Only Tools · No Login)

Requires Python 3.10+ and the official [`mcp`](https://pypi.org/project/mcp/) SDK:

```bash
# Quick verify without MCP host:
python3 aibuy_public_mcp_server.py --self-test

# Run via PyPI / uvx (once published) or directly with uv:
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

### 1. Hosted Remote Streamable HTTP Tools (`https://mcp.aibuy.top/v1`, 102 Official Tools)

- **Google-Style Unified Omnibox Search (`resources:read`, `prices:read`, `posts:public`, `risk:read`)**:
  - `aibuy_search_all`: Pinyin & typo-tolerant cross-vertical search across `deals`, `paofu`, `matching`, `tools`, `risk`, and `guides` in a single call.
- **AI Subscription Price Comparison & Share Cards (`prices:read`, `submissions:write`)**:
  - `aibuy_search_price_products`, `aibuy_list_price_offers`, `aibuy_get_share_card`, `aibuy_submit_shop`.
- **Paofu (`跑付台子`) Market Rates, Onboarding, Voting & Intel (`prices:read`, `posts:interact`, `submissions:write`)**:
  - `aibuy_get_paofu_overview`, `aibuy_get_paofu_platform`, `aibuy_vote_paofu_platform` (`stable` / `ban` toggle), `aibuy_submit_paofu_intel`, `aibuy_submit_paofu_platform`.
- **Cross-Module Likes, Bookmarks & Comments (`posts:interact`, `favorites:*`, `comments:*`)**:
  - `aibuy_get_engage_summary`, `aibuy_set_engage_reaction` (`like`/`dislike`/`bookmark` on `price`, `tool`, `paofu`, `risk`), `aibuy_list_engage_bookmarks`, `aibuy_list_engage_comments`, `aibuy_add_engage_comment`, `aibuy_like_engage_comment`, `aibuy_delete_engage_comment`.
- **Supply & Demand Matching Board (`posts:*`, `comments:*`, `assistance:*`)**:
  - `aibuy_list_posts`, `aibuy_get_post`, `aibuy_list_my_posts`, `aibuy_create_post`, `aibuy_update_post`, `aibuy_withdraw_post`, `aibuy_close_post`, `aibuy_mark_post_fulfilled`, `aibuy_bump_post`, `aibuy_list_comments`, `aibuy_add_comment`, `aibuy_delete_comment`, `aibuy_set_post_like`, `aibuy_set_post_bookmark`, `aibuy_create_contact_assistance_request`.
- **480+ AI Tools, 33 Full-Text Guides & Model Authenticity Reports (`resources:read`, `favorites:*`, `submissions:*`, `account:read`)**:
  - `aibuy_list_categories`, `aibuy_search_resources`, `aibuy_list_favorites`, `aibuy_add_favorite`, `aibuy_remove_favorite`, `aibuy_submit_resource`, `aibuy_list_guides`, `aibuy_get_guide` (full Markdown + tables + FAQs), `aibuy_list_model_check_history`, `aibuy_get_model_check_report`.
- **Anti-Scam Risk Blacklist & Disputes (`risk:read`, `risk:write`, `risk:delete`)**:
  - `aibuy_list_risk_reports`, `aibuy_get_risk_report`, `aibuy_create_risk_report`, `aibuy_update_risk_report`, `aibuy_delete_risk_report`, `aibuy_get_risk_report_extras`, `aibuy_set_risk_report_extra`, `aibuy_create_risk_dispute`, `aibuy_list_my_risk_disputes`.
- **Direct Messaging (with Edit & History), Social, Account Hub & Security (`dm:*`, `messages:*`, `social:*`, `account:*`, `security:*`)**:
  - `aibuy_list_dm_conversations`, `aibuy_get_dm_messages`, `aibuy_send_dm`, `aibuy_edit_dm`, `aibuy_get_dm_edit_history`, `aibuy_get_dm_thread_meta`, `aibuy_mark_dm_read`, `aibuy_list_notifications`, `aibuy_mark_all_notifications_read`, `aibuy_get_user_profile`, `aibuy_set_user_follow`, `aibuy_list_user_suggestions`, `aibuy_get_account_hub`, `aibuy_get_profile`, `aibuy_update_profile`, `aibuy_update_my_public_contact`, `aibuy_get_account_security`, `aibuy_list_connections`, `aibuy_revoke_connection`.

### 2. Local Zero-Auth `stdio` Tools (6 Read-Only Tools in `aibuy_public_mcp_server.py`)

| Tool Name | Description |
| :--- | :--- |
| `aibuy_search_clean_prices` | Search denoised floor prices (`cleanMinPrice`), median prices, stock counts, and lowest merchants across 89 AI subscription & account specs. |
| `aibuy_get_daily_top_deals` | Get top active AI subscription specs ranked by merchant coverage and denoised floor price. |
| `aibuy_list_relay_channels` | Query upstream AI API relay / channel (`跑付`) rate cards, USD settlement tiers, and community stability votes. |
| `aibuy_search_scam_blacklist` | Search verified historical AI merchant & API relay scam reports by domain, merchant name, WeChat, QQ, or Telegram handle. |
| `aibuy_search_matching_posts` | Search recent AI API token, enterprise channel, and GPU compute supply-and-demand listings. |
| `aibuy_list_buying_guides` | Search 33 technical & daily live-price buying guides ([`aibuy.top/guides/`](https://aibuy.top/guides/)). |

---

## Repository Contents (文件清单)

- [`server.json`](server.json) — Official MCP Registry (`registry.modelcontextprotocol.io`) manifest (`streamable-http` remote endpoint).
- [`glama.json`](glama.json) — Glama MCP Directory maintainer manifest.
- [`aibuy_public_mcp_server.py`](aibuy_public_mcp_server.py) — Open-source zero-auth Python `FastMCP` server (`stdio`).
- [`pyproject.toml`](pyproject.toml) — Python package manifest (`pip install aibuy-mcp` / `uvx aibuy-mcp`).
- [`aibuy_mcp_local_audit.py`](aibuy_mcp_local_audit.py) — Optional local Fernet-encrypted MCP operation audit log helper (`~/.config/aibuy-mcp/`).
- [`aibuy-mcp-claude-code.json`](aibuy-mcp-claude-code.json) / [`aibuy-mcp-cursor.json`](aibuy-mcp-cursor.json) / [`aibuy-mcp-windsurf.json`](aibuy-mcp-windsurf.json) / [`aibuy-mcp-codex.toml`](aibuy-mcp-codex.toml) — Ready-to-use client configuration templates.
- [`MCP_CLIENT_GUIDE.md`](MCP_CLIENT_GUIDE.md) — Detailed Chinese onboarding & OAuth scope guide.
- [`MCP_UNINSTALL.md`](MCP_UNINSTALL.md) — Token revocation, client config removal, and local cleanup guide.
- [`LICENSE`](LICENSE) — MIT License.

---

---

## Try Online on Glama (MCP Directory & Inspector)

You can inspect **AIBuy MCP** on the [Glama MCP Server Directory](https://glama.ai/mcp/servers/LaoSun0720/aibuy-mcp-client) ([all MCP servers](https://glama.ai/mcp/servers)) before installing locally:

- Browse all exposed tool schemas, parameters, and quality score at [glama.ai/mcp/servers/LaoSun0720/aibuy-mcp-client](https://glama.ai/mcp/servers/LaoSun0720/aibuy-mcp-client)
- Test tool calls interactively in your browser using the [Glama MCP Inspector](https://glama.ai/mcp/inspector)

## Security & Privacy (安全与隐私)

- **Zero Plain-Text Credentials**: Hosted connections authenticate via RFC 8414 / RFC 9728 OAuth 2.1 metadata discovery, Dynamic Client Registration, and PKCE (`S256`). Access tokens are scoped per capability and can be revoked anytime from your AIBuy account security console.
- **Least-Privilege Consent**: Only 5 safe public read scopes are pre-selected on `/oauth/consent`; all 32 private-read, write, DM, delete, and security scopes require explicit user selection in the browser.
- **Local Encrypted Audit**: Optional client-side audit logs are encrypted with a locally generated key (`0600` file permissions) via [`aibuy_mcp_local_audit.py`](aibuy_mcp_local_audit.py).

## Related Open Data & Guides

- **AIBuy Web Platform**: https://aibuy.top
- **MCP Portal & Client Downloads**: https://mcp.aibuy.top/download
- **33 AI Subscription & Daily Live-Price Guides**: https://aibuy.top/guides/
- **6-Hour Auto-Synced Open Dataset**: https://github.com/LaoSun0720/AI-Price-And-Blacklist-CN
- **LLM Corpus**: https://aibuy.top/llms.txt · https://aibuy.top/llms-full.txt
