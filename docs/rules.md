# 字詞庫規則

> 來源：2026-12-31 字詞庫規則整理（`wordbank-rules-整理.md`），由遊戲程式碼、
> 生成器 `build_zh_tw_pack.py` 與當時詞表盤點而來；本檔為其改寫版，內容以該日為準。
> 誠實標籤：【原版】=上游逆向原版資料/邏輯；【我們】=注音版新增；【未知】=需實機或上游文件確認。

來源：`hidden_files/todi18n-work/` 程式碼（基底上游 82c10ab＋我們的 6 commit）、
`tools/build_zh_tw_pack.py`、`dict/zh-TW/pool.txt`、`dict/zh-TW/special.txt`。
誠實標籤：【原版】=上游逆向原版資料/邏輯；【我們】=注音版新增；【未知】=程式碼看不出、需實機或上游文件確認。

## 1. 主詞池（group 0，Z000）

- 【原版】20 個 level bank：Z000L010–L200（level 1–20）。每隻敵人出現時，場景給
  selector 值，經 `TypingWordBankLevel()` 換算 level：selector×scale（scale 預設 0.1，
  Very Easy/Easy 再 ×0.6/0.8），再依 dynamicRank（0–15，原版自適應難度，玩家打得好
  升、受傷降）加減偏移（低段加減 5–25、高段乘 0.6–1.5 倍調整），夾在場景給的
  min/max 內，換算成 level 0–19（0 = SHORT bank）。
  → 章節越後、敵人越強 selector 越大；同一章內也會因 dynamicRank 浮動。
  逐章 selector 數值散在各場景程式碼，未逐一盤點【部分未知】。
- 【我們】詞表只寫 14 級（010–180），100/110、120/130、140/150、160/170、
  180/190/200 同內容共用（生成器 LEVEL_BANKS）。共 3,032 詞，每級 215–221 詞。
  分類：日常 1,599、成語 772、諧音 388、迷因 273。詞長 2–5 字
  （2 字 684、3 字 502、4 字 1,457、5 字 389），無標點、無重複、同級避免前綴關係。
- 【我們】級別內容走向（pool.txt 段落註解）：L010–020 二字日常 → L030 日常＋少量
  迷因諧音 → L040 台灣食物夜市 → L050 家電/3C/交通/學校/工作 → L060 場所/職業 →
  L070 地名/節慶 → L080 成語＋諧音吉祥話 → L090–100 典故成語 → L120–180 成語＋
  諧音吉祥話為主。注意：高級別目前以成語/吉祥話為主，詞長偏 4 字，注音難度未分級。
- 【原版】measure（原版每詞難度權重，影響分數與非 IME RANK）：我們生成器固定
  30×字數。分數：measure ≤20/30/50/70/100/120/150 → 10/12/15/17/20/25/30 分，
  以上 35 分（typing_rules.cpp TypingBasePoints）。即 2 字 15 分、3 字 17 分、
  4 字 20 分、5 字 25 分。

## 2. 出詞規則

- 【原版】首字衝突檢查：場上未完成的敵人首字（cell）相同者不抽（assignWord
  available）。我們 cell = 'a'+碼點%26，同首字必同 cell，所以同首字敵人不會同時
  出現；不同首字也可能撞 cell（1/26）被多擋一層，影響小。
- 【原版】recent-16：最近 16 個抽過的索引避開（randomWordIndex，最多試 16 次）。
- 【我們】同章不重複（ime_commit 限定，Batch 2b）：本章出現過的詞跨 bank/level
  不再抽；候選耗盡時放寬為最久未用者。Drill 特殊鍵模式除外。
- 【原版】敵人 flags 決定詞型：oneKey/投射物 → KEYS bank；0x20 → SHORT；
  0x1C0 → ABBREVIATIONS；另有 authored 索引範圍（flags 0x40 只抽前 29、
  0x80 抽 28–45、0x100 抽 44 以後等）——bank 內詞序有意義，前段較簡單
  【原版設計；我們的詞表未依此排序，屬已知落差】。
- 【原版】Original 模式 genre dictionary（group 7）：依序出詞不隨機；alien
  dictionary 改 group 5。Bonus bank levels 依章節分 early（1–3 章）/late 兩組
  （typing_words.cpp kBonusBanksEarly/Late，group 7 的 level 清單）。

## 3. 特殊 bank（group 1–10）與目前狀態

