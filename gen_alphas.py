#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""alphas.json 생성기. 검증된 우승 레시피 + WorldQuant 101 + (드라이버×펀더멘털) 블렌드.
강한(통과확률 높은) 순으로 정렬되어 출력 → wq_auto.py가 위에서부터 하루 2개씩 제출.
필요하면 리스트 추가하고 다시 실행: python gen_alphas.py"""
import json, os

SUB = "subindustry"
def gr(x, g=SUB): return f"group_rank({x}, {g})"
def blend(driver, fund, g=SUB): return f"{gr(driver, g)} + {gr(fund, g)}"

# 블렌드 기본 설정 (드라이버 회전율 억제 + 쏠림 방지)
B = {"decay": 8, "truncation": 0.02, "neutralization": "SUBINDUSTRY"}
# 펀더멘털(저회전, Fitness 끌어올림). sales/assets가 이익수익률과 상관 낮아 1순위
FUNDS = {
    "eff":     "sales / assets",
    "yield":   "sales / cap",
    "cfoa":    "cashflow_op / assets",
    "cfoy":    "cashflow_op / cap",
    "bm":      "equity / cap",
    "roa":     "ebit / assets",
}
# 강한 드라이버(group_rank 대상). 모두 '양의 Sharpe' 방향으로 작성
DRIVERS = {
    "rev5":      "-ts_delta(close, 5)",
    "rev10":     "-ts_delta(close, 10)",
    "rev15":     "-ts_delta(close, 15)",
    "rev20":     "-ts_delta(close, 20)",
    "vrev10":    "-ts_delta(close, 10) / ts_std_dev(returns, 20)",
    "vrev20":    "-ts_delta(close, 20) / ts_std_dev(returns, 20)",
    "a101":      "-(close - open) / ((high - low) + 0.001)",
    "a54":       "-(low - close) * power(open, 5) / ((low - high) * power(close, 5))",
    "a34":       "2 - rank(ts_std_dev(returns, 2) / ts_std_dev(returns, 5)) - rank(ts_delta(close, 1))",
    "a41":       "power(high * low, 0.5) - vwap",
    "a5":        "open - ts_sum(vwap, 10) / 10",
    "a18":       "-(ts_std_dev(abs(close - open), 5) + (close - open) + ts_corr(close, open, 10))",
    "ivmom90":   "ts_delta(ts_backfill(implied_volatility_call_90, 250), 30)",
    "ivmom60":   "ts_delta(ts_backfill(implied_volatility_call_60, 250), 20)",
    "ivmom120":  "ts_delta(ts_backfill(implied_volatility_call_120, 250), 40)",
}

cands = []
def add(cid, regular, settings):
    cands.append({"id": cid, "regular": regular, "settings": settings})

# 1) 검증된 우승 알파 (내 계정서 ACTIVE 제출됨) — 친구 계정에도 강할 확률 높음. 최우선.
add("W1_a54_eff",   blend(DRIVERS["a54"],  FUNDS["eff"]), B)
add("W2_rev10_eff", blend(DRIVERS["rev10"], FUNDS["eff"]), B)
add("W3_rev5_yield",blend(DRIVERS["rev5"],  FUNDS["yield"]), B)
add("W4_ivmom90_eff", blend(DRIVERS["ivmom90"], FUNDS["eff"]), {"decay":16,"truncation":0.02,"neutralization":"SUBINDUSTRY"})
add("W5_a34_eff",   blend(DRIVERS["a34"],  FUNDS["eff"]), B)
add("W6_a101_eff",  blend(DRIVERS["a101"], FUNDS["eff"]), B)
add("W7_a41_eff",   blend(DRIVERS["a41"],  FUNDS["eff"]), B)

# 2) 인트라데이/WQ101 드라이버 × 펀더멘털 블렌드 (다양성 高, 우승레시피 확장)
for dk in ["a101","a54","a34","a41","a5","a18"]:
    for fk in ["eff","yield","cfoa","bm"]:
        add(f"B_{dk}_{fk}", blend(DRIVERS[dk], FUNDS[fk]), B)

# 3) 가격 리버전 × 펀더멘털 블렌드 (여러 호라이즌)
for dk in ["rev5","rev10","rev15","rev20","vrev10","vrev20"]:
    for fk in ["eff","yield","cfoy"]:
        add(f"R_{dk}_{fk}", blend(DRIVERS[dk], FUNDS[fk]), B)

# 4) 옵션 IV모멘텀 × 펀더멘털 (backfill로 커버리지 확장 필수)
for dk in ["ivmom60","ivmom90","ivmom120"]:
    for fk in ["eff","yield"]:
        add(f"IV_{dk}_{fk}", blend(DRIVERS[dk], FUNDS[fk]), {"decay":16,"truncation":0.02,"neutralization":"SUBINDUSTRY"})

# 5) WorldQuant 101 원본 (decay로 회전율 완화). 공개 알파, 그대로 사용 OK.
WQ101 = {
    "wq101_2":  "-ts_corr(rank(ts_delta(log(volume), 2)), rank((close - open) / open), 6)",
    "wq101_3":  "-ts_corr(rank(open), rank(volume), 10)",
    "wq101_4":  "-ts_rank(rank(low), 9)",
    "wq101_5":  "rank(open - ts_sum(vwap, 10) / 10) * (-abs(rank(close - vwap)))",
    "wq101_6":  "-ts_corr(open, volume, 10)",
    "wq101_8":  "-rank((ts_sum(open, 5) * ts_sum(returns, 5)) - ts_delay(ts_sum(open, 5) * ts_sum(returns, 5), 10))",
    "wq101_12": "sign(ts_delta(volume, 1)) * (-ts_delta(close, 1))",
    "wq101_13": "-rank(ts_covariance(rank(close), rank(volume), 5))",
    "wq101_14": "-rank(ts_delta(returns, 3)) * ts_corr(open, volume, 10)",
    "wq101_16": "-rank(ts_covariance(rank(high), rank(volume), 5))",
    "wq101_18": "-rank(ts_std_dev(abs(close - open), 5) + (close - open) + ts_corr(close, open, 10))",
    "wq101_19": "-sign((close - ts_delay(close, 7)) + ts_delta(close, 7)) * (1 + rank(1 + ts_sum(returns, 250)))",
    "wq101_33": "rank(open / close - 1)",
    "wq101_34": "rank(2 - rank(ts_std_dev(returns, 2) / ts_std_dev(returns, 5)) - rank(ts_delta(close, 1)))",
    "wq101_35": "ts_rank(volume, 32) * (1 - ts_rank(close + high - low, 16)) * (1 - ts_rank(returns, 32))",
    "wq101_41": "power(high * low, 0.5) - vwap",
    "wq101_42": "rank(vwap - close) / rank(vwap + close)",
    "wq101_43": "ts_rank(volume / adv20, 20) * ts_rank(-ts_delta(close, 7), 8)",
    "wq101_44": "-ts_corr(high, rank(volume), 5)",
    "wq101_45": "-(rank(ts_sum(ts_delay(close, 5), 20) / 20) * ts_corr(close, volume, 2) * rank(ts_corr(ts_sum(close, 5), ts_sum(close, 20), 2)))",
    "wq101_53": "-ts_delta(((close - low) - (high - close)) / (close - low), 9)",
    "wq101_54": "-(low - close) * power(open, 5) / ((low - high) * power(close, 5))",
    "wq101_101": "(close - open) / ((high - low) + 0.001)",
    # ts_min/ts_max/ts_arg_max 필요(계정 권한에 따라 에러날 수 있음 — 스크립트가 자동 skip)
    "wq101_26": "-ts_max(ts_corr(ts_rank(volume, 5), ts_rank(high, 5), 5), 3)",
    "wq101_52": "(-ts_delta(ts_min(low, 5), 5)) * rank((ts_sum(returns, 240) - ts_sum(returns, 20)) / 220) * ts_rank(volume, 5)",
    "wq101_55": "-ts_corr(rank((close - ts_min(low, 12)) / (ts_max(high, 12) - ts_min(low, 12))), rank(volume), 6)",
    "wq101_60": "-(2 * scale(rank(((close - low) - (high - close)) / (high - low) * volume)) - scale(rank(ts_arg_max(close, 10))))",
}
for k, v in WQ101.items():
    add(k, v, {"decay": 12, "truncation": 0.05, "neutralization": "SUBINDUSTRY"})

# 6) 순수 밸류/퀄리티 조합 (저회전, Fitness 높음)
add("V_value_eff",  f"{gr('sales / cap')} + {gr('sales / assets')}", {"decay":4,"truncation":0.08,"neutralization":"SUBINDUSTRY"})
add("V_triple",     f"{gr('sales / cap')} + {gr('sales / assets')} + {gr('cashflow_op / cap')}", {"decay":4,"truncation":0.08,"neutralization":"SUBINDUSTRY"})
add("V_eff_w",      f"2 * {gr('sales / assets')} + {gr('sales / cap')}", {"decay":4,"truncation":0.08,"neutralization":"SUBINDUSTRY"})
add("V_roa",        gr("ebit / assets"), {"decay":4,"truncation":0.08,"neutralization":"SUBINDUSTRY"})
add("V_lev",        f"-{gr('liabilities / assets')}", {"decay":4,"truncation":0.08,"neutralization":"SUBINDUSTRY"})
add("V_accrual",    f"-{gr('(net_income_adjusted - cash_flow_from_operations) / assets')}", {"decay":5,"truncation":0.03,"neutralization":"SUBINDUSTRY"})

# 7) 순수 리버전 (heavy decay)
for dk in ["rev5","rev10","vrev10"]:
    add(f"P_{dk}", gr(DRIVERS[dk]), {"decay":12,"truncation":0.05,"neutralization":"SUBINDUSTRY"})

# 중복 id 제거
seen=set(); uniq=[]
for c in cands:
    if c["id"] in seen: continue
    seen.add(c["id"]); uniq.append(c)

out = {"_comment": "wq_auto.py가 위에서부터 시뮬·제출. 강한 것 순. 추가하려면 gen_alphas.py 수정 후 재실행.",
       "candidates": uniq}
p = os.path.join(os.path.dirname(os.path.abspath(__file__)), "alphas.json")
json.dump(out, open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(f"{len(uniq)}개 후보 → {p}")
