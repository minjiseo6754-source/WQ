# 알파 후보 카탈로그 (91개)

> wq_auto.py가 위에서부터 하루 2개씩 시뮬·제출. **Claude는 이 파일 읽을 필요 없음**(스크립트가 처리).

| # | id | decay | trunc | neut | expression |
|--|--|--|--|--|--|
| 1 | W1_a54_eff | 8 | 0.02 | SUB | `group_rank(-(low - close) * power(open, 5) / ((low - high) * power(close, 5)), subindustry) + group_rank(sales / assets, subindustry)` |
| 2 | W2_rev10_eff | 8 | 0.02 | SUB | `group_rank(-ts_delta(close, 10), subindustry) + group_rank(sales / assets, subindustry)` |
| 3 | W3_rev5_yield | 8 | 0.02 | SUB | `group_rank(-ts_delta(close, 5), subindustry) + group_rank(sales / cap, subindustry)` |
| 4 | W4_ivmom90_eff | 16 | 0.02 | SUB | `group_rank(ts_delta(ts_backfill(implied_volatility_call_90, 250), 30), subindustry) + group_rank(sales / assets, subindustry)` |
| 5 | W5_a34_eff | 8 | 0.02 | SUB | `group_rank(2 - rank(ts_std_dev(returns, 2) / ts_std_dev(returns, 5)) - rank(ts_delta(close, 1)), subindustry) + group_rank(sales / assets, subindustry)` |
| 6 | W6_a101_eff | 8 | 0.02 | SUB | `group_rank(-(close - open) / ((high - low) + 0.001), subindustry) + group_rank(sales / assets, subindustry)` |
| 7 | W7_a41_eff | 8 | 0.02 | SUB | `group_rank(power(high * low, 0.5) - vwap, subindustry) + group_rank(sales / assets, subindustry)` |
| 8 | B_a101_eff | 8 | 0.02 | SUB | `group_rank(-(close - open) / ((high - low) + 0.001), subindustry) + group_rank(sales / assets, subindustry)` |
| 9 | B_a101_yield | 8 | 0.02 | SUB | `group_rank(-(close - open) / ((high - low) + 0.001), subindustry) + group_rank(sales / cap, subindustry)` |
| 10 | B_a101_cfoa | 8 | 0.02 | SUB | `group_rank(-(close - open) / ((high - low) + 0.001), subindustry) + group_rank(cashflow_op / assets, subindustry)` |
| 11 | B_a101_bm | 8 | 0.02 | SUB | `group_rank(-(close - open) / ((high - low) + 0.001), subindustry) + group_rank(equity / cap, subindustry)` |
| 12 | B_a54_eff | 8 | 0.02 | SUB | `group_rank(-(low - close) * power(open, 5) / ((low - high) * power(close, 5)), subindustry) + group_rank(sales / assets, subindustry)` |
| 13 | B_a54_yield | 8 | 0.02 | SUB | `group_rank(-(low - close) * power(open, 5) / ((low - high) * power(close, 5)), subindustry) + group_rank(sales / cap, subindustry)` |
| 14 | B_a54_cfoa | 8 | 0.02 | SUB | `group_rank(-(low - close) * power(open, 5) / ((low - high) * power(close, 5)), subindustry) + group_rank(cashflow_op / assets, subindustry)` |
| 15 | B_a54_bm | 8 | 0.02 | SUB | `group_rank(-(low - close) * power(open, 5) / ((low - high) * power(close, 5)), subindustry) + group_rank(equity / cap, subindustry)` |
| 16 | B_a34_eff | 8 | 0.02 | SUB | `group_rank(2 - rank(ts_std_dev(returns, 2) / ts_std_dev(returns, 5)) - rank(ts_delta(close, 1)), subindustry) + group_rank(sales / assets, subindustry)` |
| 17 | B_a34_yield | 8 | 0.02 | SUB | `group_rank(2 - rank(ts_std_dev(returns, 2) / ts_std_dev(returns, 5)) - rank(ts_delta(close, 1)), subindustry) + group_rank(sales / cap, subindustry)` |
| 18 | B_a34_cfoa | 8 | 0.02 | SUB | `group_rank(2 - rank(ts_std_dev(returns, 2) / ts_std_dev(returns, 5)) - rank(ts_delta(close, 1)), subindustry) + group_rank(cashflow_op / assets, subindustry)` |
| 19 | B_a34_bm | 8 | 0.02 | SUB | `group_rank(2 - rank(ts_std_dev(returns, 2) / ts_std_dev(returns, 5)) - rank(ts_delta(close, 1)), subindustry) + group_rank(equity / cap, subindustry)` |
| 20 | B_a41_eff | 8 | 0.02 | SUB | `group_rank(power(high * low, 0.5) - vwap, subindustry) + group_rank(sales / assets, subindustry)` |
| 21 | B_a41_yield | 8 | 0.02 | SUB | `group_rank(power(high * low, 0.5) - vwap, subindustry) + group_rank(sales / cap, subindustry)` |
| 22 | B_a41_cfoa | 8 | 0.02 | SUB | `group_rank(power(high * low, 0.5) - vwap, subindustry) + group_rank(cashflow_op / assets, subindustry)` |
| 23 | B_a41_bm | 8 | 0.02 | SUB | `group_rank(power(high * low, 0.5) - vwap, subindustry) + group_rank(equity / cap, subindustry)` |
| 24 | B_a5_eff | 8 | 0.02 | SUB | `group_rank(open - ts_sum(vwap, 10) / 10, subindustry) + group_rank(sales / assets, subindustry)` |
| 25 | B_a5_yield | 8 | 0.02 | SUB | `group_rank(open - ts_sum(vwap, 10) / 10, subindustry) + group_rank(sales / cap, subindustry)` |
| 26 | B_a5_cfoa | 8 | 0.02 | SUB | `group_rank(open - ts_sum(vwap, 10) / 10, subindustry) + group_rank(cashflow_op / assets, subindustry)` |
| 27 | B_a5_bm | 8 | 0.02 | SUB | `group_rank(open - ts_sum(vwap, 10) / 10, subindustry) + group_rank(equity / cap, subindustry)` |
| 28 | B_a18_eff | 8 | 0.02 | SUB | `group_rank(-(ts_std_dev(abs(close - open), 5) + (close - open) + ts_corr(close, open, 10)), subindustry) + group_rank(sales / assets, subindustry)` |
| 29 | B_a18_yield | 8 | 0.02 | SUB | `group_rank(-(ts_std_dev(abs(close - open), 5) + (close - open) + ts_corr(close, open, 10)), subindustry) + group_rank(sales / cap, subindustry)` |
| 30 | B_a18_cfoa | 8 | 0.02 | SUB | `group_rank(-(ts_std_dev(abs(close - open), 5) + (close - open) + ts_corr(close, open, 10)), subindustry) + group_rank(cashflow_op / assets, subindustry)` |
| 31 | B_a18_bm | 8 | 0.02 | SUB | `group_rank(-(ts_std_dev(abs(close - open), 5) + (close - open) + ts_corr(close, open, 10)), subindustry) + group_rank(equity / cap, subindustry)` |
| 32 | R_rev5_eff | 8 | 0.02 | SUB | `group_rank(-ts_delta(close, 5), subindustry) + group_rank(sales / assets, subindustry)` |
| 33 | R_rev5_yield | 8 | 0.02 | SUB | `group_rank(-ts_delta(close, 5), subindustry) + group_rank(sales / cap, subindustry)` |
| 34 | R_rev5_cfoy | 8 | 0.02 | SUB | `group_rank(-ts_delta(close, 5), subindustry) + group_rank(cashflow_op / cap, subindustry)` |
| 35 | R_rev10_eff | 8 | 0.02 | SUB | `group_rank(-ts_delta(close, 10), subindustry) + group_rank(sales / assets, subindustry)` |
| 36 | R_rev10_yield | 8 | 0.02 | SUB | `group_rank(-ts_delta(close, 10), subindustry) + group_rank(sales / cap, subindustry)` |
| 37 | R_rev10_cfoy | 8 | 0.02 | SUB | `group_rank(-ts_delta(close, 10), subindustry) + group_rank(cashflow_op / cap, subindustry)` |
| 38 | R_rev15_eff | 8 | 0.02 | SUB | `group_rank(-ts_delta(close, 15), subindustry) + group_rank(sales / assets, subindustry)` |
| 39 | R_rev15_yield | 8 | 0.02 | SUB | `group_rank(-ts_delta(close, 15), subindustry) + group_rank(sales / cap, subindustry)` |
| 40 | R_rev15_cfoy | 8 | 0.02 | SUB | `group_rank(-ts_delta(close, 15), subindustry) + group_rank(cashflow_op / cap, subindustry)` |
| 41 | R_rev20_eff | 8 | 0.02 | SUB | `group_rank(-ts_delta(close, 20), subindustry) + group_rank(sales / assets, subindustry)` |
| 42 | R_rev20_yield | 8 | 0.02 | SUB | `group_rank(-ts_delta(close, 20), subindustry) + group_rank(sales / cap, subindustry)` |
| 43 | R_rev20_cfoy | 8 | 0.02 | SUB | `group_rank(-ts_delta(close, 20), subindustry) + group_rank(cashflow_op / cap, subindustry)` |
| 44 | R_vrev10_eff | 8 | 0.02 | SUB | `group_rank(-ts_delta(close, 10) / ts_std_dev(returns, 20), subindustry) + group_rank(sales / assets, subindustry)` |
| 45 | R_vrev10_yield | 8 | 0.02 | SUB | `group_rank(-ts_delta(close, 10) / ts_std_dev(returns, 20), subindustry) + group_rank(sales / cap, subindustry)` |
| 46 | R_vrev10_cfoy | 8 | 0.02 | SUB | `group_rank(-ts_delta(close, 10) / ts_std_dev(returns, 20), subindustry) + group_rank(cashflow_op / cap, subindustry)` |
| 47 | R_vrev20_eff | 8 | 0.02 | SUB | `group_rank(-ts_delta(close, 20) / ts_std_dev(returns, 20), subindustry) + group_rank(sales / assets, subindustry)` |
| 48 | R_vrev20_yield | 8 | 0.02 | SUB | `group_rank(-ts_delta(close, 20) / ts_std_dev(returns, 20), subindustry) + group_rank(sales / cap, subindustry)` |
| 49 | R_vrev20_cfoy | 8 | 0.02 | SUB | `group_rank(-ts_delta(close, 20) / ts_std_dev(returns, 20), subindustry) + group_rank(cashflow_op / cap, subindustry)` |
| 50 | IV_ivmom60_eff | 16 | 0.02 | SUB | `group_rank(ts_delta(ts_backfill(implied_volatility_call_60, 250), 20), subindustry) + group_rank(sales / assets, subindustry)` |
| 51 | IV_ivmom60_yield | 16 | 0.02 | SUB | `group_rank(ts_delta(ts_backfill(implied_volatility_call_60, 250), 20), subindustry) + group_rank(sales / cap, subindustry)` |
| 52 | IV_ivmom90_eff | 16 | 0.02 | SUB | `group_rank(ts_delta(ts_backfill(implied_volatility_call_90, 250), 30), subindustry) + group_rank(sales / assets, subindustry)` |
| 53 | IV_ivmom90_yield | 16 | 0.02 | SUB | `group_rank(ts_delta(ts_backfill(implied_volatility_call_90, 250), 30), subindustry) + group_rank(sales / cap, subindustry)` |
| 54 | IV_ivmom120_eff | 16 | 0.02 | SUB | `group_rank(ts_delta(ts_backfill(implied_volatility_call_120, 250), 40), subindustry) + group_rank(sales / assets, subindustry)` |
| 55 | IV_ivmom120_yield | 16 | 0.02 | SUB | `group_rank(ts_delta(ts_backfill(implied_volatility_call_120, 250), 40), subindustry) + group_rank(sales / cap, subindustry)` |
| 56 | wq101_2 | 12 | 0.05 | SUB | `-ts_corr(rank(ts_delta(log(volume), 2)), rank((close - open) / open), 6)` |
| 57 | wq101_3 | 12 | 0.05 | SUB | `-ts_corr(rank(open), rank(volume), 10)` |
| 58 | wq101_4 | 12 | 0.05 | SUB | `-ts_rank(rank(low), 9)` |
| 59 | wq101_5 | 12 | 0.05 | SUB | `rank(open - ts_sum(vwap, 10) / 10) * (-abs(rank(close - vwap)))` |
| 60 | wq101_6 | 12 | 0.05 | SUB | `-ts_corr(open, volume, 10)` |
| 61 | wq101_8 | 12 | 0.05 | SUB | `-rank((ts_sum(open, 5) * ts_sum(returns, 5)) - ts_delay(ts_sum(open, 5) * ts_sum(returns, 5), 10))` |
| 62 | wq101_12 | 12 | 0.05 | SUB | `sign(ts_delta(volume, 1)) * (-ts_delta(close, 1))` |
| 63 | wq101_13 | 12 | 0.05 | SUB | `-rank(ts_covariance(rank(close), rank(volume), 5))` |
| 64 | wq101_14 | 12 | 0.05 | SUB | `-rank(ts_delta(returns, 3)) * ts_corr(open, volume, 10)` |
| 65 | wq101_16 | 12 | 0.05 | SUB | `-rank(ts_covariance(rank(high), rank(volume), 5))` |
| 66 | wq101_18 | 12 | 0.05 | SUB | `-rank(ts_std_dev(abs(close - open), 5) + (close - open) + ts_corr(close, open, 10))` |
| 67 | wq101_19 | 12 | 0.05 | SUB | `-sign((close - ts_delay(close, 7)) + ts_delta(close, 7)) * (1 + rank(1 + ts_sum(returns, 250)))` |
| 68 | wq101_33 | 12 | 0.05 | SUB | `rank(open / close - 1)` |
| 69 | wq101_34 | 12 | 0.05 | SUB | `rank(2 - rank(ts_std_dev(returns, 2) / ts_std_dev(returns, 5)) - rank(ts_delta(close, 1)))` |
| 70 | wq101_35 | 12 | 0.05 | SUB | `ts_rank(volume, 32) * (1 - ts_rank(close + high - low, 16)) * (1 - ts_rank(returns, 32))` |
| 71 | wq101_41 | 12 | 0.05 | SUB | `power(high * low, 0.5) - vwap` |
| 72 | wq101_42 | 12 | 0.05 | SUB | `rank(vwap - close) / rank(vwap + close)` |
| 73 | wq101_43 | 12 | 0.05 | SUB | `ts_rank(volume / adv20, 20) * ts_rank(-ts_delta(close, 7), 8)` |
| 74 | wq101_44 | 12 | 0.05 | SUB | `-ts_corr(high, rank(volume), 5)` |
| 75 | wq101_45 | 12 | 0.05 | SUB | `-(rank(ts_sum(ts_delay(close, 5), 20) / 20) * ts_corr(close, volume, 2) * rank(ts_corr(ts_sum(close, 5), ts_sum(close, 20), 2)))` |
| 76 | wq101_53 | 12 | 0.05 | SUB | `-ts_delta(((close - low) - (high - close)) / (close - low), 9)` |
| 77 | wq101_54 | 12 | 0.05 | SUB | `-(low - close) * power(open, 5) / ((low - high) * power(close, 5))` |
| 78 | wq101_101 | 12 | 0.05 | SUB | `(close - open) / ((high - low) + 0.001)` |
| 79 | wq101_26 | 12 | 0.05 | SUB | `-ts_max(ts_corr(ts_rank(volume, 5), ts_rank(high, 5), 5), 3)` |
| 80 | wq101_52 | 12 | 0.05 | SUB | `(-ts_delta(ts_min(low, 5), 5)) * rank((ts_sum(returns, 240) - ts_sum(returns, 20)) / 220) * ts_rank(volume, 5)` |
| 81 | wq101_55 | 12 | 0.05 | SUB | `-ts_corr(rank((close - ts_min(low, 12)) / (ts_max(high, 12) - ts_min(low, 12))), rank(volume), 6)` |
| 82 | wq101_60 | 12 | 0.05 | SUB | `-(2 * scale(rank(((close - low) - (high - close)) / (high - low) * volume)) - scale(rank(ts_arg_max(close, 10))))` |
| 83 | V_value_eff | 4 | 0.08 | SUB | `group_rank(sales / cap, subindustry) + group_rank(sales / assets, subindustry)` |
| 84 | V_triple | 4 | 0.08 | SUB | `group_rank(sales / cap, subindustry) + group_rank(sales / assets, subindustry) + group_rank(cashflow_op / cap, subindustry)` |
| 85 | V_eff_w | 4 | 0.08 | SUB | `2 * group_rank(sales / assets, subindustry) + group_rank(sales / cap, subindustry)` |
| 86 | V_roa | 4 | 0.08 | SUB | `group_rank(ebit / assets, subindustry)` |
| 87 | V_lev | 4 | 0.08 | SUB | `-group_rank(liabilities / assets, subindustry)` |
| 88 | V_accrual | 5 | 0.03 | SUB | `-group_rank((net_income_adjusted - cash_flow_from_operations) / assets, subindustry)` |
| 89 | P_rev5 | 12 | 0.05 | SUB | `group_rank(-ts_delta(close, 5), subindustry)` |
| 90 | P_rev10 | 12 | 0.05 | SUB | `group_rank(-ts_delta(close, 10), subindustry)` |
| 91 | P_vrev10 | 12 | 0.05 | SUB | `group_rank(-ts_delta(close, 10) / ts_std_dev(returns, 20), subindustry)` |

## 카테고리
- **W1~W7**: 검증된 우승 레시피(작성자 계정서 ACTIVE 제출됨) — 최우선
- **B_**: 인트라데이/WQ101 드라이버 × 펀더멘털 블렌드
- **R_**: 가격 리버전(5~20일) × 펀더멘털
- **IV_**: 옵션 IV모멘텀(backfill) × 펀더멘털
- **wq101_**: WorldQuant 101 공개 알파 원본
- **V_**: 순수 밸류/퀄리티 조합
- **P_**: 순수 리버전(heavy decay)

연산자/데이터 출처: WorldQuant 101 Formulaic Alphas (공개). 베껴서 등록 허용됨.