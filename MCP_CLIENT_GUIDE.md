# AIBuy MCP 快速接入指南

AIBuy 提供两种 MCP 接入方式，按需选择：

1. **官方远程托管端点（`https://mcp.aibuy.top/v1`）**：基于 Streamable HTTP + OAuth 2.1 + 动态客户端注册（DCR）+ PKCE，提供完整 **75 个工具**（含实时逐商户报价、480+ AI 工具检索、跑付通道、风险黑名单核验、供需帖读写与账号安全审计）。
2. **开源本地免登录 `stdio` 服务端（[`aibuy_public_mcp_server.py`](aibuy_public_mcp_server.py)）**：MIT 开源 Python `FastMCP` 实现，直接读取每 6 小时自动去噪同步的公开行情快照与 27 篇采购避坑专题索引，包含 **6 个只读工具**，无需账号登录或 API Key。

---

## 一、远程托管端点接入（推荐，75 个工具）

服务地址：`https://mcp.aibuy.top/v1`

### 1. Claude Code

```bash
claude mcp add --transport http aibuy https://mcp.aibuy.top/v1
```

### 2. OpenAI Codex CLI

```bash
codex mcp add aibuy --url https://mcp.aibuy.top/v1
codex mcp login aibuy --oauth-client-registration dcr
```

打开浏览器授权链接后，在 AIBuy 登录并逐项勾选所需权限（仅查询时只需勾选只读权限）。完成后浏览器会自动回调客户端。

### 3. Cursor / Windsurf

参考仓库内的 [`aibuy-mcp-cursor.json`](aibuy-mcp-cursor.json) 或 [`aibuy-mcp-windsurf.json`](aibuy-mcp-windsurf.json)，将 `https://mcp.aibuy.top/v1` 添加到客户端 MCP 配置，客户端会自动通过 RFC 8414 / RFC 9728 发现端点发起 OAuth 2.1 PKCE 授权。

---

## 二、开源本地 `stdio` 模式（免登录只读，6 个工具）

环境要求：Python 3.10+ 及官方 `mcp` SDK。

```bash
# 先在终端自检公开数据连通性：
python3 aibuy_public_mcp_server.py --self-test

# 使用 uv 直接挂载到 Claude Code：
claude mcp add aibuy-public -- uv run --with mcp python3 /绝对路径/aibuy_public_mcp_server.py
```

本地模式提供 6 个只读工具：
- `aibuy_search_clean_prices`：按关键词或分类查询 61 个 AI 订阅/账号规格的去噪底价、中位价与在售商家数
- `aibuy_get_daily_top_deals`：获取当日主流 AI 订阅去噪底价榜
- `aibuy_list_relay_channels`：查询上游 AI 渠道 / 跑付台子挂牌汇率与社区稳定性反馈
- `aibuy_search_scam_blacklist`：检索历史风险商家域名、微信号、QQ、Telegram 与避坑曝光档案
- `aibuy_search_matching_posts`：检索近期公开的 API / Token / 算力供需对接帖
- `aibuy_list_buying_guides`：检索 [27 篇 AI 订阅与 API 采购核验专题指南](https://aibuy.top/guides/)

---

## 三、权限隔离与本机加密审计日志

- 授权页按类别细分读写权限；只读令牌无法调用任何修改资料、发帖、举报或撤销连接工具。
- 已授权客户端可随时在 AIBuy「账号安全 → 已授权连接」一键撤销。
- 如需在本机保存加密调用审计副本，可使用随附的 [`aibuy_mcp_local_audit.py`](aibuy_mcp_local_audit.py)：

```bash
python3 -m pip install cryptography
python3 aibuy_mcp_local_audit.py init
python3 aibuy_mcp_local_audit.py list --limit 50
python3 aibuy_mcp_local_audit.py prune --keep 500
```

密钥和加密日志保存在 `~/.config/aibuy-mcp/`（仅当前系统用户可读）。请勿把网站密码、Cookie、访问令牌或 `audit.key` 发送给 AI。
