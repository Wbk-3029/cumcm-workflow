# -*- coding: utf-8 -*-
"""数模竞赛交付验证脚本: 检查论文 docx 的国赛格式 + AI 合规项。

用法: python verify_paper.py 论文.docx [AI详情.pdf路径]
输出: 每项 ✓/✗, 任一 ✗ 需修复后再交付。

检查项:
  1. 图片嵌入 (word/media/ 非空 + <w:drawing> 计数) —— pandoc 相对路径坑
  2. 公式 OMML (<m:oMath>)
  3. 三线表 (tblBorders 顶/底线 sz=24, 无竖线)
  4. 分页符 (摘要独立页)
  5. 页边距 1417 twips (2.5cm)
  6. AI 工具使用声明在参考文献之前
  7. 无乱码 (无 \ufffd, 无 ``` 残留)
  8. 参考文献存在
"""
import sys, re, zipfile

def check_docx(path):
    ok = True
    with zipfile.ZipFile(path) as z:
        doc = z.read("word/document.xml").decode("utf-8")
        media = [n for n in z.namelist() if n.startswith("word/media/")]
    text = re.sub(r"<[^>]+>", "", doc)

    n_img = len(re.findall(r"<w:drawing>", doc))
    print(f"[{'✓' if media and n_img else '✗'}] 图片嵌入: {n_img} 张, media {len(media)} 个")
    if not media or not n_img: ok = False

    n_omml = len(re.findall(r"<m:oMath>", doc))
    print(f"[{'✓' if n_omml else '✗'}] OMML 公式: {n_omml} 个")
    if not n_omml: ok = False

    tbls = re.findall(r"<w:tbl>.*?</w:tbl>", doc, re.DOTALL)
    good = sum(1 for t in tbls if 'w:top w:val="single" w:sz="24"' in t and 'w:bottom w:val="single" w:sz="24"' in t)
    print(f"[{'✓' if good == len(tbls) else '✗'}] 三线表: {good}/{len(tbls)}")
    if good != len(tbls): ok = False

    npg = len(re.findall(r'<w:br w:type="page"', doc))
    print(f"[{'✓' if npg else '✗'}] 摘要独立页分页符: {npg}")
    if not npg: ok = False

    pg = re.search(r'<w:pgMar[^/]*/>', doc)
    has_margin = bool(pg) and "1417" in pg.group(0)
    print(f"[{'✓' if has_margin else '✗'}] 页边距 2.5cm (1417 twips)")
    if not has_margin: ok = False

    pos_ai = text.find("AI 工具使用声明")
    pos_ref = text.find("参考文献")
    ai_ok = pos_ai != -1 and (pos_ref == -1 or pos_ai < pos_ref)
    print(f"[{'✓' if ai_ok else '✗'}] AI 声明在参考文献之前")
    if not ai_ok: ok = False

    bad = [b for b in ["\ufffd", "```"] if b in text]
    print(f"[{'✓' if not bad else '✗'}] 无乱码残留: {bad if bad else 'OK'}")
    if bad: ok = False

    print(f"[{'✓' if '参考文献' in text else '✗'}] 参考文献存在")
    if "参考文献" not in text: ok = False

    return ok

def check_pdf(path):
    """AI 详情 PDF 四要素检查 (用 pypdf 文本层)。"""
    try:
        from pypdf import PdfReader
    except ImportError:
        print("[✗] pypdf 未安装 (pip install pypdf)")
        return False
    t = "\n".join(p.extract_text() or "" for p in PdfReader(path).pages)
    items = {
        "工具名称": "所用 AI 工具名称" in t or "工具名称" in t,
        "用途环节": "具体使用目的和环节" in t or "使用目的" in t,
        "提示方式": "主要提示方式" in t or "提示方式" in t,
        "采纳核验": "采纳、人工修改和核验" in t or "人工修改" in t,
    }
    all_ok = True
    for k, v in items.items():
        print(f"[{'✓' if v else '✗'}] AI 详情四要素 - {k}")
        if not v: all_ok = False
    return all_ok

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("用法: python verify_paper.py 论文.docx [AI详情.pdf]")
        sys.exit(1)
    ok = check_docx(sys.argv[1])
    if len(sys.argv) > 2:
        ok = check_pdf(sys.argv[2]) and ok
    print("\n结论:", "✅ 全部通过" if ok else "❌ 有项未过, 修复后再交付")
    sys.exit(0 if ok else 1)