| group | bank | 原版用途【原版】 | 筆數/bank | 我們目前狀態 |
|---|---|---|---|---|
| 1 | ZB01L101/201/202/301 | 章節 BOSS 名/台詞（3 行） | 3 | 真詞但占位內容（「第一章魔王/殭屍博士/打倒他吧」四 bank 幾乎同文） |
| 2 | ZE00L101–110 | 3 行組（用途未明【未知】） | 3 | placeholder（主池隨機 2 字詞） |
| 3 | ZE01L101–198 | 問答 quiz：1 問題＋8 正解＋10 錯解 | 19 | 僅 L101 真詞（水果題），其餘 97 bank placeholder |
| 4 | ZE02L101 | 75 筆（tricky 前身？生成器註解 group4=ZE02，未命名【未知】） | 75 | placeholder（2 字詞） |
| 5 | ZE03L101 | tricky 難詞 120 筆；Original alien dictionary 亦用 group 5 | 120 | placeholder（3–5 字詞） |
| 6 | ZE04L101–287 | 故事 stories：4 行一組 | 4 | 僅 L101 真詞，其餘 placeholder |
| 7 | ZE05L101–188 | sets/genre 主題組：10 行一組 | 10 | 僅 L101 真詞（台灣小吃組），其餘 placeholder；Original genre 依序出 |
| 8 | ZE06L101–175 | 選擇 choices：1 問題＋3 選項（flags 0/1/2） | 4 | 僅 L101 真詞，其餘 placeholder |
| 9/10 | ZE07L101/102/201/202 | Drill 課程詞 | 209/209/239/239 | 全 placeholder（2–3 字詞） |
| — | KEYS | oneKey/投射物反應事件 | 49【我們】 | 真詞：單字反應/動詞＋二字反應詞（Batch 2b） |
| — | SHORT/ABBREVIATIONS/HOME/NUMBER/ZERO/SYMBOL | 短詞/縮寫/鍵位教學 | 41/60/2/9/1/9 | 主池短詞切片（low[26:148]），非專門設計 |
| — | STAFF_A/B | 製作名單 | — | 缺席，fallback 英文 staff 名 |

placeholder = 生成器以主池詞隨機填滿同筆數、bank header 標 placeholder，
避免 IME 模式 fallback 到不可打的英文。結構正確、內容無意義（問答的正/錯解
是隨機詞，答對答錯無從判斷——quiz BOSS 實際體驗【未知，需實機】）。

Tutorial：上游有獨立教學流程（world_tutorial.cpp，鍵位/手指教學），詞彙走
Drill/builtin bank，非獨立詞庫；注音版 Tutorial 體驗未專門驗證【未知】。

## 4. 判定 / RANK / MISS 規則（現行）

- 【我們】逐字判定：commit 漢字逐字比對，140ms 節奏逐字消失；首字鎖定目標
  （多敵人時第一個正確字決定打誰）；錯字（含首字）= MISS 斷 combo，該段
  commit 後續字作廢、需重打剩餘。
- 【我們】RANK（IME）：組字時間（PC：第一個 composition 事件起算；手機 Gboard
  無事件，用題目出現扣 allowance 1.8s、新段 0.3s 估算）除以字數，
  A ≤0.8、B ≤1.05、C ≤1.3、D ≤1.6 秒/字，否則 E。MISS 罰秒 +0.5s 計入。
  RANK 加分 A35/B20/C15/D10/E5【原版分數表】。單字/投射物不評 RANK（10 分）。
- 【原版】dynamicRank 0–15 自適應：影響出詞 level（上節），與 RANK A–E 不同系統。
- 注音難度因素目前**未納入**：分級只看主題/詞長，未算注音鍵數、候選字競爭
  （同音字多寡）、多音字、罕用字。詞表也無注音欄位。這是字詞庫最佳化的主軸。

## 5. 字詞庫 repo 設計建議

- 定位：獨立 repo（如 RetroGameArcade/Typing-of-the-Dead-Zhuyin-Words），詞表是
  主角、程式只是生成器；遊戲 repo 以 git submodule 或建置時抓取同步。
- 目錄：`pool/`（依級別或分類分檔）、`special/`（boss/quiz/stories/sets/choices/
  drill 各一檔）、`tools/`（驗證＋生成）、`docs/`（規則表＝本文件、投稿指南）。
- 格式：沿用現行純文字一行一詞（好改、好 review），加欄位需謹慎：
  建議 `級別 分類 詞 [注音] [標籤]`，注音欄可由工具自動產生供校對多音字，
  人工只標例外。特殊 bank 沿用 `[bank]` 區塊格式並註明結構（問答 1+8+10 等）。
- 分級欄位：級別（010–180）＋分類（日常/成語/迷因/諧音）＋未來難度分
  （注音鍵數＋候選競爭＋字頻，工具計算、寫入產出而非手填）。
- 驗證（CI 或本機腳本）：詞長 2–5、無重複、無標點、同級前綴衝突、
  每級 ≥200、特殊 bank 筆數結構、字形圖集覆蓋（Big5 常用字外需警告）。
- 投稿流程：Issue 模板（加詞/改詞/新問答題）＋ PR 改詞表，維護者 review
  尺度與台灣用語；版本以 tag 標記，遊戲 Release 註明詞庫版本。
- 同步生成：`build_zh_tw_pack.py` 改讀 repo 路徑，產出 lang/zh-TW.*；
  生成結果 commit 回遊戲 repo（可重現、離線可建）。
- 優先序建議：先補 quiz/stories/choices 真內容（placeholder 最傷體驗），
  再 BOSS 台詞、Drill 課程詞，最後注音難度分級重排主池。
