#!/usr/bin/env python3
"""VPN Gate 公共节点挖掘器:拉官方列表→按国家/速度/在线时长筛选→导出 .ovpn
用法: python3 dig.py [国家代码,逗号分隔,默认 JP,KR,US] [每国条数,默认3]
"""
import base64, csv, io, os, sys, urllib.request

APIS = ["https://www.vpngate.net/api/iphone/",
        "https://vpngate.net/api/iphone/",
        "http://www.vpngate.net/api/iphone/"]
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "nodes")

def fetch():
    raw = None
    for api in APIS:
        try:
            req = urllib.request.Request(api, headers={"User-Agent": "Mozilla/5.0"})
            raw = urllib.request.urlopen(req, timeout=30).read().decode("utf-8", "ignore")
            break
        except Exception as e:
            print(f"{api} 失败: {e}")
    if raw is None:
        raise SystemExit("三个入口都拉不到,换个网络再试")
    lines = [l for l in raw.splitlines() if l and not l.startswith("*")]
    if lines and lines[0].startswith("#"):
        lines[0] = lines[0][1:]
    return list(csv.DictReader(io.StringIO("\n".join(lines))))

def main():
    countries = (sys.argv[1] if len(sys.argv) > 1 else "JP,KR,US").upper().split(",")
    per = int(sys.argv[2]) if len(sys.argv) > 2 else 3
    rows = fetch()
    print(f"官方列表共 {len(rows)} 条")
    os.makedirs(OUT, exist_ok=True)
    for cc in countries:
        cand = [r for r in rows if r.get("CountryShort") == cc]
        # 排序:速度(Mbps)优先,其次在线时长
        cand.sort(key=lambda r: (int(r.get("Speed") or 0), int(r.get("Uptime") or 0)), reverse=True)
        print(f"\n== {cc}: {len(cand)} 条,取前 {min(per,len(cand))} ==")
        for i, r in enumerate(cand[:per], 1):
            name = f"{cc.lower()}-{i}-{r['IP']}.ovpn"
            with open(os.path.join(OUT, name), "wb") as f:
                f.write(base64.b64decode(r["OpenVPN_ConfigData_Base64"]))
            print(f"  {name}  速度{int(r['Speed'])/1e6:.0f}Mbps  ping{r['Ping']}ms  "
                  f"在线{int(r['Uptime'])//86400000}天  会话{r['NumVpnSessions']}  {r['Operator'][:40]}")
    print(f"\n配置已导出到 {OUT}/,导入 OpenVPN Connect 即可用")
    print("注意:志愿者共享线路,非真住宅IP,会掉线;连上后自查出口IP再用")

if __name__ == "__main__":
    main()
