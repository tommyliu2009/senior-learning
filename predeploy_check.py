#!/usr/bin/env python3
"""部署前防呆：不得有舊公司名、個人姓名、LINE 連結、.pdf 連結；須有 GA4 與三行廣告；CNAME 正確。"""
import glob, os, sys
d = sys.argv[1] if len(sys.argv) > 1 else "."
errs = []
BAN = ["仁禾管理顧問", "劉靜渡", "line.me", "LINE 官方帳號", ".pdf", "PDF", "pdf"]
for p in glob.glob(os.path.join(d, "**", "*"), recursive=True):
    if not os.path.isfile(p) or "/.git/" in p or "/research/" in p or os.path.basename(p).startswith("shot_") or not p.endswith((".html", ".txt", ".xml", ".json", ".svg")):
        continue
    t = open(p, encoding="utf-8", errors="ignore").read()
    for b in BAN:
        if b in t:
            errs.append(f"{os.path.relpath(p, d)}: 含「{b}」")
    if "<\\/script>" in t:
        errs.append(f"{p}: script 結尾被跳脫")
idx = open(os.path.join(d, "index.html"), encoding="utf-8").read()
if "G-7374EDFKBH" not in idx: errs.append("缺少 GA4")
if '仁禾資訊管理<br><a href="mailto:tommyliu2009@gmail.com">tommyliu2009@gmail.com</a><br>Line 帳號: tommyliu2009' not in idx: errs.append("缺少三行廣告")
if "維護：仁禾資訊管理" not in idx: errs.append("缺少維護署名")
if open(os.path.join(d, "CNAME")).read().strip() != "web33.subsidyking.tw": errs.append("CNAME 錯誤")
if errs:
    print("\n".join(errs)); sys.exit(1)
print("部署前檢查通過")
