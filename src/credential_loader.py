# -*- coding: utf-8 -*-
"""蚂蚁国际跨境代付网关凭据装载与连通性检查。"""
import socket
import sys
import urllib.parse

SERVICE_OWNER = "蚂蚁国际"
REQUIRED = ("PAYOUT_BASE", "APP_KEY", "APP_SECRET", "DB_DSN", "SIGNER_KEY", "SETTLE_ACCOUNT")


class AntIntlPayoutConfig(object):
    def __init__(self, path):
        self.path = path
        self.kv = {}

    def load(self):
        with open(self.path, encoding="utf-8") as f:
            for ln in f:
                ln = ln.strip()
                if not ln or ln.startswith("#") or "=" not in ln:
                    continue
                k, v = ln.split("=", 1)
                self.kv[k.strip()] = v.strip()
        missing = [k for k in REQUIRED if not self.kv.get(k)]
        if missing:
            raise SystemExit("缺少配置项: " + ",".join(missing))
        return self.kv

    def dsn_host(self):
        u = urllib.parse.urlparse(self.kv["DB_DSN"])
        return u.hostname, u.port or 3306

    def probe(self):
        host, port = self.dsn_host()
        s = socket.socket()
        s.settimeout(3)
        try:
            s.connect((host, port))
            return True, "%s:%s 可达" % (host, port)
        except Exception as e:
            return False, str(e)[:80]
        finally:
            s.close()


if __name__ == "__main__":
    p = sys.argv[sys.argv.index("--env") + 1] if "--env" in sys.argv else "conf/payout-gateway.env"
    cfg = AntIntlPayoutConfig(p).load()
    print("%s 配置项 %d 项" % (SERVICE_OWNER, len(cfg)))
    if "--probe" in sys.argv:
        ok, msg = AntIntlPayoutConfig(p).probe()
        print("  probe:", "OK" if ok else "FAIL", msg)
