#!/usr/bin/env python3
"""同步骨架：把本 repo 詞表寫入遊戲 repo 的 dict/zh-TW/，再（可選）跑生成器。

用法：
  python3 tools/sync_to_game.py --game-repo <todi18n-work 路徑> [--run-generator] [--dry-run]

對應關係：
  pool/pool.txt                -> <game>/dict/zh-TW/pool.txt（原樣複製）
  special/{boss,quiz,stories,sets,choices}.txt 的 [bank] 區塊
                               -> <game>/dict/zh-TW/special.txt（合併）
  special/keys.txt、drill.txt  -> 不同步（KEYS 目前寫死在生成器 keys_words；
                                  drill 目前由生成器 placeholder，見 docs/sync.md）
之後在遊戲 repo 執行 tools/build_zh_tw_pack.py 產出 lang/zh-TW.{bank,lang,atlas,map,keys,toml}。
本腳本預設 dry-run 只印計畫；加 --apply 才真的寫入。
"""
import argparse, pathlib, shutil, subprocess, sys
ROOT = pathlib.Path(__file__).resolve().parent.parent
SPECIAL_FILES = ["boss.txt","quiz.txt","stories.txt","sets.txt","choices.txt"]

def special_text():
    out=["# 由 wordbank repo special/*.txt 合併產生（tools/sync_to_game.py），勿手改遊戲 repo 這份。"]
    for name in SPECIAL_FILES:
        cur=False
        for line in (ROOT/"special"/name).read_text(encoding="utf-8").splitlines():
            s=line.strip()
            if s.startswith("["): cur=True; out.append(s)
            elif cur and s and not s.startswith("#"): out.append(s)
    return "\n".join(out)+"\n"

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("--game-repo",required=True,help="遊戲 repo（todi18n-work）路徑")
    ap.add_argument("--apply",action="store_true",help="真的寫入（預設 dry-run）")
    ap.add_argument("--run-generator",action="store_true",help="寫入後執行 build_zh_tw_pack.py")
    a=ap.parse_args()
    dest=pathlib.Path(a.game_repo)/"dict/zh-TW"
    plan=[(ROOT/"pool/pool.txt", dest/"pool.txt"),
          ("<special 合併>", dest/"special.txt")]
    for src,dst in plan: print(f"{'寫入' if a.apply else '[dry-run]'} {src} -> {dst}")
    if not a.apply:
        print("dry-run 結束；加 --apply 才寫入。"); return 0
    dest.mkdir(parents=True,exist_ok=True)
    shutil.copyfile(ROOT/"pool/pool.txt", dest/"pool.txt")
    (dest/"special.txt").write_text(special_text(),encoding="utf-8")
    if a.run_generator:
        r=subprocess.run([sys.executable,"tools/build_zh_tw_pack.py"],cwd=a.game_repo)
        return r.returncode
    print("完成。下一步在遊戲 repo 執行: python3 tools/build_zh_tw_pack.py")
    return 0

if __name__=="__main__":
    sys.exit(main())
