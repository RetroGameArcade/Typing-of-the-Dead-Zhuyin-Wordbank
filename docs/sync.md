# 生成器同步說明

## 現況（2026-12-31）

遊戲 repo [RetroGameArcade/Typing-of-the-Dead-Zhuyin](https://github.com/RetroGameArcade/Typing-of-the-Dead-Zhuyin)
的生成器 `tools/build_zh_tw_pack.py` 目前讀遊戲 repo 內的
`dict/zh-TW/pool.txt` 與 `dict/zh-TW/special.txt`，產出
`lang/zh-TW.{bank,lang,atlas,map,keys,toml}`：

- 主詞池 14 個書寫級別（010–180）展開成 20 個 Z000 bank
  （100/110、120/130、140/150、160/170、180/190/200 共用內容）。
- 特殊 bank：`special.txt` 有真詞的 bank 用真詞，其餘以主詞池固定種子隨機
  placeholder 填滿同筆數（header 標 placeholder）。
- KEYS 49 詞目前寫死在生成器的 `keys_words`；SHORT/ABBREVIATIONS 等
  builtin bank 是主池短詞切片；STAFF_A/B 缺席、fallback 英文。
- measure 固定 30×字數；atlas 收詞表字 + 注音符號 + Big5 常用字集。

## 本 repo 與遊戲 repo 的同步方式（本批只寫說明與骨架，不改遊戲 repo）

1. 詞表正本在本 repo：`pool/pool.txt` 與 `special/*.txt`（真詞區塊）。
2. 用骨架腳本把詞表寫回遊戲 repo：
   `python3 tools/sync_to_game.py --game-repo <todi18n-work 路徑> --apply`
   （預設 dry-run；`special/keys.txt`、`special/drill.txt` 不同步，原因見腳本說明。）
3. 在遊戲 repo 執行 `python3 tools/build_zh_tw_pack.py` 產出 `lang/zh-TW.*`，
   生成結果 commit 回遊戲 repo（可重現、離線可建）。
4. 遊戲 Release 註明所用詞庫版本（本 repo 的 tag / commit）。

## 未來待辦（需改遊戲生成器，不在本批）

- 生成器改讀本 repo 路徑（或以 git submodule 掛入遊戲 repo），省去複製步驟。
- KEYS 改讀 `special/keys.txt`；drill 有真詞後改讀 `special/drill.txt`。
- 注音難度分（注音鍵數＋候選競爭＋字頻）由工具計算後寫入產出，不手填詞表。
