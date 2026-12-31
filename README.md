# The Typing of the Dead 繁體注音選字版 — 字詞庫

《The Typing of the Dead》繁體注音選字版的字詞庫獨立 repo：詞表是主角，
程式只是驗證與同步工具。玩家用系統注音輸入法（微軟新注音、Gboard 等）
選字打殭屍，題目就是這裡的詞。

- 遊戲本體：[RetroGameArcade/Typing-of-the-Dead-Zhuyin](https://github.com/RetroGameArcade/Typing-of-the-Dead-Zhuyin)
  （本 repo 只放詞表與文件，不含任何遊戲資料、BIOS 或原版素材。）
- 規則全整理：[`docs/rules.md`](docs/rules.md)（出詞、特殊 bank、RANK/MISS 規則）
- 生成器同步：[`docs/sync.md`](docs/sync.md)

## 現況（2026-12-31，Batch 2b 詞表）

主詞池共 **3,032 詞**：日常 1,599、成語 772、諧音 388、迷因 273；
14 個書寫級別（010–180），每級 215–221 詞，詞長 2–5 字。
特殊 bank 僅 boss（占位台詞）與 quiz/stories/sets/choices 的 L101 為真詞，
其餘為生成器 placeholder——補真內容是後續批次，結構與現況見 `special/`。

## 目錄

```
pool/pool.txt            主詞池正本，一行一詞，格式「級別 分類 詞」
pool/by-level/L*.txt     依級別檢視（產生檔，勿直接編輯）
pool/by-category/*.txt   依分類檢視（產生檔，勿直接編輯）
special/boss.txt         BOSS 台詞（ZB01，每 bank 3 行）
special/quiz.txt         問答（ZE01，19 行 = 1 問題 + 8 正解 + 10 錯解）
special/stories.txt      故事（ZE04，4 行一組）
special/sets.txt         主題組（ZE05，10 行一組）
special/choices.txt      選擇題（ZE06，4 行 = 1 問題 + 3 選項）
special/drill.txt        Drill 課程詞（ZE07，目前全 placeholder）
special/keys.txt         反應事件詞（KEYS 49 詞，目前寫死在生成器）
special/other-banks.md   其他特殊 bank 結構與現況
tools/validate.py        詞表驗證（投稿/PR 前先跑）
tools/sync_to_game.py    同步到遊戲 repo 的骨架腳本
docs/rules.md            字詞庫規則
docs/sync.md             生成器同步說明
```

格式說明：主詞池採「級別 分類 詞」一行一詞（級別 010–180、分類
日常/成語/諧音/迷因），與遊戲生成器現行格式相同，好改、好 review。
`by-level/`、`by-category/` 是同一份正本的檢視，改詞只改 `pool/pool.txt`。

## 投稿方式

- 加詞/改詞/新問答題：開 Issue（有模板）或直接 PR 改詞表，見
  [`CONTRIBUTING.md`](CONTRIBUTING.md)。
- 尺度：日常詞、成語、迷因、台灣諧音梗（含故意換同音字的吉祥話）都歡迎；
  保持乾淨尺度——不用髒話、性暗示、歧視或攻擊性用語，迷因以台灣玩家
  看得懂、過幾年不過時為原則。
- 詞長 2–5 字、無標點、同級避免一詞為另一詞前綴；PR 前跑
  `python3 tools/validate.py`。

## 授權

詞表與文件採 MIT 授權（見 [`LICENSE`](LICENSE)）。本 repo 不含任何
SEGA 遊戲資料或素材；《The Typing of the Dead》為 SEGA 商標，
本專案為非官方粉絲作品。
