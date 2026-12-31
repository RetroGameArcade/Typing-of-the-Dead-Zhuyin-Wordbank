#!/usr/bin/env python3
"""驗證字詞庫：主詞池 + 特殊 bank 結構。

用法：python3 tools/validate.py [--strict]
檢查（錯誤，exit 1）：詞長 2-5、無重複、無標點/空白/非漢字、同級前綴衝突、
每級 >=200、級別/分類合法、特殊 bank 筆數結構、by-level/by-category 檢視與正本一致。
警告（不擋，--strict 時擋）：圖集覆蓋——以 Big5 常用字集（A440-C67E，與遊戲
生成器 build_zh_tw_pack.py 追加進 atlas 的字集相同）檢查；不在字集內的字
仍會因出現在詞表而被生成器收進 atlas，但玩家組字時的同音候選字可能顯示 □，
且多半是罕用字，投稿時請斟酌。
"""
import argparse, collections, pathlib, re, sys
ROOT = pathlib.Path(__file__).resolve().parent.parent
LEVELS = ["010","020","030","040","050","060","070","080","090","100","120","140","160","180"]
CATS = ["日常","成語","諧音","迷因"]
# 特殊 bank 真詞筆數結構：bank 前綴 -> 每 bank 筆數
SPECIAL_COUNT = {"ZB01":3, "ZE01":19, "ZE04":4, "ZE05":10, "ZE06":4, "KEYS":49}
errors, warnings = [], []

def big5_common():
    s=set()
    for hi in range(0xA4,0xC7):
        for lo in list(range(0x40,0x7F))+list(range(0xA1,0xFF)):
            try: ch=bytes([hi,lo]).decode("big5")
            except UnicodeDecodeError: continue
            if len(ch)==1 and 0x4E00<=ord(ch)<=0x9FFF: s.add(ch)
    return s

def read_pool(path):
    rows=[]
    for n,line in enumerate(path.read_text(encoding="utf-8").splitlines(),1):
        s=line.strip()
        if not s or s.startswith("#"): continue
        p=s.split()
        if len(p)!=3:
            errors.append(f"{path.name}:{n} 格式應為「級別 分類 詞」: {s}"); continue
        rows.append((p[0],p[1],p[2],n))
    return rows

def main():
    ap=argparse.ArgumentParser(); ap.add_argument("--strict",action="store_true")
    args=ap.parse_args()
    rows=read_pool(ROOT/"pool/pool.txt")
    seen={}
    for lv,cat,w,n in rows:
        if lv not in LEVELS: errors.append(f"pool.txt:{n} 級別不合法 {lv}（{w}）")
        if cat not in CATS: errors.append(f"pool.txt:{n} 分類不合法 {cat}（{w}）")
        if not 2<=len(w)<=5: errors.append(f"pool.txt:{n} 詞長 {len(w)} 不在 2-5: {w}")
        if not re.fullmatch(r"[\u4e00-\u9fff]+",w):
            errors.append(f"pool.txt:{n} 含標點/非漢字: {w}")
        if w in seen: errors.append(f"pool.txt:{n} 重複詞 {w}（首次在第 {seen[w]} 行）")
        seen.setdefault(w,n)
    bylv=collections.defaultdict(list); bycat=collections.Counter()
    for lv,cat,w,n in rows: bylv[lv].append(w); bycat[cat]+=1
    for lv in LEVELS:
        if len(bylv[lv])<200: errors.append(f"L{lv} 只有 {len(bylv[lv])} 詞（<200）")
        ws=sorted(set(bylv[lv]))
        for a in ws:
            for b in ws:
                if a!=b and b.startswith(a):
                    errors.append(f"L{lv} 前綴衝突: {a} 為 {b} 的前綴")
    # 檢視檔一致性
    for lv in LEVELS:
        p=ROOT/f"pool/by-level/L{lv}.txt"
        if p.exists():
            view=[(a,b,c) for a,b,c,_ in read_pool(p)]
            canon=[(a,b,c) for a,b,c,_ in rows if a==lv]
            if view!=canon: errors.append(f"pool/by-level/L{lv}.txt 與 pool.txt 不一致（請重新產生檢視）")
    for cat in CATS:
        p=ROOT/f"pool/by-category/{cat}.txt"
        if p.exists():
            view=[(a,b,c) for a,b,c,_ in read_pool(p)]
            canon=[(a,b,c) for a,b,c,_ in rows if b==cat]
            if view!=canon: errors.append(f"pool/by-category/{cat}.txt 與 pool.txt 不一致（請重新產生檢視）")
    # 特殊 bank
    special_total={}
    for p in sorted((ROOT/"special").glob("*.txt")):
        banks,cur={},None
        for line in p.read_text(encoding="utf-8").splitlines():
            s=line.strip()
            if not s or s.startswith("#"): continue
            if s.startswith("["): cur=s.strip("[]"); banks[cur]=[]
            elif cur: banks[cur].append(s)
            else: errors.append(f"special/{p.name}: bank 區塊外的詞 {s}")
        for name,words in banks.items():
            pref=name[:4] if name!="KEYS" else "KEYS"
            want=SPECIAL_COUNT.get(pref)
            if want is None: warnings.append(f"special/{p.name}: 未知 bank {name}（{len(words)} 筆）")
            elif len(words)!=want:
                errors.append(f"special/{p.name}: {name} {len(words)} 筆，應為 {want} 筆")
            if len(set(words))!=len(words):
                warnings.append(f"special/{p.name}: {name} 內有重複行")
            special_total[name]=len(words)
    # 圖集覆蓋警告（Big5 常用字）
    common=big5_common()
    outside=collections.Counter(ch for _,_,w,_ in rows for ch in w if ch not in common)
    if outside:
        warnings.append("Big5 常用字集外字元（%d 種）: %s" % (
            len(outside), " ".join(f"{c}×{n}" for c,n in outside.most_common())))
    print(f"主詞池總數: {len(rows)}")
    print("分類: " + " / ".join(f"{c} {bycat[c]}" for c in CATS))
    print("每級: " + " ".join(f"L{lv}={len(bylv[lv])}" for lv in LEVELS))
    print("詞長: " + " ".join(f"{k}字={v}" for k,v in sorted(collections.Counter(len(w) for _,_,w,_ in rows).items())))
    print("特殊 bank 真詞: " + (", ".join(f"{k}={v}" for k,v in sorted(special_total.items())) or "無"))
    for w_ in warnings: print("警告:", w_)
    for e in errors: print("錯誤:", e)
    if errors or (args.strict and warnings):
        print(f"結果: FAIL（錯誤 {len(errors)}、警告 {len(warnings)}）"); return 1
    print(f"結果: PASS（錯誤 0、警告 {len(warnings)}）"); return 0

if __name__=="__main__":
    sys.exit(main())
