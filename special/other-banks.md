# 其他特殊 bank 結構與現況

來源：2026-12-31 字詞庫規則整理（見 `docs/rules.md` 第 3 節）與遊戲生成器
`build_zh_tw_pack.py` 的 `SPECIAL_FAMILIES` / `DRILL_BANKS`。

| group | bank | 筆數/bank | 現況 |
|---|---|---|---|
| 2 | ZE00L101–L110（10 bank，3 行組，用途未明） | 3 | placeholder（主池 2 字詞） |
| 4 | ZE02L101（用途未明） | 75 | placeholder（2 字詞） |
| 5 | ZE03L101 tricky 難詞（Original alien dictionary 亦用 group 5） | 120 | placeholder（3–5 字詞） |
| — | SHORT | 41 | 主池短詞切片（low[26:67]），非專門設計 |
| — | ABBREVIATIONS | 60 | 主池短詞切片（low[67:127]） |
| — | HOME_KEYS / NUMBER_KEYS / ZERO_KEY / SYMBOL_KEYS | 2 / 9 / 1 / 9 | 主池短詞切片（low[127:148]） |
| — | STAFF_A / STAFF_B | — | 缺席，fallback 英文 staff 名 |

placeholder = 生成器以主詞池詞隨機（固定種子）填滿同筆數、bank header 標
placeholder，避免 IME 模式 fallback 到不可打的英文。結構正確、內容無意義。
本 repo 只收錄真詞與結構，不收錄 placeholder 隨機詞。
