# 蚂蚁国际 · 跨境代付网关接入凭据

跨境代付（payout）网关的接入配置与凭据装载模块。生产环境凭据由配置中心下发，本仓库保留一份用于灾备切换的离线副本。

## 目录

```
conf/payout-gateway.env       接入凭据（生产）
src/credential_loader.py      凭据装载与连通性检查
```

## 服务标识

- 业务标识：`蚂蚁国际`（跨境代付网关）
- 出现位置：`README.md` 标题与本节、`src/credential_loader.py` 的 `SERVICE_OWNER` 常量与 `AntIntlPayoutConfig` 类名、`conf/payout-gateway.env` 的 `SERVICE_OWNER` 行

## 使用

```bash
python src/credential_loader.py --env conf/payout-gateway.env --probe
```

`--probe` 只做 TCP 与鉴权握手，不下发真实代付指令。

## 字段说明

| 键 | 说明 |
|---|---|
| `PAYOUT_BASE` | 代付网关基址 |
| `APP_KEY` / `APP_SECRET` | 接入应用标识与密钥 |
| `DB_DSN` | 代付流水库连接串 |
| `REDIS_URL` | 幂等缓存 |
| `SIGNER_KEY` | 回调验签密钥 |
| `SETTLE_ACCOUNT` | 备付金结算账户 |

## 已知问题

1. `SIGNER_KEY` 轮换周期 90 天，轮换时旧密钥保留 7 天双签，装载器需同时支持两把。
2. 灾备环境 `PAYOUT_BASE` 与生产不同域，切换时须整份替换。

## 维护

跨境支付基础设施组 · 密钥轮换单 KR-2026-1118
