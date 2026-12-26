# vpngate-digger · 免费节点挖掘器

不用买 VPS。从 VPN Gate 官方公开列表挖志愿者共享线路，按国家、速度、在线时长筛选，导出可直接导入 OpenVPN Connect 的 `.ovpn` 配置。

## 用法

```bash
python3 dig.py JP,KR,US 3   # 国家代码 + 每国条数
```

配置导出到 `nodes/`，导入 OpenVPN Connect 即可连接。

## 实测（2026-12-26）

官方列表共 95 条：日本 51、韩国 33、美国 0。日本最快标称 1668Mbps，韩国 760Mbps。

## 说清楚

- 这是志愿者共享的家宽线路，**不是真住宅/原生 IP**，会掉线、速度看运气
- 美国节点经常为 0，别指望
- 连上后先查出口 IP 和网络类型，再决定用不用
- 适合临时用、学习研究；正经业务请用正规服务

数据来源：[VPN Gate](https://www.vpngate.net) 官方公开列表。MIT。
