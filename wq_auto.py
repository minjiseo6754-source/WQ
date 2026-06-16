#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
WorldQuant BRAIN 알파 자동 시뮬·제출기 (공유판)
================================================
alphas.json 의 후보를 위에서부터 순서대로 시뮬레이션하고,
BRAIN의 모든 제출 체크 + self-correlation<0.7 을 통과하는 것을
하루 DAILY_LIMIT(기본 2)개씩 자동 제출한다. (lazy: 하루치 채우면 즉시 종료)

사용:
  python wq_auto.py --submit    # 시뮬+오늘치(<=2) 제출   ← 매일 이거만 돌리면 됨
  python wq_auto.py --dry-run   # 시뮬+판정만 (제출 안 함)
  python wq_auto.py --status    # 진행상황 요약

준비: pip install requests  /  credentials.json = {"email":..,"password":..}
"""
import sys, os, json, time, datetime, argparse
import requests

API = "https://api.worldquantbrain.com"
PLATFORM = "https://platform.worldquantbrain.com"
HERE = os.path.dirname(os.path.abspath(__file__))
CRED, ALPHA, STATE, LOG = (os.path.join(HERE, f) for f in
                           ("credentials.json", "alphas.json", "state.json", "run.log"))

DEFAULTS = {"instrumentType": "EQUITY", "region": "USA", "universe": "TOP3000",
            "delay": 1, "decay": 6, "neutralization": "SUBINDUSTRY", "truncation": 0.08,
            "pasteurization": "ON", "unitHandling": "VERIFY", "nanHandling": "OFF",
            "language": "FASTEXPR", "visualization": False}

DAILY_LIMIT  = 2       # BRAIN 일일 제출 한도
MIN_SHARPE   = 1.25
MIN_FITNESS  = 1.0
MAX_SELFCORR = 0.70
AUTO_FLIP    = True    # Sharpe가 강한 음수면 부호 자동 반전 후 재시도


def log(m):
    line = f"[{datetime.datetime.now():%m-%d %H:%M}] {m}"
    print(line, flush=True)
    try:
        open(LOG, "a", encoding="utf-8").write(line + "\n")
    except Exception:
        pass


def jload(p, d=None):
    return json.load(open(p, encoding="utf-8")) if os.path.exists(p) else d


def jsave(p, o):
    json.dump(o, open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=1)


def today():
    return datetime.date.today().isoformat()


class Brain:
    def __init__(self):
        self.s = requests.Session()
        self.s.headers.update({"Content-Type": "application/json"})

    def login(self):
        c = jload(CRED)
        if not c or not c.get("email") or not c.get("password"):
            log("ERROR: credentials.json 없음/비어있음"); sys.exit(2)
        self.s.auth = (c["email"], c["password"])
        r = self.s.post(f"{API}/authentication")
        if r.status_code in (200, 201):
            log(f"로그인 OK ({c['email']})"); return
        if r.status_code == 401 and "persona" in (r.headers.get("WWW-Authenticate", "") + r.text).lower():
            log(f"⚠ 생체인증 필요 → 브라우저로 {PLATFORM} 로그인 후 재실행"); sys.exit(3)
        log(f"로그인 실패 {r.status_code}: {r.text[:150]}"); sys.exit(3)

    def _retry(self, r):
        ra = r.headers.get("Retry-After")
        if ra:
            try: time.sleep(float(ra))
            except ValueError: time.sleep(3)
            return True
        return False

    def simulate(self, regular, settings):
        r = self.s.post(f"{API}/simulations", json={"type": "REGULAR", "regular": regular, "settings": settings})
        if r.status_code == 401:
            self.login(); r = self.s.post(f"{API}/simulations", json={"type": "REGULAR", "regular": regular, "settings": settings})
        if r.status_code not in (200, 201):
            return ("ERR", f"sim {r.status_code}: {r.text[:120]}")
        url = r.headers.get("Location", "")
        if url.startswith("/"): url = API + url
        if not url: return ("ERR", "no Location")
        for _ in range(600):
            p = self.s.get(url)
            if self._retry(p): continue
            try: j = p.json()
            except Exception: time.sleep(3); continue
            if j.get("alpha"): return j["alpha"]
            if j.get("status") == "ERROR" or j.get("message"):
                return ("ERR", j.get("message", "sim error")[:120])
            time.sleep(3)
        return ("ERR", "timeout")

    def alpha(self, aid):
        r = self.s.get(f"{API}/alphas/{aid}")
        return r.json() if r.status_code == 200 else {}

    def checks(self, aid):
        for _ in range(120):
            r = self.s.get(f"{API}/alphas/{aid}/check")
            if self._retry(r): continue
            if r.status_code in (200, 201):
                try: j = r.json()
                except Exception: return []
                return (j.get("is") or {}).get("checks", []) or j.get("checks", [])
            return []
        return []

    def submit(self, aid):
        url = f"{API}/alphas/{aid}/submit"
        r = self.s.post(url, allow_redirects=False)   # 리다이렉트 따라가면 안 됨
        for _ in range(180):
            if not self._retry(r): break
            r = self.s.get(url, allow_redirects=False)
        a = self.alpha(aid)
        return a.get("status") == "ACTIVE" or bool(a.get("dateSubmitted"))


def metrics(aj):
    is_ = aj.get("is", {}) or {}
    m = {k: is_.get(k) for k in ("sharpe", "fitness", "turnover")}
    m["checks"] = is_.get("checks", [])
    return m


def eligible(checks):
    """BRAIN 체크 기반 판정. (ok, selfcorr, failed_names)"""
    sc, fails = None, []
    for c in checks:
        if c.get("name") == "SELF_CORRELATION" and c.get("value") is not None:
            sc = c.get("value")
        if c.get("result") in ("FAIL", "ERROR"):
            fails.append(c.get("name"))
    if sc is not None and sc > MAX_SELFCORR and "SELF_CORRELATION" not in fails:
        fails.append("SELF_CORRELATION")
    return (not fails, sc, fails)


def run(mode):
    cands = jload(ALPHA, {}).get("candidates", [])
    st = jload(STATE, {}) or {}
    st.setdefault("a", {}); st.setdefault("log", [])
    if mode == "status":
        sub = [e for e in st["log"]]
        print(f"제출 누적 {len(sub)}개: " + ", ".join(e["id"] for e in sub))
        done = sum(1 for e in st["log"] if e["date"] == today())
        print(f"오늘 {done}/{DAILY_LIMIT}")
        return

    b = Brain(); b.login()
    done_today = sum(1 for e in st["log"] if e["date"] == today())
    slots = DAILY_LIMIT - done_today
    if mode == "submit" and slots <= 0:
        log(f"오늘 한도 도달 ({done_today}/{DAILY_LIMIT}). 내일 다시."); _summary(st, cands); return

    submitted = skipped = simerr = 0
    for c in cands:
        cid = c["id"]
        rec = st["a"].get(cid, {})
        if rec.get("status") == "submitted":
            continue
        # --- 시뮬 (필요시) ---
        if not rec.get("aid"):
            stg = dict(DEFAULTS); stg.update(c.get("settings", {}))
            reg = c["regular"]
            res = b.simulate(reg, stg)
            if isinstance(res, tuple):
                st["a"][cid] = {"status": "sim_err", "msg": res[1]}; jsave(STATE, st); simerr += 1; continue
            aj = b.alpha(res); m = metrics(aj)
            # 자동 부호반전: 강한 음수 Sharpe면 -(expr)로 1회 재시도
            if AUTO_FLIP and (m.get("sharpe") or 0) <= -MIN_SHARPE and not reg.strip().startswith("-(") and "\n" not in reg:
                res2 = b.simulate(f"-({reg})", stg)
                if not isinstance(res2, tuple):
                    aj = b.alpha(res2); m2 = metrics(aj)
                    if abs(m2.get("sharpe") or 0) >= abs(m.get("sharpe") or 0):
                        res, m, reg = res2, m2, f"-({reg})"
            rec = {"aid": res, "regular": reg, "settings": stg, "m": m, "status": "sim"}
            st["a"][cid] = rec; jsave(STATE, st)
            log(f"sim {cid}: Sh={_f(m.get('sharpe'))} Fit={_f(m.get('fitness'))} TO={_p(m.get('turnover'))}")
        m = rec.get("m", {})
        # --- 빠른 prefilter ---
        if not (abs(m.get("sharpe") or 0) >= MIN_SHARPE and abs(m.get("fitness") or 0) >= MIN_FITNESS):
            rec["status"] = "weak"; st["a"][cid] = rec; jsave(STATE, st); continue
        if mode != "submit":
            rec["status"] = "ok?"; st["a"][cid] = rec; jsave(STATE, st); continue
        if submitted >= slots:
            break
        # --- 풀 체크(상관 포함) 후 제출 ---
        ok, sc, fails = eligible(b.checks(rec["aid"]))
        if not ok:
            rec["status"] = "blocked"; rec["why"] = ",".join(fails); st["a"][cid] = rec; jsave(STATE, st)
            skipped += 1; continue
        if b.submit(rec["aid"]):
            rec["status"] = "submitted"; st["a"][cid] = rec
            st["log"].append({"date": today(), "id": cid, "aid": rec["aid"]})
            jsave(STATE, st); submitted += 1
            log(f"✅ 제출 {cid} (Sh={_f(m.get('sharpe'))}) {PLATFORM}/alpha/{rec['aid']}")
        else:
            rec["status"] = "submit_fail"; st["a"][cid] = rec; jsave(STATE, st)

    _summary(st, cands, submitted)


def _f(x): return "-" if x is None else f"{x:.2f}"
def _p(x): return "-" if x is None else f"{x*100:.0f}%"


def _summary(st, cands, submitted=0):
    tot = len(st["log"]); today_n = sum(1 for e in st["log"] if e["date"] == today())
    n_sim = sum(1 for r in st["a"].values() if r.get("aid"))
    log(f"== 요약: 이번에 {submitted}개 제출 | 오늘 {today_n}/{DAILY_LIMIT} | 누적 {tot} | 시뮬됨 {n_sim}/{len(cands)} ==")
    if tot:
        log("제출목록: " + ", ".join(f"{e['id']}" for e in st["log"]))


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    g = ap.add_mutually_exclusive_group()
    g.add_argument("--submit", action="store_true")
    g.add_argument("--dry-run", action="store_true")
    g.add_argument("--status", action="store_true")
    a = ap.parse_args()
    run("submit" if a.submit else "status" if a.status else "dry-run")
