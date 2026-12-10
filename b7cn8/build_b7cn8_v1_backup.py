# -*- coding: utf-8 -*-
import os
import json
import re

ROOT = r"E:\Bài giảng elearning\b7cn8"
CACHE_PATH = os.path.join(ROOT, "phosphor_cache.json")
OUT_HTML = os.path.join(ROOT, "index.html")

with open(CACHE_PATH, "r", encoding="utf-8") as f:
    ICONS = json.load(f)


def icon(key, size=20, cls=""):
    raw = ICONS[key]
    extra = f'width="{size}" height="{size}" aria-hidden="true"'
    if cls:
        extra += f' class="{cls}"'
    return raw.replace("<svg ", f"<svg {extra} ", 1)


SLIDE_META = [
    {"n": 1, "sec": "MỞ ĐẦU", "color": "sky", "title": "Bài 7: Truyền và biến đổi chuyển động"},
    {"n": 2, "sec": "KHỞI ĐỘNG", "color": "amber", "title": "Từ bàn đạp đến bánh xe"},
    {"n": 3, "sec": "KHÁI NIỆM", "color": "sky", "title": "Bản đồ bài học & Truyền chuyển động"},
    {"n": 4, "sec": "PHẦN I · 1", "color": "mint", "title": "Truyền động ma sát (Bộ truyền động đai)"},
    {"n": 5, "sec": "PHẦN I · 1", "color": "mint", "title": "Tỉ số truyền đai & Phòng thí nghiệm ảo"},
    {"n": 6, "sec": "PHẦN I · 1", "color": "mint", "title": "Ứng dụng bộ truyền động đai"},
    {"n": 7, "sec": "PHẦN I · 2", "color": "mint", "title": "Truyền động ăn khớp (Bánh răng & Xích)"},
    {"n": 8, "sec": "PHẦN I · 2", "color": "mint", "title": "Tỉ số truyền ăn khớp & Mô phỏng xe đạp"},
    {"n": 9, "sec": "PHẦN II · 1", "color": "lavender", "title": "Cơ cấu tay quay – con trượt"},
    {"n": 10, "sec": "PHẦN II · 2", "color": "lavender", "title": "Cơ cấu tay quay – thanh lắc"},
    {"n": 11, "sec": "PHẦN III", "color": "amber", "title": "Thực hành: Tháo lắp & Tính tỉ số truyền"},
    {"n": 12, "sec": "PHIẾU HỌC TẬP", "color": "pink", "title": "Phân loại & Phiếu học tập tương tác 16:9"},
    {"n": 13, "sec": "TỔNG KẾT", "color": "sky", "title": "Mở rộng (Video), Vận dụng & Tự đánh giá"},
]

toc_items_html = "\n".join(
    f'''<button type="button" class="toc-item" data-goto="{m['n']}">
      <i class="toc-num tone-{m['color']}">{m['n']:02d}</i>
      <span class="toc-txt"><b>{m['sec']}</b><small>{m['title']}</small></span>
      <span class="toc-done" id="toc-done-{m['n']}"></span>
    </button>'''
    for m in SLIDE_META
)

dots_html = "\n".join(
    f'<button type="button" class="dot{" active" if m["n"] == 1 else ""}" data-goto="{m["n"]}" aria-label="Slide {m["n"]}: {m["title"]}" title="{m["n"]:02d}. {m["title"]}"></button>'
    for m in SLIDE_META
)

html = f"""<!DOCTYPE html>
<html lang="vi">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>Bài 7: Truyền và biến đổi chuyển động · Công nghệ 8 (KNTT)</title>
<meta name="description" content="Bài giảng E-learning Công nghệ 8 - Bài 7: Truyền và biến đổi chuyển động. Thiết kế pastel thân thiện, mô phỏng SVG tương tác, âm thanh CIT Voice Studio và tích hợp Phiếu học tập tương tác 16:9.">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E%3Crect width='64' height='64' rx='16' fill='%23DBEAFE'/%3E%3Ccircle cx='32' cy='32' r='14' fill='none' stroke='%231D4ED8' stroke-width='6'/%3E%3C/svg%3E">
<style>
:root {{
  --bg: #F4F8FD;
  --surface: #FFFFFF;
  --surface-soft: #F8FAFC;
  --ink: #191D2B;
  --muted: #475569;
  --line: #DCE5F0;
  --sky-bg: #DBEAFE; --sky-fg: #1D4ED8; --sky-bd: #BFDBFE;
  --mint-bg: #CFE8E4; --mint-fg: #0F766E; --mint-bd: #99D5CD;
  --lav-bg: #E2D4F3; --lav-fg: #6D28D9; --lav-bd: #CBB2EB;
  --amb-bg: #FFE7A7; --amb-fg: #A56E11; --amb-bd: #F7CE70;
  --pink-bg: #FAD6E8; --pink-fg: #B9467B; --pink-bd: #F3B3D3;
  --ok-bg: #DCFCE7; --ok-fg: #15803D; --ok-bd: #86EFAC;
  --bad-bg: #FEE2E2; --bad-fg: #B91C1C; --bad-bd: #FCA5A5;
  --shadow: 0 10px 28px rgba(25, 29, 43, 0.06);
  --shadow-lg: 0 18px 46px rgba(25, 29, 43, 0.14);
  --r-card: 20px;
  --r-sm: 12px;
  --font-sans: "Segoe UI", "Roboto", system-ui, -apple-system, sans-serif;
  --font-mono: "Consolas", "JetBrains Mono", ui-monospace, monospace;
}}

* {{ box-sizing: border-box; -webkit-tap-highlight-color: transparent; }}

html, body {{
  height: 100%;
  height: 100dvh;
  margin: 0;
  padding: 0;
  overflow: hidden;
  font-family: var(--font-sans);
  color: var(--ink);
  background:
    radial-gradient(900px 480px at 10% -5%, #E0EEFF 0%, transparent 65%),
    radial-gradient(800px 420px at 92% 8%, #DCF5EE 0%, transparent 60%),
    radial-gradient(700px 400px at 50% 105%, #F4E9FF 0%, transparent 60%),
    var(--bg);
}}

button, input, select {{ font-family: inherit; }}
button:focus-visible, input:focus-visible, select:focus-visible {{
  outline: 3px solid #2563EB;
  outline-offset: 2px;
}}

/* ============ SHELL ============ */
.app {{
  position: relative;
  width: 100%;
  height: 100dvh;
  display: flex;
  flex-direction: column;
  overflow: hidden;
}}

.topbar {{
  height: 50px;
  padding: 0 20px;
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 12px;
  background: rgba(255, 255, 255, 0.86);
  backdrop-filter: blur(10px);
  border-bottom: 1px solid var(--line);
  flex-shrink: 0;
  z-index: 20;
}}

.brand {{
  display: flex;
  align-items: center;
  gap: 10px;
  min-width: 0;
}}

.brand-ico {{
  width: 34px; height: 34px;
  border-radius: 11px;
  background: var(--sky-bg);
  color: var(--sky-fg);
  display: grid; place-items: center;
  flex-shrink: 0;
}}

.brand-txt {{
  display: flex; align-items: center; gap: 8px;
  font-weight: 800; font-size: 14px; color: var(--ink);
  white-space: nowrap; overflow: hidden; text-overflow: ellipsis;
}}

.stage-pill {{
  display: inline-flex; align-items: center; gap: 6px;
  padding: 5px 12px; border-radius: 999px;
  font-size: 12.5px; font-weight: 800; letter-spacing: .2px;
  white-space: nowrap;
}}

.top-actions {{
  display: flex; align-items: center; gap: 8px; flex-shrink: 0;
}}

.pill-btn {{
  display: inline-flex; align-items: center; gap: 6px;
  height: 34px; padding: 0 12px; border-radius: 999px;
  border: 1px solid var(--line); background: #fff;
  color: var(--ink); font-size: 13px; font-weight: 700;
  cursor: pointer; transition: .15s ease;
}}
.pill-btn:hover {{ background: #F1F5F9; transform: translateY(-1px); }}
.pill-btn.primary {{
  background: var(--pink-bg); color: var(--pink-fg); border-color: var(--pink-bd);
}}
.pill-btn.primary:hover {{ filter: brightness(0.97); }}

/* ============ STAGE & SLIDES ============ */
.stage {{
  position: relative;
  flex: 1;
  min-height: 0;
  overflow: hidden;
}}

.slide {{
  position: absolute;
  inset: 0;
  padding: 14px 24px 72px;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  opacity: 0;
  visibility: hidden;
  pointer-events: none;
  transform: translateY(10px) scale(0.992);
  transition: opacity .26s ease, transform .26s ease, visibility 0s linear .26s;
  overflow: hidden;
}}
.slide.active {{
  opacity: 1;
  visibility: visible;
  pointer-events: auto;
  transform: none;
  transition: opacity .28s ease, transform .28s ease, visibility 0s;
}}

.slide-inner {{
  width: 100%;
  max-width: 1220px;
  max-height: 100%;
  display: flex;
  flex-direction: column;
  gap: 12px;
  min-height: 0;
}}

.slide-head {{
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 12px;
  flex-shrink: 0;
}}

.slide-head h2 {{
  margin: 0;
  font-size: clamp(20px, 2.3vw, 29px);
  line-height: 1.2;
  font-weight: 800;
  color: var(--ink);
  letter-spacing: -.3px;
}}

.slide-lead {{
  margin: 2px 0 0;
  font-size: clamp(13.5px, 1.25vw, 15.5px);
  color: var(--muted);
}}

/* ============ LAYOUT HELPERS ============ */
.grid-2 {{
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 16px;
  min-height: 0;
  align-items: stretch;
}}
.grid-2.w40 {{ grid-template-columns: 0.92fr 1.08fr; }}
.grid-2.w60 {{ grid-template-columns: 1.08fr 0.92fr; }}
.grid-3 {{
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: 14px;
  min-height: 0;
}}
.grid-4 {{
  display: grid;
  grid-template-columns: repeat(4, 1fr);
  gap: 12px;
}}

.card {{
  background: var(--surface);
  border: 1px solid var(--line);
  border-radius: var(--r-card);
  padding: 15px 18px;
  box-shadow: var(--shadow);
  min-height: 0;
  display: flex;
  flex-direction: column;
  gap: 10px;
}}
.card.soft {{ background: var(--surface-soft); }}
.card.tone-sky {{ background: linear-gradient(180deg, #F0F7FF 0%, #FFFFFF 100%); border-color: var(--sky-bd); }}
.card.tone-mint {{ background: linear-gradient(180deg, #EFFAF8 0%, #FFFFFF 100%); border-color: var(--mint-bd); }}
.card.tone-lavender {{ background: linear-gradient(180deg, #F7F2FF 0%, #FFFFFF 100%); border-color: var(--lav-bd); }}
.card.tone-amber {{ background: linear-gradient(180deg, #FFFBEB 0%, #FFFFFF 100%); border-color: var(--amb-bd); }}
.card.tone-pink {{ background: linear-gradient(180deg, #FDF2F8 0%, #FFFFFF 100%); border-color: var(--pink-bd); }}

.tone-sky {{ background: var(--sky-bg); color: var(--sky-fg); }}
.tone-mint {{ background: var(--mint-bg); color: var(--mint-fg); }}
.tone-lavender {{ background: var(--lav-bg); color: var(--lav-fg); }}
.tone-amber {{ background: var(--amb-bg); color: var(--amb-fg); }}
.tone-pink {{ background: var(--pink-bg); color: var(--pink-fg); }}

.icon-box {{
  width: 44px; height: 44px;
  border-radius: 14px;
  display: grid; place-items: center;
  flex-shrink: 0;
}}

.card-title-row {{
  display: flex; align-items: center; gap: 11px;
}}
.card-title-row h3 {{
  margin: 0; font-size: 17px; font-weight: 800; color: var(--ink);
}}

.badge {{
  display: inline-flex; align-items: center; gap: 5px;
  padding: 3px 10px; border-radius: 999px;
  font-size: 12px; font-weight: 800;
}}

/* ============ IMAGES & LIGHTBOX ============ */
.fig-box {{
  background: #fff;
  border: 1px solid var(--line);
  border-radius: 16px;
  padding: 10px;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  gap: 6px;
  position: relative;
  min-height: 0;
}}
.fig-box img {{
  max-width: 100%;
  max-height: clamp(130px, 31vh, 265px);
  width: auto;
  height: auto;
  object-fit: contain;
  border-radius: 10px;
  cursor: zoom-in;
  display: block;
}}
.fig-box.tall img {{
  max-height: clamp(160px, 38vh, 320px);
}}
.fig-cap {{
  font-size: 12.5px;
  color: var(--muted);
  text-align: center;
  line-height: 1.3;
}}
.zoom-hint {{
  position: absolute; top: 8px; right: 8px;
  width: 30px; height: 30px; border-radius: 999px;
  background: rgba(255,255,255,0.9); border: 1px solid var(--line);
  color: var(--muted); display: grid; place-items: center;
  pointer-events: none;
}}

/* ============ INTERACTIVE CONTROLS ============ */
.btn {{
  display: inline-flex; align-items: center; justify-content: center; gap: 8px;
  padding: 10px 18px; border-radius: 13px; border: 0;
  font-size: 14.5px; font-weight: 800; cursor: pointer;
  transition: .16s ease;
}}
.btn-primary {{ background: #2563EB; color: #fff; box-shadow: 0 6px 16px rgba(37, 99, 235, 0.25); }}
.btn-primary:hover {{ background: #1D4ED8; transform: translateY(-1px); }}
.btn-mint {{ background: #0F766E; color: #fff; }}
.btn-mint:hover {{ background: #0D5E57; }}
.btn-pink {{ background: #BE185D; color: #fff; box-shadow: 0 6px 16px rgba(190, 24, 93, 0.24); }}
.btn-pink:hover {{ background: #9D174D; transform: translateY(-1px); }}
.btn-soft {{ background: #F1F5F9; color: var(--ink); border: 1px solid var(--line); }}
.btn-soft:hover {{ background: #E2E8F0; }}

.opt-list {{ display: grid; gap: 7px; }}
.opt-btn {{
  display: flex; align-items: center; gap: 10px;
  width: 100%; text-align: left;
  padding: 9px 12px; border-radius: 12px;
  border: 2px solid var(--line); background: #fff;
  font-size: 14px; font-weight: 600; color: var(--ink);
  cursor: pointer; transition: .15s;
}}
.opt-btn:hover {{ border-color: #93C5FD; background: #F8FBFF; }}
.opt-key {{
  width: 26px; height: 26px; border-radius: 8px;
  background: var(--sky-bg); color: var(--sky-fg);
  display: grid; place-items: center; font-weight: 800; font-size: 13px; flex-shrink: 0;
}}
.opt-btn.ok {{ border-color: var(--ok-bd); background: var(--ok-bg); color: var(--ok-fg); }}
.opt-btn.ok .opt-key {{ background: var(--ok-fg); color: #fff; }}
.opt-btn.bad {{ border-color: var(--bad-bd); background: var(--bad-bg); color: var(--bad-fg); }}
.opt-btn.bad .opt-key {{ background: var(--bad-fg); color: #fff; }}

.fb-note {{
  font-size: 13px; font-weight: 700; padding: 7px 11px; border-radius: 10px;
  display: none; line-height: 1.35;
}}
.fb-note.show {{ display: block; }}
.fb-note.ok {{ background: var(--ok-bg); color: var(--ok-fg); border: 1px solid var(--ok-bd); }}
.fb-note.bad {{ background: var(--bad-bg); color: var(--bad-fg); border: 1px solid var(--bad-bd); }}

@keyframes shake {{
  0%,100%{{transform:translateX(0)}} 20%{{transform:translateX(-6px)}} 40%{{transform:translateX(6px)}} 60%{{transform:translateX(-4px)}} 80%{{transform:translateX(4px)}}
}}
.shake {{ animation: shake .36s ease; }}

/* Formula banner */
.formula-card {{
  background: linear-gradient(135deg, #EFF6FF 0%, #ECFEFF 100%);
  border: 2px solid #93C5FD;
  border-radius: 16px;
  padding: 11px 16px;
  display: flex; align-items: center; justify-content: space-between; gap: 14px;
}}
.formula-math {{
  font-family: var(--font-mono);
  font-size: clamp(19px, 2vw, 25px);
  font-weight: 800;
  color: #1E3A8A;
  white-space: nowrap;
}}

/* Range sliders & numeric inputs */
.slider-row {{
  display: grid; grid-template-columns: 115px 1fr 68px; align-items: center; gap: 10px;
  font-size: 13.5px; font-weight: 700;
}}
.slider-row input[type=range] {{ width: 100%; accent-color: #0F766E; cursor: pointer; }}
.val-chip {{
  font-family: var(--font-mono); text-align: right; font-weight: 800;
  background: #F1F5F9; padding: 3px 8px; border-radius: 8px; font-size: 13px;
}}

select.inp, input.inp {{
  padding: 7px 10px; border-radius: 10px; border: 1.5px solid #CBD5E1;
  background: #fff; color: var(--ink); font-size: 14px; font-weight: 600;
}}
select.inp.ok, input.inp.ok {{ border-color: #16A34A; background: var(--ok-bg); }}
select.inp.bad, input.inp.bad {{ border-color: #DC2626; background: var(--bad-bg); }}

/* Table */
.tbl {{ width: 100%; border-collapse: collapse; font-size: 13.5px; }}
.tbl th, .tbl td {{ border: 1px solid var(--line); padding: 7px 10px; text-align: left; }}
.tbl th {{ background: #EEF4FF; color: #1E3A8A; font-weight: 800; }}

/* Drag-Sort on Slide 12 */
.sort-bank {{
  display: flex; flex-wrap: wrap; gap: 8px; padding: 10px;
  background: #F8FAFC; border: 2px dashed #CBD5E1; border-radius: 14px; min-height: 52px;
}}
.sort-chip {{
  padding: 7px 13px; border-radius: 10px;
  background: var(--sky-bg); border: 1.5px solid #93C5FD; color: #1E40AF;
  font-weight: 700; font-size: 13.5px; cursor: pointer; user-select: none; transition: .15s;
}}
.sort-chip.sel {{ outline: 3px solid #F59E0B; outline-offset: 1px; }}
.sort-chip.ok {{ background: var(--ok-bg); border-color: var(--ok-bd); color: var(--ok-fg); }}
.sort-chip.bad {{ background: var(--bad-bg); border-color: var(--bad-bd); color: var(--bad-fg); }}
.sort-zone {{
  min-height: 108px; padding: 10px; border-radius: 14px;
  border: 2px dashed #CBD5E1; background: #fff;
  display: flex; flex-wrap: wrap; gap: 7px; align-content: flex-start; cursor: pointer;
}}
.sort-zone.over {{ background: #EFF6FF; border-color: #3B82F6; }}
.sort-zone h4 {{ margin: 0 0 6px; width: 100%; font-size: 13.5px; color: var(--ink); }}

/* ============ BOTTOM FLOATING NAV ============ */
.dock {{
  position: fixed;
  bottom: 11px;
  left: 50%;
  transform: translateX(-50%);
  display: flex;
  align-items: center;
  gap: 8px;
  padding: 6px 12px;
  border-radius: 999px;
  background: rgba(255, 255, 255, 0.94);
  backdrop-filter: blur(12px);
  border: 1px solid var(--line);
  box-shadow: 0 12px 30px rgba(15, 23, 42, 0.12);
  z-index: 40;
  transition: opacity .25s ease;
}}
.dock-btn {{
  width: 38px; height: 38px; border-radius: 999px; border: 0;
  background: #F1F5F9; color: var(--ink);
  display: grid; place-items: center; cursor: pointer; transition: .15s;
}}
.dock-btn:hover:not(:disabled) {{ background: var(--sky-bg); color: var(--sky-fg); }}
.dock-btn:disabled {{ opacity: 0.35; cursor: not-allowed; }}

@keyframes pulseRing {{
  0%,100% {{ box-shadow: 0 0 0 0 rgba(37,99,235,0.55); transform: scale(1); }}
  50% {{ box-shadow: 0 0 0 9px rgba(37,99,235,0); transform: scale(1.08); }}
}}
.dock-btn.pulse {{
  background: #2563EB; color: #fff;
  animation: pulseRing 1.2s ease-in-out 3;
}}

.dots {{ display: flex; align-items: center; gap: 5px; padding: 0 4px; }}
.dot {{
  width: 8px; height: 8px; border-radius: 999px; border: 0; padding: 0;
  background: #CBD5E1; cursor: pointer; transition: all .2s ease;
}}
.dot.done {{ background: #14B8A6; }}
.dot.active {{ width: 22px; background: #2563EB; }}

.pos-lbl {{
  font-family: var(--font-mono); font-size: 12.5px; font-weight: 800;
  color: var(--muted); min-width: 52px; text-align: center;
}}
.dock-sep {{ width: 1px; height: 22px; background: var(--line); }}

/* ============ OVERLAYS ============ */
.modal-bg {{
  position: fixed; inset: 0;
  background: rgba(15, 23, 42, 0.65);
  backdrop-filter: blur(4px);
  display: none; place-items: center;
  padding: 20px; z-index: 100;
}}
.modal-bg.open {{ display: grid; }}

.x-close {{
  position: fixed; top: 14px; right: 16px;
  width: 48px; height: 48px; border-radius: 999px;
  border: 1px solid var(--line); background: #fff; color: var(--ink);
  box-shadow: var(--shadow-lg);
  display: grid; place-items: center; cursor: pointer; z-index: 120;
}}
.x-close:hover {{ background: #FEE2E2; color: #B91C1C; }}

.toc-box {{
  background: #fff; border-radius: 24px; max-width: 880px; width: 100%;
  max-height: 86dvh; overflow-y: auto; padding: 22px 24px; box-shadow: var(--shadow-lg);
}}
.toc-grid {{
  display: grid; grid-template-columns: repeat(2, 1fr); gap: 10px; margin-top: 14px;
}}
.toc-item {{
  display: flex; align-items: center; gap: 11px; text-align: left;
  padding: 10px 12px; border-radius: 14px; border: 1.5px solid var(--line);
  background: #fff; cursor: pointer; transition: .15s;
}}
.toc-item:hover {{ border-color: #60A5FA; background: #F8FAFF; }}
.toc-item.cur {{ border-color: #2563EB; background: #EFF6FF; }}
.toc-num {{
  flex: 0 0 32px; height: 32px; border-radius: 10px;
  font-style: normal; font-family: var(--font-mono); font-weight: 800; font-size: 13px;
  display: grid; place-items: center;
}}
.toc-txt {{ flex: 1 1 auto; min-width: 0; display: flex; flex-direction: column; }}
.toc-txt b {{ font-size: 11px; letter-spacing: .4px; color: var(--muted); }}
.toc-txt small {{ font-size: 13.5px; font-weight: 700; color: var(--ink); white-space: normal; }}
.toc-done {{ color: #0F766E; font-weight: 800; font-size: 13px; }}

.lb-img {{
  max-width: 92vw; max-height: 82dvh; border-radius: 16px;
  background: #fff; padding: 8px; box-shadow: var(--shadow-lg); object-fit: contain;
}}
.lb-cap {{
  color: #fff; font-size: 14px; font-weight: 600; text-align: center; margin-top: 10px;
}}

.phieu-frame-wrap {{
  width: 100%; height: 100%; max-width: 1340px; max-height: 92dvh;
  background: #fff; border-radius: 20px; overflow: hidden;
  display: flex; flex-direction: column; box-shadow: var(--shadow-lg);
}}
.phieu-frame-bar {{
  height: 46px; padding: 0 70px 0 18px;
  background: #EFF6FF; border-bottom: 1px solid var(--line);
  display: flex; align-items: center; justify-content: space-between;
  font-size: 14px; font-weight: 800; color: #1E3A8A; flex-shrink: 0;
}}
.phieu-frame-wrap iframe {{ flex: 1; width: 100%; border: 0; }}

/* Confetti canvas */
#fx-confetti {{
  position: fixed; inset: 0; width: 100%; height: 100%;
  pointer-events: none; z-index: 95;
}}

/* ============ RESPONSIVE MOBILE (<= 860px) ============ */
@media (max-width: 860px) {{
  html, body {{ height: auto; min-height: 100dvh; overflow-y: auto; overflow-x: hidden; }}
  .app {{ height: auto; min-height: 100dvh; overflow: visible; }}
  .topbar {{ position: sticky; top: 0; padding: 0 10px; height: 46px; }}
  .brand-txt {{ font-size: 13px; max-width: 150px; }}
  .brand-txt span.hide-sm {{ display: none; }}
  .pill-btn span.hide-sm {{ display: none; }}
  .stage {{ flex: none; overflow: visible; }}
  .slide {{
    position: static;
    display: none;
    height: auto;
    opacity: 1;
    visibility: visible;
    transform: none;
    transition: none;
    padding: 12px 12px 84px;
    overflow: visible;
  }}
  .slide.active {{ display: block; }}
  .slide-inner, .grid-2, .grid-3, .card {{
    height: auto !important;
    min-height: auto !important;
    max-height: none !important;
    flex: none !important;
    overflow: visible !important;
  }}
  .slide-head {{ flex-direction: column; align-items: flex-start; gap: 6px; }}
  .grid-2, .grid-2.w40, .grid-2.w60, .grid-3, .grid-4, .toc-grid {{
    grid-template-columns: 1fr;
  }}
  .dots {{ display: none; }}
  .formula-card {{ flex-direction: column; align-items: flex-start; }}
  .eval-grp {{ flex-wrap: wrap !important; }}
}}

@media print {{
  html, body {{ height: auto; overflow: visible; background: #fff; }}
  .topbar, .dock, .modal-bg {{ display: none !important; }}
  .slide {{ position: static !important; opacity: 1 !important; visibility: visible !important; transform: none !important; page-break-after: always; padding: 12px; }}
}}
</style>
</head>
<body>

<canvas id="fx-confetti"></canvas>

<div class="app">
  <!-- TOPBAR -->
  <header class="topbar">
    <div class="brand">
      <div class="brand-ico">{icon("duotone:gear-six", 20)}</div>
      <div class="brand-txt">
        <span>Bài 7: Truyền và biến đổi chuyển động</span>
        <span class="badge tone-sky hide-sm">Công nghệ 8 · KNTT</span>
      </div>
    </div>

    <div class="stage-pill tone-sky" id="hdr-stage">MỞ ĐẦU</div>

    <div class="top-actions">
      <button type="button" class="pill-btn" id="btn-replay" title="Nghe lại lời giảng slide hiện tại">
        {icon("regular:arrow-counter-clockwise", 16)}
        <span class="hide-sm">Nghe lại</span>
      </button>
      <button type="button" class="pill-btn primary" id="btn-top-phieu" title="Mở Phiếu học tập tương tác 16:9">
        {icon("duotone:clipboard-text", 17)}
        <span class="hide-sm">Phiếu bài tập</span>
      </button>
    </div>
  </header>

  <!-- SLIDES STAGE -->
  <main class="stage" id="stage">

    <!-- SLIDE 1: CHÀO MỪNG & MỤC TIÊU -->
    <section class="slide active" data-slide="1" data-sec="MỞ ĐẦU" data-color="sky">
      <div class="slide-inner" style="justify-content:center;gap:16px">
        <div class="card tone-sky" style="padding:24px 28px;border-width:2px">
          <div style="display:flex;align-items:center;justify-content:space-between;gap:20px;flex-wrap:wrap">
            <div style="flex:1;min-width:280px">
              <div style="display:flex;gap:8px;flex-wrap:wrap;margin-bottom:10px">
                <span class="badge tone-sky">CÔNG NGHỆ 8 · KẾT NỐI TRI THỨC</span>
                <span class="badge tone-mint">Tuần 14 – 16 · Tiết 14 – 16</span>
              </div>
              <h1 style="margin:0;font-size:clamp(26px,3.4vw,42px);line-height:1.12;color:#0F172A;letter-spacing:-.5px">
                BÀI 7: TRUYỀN VÀ BIẾN ĐỔI<br>CHUYỂN ĐỘNG
              </h1>
              <p class="slide-lead" style="margin-top:10px;font-size:16px">
                Khám phá cơ cấu cơ khí quanh em · Thực hành mô phỏng tỉ số truyền · Hoàn thành Phiếu học tập tương tác 16:9.
              </p>
              <div style="display:flex;gap:10px;margin-top:16px;flex-wrap:wrap">
                <button type="button" class="btn btn-primary" onclick="goSlide(2)">
                  {icon("duotone:rocket-launch", 20)}
                  <span>Bắt đầu hành trình</span>
                </button>
                <button type="button" class="btn btn-soft" onclick="openToc()">
                  {icon("regular:book-open", 18)}
                  <span>Xem 13 chặng học</span>
                </button>
              </div>
            </div>
            <div style="display:grid;grid-template-columns:1fr 1fr;gap:10px;width:min(360px,100%)">
              <div class="card soft" style="padding:12px;align-items:center;text-align:center">
                <div class="icon-box tone-mint">{icon("duotone:arrows-clockwise", 26)}</div>
                <b style="font-size:13.5px">Phần I</b>
                <span style="font-size:12.5px;color:var(--muted)">Cơ cấu truyền chuyển động</span>
              </div>
              <div class="card soft" style="padding:12px;align-items:center;text-align:center">
                <div class="icon-box tone-lavender">{icon("duotone:gear", 26)}</div>
                <b style="font-size:13.5px">Phần II</b>
                <span style="font-size:12.5px;color:var(--muted)">Cơ cấu biến đổi chuyển động</span>
              </div>
              <div class="card soft" style="padding:12px;align-items:center;text-align:center">
                <div class="icon-box tone-amber">{icon("duotone:wrench", 26)}</div>
                <b style="font-size:13.5px">Phần III</b>
                <span style="font-size:12.5px;color:var(--muted)">Thực hành tính tỉ số truyền</span>
              </div>
              <div class="card soft" style="padding:12px;align-items:center;text-align:center">
                <div class="icon-box tone-pink">{icon("duotone:clipboard-text", 26)}</div>
                <b style="font-size:13.5px">Phần IV</b>
                <span style="font-size:12.5px;color:var(--muted)">Phiếu tương tác 10 điểm</span>
              </div>
            </div>
          </div>
        </div>

        <div class="grid-3">
          <div class="card tone-mint" style="padding:13px 16px">
            <div class="card-title-row">
              <div class="icon-box tone-mint">{icon("duotone:target", 24)}</div>
              <h3>Mục tiêu 1 · Nhận biết</h3>
            </div>
            <p style="margin:0;font-size:13.5px;color:var(--muted)">Phân biệt được truyền động ma sát, truyền động ăn khớp, tay quay – con trượt và tay quay – thanh lắc.</p>
          </div>
          <div class="card tone-lavender" style="padding:13px 16px">
            <div class="card-title-row">
              <div class="icon-box tone-lavender">{icon("duotone:lightning", 24)}</div>
              <h3>Mục tiêu 2 · Tính toán</h3>
            </div>
            <p style="margin:0;font-size:13.5px;color:var(--muted)">Viết và vận dụng đúng công thức tỉ số truyền <i>i</i> = <i>n</i><sub>1</sub>/<i>n</i><sub>2</sub> = <i>D</i><sub>2</sub>/<i>D</i><sub>1</sub> = <i>Z</i><sub>2</sub>/<i>Z</i><sub>1</sub> để xác định tốc độ và chiều quay.</p>
          </div>
          <div class="card tone-amber" style="padding:13px 16px">
            <div class="card-title-row">
              <div class="icon-box tone-amber">{icon("duotone:graduation-cap", 24)}</div>
              <h3>Mục tiêu 3 · Vận dụng</h3>
            </div>
            <p style="margin:0;font-size:13.5px;color:var(--muted)">Tháo lắp, đo kiểm tỉ số truyền trên bộ mô hình và nhận diện cơ cấu trong máy móc gia đình.</p>
          </div>
        </div>
      </div>
    </section>

    <!-- SLIDE 2: KHỞI ĐỘNG -->
    <section class="slide" data-slide="2" data-sec="KHỞI ĐỘNG" data-color="amber">
      <div class="slide-inner">
        <div class="slide-head">
          <div>
            <h2>Khởi động: Từ bàn đạp đến bánh xe</h2>
            <p class="slide-lead">Quan sát các phương tiện, thiết bị quen thuộc và trả lời nhanh 2 câu hỏi khám phá.</p>
          </div>
          <span class="badge tone-amber">{icon("duotone:bicycle", 16)} Khởi động</span>
        </div>

        <div class="grid-2 w60" style="flex:1">
          <div style="display:flex;flex-direction:column;gap:10px;min-height:0">
            <div class="card tone-amber" style="padding:12px 15px">
              <div style="font-weight:800;font-size:14.5px">Câu 1. Bộ phận nào truyền chuyển động từ bàn đạp đến bánh sau xe đạp?</div>
              <div class="opt-list" data-quiz="s2q1" data-ans="a">
                <button type="button" class="opt-btn" data-v="a"><span class="opt-key">A</span>Bộ truyền động xích (đĩa xích – xích – líp)</button>
                <button type="button" class="opt-btn" data-v="b"><span class="opt-key">B</span>Bộ truyền động đai (bánh đai – dây đai)</button>
                <button type="button" class="opt-btn" data-v="c"><span class="opt-key">C</span>Cơ cấu tay quay – con trượt</button>
              </div>
              <div class="fb-note" id="fb-s2q1"></div>
            </div>

            <div class="card" style="padding:12px 15px">
              <div style="font-weight:800;font-size:14.5px">Câu 2. Quạt điện đang quay là ví dụ chủ yếu về quá trình nào?</div>
              <div class="opt-list" data-quiz="s2q2" data-ans="b">
                <button type="button" class="opt-btn" data-v="a"><span class="opt-key">A</span>Biến chuyển động quay thành chuyển động tịnh tiến</button>
                <button type="button" class="opt-btn" data-v="b"><span class="opt-key">B</span>Truyền chuyển động quay từ động cơ tới cánh quạt</button>
                <button type="button" class="opt-btn" data-v="c"><span class="opt-key">C</span>Biến chuyển động quay thành chuyển động lắc</button>
              </div>
              <div class="fb-note" id="fb-s2q2"></div>
            </div>
          </div>

          <div class="card soft" style="justify-content:space-between">
            <div class="fig-box tall" style="flex:1">
              <img src="assets/img/xe_dap.jpg" alt="Chiếc xe đạp với bộ truyền xích" class="zoomable">
              <span class="zoom-hint">{icon("regular:magnifying-glass-plus", 15)}</span>
              <div class="fig-cap">Bàn đạp và bánh sau đặt xa nhau — cần bộ truyền chuyển động kết nối!</div>
            </div>
            <div class="card tone-mint" style="padding:10px 14px;gap:4px">
              <b style="font-size:13.5px;color:var(--mint-fg)">Kết luận dẫn nhập</b>
              <span style="font-size:13px">Các bộ phận trong máy thường đặt xa nhau và có tốc độ khác nhau, vì vậy cần <b>cơ cấu truyền và biến đổi chuyển động</b>.</span>
            </div>
          </div>
        </div>
      </div>
    </section>

    <!-- SLIDE 3: BẢN ĐỒ BÀI HỌC & KHÁI NIỆM TRUYỀN CHUYỂN ĐỘNG -->
    <section class="slide" data-slide="3" data-sec="KHÁI NIỆM" data-color="sky">
      <div class="slide-inner">
        <div class="slide-head">
          <div>
            <h2>I. Một số cơ cấu truyền chuyển động</h2>
            <p class="slide-lead">Bấm vào từng thẻ để khám phá hai nhóm cơ cấu truyền chuyển động cốt lõi trong SGK.</p>
          </div>
          <span class="badge tone-sky">{icon("duotone:compass", 16)} Khái niệm lõi</span>
        </div>

        <div class="card tone-sky" style="padding:14px 18px">
          <div class="card-title-row">
            <div class="icon-box tone-sky">{icon("duotone:link", 24)}</div>
            <div>
              <h3>Truyền chuyển động là gì?</h3>
              <p style="margin:3px 0 0;font-size:14.5px;color:var(--ink)">
                Là truyền và biến đổi tốc độ chuyển động giữa các bộ phận của máy <b>đặt xa nhau</b> hoặc có yêu cầu tốc độ quay khác nhau.
              </p>
            </div>
          </div>
        </div>

        <div class="grid-2" style="flex:1">
          <div class="card tone-mint" style="justify-content:space-between">
            <div>
              <div class="card-title-row">
                <div class="icon-box tone-mint">{icon("duotone:arrows-clockwise", 26)}</div>
                <div>
                  <span class="badge tone-mint">Nhóm 1</span>
                  <h3 style="margin-top:4px">Truyền động ma sát</h3>
                </div>
              </div>
              <p style="font-size:14px;margin:10px 0 6px;color:var(--ink)">
                Truyền chuyển động từ vật dẫn tới vật bị dẫn <b>nhờ lực ma sát</b> giữa bề mặt tiếp xúc của chúng.
              </p>
              <div class="card soft" style="padding:9px 12px;font-size:13.5px">
                <b>Đại diện phổ biến:</b> Bộ truyền động đai (bánh dẫn, bánh bị dẫn, dây đai).
              </div>
            </div>
            <button type="button" class="btn btn-mint" onclick="goSlide(4)">
              <span>Khám phá Bộ truyền động đai</span>
              {icon("regular:caret-right", 16)}
            </button>
          </div>

          <div class="card tone-lavender" style="justify-content:space-between">
            <div>
              <div class="card-title-row">
                <div class="icon-box tone-lavender">{icon("duotone:gear-six", 26)}</div>
                <div>
                  <span class="badge tone-lavender">Nhóm 2</span>
                  <h3 style="margin-top:4px">Truyền động ăn khớp</h3>
                </div>
              </div>
              <p style="font-size:14px;margin:10px 0 6px;color:var(--ink)">
                Truyền chuyển động từ vật dẫn tới vật bị dẫn <b>qua sự ăn khớp</b> trực tiếp hoặc gián tiếp giữa các răng.
              </p>
              <div class="card soft" style="padding:9px 12px;font-size:13.5px">
                <b>Đại diện phổ biến:</b> Truyền động bánh răng và Truyền động xích.
              </div>
            </div>
            <button type="button" class="btn btn-primary" onclick="goSlide(7)">
              <span>Khám phá Bánh răng &amp; Xích</span>
              {icon("regular:caret-right", 16)}
            </button>
          </div>
        </div>

        <div class="card soft" style="padding:10px 16px;flex-direction:row;align-items:center;justify-content:space-between;flex-wrap:wrap;gap:8px">
          <span style="font-size:13.5px;font-weight:700">Mạch bài học: <b>01. Truyền chuyển động</b> (Đai · Bánh răng · Xích) → <b>02. Biến đổi chuyển động</b> (Tay quay – con trượt · Tay quay – thanh lắc)</span>
          <span class="badge tone-amber">SGK Công nghệ 8</span>
        </div>
      </div>
    </section>

    <!-- SLIDE 4: I.1 TRUYỀN ĐỘNG MA SÁT - CẤU TẠO ĐAI & NHẬN BIẾT -->
    <section class="slide" data-slide="4" data-sec="PHẦN I · 1" data-color="mint">
      <div class="slide-inner">
        <div class="slide-head">
          <div>
            <h2>1. Truyền động ma sát — Cấu tạo bộ truyền động đai</h2>
            <p class="slide-lead">So sánh đai thẳng với đai chéo và gọi tên 3 bộ phận trên sơ đồ (bài tập từ Phiếu học tập).</p>
          </div>
          <span class="badge tone-mint">{icon("duotone:arrows-clockwise", 16)} Truyền động đai</span>
        </div>

        <div class="grid-2 w60" style="flex:1">
          <div class="card tone-mint" style="justify-content:space-between">
            <div class="fig-box">
              <img src="assets/img/h7_2_dai.png" alt="Hình 7.2 Truyền động đai" class="zoomable">
              <span class="zoom-hint">{icon("regular:magnifying-glass-plus", 15)}</span>
              <div class="fig-cap">Hình 7.2. Truyền động đai thẳng (hai bánh <b>cùng chiều</b>) và đai chéo (hai bánh <b>ngược chiều</b>).</div>
            </div>
            <div style="display:grid;gap:6px;font-size:13.5px">
              <div>• <b>Cấu tạo:</b> gồm bánh dẫn (1), bánh bị dẫn (2) và dây đai (3) mắc căng qua hai bánh.</div>
              <div>• <b>Chất liệu dây đai:</b> da thuộc, vải dệt nhiều lớp hoặc vải đúc với cao su.</div>
              <div>• <b>Lưu ý:</b> nếu lực ma sát không đủ, dây đai có thể bị trượt làm sai lệch tỉ số truyền.</div>
            </div>
          </div>

          <div class="card" style="justify-content:space-between">
            <div>
              <span class="badge tone-sky">Hoạt động nhận biết bộ phận</span>
              <h3 style="margin:6px 0 8px;font-size:16px">Gọi tên đúng vị trí 1, 2, 3 trên sơ đồ</h3>
              <div class="fig-box" style="padding:8px;background:#F8FAFC">
                <svg viewBox="0 0 460 215" style="width:100%;max-height:175px;display:block" role="img" aria-label="Sơ đồ bộ truyền động đai đánh số 1 2 3">
                  <path d="M120,62 L320,34 A74,74 0 0 1 320,182 L120,154 A46,46 0 0 1 120,62" fill="none" stroke="#D97706" stroke-width="9" opacity="0.88"/>
                  <circle cx="120" cy="108" r="46" fill="#DBEAFE" stroke="#1D4ED8" stroke-width="5"/>
                  <circle cx="320" cy="108" r="74" fill="#CFE8E4" stroke="#0F766E" stroke-width="5"/>
                  <g font-family="Segoe UI,Arial" font-size="15" font-weight="800" text-anchor="middle">
                    <circle cx="120" cy="108" r="17" fill="#fff" stroke="#1D4ED8" stroke-width="2.5"/><text x="120" y="114" fill="#1D4ED8">1</text>
                    <circle cx="220" cy="46" r="17" fill="#fff" stroke="#D97706" stroke-width="2.5"/><text x="220" y="52" fill="#D97706">2</text>
                    <circle cx="320" cy="108" r="17" fill="#fff" stroke="#0F766E" stroke-width="2.5"/><text x="320" y="114" fill="#0F766E">3</text>
                  </g>
                </svg>
              </div>
            </div>

            <div style="display:grid;gap:7px">
              <div style="display:flex;align-items:center;gap:8px"><b style="width:26px">1.</b><select class="inp" id="s4-1" style="flex:1"><option value="">-- Chọn bộ phận 1 --</option><option>Bánh dẫn</option><option>Dây đai</option><option>Bánh bị dẫn</option></select></div>
              <div style="display:flex;align-items:center;gap:8px"><b style="width:26px">2.</b><select class="inp" id="s4-2" style="flex:1"><option value="">-- Chọn bộ phận 2 --</option><option>Bánh dẫn</option><option>Dây đai</option><option>Bánh bị dẫn</option></select></div>
              <div style="display:flex;align-items:center;gap:8px"><b style="width:26px">3.</b><select class="inp" id="s4-3" style="flex:1"><option value="">-- Chọn bộ phận 3 --</option><option>Bánh dẫn</option><option>Dây đai</option><option>Bánh bị dẫn</option></select></div>
              <div style="display:flex;align-items:center;gap:10px;margin-top:2px">
                <button type="button" class="btn btn-mint" onclick="checkSlide4()">{icon("regular:check-circle", 17)} Kiểm tra</button>
                <div class="fb-note" id="fb-s4" style="flex:1;margin:0"></div>
              </div>
            </div>
          </div>
        </div>
      </div>
    </section>

    <!-- SLIDE 5: NGUYÊN LÍ & PHÒNG THÍ NGHIỆM ẢO ĐAI -->
    <section class="slide" data-slide="5" data-sec="PHẦN I · 1" data-color="mint">
      <div class="slide-inner">
        <div class="slide-head">
          <div>
            <h2>Nguyên lí làm việc &amp; Phòng thí nghiệm ảo Tỉ số truyền đai</h2>
            <p class="slide-lead">Thay đổi đường kính bánh dẫn <i>D</i><sub>1</sub>, bánh bị dẫn <i>D</i><sub>2</sub> để quan sát tốc độ quay và trả lời Luyện tập SGK tr.38.</p>
          </div>
          <span class="badge tone-mint">{icon("regular:sliders", 16)} Mô phỏng trực quan</span>
        </div>

        <div class="grid-2" style="flex:1">
          <div style="display:flex;flex-direction:column;gap:10px;min-height:0">
            <div class="formula-card">
              <div>
                <div style="font-size:12px;font-weight:800;color:#1D4ED8">CÔNG THỨC TỈ SỐ TRUYỀN ĐAI (SGK)</div>
                <div style="font-size:12.5px;color:var(--muted);margin-top:2px"><i>D</i><sub>1</sub>, <i>D</i><sub>2</sub>: đường kính (mm) · <i>n</i><sub>1</sub>, <i>n</i><sub>2</sub>: tốc độ (vòng/phút)</div>
              </div>
              <div class="formula-math">i = n₁/n₂ = D₂/D₁</div>
            </div>

            <div class="card soft" style="padding:11px 14px;gap:6px;font-size:13.5px">
              <div>• <b><i>i</i> = 1</b> (<i>D</i><sub>2</sub> = <i>D</i><sub>1</sub>): hai bánh quay tốc độ bằng nhau (<i>n</i><sub>2</sub> = <i>n</i><sub>1</sub>).</div>
              <div>• <b><i>i</i> &gt; 1</b> (<i>D</i><sub>2</sub> &gt; <i>D</i><sub>1</sub>): bánh dẫn quay <b>nhanh hơn</b> bánh bị dẫn (<i>n</i><sub>2</sub> &lt; <i>n</i><sub>1</sub>).</div>
              <div>• <b><i>i</i> &lt; 1</b> (<i>D</i><sub>2</sub> &lt; <i>D</i><sub>1</sub>): bánh dẫn quay <b>chậm hơn</b> bánh bị dẫn (<i>n</i><sub>2</sub> &gt; <i>n</i><sub>1</sub>).</div>
            </div>

            <div class="card tone-amber" style="padding:12px 15px;flex:1;justify-content:center">
              <div style="font-weight:800;font-size:14px">Luyện tập (SGK tr.38): Đường kính bánh đai càng lớn thì số vòng quay của nó càng như thế nào?</div>
              <div class="opt-list" data-quiz="s5q1" data-ans="a">
                <button type="button" class="opt-btn" data-v="a"><span class="opt-key">A</span>Càng nhỏ (đường kính và tốc độ quay tỉ lệ nghịch)</button>
                <button type="button" class="opt-btn" data-v="b"><span class="opt-key">B</span>Càng lớn (tỉ lệ thuận với đường kính)</button>
              </div>
              <div class="fb-note" id="fb-s5q1"></div>
            </div>
          </div>

          <div class="card tone-mint" style="justify-content:space-between">
            <div style="display:flex;align-items:center;justify-content:space-between">
              <b style="font-size:15px;color:var(--mint-fg)">Mô phỏng bộ truyền động đai</b>
              <button type="button" class="pill-btn" id="btn-belt-preset" style="height:28px;font-size:12px">Mẫu Phiếu (80 / 160)</button>
            </div>
            <svg id="svg-belt" viewBox="0 0 460 195" style="width:100%;max-height:190px;background:#fff;border-radius:14px;border:1px solid var(--mint-bd)">
              <path id="belt-loop" fill="none" stroke="#D97706" stroke-width="6" stroke-dasharray="10 6"/>
              <g id="pulley1-g" transform="translate(125,98)">
                <circle r="40" fill="#DBEAFE" stroke="#1D4ED8" stroke-width="4"/>
                <line x1="-36" y1="0" x2="36" y2="0" stroke="#1D4ED8" stroke-width="3"/>
                <line x1="0" y1="-36" x2="0" y2="36" stroke="#1D4ED8" stroke-width="3"/>
                <circle r="7" fill="#1E3A8A"/>
              </g>
              <g id="pulley2-g" transform="translate(335,98)">
                <circle r="60" fill="#CFE8E4" stroke="#0F766E" stroke-width="4"/>
                <line x1="-54" y1="0" x2="54" y2="0" stroke="#0F766E" stroke-width="3"/>
                <line x1="0" y1="-54" x2="0" y2="54" stroke="#0F766E" stroke-width="3"/>
                <circle r="7" fill="#134E4A"/>
              </g>
              <text x="125" y="185" text-anchor="middle" font-size="12" font-weight="700" fill="#1D4ED8">Bánh dẫn (D₁, n₁)</text>
              <text x="335" y="185" text-anchor="middle" font-size="12" font-weight="700" fill="#0F766E">Bánh bị dẫn (D₂, n₂)</text>
            </svg>
            <div style="display:grid;gap:6px">
              <div class="slider-row"><span>Bánh dẫn D₁</span><input type="range" id="sl-d1" min="40" max="180" step="10" value="80"><span class="val-chip" id="val-d1">80 mm</span></div>
              <div class="slider-row"><span>Bánh bị dẫn D₂</span><input type="range" id="sl-d2" min="40" max="180" step="10" value="160"><span class="val-chip" id="val-d2">160 mm</span></div>
              <div class="slider-row"><span>Tốc độ n₁</span><input type="range" id="sl-n1" min="20" max="120" step="10" value="60"><span class="val-chip" id="val-n1">60 v/ph</span></div>
            </div>
            <div style="display:flex;gap:8px;align-items:center;justify-content:space-between;background:#fff;padding:8px 12px;border-radius:12px;border:1px solid var(--mint-bd);font-size:13.5px;font-weight:800">
              <span>Tỉ số truyền <span style="color:#1D4ED8" id="out-belt-i">i = 2</span></span>
              <span>Bánh bị dẫn <span style="color:#0F766E" id="out-belt-n2">n₂ = 30 v/ph</span></span>
            </div>
          </div>
        </div>
      </div>
    </section>

    <!-- SLIDE 6: ỨNG DỤNG BỘ TRUYỀN ĐỘNG ĐAI -->
    <section class="slide" data-slide="6" data-sec="PHẦN I · 1" data-color="mint">
      <div class="slide-inner">
        <div class="slide-head">
          <div>
            <h2>c) Ứng dụng thực tế của bộ truyền động đai</h2>
            <p class="slide-lead">Dùng truyền chuyển động êm giữa hai trục đặt xa nhau trong máy gia dụng và máy công nghiệp.</p>
          </div>
          <span class="badge tone-mint">{icon("duotone:wrench", 16)} Thực tiễn</span>
        </div>

        <div class="grid-3" style="flex:1">
          <div class="card tone-mint" style="justify-content:space-between">
            <div class="fig-box">
              <img src="assets/img/ud_may_khau.jpg" alt="Máy khâu dùng truyền động đai" class="zoomable">
              <span class="zoom-hint">{icon("regular:magnifying-glass-plus", 15)}</span>
            </div>
            <div>
              <h3 style="margin:0;font-size:16.5px">1. Máy khâu</h3>
              <p style="margin:5px 0 0;font-size:13.5px;color:var(--muted)">Dây đai truyền chuyển động quay từ bánh đà dưới bàn máy lên trục chính đầu máy khâu rất êm, ít ồn.</p>
            </div>
          </div>

          <div class="card tone-sky" style="justify-content:space-between">
            <div class="fig-box">
              <img src="assets/img/maykhoan.jpg" alt="Máy khoan bàn dùng truyền động đai" class="zoomable">
              <span class="zoom-hint">{icon("regular:magnifying-glass-plus", 15)}</span>
            </div>
            <div>
              <h3 style="margin:0;font-size:16.5px">2. Máy khoan bàn &amp; Máy tiện</h3>
              <p style="margin:5px 0 0;font-size:13.5px;color:var(--muted)">Thay đổi rãnh puli nhiều cấp đường kính giúp điều chỉnh linh hoạt tốc độ mũi khoan.</p>
            </div>
          </div>

          <div class="card tone-amber" style="justify-content:space-between">
            <div class="fig-box">
              <img src="assets/img/ud_o_to_dai.jpg" alt="Đai truyền trong động cơ ô tô" class="zoomable">
              <span class="zoom-hint">{icon("regular:magnifying-glass-plus", 15)}</span>
            </div>
            <div>
              <h3 style="margin:0;font-size:16.5px">3. Động cơ ô tô &amp; Máy kéo</h3>
              <p style="margin:5px 0 0;font-size:13.5px;color:var(--muted)">Dây đai kéo máy phát điện, quạt làm mát, máy bơm nước; đai thang/đai răng giúp bám chắc.</p>
            </div>
          </div>
        </div>

        <div class="card soft" style="padding:11px 16px;flex-direction:row;align-items:center;justify-content:space-between;flex-wrap:wrap;gap:10px">
          <div style="font-size:13.5px"><b>Ghi nhớ nhanh:</b> Truyền động đai cần dây đai mắc căng; cấu tạo đơn giản, làm việc êm, bảo vệ máy khi quá tải nhờ trượt đai.</div>
          <span class="badge tone-mint">Ngoài ra: máy xay xát, máy nén khí</span>
        </div>
      </div>
    </section>

    <!-- SLIDE 7: I.2 TRUYỀN ĐỘNG ĂN KHỚP -->
    <section class="slide" data-slide="7" data-sec="PHẦN I · 2" data-color="mint">
      <div class="slide-inner">
        <div class="slide-head">
          <div>
            <h2>2. Truyền động ăn khớp — Bánh răng &amp; Truyền động xích</h2>
            <p class="slide-lead">So sánh cấu tạo và đặc điểm chiều quay giữa bộ truyền động bánh răng và bộ truyền động xích.</p>
          </div>
          <span class="badge tone-mint">{icon("duotone:gear-six", 16)} Ăn khớp</span>
        </div>

        <div class="grid-2" style="flex:1">
          <div class="card tone-sky" style="justify-content:space-between">
            <div>
              <div class="card-title-row">
                <span class="badge tone-sky">a) Truyền động bánh răng</span>
                <span class="badge tone-pink">Quay ngược chiều</span>
              </div>
              <div class="fig-box" style="margin-top:8px">
                <img src="assets/img/h7_3_an_khop.png" alt="Hình 7.3a Truyền động bánh răng và 7.3b Xích" class="zoomable">
                <span class="zoom-hint">{icon("regular:magnifying-glass-plus", 15)}</span>
              </div>
            </div>
            <div style="font-size:13.5px;display:grid;gap:4px">
              <div>• <b>Cấu tạo:</b> Bánh dẫn (1) và bánh bị dẫn (2) ăn khớp trực tiếp với nhau.</div>
              <div>• <b>Chiều quay:</b> Cặp bánh răng ăn khớp ngoài quay <b>ngược chiều</b> nhau.</div>
              <div>• <b>Vị trí trục:</b> Trục song song hoặc vuông góc đặt <b>gần nhau</b>.</div>
            </div>
          </div>

          <div class="card tone-mint" style="justify-content:space-between">
            <div>
              <div class="card-title-row">
                <span class="badge tone-mint">b) Truyền động xích</span>
                <span class="badge tone-mint">Quay cùng chiều</span>
              </div>
              <div class="fig-box" style="margin-top:8px">
                <img src="assets/img/h7_3b_xich.png" alt="Cấu tạo bộ truyền động xích" class="zoomable">
                <span class="zoom-hint">{icon("regular:magnifying-glass-plus", 15)}</span>
              </div>
            </div>
            <div style="font-size:13.5px;display:grid;gap:4px">
              <div>• <b>Cấu tạo:</b> Đĩa dẫn (1), đĩa bị dẫn (2) và xích (3) nối hai đĩa.</div>
              <div>• <b>Chiều quay:</b> Đĩa bị dẫn quay <b>cùng chiều</b> với đĩa dẫn.</div>
              <div>• <b>Vị trí trục:</b> Truyền chuyển động giữa hai trục <b>cách xa nhau</b> (xe đạp, xe máy).</div>
            </div>
          </div>
        </div>

        <div class="card tone-amber" style="padding:10px 16px;flex-direction:row;align-items:center;justify-content:space-between;flex-wrap:wrap;gap:10px">
          <div style="font-size:13.5px">
            <b>Kí hiệu chuẩn SGK (đã hiệu đính):</b> <i>Z</i><sub>1</sub>: số răng của bánh dẫn (đĩa dẫn) 1 · <b><i>Z</i><sub>2</sub>: số răng của bánh bị dẫn (đĩa bị dẫn) 2</b>.
          </div>
          <span class="badge tone-amber">Số răng ít hơn → quay nhanh hơn</span>
        </div>
      </div>
    </section>

    <!-- SLIDE 8: TỈ SỐ TRUYỀN ĂN KHỚP & MÔ PHỎNG XE ĐẠP -->
    <section class="slide" data-slide="8" data-sec="PHẦN I · 2" data-color="mint">
      <div class="slide-inner">
        <div class="slide-head">
          <div>
            <h2>Nguyên lí tỉ số truyền ăn khớp &amp; Bài toán xe đạp chuẩn</h2>
            <p class="slide-lead">Áp dụng đúng <i>i</i> = <i>n</i><sub>1</sub>/<i>n</i><sub>2</sub> = <i>Z</i><sub>2</sub>/<i>Z</i><sub>1</sub> (đã sửa lỗi công thức từ bài PowerPoint cũ) và xem ứng dụng thực tế.</p>
          </div>
          <span class="badge tone-mint">{icon("duotone:gear", 16)} Công thức ăn khớp</span>
        </div>

        <div class="grid-2" style="flex:1">
          <div style="display:flex;flex-direction:column;gap:10px;min-height:0">
            <div class="formula-card">
              <div>
                <div style="font-size:12px;font-weight:800;color:#1D4ED8">TỈ SỐ TRUYỀN BÁNH RĂNG &amp; XÍCH</div>
                <div style="font-size:12.5px;color:var(--muted);margin-top:2px">Bánh ít răng hơn sẽ có số vòng quay lớn hơn</div>
              </div>
              <div class="formula-math">i = n₁/n₂ = Z₂/Z₁</div>
            </div>

            <div class="card tone-amber" style="padding:11px 14px;gap:6px">
              <div style="display:flex;align-items:center;justify-content:space-between;gap:8px;flex-wrap:wrap">
                <b style="font-size:14px">Ví dụ chuẩn: Xe đạp (<i>Z</i><sub>1</sub> = 50 răng, <i>Z</i><sub>2</sub> = 20 răng)</b>
                <button type="button" class="pill-btn" id="btn-bike-demo" style="height:28px;font-size:12px">Nạp vào mô phỏng</button>
              </div>
              <div style="font-size:13.5px;line-height:1.4">
                Đĩa xích là bánh dẫn (<i>Z</i><sub>1</sub> = 50), đĩa líp là bánh bị dẫn (<i>Z</i><sub>2</sub> = 20).<br>
                Áp dụng đúng công thức: <b><i>i</i> = <i>Z</i><sub>2</sub> / <i>Z</i><sub>1</sub> = 20 / 50 = 0,4</b> (<i>i</i> &lt; 1 ⇒ líp quay <b>nhanh gấp 2,5 lần</b> đĩa xích!).
              </div>
            </div>

            <div class="grid-2" style="gap:10px;flex:1">
              <div class="fig-box" style="padding:8px">
                <img src="assets/img/ud_dong_ho.jpg" alt="Đồng hồ cơ dùng truyền động bánh răng" class="zoomable" style="max-height:110px">
                <div class="fig-cap"><b>Bánh răng:</b> Đồng hồ, hộp số xe máy (trục gần nhau).</div>
              </div>
              <div class="fig-box" style="padding:8px">
                <img src="assets/img/ud_xich_xe_may.jpg" alt="Truyền động xích ở xe nâng" class="zoomable" style="max-height:110px">
                <div class="fig-cap"><b>Xích:</b> Xe đạp, xe máy, xe nâng (trục xa nhau).</div>
              </div>
            </div>
          </div>

          <div class="card tone-sky" style="justify-content:space-between">
            <div style="display:flex;align-items:center;justify-content:space-between;gap:8px">
              <b style="font-size:15px;color:var(--sky-fg)">Mô phỏng Bánh răng / Đĩa xích</b>
              <div style="display:flex;gap:6px">
                <button type="button" class="pill-btn primary" id="btn-mode-gear" style="height:28px;font-size:12px">Bánh răng</button>
                <button type="button" class="pill-btn" id="btn-mode-chain" style="height:28px;font-size:12px">Xích</button>
              </div>
            </div>
            <svg id="svg-gear" viewBox="0 0 460 190" style="width:100%;max-height:185px;background:#fff;border-radius:14px;border:1px solid var(--sky-bd)">
              <path id="chain-band" fill="none" stroke="#64748B" stroke-width="5" stroke-dasharray="6 4" style="display:none"/>
              <g id="gear1-g" transform="translate(155,95)"></g>
              <g id="gear2-g" transform="translate(305,95)"></g>
              <text id="gear-dir-lbl" x="230" y="180" text-anchor="middle" font-size="12.5" font-weight="800" fill="#1D4ED8">Ăn khớp ngoài: hai bánh quay NGƯỢC CHIỀU</text>
            </svg>
            <div style="display:grid;gap:6px">
              <div class="slider-row"><span>Bánh dẫn Z₁</span><input type="range" id="sl-z1" min="10" max="60" step="2" value="50"><span class="val-chip" id="val-z1">50 răng</span></div>
              <div class="slider-row"><span>Bánh bị dẫn Z₂</span><input type="range" id="sl-z2" min="10" max="60" step="2" value="20"><span class="val-chip" id="val-z2">20 răng</span></div>
              <div class="slider-row"><span>Tốc độ n₁</span><input type="range" id="sl-gn1" min="20" max="120" step="10" value="40"><span class="val-chip" id="val-gn1">40 v/ph</span></div>
            </div>
            <div style="display:flex;gap:8px;align-items:center;justify-content:space-between;background:#fff;padding:8px 12px;border-radius:12px;border:1px solid var(--sky-bd);font-size:13.5px;font-weight:800">
              <span>Tỉ số truyền <span style="color:#1D4ED8" id="out-gear-i">i = 0,4</span></span>
              <span>Bánh bị dẫn <span style="color:#0F766E" id="out-gear-n2">n₂ = 100 v/ph</span></span>
            </div>
          </div>
        </div>
      </div>
    </section>

    <!-- SLIDE 9: II.1 CƠ CẤU TAY QUAY - CON TRƯỢT -->
    <section class="slide" data-slide="9" data-sec="PHẦN II · 1" data-color="lavender">
      <div class="slide-inner">
        <div class="slide-head">
          <div>
            <h2>II.1 Cơ cấu tay quay – con trượt</h2>
            <p class="slide-lead">Biến đổi chuyển động quay tròn thành chuyển động tịnh tiến qua lại và ngược lại.</p>
          </div>
          <span class="badge tone-lavender">{icon("duotone:gear", 16)} Biến đổi chuyển động</span>
        </div>

        <div class="grid-2" style="flex:1">
          <div class="card tone-lavender" style="justify-content:space-between">
            <div style="display:flex;align-items:center;justify-content:space-between">
              <b style="font-size:14.5px;color:var(--lav-fg)">Hoạt họa nguyên lí &amp; Nhận biết bộ phận</b>
              <button type="button" class="pill-btn" id="btn-cs-play" style="height:28px;font-size:12px">{icon("regular:pause", 14)} Tạm dừng</button>
            </div>
            <svg id="svg-cs" viewBox="0 0 460 185" style="width:100%;max-height:175px;background:#fff;border-radius:14px;border:1px solid var(--lav-bd)">
              <line x1="230" y1="68" x2="435" y2="68" stroke="#94A3B8" stroke-width="5"/>
              <line x1="230" y1="122" x2="435" y2="122" stroke="#94A3B8" stroke-width="5"/>
              <circle cx="105" cy="95" r="50" fill="none" stroke="#CBD5E1" stroke-width="2" stroke-dasharray="5 5"/>
              <polygon points="105,95 93,115 117,115" fill="#E2D4F3" stroke="#6D28D9" stroke-width="2"/>
              <line id="cs-crank" x1="105" y1="95" x2="105" y2="45" stroke="#2563EB" stroke-width="7" stroke-linecap="round"/>
              <line id="cs-rod" x1="105" y1="45" x2="295" y2="95" stroke="#D97706" stroke-width="6" stroke-linecap="round"/>
              <rect id="cs-slider" x="270" y="73" width="54" height="44" rx="7" fill="#DBEAFE" stroke="#1D4ED8" stroke-width="4"/>
              <circle cx="105" cy="95" r="5" fill="#1E293B"/>
              <circle id="cs-b" cx="105" cy="45" r="5" fill="#fff" stroke="#1E293B" stroke-width="2.5"/>
              <circle id="cs-c" cx="297" cy="95" r="5" fill="#fff" stroke="#1E293B" stroke-width="2.5"/>
              <g font-family="Segoe UI,Arial" font-size="13" font-weight="800" text-anchor="middle">
                <circle id="cs-n1" cx="105" cy="70" r="13" fill="#fff" stroke="#2563EB" stroke-width="2"/><text id="cs-t1" x="105" y="75" fill="#2563EB">1</text>
                <circle id="cs-n2" cx="200" cy="70" r="13" fill="#fff" stroke="#D97706" stroke-width="2"/><text id="cs-t2" x="200" y="75" fill="#D97706">2</text>
                <circle id="cs-n3" cx="297" cy="95" r="13" fill="#fff" stroke="#1D4ED8" stroke-width="2"/><text id="cs-t3" x="297" y="100" fill="#1D4ED8">3</text>
              </g>
              <text x="105" y="168" text-anchor="middle" font-size="12" fill="#475569">Tay quay quay tròn quanh A</text>
              <text x="335" y="168" text-anchor="middle" font-size="12" fill="#475569">Con trượt tịnh tiến trên giá đỡ (4)</text>
            </svg>
            <div style="display:grid;grid-template-columns:repeat(3,1fr);gap:8px">
              <div><small style="font-weight:700">1 là gì?</small><select class="inp" id="s9-1" style="width:100%"><option value="">-- Chọn --</option><option>Tay quay</option><option>Thanh truyền</option><option>Con trượt</option></select></div>
              <div><small style="font-weight:700">2 là gì?</small><select class="inp" id="s9-2" style="width:100%"><option value="">-- Chọn --</option><option>Tay quay</option><option>Thanh truyền</option><option>Con trượt</option></select></div>
              <div><small style="font-weight:700">3 là gì?</small><select class="inp" id="s9-3" style="width:100%"><option value="">-- Chọn --</option><option>Tay quay</option><option>Thanh truyền</option><option>Con trượt</option></select></div>
            </div>
            <div style="display:flex;align-items:center;gap:10px">
              <button type="button" class="btn btn-primary" onclick="checkSlide9()">{icon("regular:check-circle", 17)} Kiểm tra</button>
              <div class="fb-note" id="fb-s9" style="flex:1;margin:0"></div>
            </div>
          </div>

          <div class="card soft" style="justify-content:space-between">
            <div class="fig-box">
              <img src="assets/img/h7_4_xi_lanh.png" alt="Hình 7.4 Mô hình tay quay con trượt và xi lanh pít tông" class="zoomable">
              <span class="zoom-hint">{icon("regular:magnifying-glass-plus", 15)}</span>
              <div class="fig-cap">Hình 7.4. Đối chiếu sang cơ cấu xi lanh – pít tông trong động cơ đốt trong.</div>
            </div>
            <div style="display:grid;grid-template-columns:1fr 1fr;gap:8px;font-size:13px">
              <div class="card" style="padding:8px 11px"><b>1. Tay quay</b> ↔ Trục khuỷu</div>
              <div class="card" style="padding:8px 11px"><b>2. Thanh truyền</b> ↔ Thanh truyền</div>
              <div class="card" style="padding:8px 11px"><b>3. Con trượt</b> ↔ Pít tông</div>
              <div class="card" style="padding:8px 11px"><b>4. Giá đỡ</b> ↔ Xi lanh</div>
            </div>
            <div style="font-size:13px;color:var(--muted)">
              • Con trượt và giá đỡ nối bằng <b>khớp tịnh tiến</b>; các chi tiết còn lại nối bằng <b>khớp quay</b>.<br>
              • Mở rộng: cơ cấu <i>bánh răng – thanh răng</i>, <i>trục vít – đai ốc</i> cũng biến đổi quay ↔ tịnh tiến.
            </div>
          </div>
        </div>
      </div>
    </section>

    <!-- SLIDE 10: II.2 CƠ CẤU TAY QUAY - THANH LẮC -->
    <section class="slide" data-slide="10" data-sec="PHẦN II · 2" data-color="lavender">
      <div class="slide-inner">
        <div class="slide-head">
          <div>
            <h2>II.2 Cơ cấu tay quay – thanh lắc</h2>
            <p class="slide-lead">Biến đổi chuyển động quay thành chuyển động lắc qua lại (và ngược lại) với 4 khâu nối bằng khớp quay.</p>
          </div>
          <span class="badge tone-lavender">{icon("duotone:arrows-clockwise", 16)} Quay ↔ Lắc</span>
        </div>

        <div class="grid-2" style="flex:1">
          <div class="card tone-lavender" style="justify-content:space-between">
            <div style="display:flex;align-items:center;justify-content:space-between">
              <b style="font-size:14.5px;color:var(--lav-fg)">Hoạt họa cơ cấu 4 khâu ABCD</b>
              <button type="button" class="pill-btn" id="btn-cr-play" style="height:28px;font-size:12px">{icon("regular:pause", 14)} Tạm dừng</button>
            </div>
            <svg id="svg-cr" viewBox="0 0 460 190" style="width:100%;max-height:175px;background:#fff;border-radius:14px;border:1px solid var(--lav-bd)">
              <circle cx="115" cy="78" r="28" fill="none" stroke="#CBD5E1" stroke-width="2" stroke-dasharray="4 4"/>
              <line x1="115" y1="78" x2="255" y2="128" stroke="#64748B" stroke-width="3.5" stroke-dasharray="6 4"/>
              <line id="cr-ab" x1="115" y1="78" x2="143" y2="78" stroke="#2563EB" stroke-width="6" stroke-linecap="round"/>
              <line id="cr-bc" x1="143" y1="78" x2="285" y2="45" stroke="#D97706" stroke-width="6" stroke-linecap="round"/>
              <line id="cr-cd" x1="285" y1="45" x2="255" y2="128" stroke="#0F766E" stroke-width="7" stroke-linecap="round"/>
              <circle cx="115" cy="78" r="5" fill="#1E293B"/>
              <circle cx="255" cy="128" r="5" fill="#1E293B"/>
              <circle id="cr-b" cx="143" cy="78" r="5" fill="#fff" stroke="#2563EB" stroke-width="2.5"/>
              <circle id="cr-c" cx="285" cy="45" r="5" fill="#fff" stroke="#0F766E" stroke-width="2.5"/>
              <text x="102" y="120" font-size="12" font-weight="800" fill="#1E293B">A</text>
              <text x="266" y="134" font-size="12" font-weight="800" fill="#1E293B">D (Giá đỡ)</text>
              <text x="36" y="176" font-size="12" font-weight="700" fill="#2563EB">AB: Tay quay (quay tròn)</text>
              <text x="238" y="176" font-size="12" font-weight="700" fill="#0F766E">CD: Thanh lắc (lắc qua lại)</text>
            </svg>
            <div class="card soft" style="padding:10px 12px;gap:6px">
              <b style="font-size:13.5px">Chốt nhanh chuyển động đầu ra (từ Phiếu học tập):</b>
              <div style="display:grid;grid-template-columns:1fr 1fr;gap:8px;align-items:center;font-size:13.5px">
                <span>1. Tay quay – con trượt:</span>
                <select class="inp" id="s10-o1"><option value="">-- Chọn --</option><option>Quay</option><option>Tịnh tiến qua lại</option><option>Lắc</option></select>
                <span>2. Tay quay – thanh lắc:</span>
                <select class="inp" id="s10-o2"><option value="">-- Chọn --</option><option>Quay</option><option>Tịnh tiến qua lại</option><option>Lắc</option></select>
              </div>
              <div style="display:flex;align-items:center;gap:10px;margin-top:2px">
                <button type="button" class="btn btn-primary" onclick="checkSlide10()" style="padding:7px 14px;font-size:13.5px">{icon("regular:check-circle", 16)} Kiểm tra</button>
                <div class="fb-note" id="fb-s10" style="flex:1;margin:0"></div>
              </div>
            </div>
          </div>

          <div class="card soft" style="justify-content:space-between">
            <div class="fig-box">
              <img src="assets/img/h7_5_may_khau.png" alt="Hình 7.5 Mô hình tay quay thanh lắc và máy khâu đạp chân" class="zoomable">
              <span class="zoom-hint">{icon("regular:magnifying-glass-plus", 15)}</span>
              <div class="fig-cap">Hình 7.5. Đối chiếu chuẩn SGK trên máy khâu đạp chân (đã sửa lỗi tráo tên của bản cũ).</div>
            </div>
            <div style="display:grid;gap:7px;font-size:13.5px">
              <div class="card tone-mint" style="padding:8px 12px;flex-direction:row;justify-content:space-between">
                <b>Tay quay (AB)</b><span>↔ <b>3. Vô lăng dẫn</b> (quay tròn đều)</span>
              </div>
              <div class="card" style="padding:8px 12px;flex-direction:row;justify-content:space-between">
                <b>Thanh truyền (BC)</b><span>↔ <b>2. Thanh truyền</b></span>
              </div>
              <div class="card tone-amber" style="padding:8px 12px;flex-direction:row;justify-content:space-between">
                <b>Thanh lắc (CD)</b><span>↔ <b>1. Bàn đạp</b> (lắc qua lại bằng chân)</span>
              </div>
            </div>
            <div style="font-size:13px;color:var(--muted)">
              <b>Ứng dụng:</b> máy khâu đạp chân, máy dệt, cần gạt nước kính ô tô, xe tự đẩy...
            </div>
          </div>
        </div>
      </div>
    </section>

    <!-- SLIDE 11: III. THỰC HÀNH -->
    <section class="slide" data-slide="11" data-sec="PHẦN III" data-color="amber">
      <div class="slide-inner">
        <div class="slide-head">
          <div>
            <h2>III. Thực hành: Tháo lắp &amp; Tính tỉ số truyền (SGK tr.41)</h2>
            <p class="slide-lead">Thực hiện đúng quy trình 3 bước, đo thông số trên bộ mô hình và kiểm tra phép tính tỉ số truyền lí thuyết.</p>
          </div>
          <span class="badge tone-amber">{icon("duotone:wrench", 16)} Thực hành</span>
        </div>

        <div class="grid-2 w60" style="align-items:center">
          <div class="grid-3" style="gap:10px">
            <div class="card tone-sky" style="padding:11px 12px;gap:5px">
              <span class="badge tone-sky">Bước 1</span>
              <b style="font-size:13.5px">Đo &amp; đếm</b>
              <span style="font-size:12.5px;color:var(--muted)">Đo đường kính bánh đai <i>D</i><sub>1</sub>, <i>D</i><sub>2</sub> và đếm số răng <i>Z</i><sub>1</sub>, <i>Z</i><sub>2</sub>.</span>
            </div>
            <div class="card tone-mint" style="padding:11px 12px;gap:5px">
              <span class="badge tone-mint">Bước 2</span>
              <b style="font-size:13.5px">Lắp ráp</b>
              <span style="font-size:12.5px;color:var(--muted)">Lắp bộ truyền đai, bánh răng, tay quay – con trượt lên đế gá.</span>
            </div>
            <div class="card tone-lavender" style="padding:11px 12px;gap:5px">
              <span class="badge tone-lavender">Bước 3</span>
              <b style="font-size:13.5px">Kiểm tra</b>
              <span style="font-size:12.5px;color:var(--muted)">Quay thử, đếm vòng và tính tỉ số truyền ghi vào bảng.</span>
            </div>
          </div>
          <div class="fig-box" style="padding:8px">
            <img src="assets/img/thuc_hanh_a_b.png" alt="Bộ mô hình thực hành truyền và biến đổi chuyển động" class="zoomable" style="max-height:145px">
            <span class="zoom-hint">{icon("regular:magnifying-glass-plus", 15)}</span>
            <div class="fig-cap">Bộ mô hình thực hành a) Truyền đai, b) Truyền bánh răng.</div>
          </div>
        </div>

        <div class="card" style="flex:1;justify-content:space-between">
          <div style="display:flex;align-items:center;justify-content:space-between;flex-wrap:wrap;gap:8px">
            <b style="font-size:15px">Bảng tính tỉ số truyền thực hành (tự động chấm kết quả)</b>
            <button type="button" class="pill-btn" id="btn-prac-sample">{icon("duotone:sparkle", 15)} Nạp số liệu mẫu (80/160 · 20/40)</button>
          </div>
          <table class="tbl">
            <tr>
              <th>Cơ cấu đo kiểm</th>
              <th>Bánh dẫn (<i>D</i><sub>1</sub> hoặc <i>Z</i><sub>1</sub>)</th>
              <th>Bánh bị dẫn (<i>D</i><sub>2</sub> hoặc <i>Z</i><sub>2</sub>)</th>
              <th>Tỉ số truyền lí thuyết em tính (<i>i</i>)</th>
            </tr>
            <tr>
              <td><b>1. Bộ truyền động đai</b> (<i>i</i> = <i>D</i><sub>2</sub> / <i>D</i><sub>1</sub>)</td>
              <td><input class="inp" id="p-d1" type="number" value="80" style="width:95px"> mm</td>
              <td><input class="inp" id="p-d2" type="number" value="160" style="width:95px"> mm</td>
              <td><input class="inp" id="p-idai" type="text" placeholder="nhập i" style="width:110px"></td>
            </tr>
            <tr>
              <td><b>2. Cặp bánh răng ăn khớp</b> (<i>i</i> = <i>Z</i><sub>2</sub> / <i>Z</i><sub>1</sub>)</td>
              <td><input class="inp" id="p-z1" type="number" value="20" style="width:95px"> răng</td>
              <td><input class="inp" id="p-z2" type="number" value="40" style="width:95px"> răng</td>
              <td><input class="inp" id="p-irang" type="text" placeholder="nhập i" style="width:110px"></td>
            </tr>
          </table>
          <div style="display:flex;align-items:center;gap:12px;flex-wrap:wrap">
            <button type="button" class="btn btn-primary" onclick="checkSlide11()">{icon("regular:check-circle", 17)} Kiểm tra kết quả</button>
            <div class="fb-note" id="fb-s11" style="flex:1;margin:0"></div>
          </div>
        </div>
      </div>
    </section>

    <!-- SLIDE 12: IV. PHIẾU HỌC TẬP TƯƠNG TÁC 16:9 -->
    <section class="slide" data-slide="12" data-sec="PHIẾU HỌC TẬP" data-color="pink">
      <div class="slide-inner">
        <div class="slide-head">
          <div>
            <h2>IV. Phân loại cơ cấu &amp; Mở Phiếu học tập tương tác 16:9</h2>
            <p class="slide-lead">Hoàn thành bài phân loại 5 thẻ rồi mở Phiếu học tập tương tác để tự chấm thang điểm 10 và gửi ảnh qua Zalo.</p>
          </div>
          <span class="badge tone-pink">{icon("duotone:clipboard-text", 16)} Tương tác tổng hợp</span>
        </div>

        <div class="grid-2 w60" style="flex:1">
          <div class="card" style="justify-content:space-between">
            <div>
              <b style="font-size:14.5px">Nhiệm vụ: Kéo (hoặc chạm) 5 thẻ vào đúng 2 nhóm cơ cấu</b>
              <div class="sort-bank" id="s12-bank" style="margin-top:8px">
                <span class="sort-chip" draggable="true" data-id="belt" data-grp="truyen">Bánh đai và dây đai</span>
                <span class="sort-chip" draggable="true" data-id="slider" data-grp="biendoi">Tay quay – con trượt</span>
                <span class="sort-chip" draggable="true" data-id="chain" data-grp="truyen">Đĩa xích và dây xích</span>
                <span class="sort-chip" draggable="true" data-id="rocker" data-grp="biendoi">Tay quay – thanh lắc</span>
                <span class="sort-chip" draggable="true" data-id="gear" data-grp="truyen">Các bánh răng ăn khớp</span>
              </div>
            </div>
            <div class="grid-2" style="gap:10px">
              <div class="sort-zone" data-accept="truyen"><h4>A. Truyền chuyển động</h4></div>
              <div class="sort-zone" data-accept="biendoi"><h4>B. Biến đổi chuyển động</h4></div>
            </div>
            <div style="display:flex;align-items:center;gap:10px;flex-wrap:wrap">
              <button type="button" class="btn btn-primary" onclick="checkSlide12()">{icon("regular:check-circle", 17)} Kiểm tra phân loại</button>
              <button type="button" class="btn btn-soft" onclick="resetSlide12()">Xếp lại</button>
              <div class="fb-note" id="fb-s12" style="flex:1;margin:0"></div>
            </div>
          </div>

          <div class="card tone-pink" style="justify-content:space-between">
            <div>
              <div class="card-title-row">
                <div class="icon-box tone-pink">{icon("duotone:paper-plane-tilt", 26)}</div>
                <div>
                  <span class="badge tone-pink">Tổng hợp 18 slide · Thang 10</span>
                  <h3 style="margin-top:4px">Phiếu học tập tương tác Bài 7</h3>
                </div>
              </div>
              <p style="font-size:13.5px;color:var(--ink);margin:10px 0 8px;line-height:1.45">
                Phiếu học tập tương tác tích hợp đầy đủ các dạng bài tập thay thế trắc nghiệm rời rạc:
              </p>
              <ul style="margin:0;padding-left:18px;font-size:13px;color:var(--muted);line-height:1.55">
                <li>Nhận biết bộ phận không lộ đáp án (truyền đai &amp; tay quay – con trượt).</li>
                <li>Đúng–Sai 5 ý, tính tỉ số truyền, điền từ và ghép ứng dụng thực tế.</li>
                <li>Chấm tự động thang điểm <b>10,0</b> và tạo <b>ảnh PNG phiếu điểm</b> gửi Zalo cho thầy Nông Văn Hùng.</li>
              </ul>
            </div>
            <div style="display:grid;gap:8px">
              <button type="button" class="btn btn-pink" id="btn-open-phieu" style="padding:13px 18px;font-size:15.5px">
                {icon("duotone:clipboard-text", 20)}
                <span>Mở Phiếu học tập tương tác (Thang 10 &amp; Gửi Zalo)</span>
              </button>
              <a href="phieu-tuong-tac/Phieu_tuong_tac_Bai7_CN8_16x9.html" target="_blank" rel="noopener" class="btn btn-soft" style="text-decoration:none;font-size:13px">
                Mở Phiếu ở tab trình duyệt riêng ↗
              </a>
            </div>
          </div>
        </div>
      </div>
    </section>

    <!-- SLIDE 13: MỞ RỘNG (VIDEO) · VẬN DỤNG & TỰ ĐÁNH GIÁ -->
    <section class="slide" data-slide="13" data-sec="TỔNG KẾT" data-color="sky">
      <div class="slide-inner">
        <div class="slide-head">
          <div>
            <h2>Mở rộng · Vận dụng &amp; Tự đánh giá cuối bài</h2>
            <p class="slide-lead">Xem video minh hoạ (cần Internet), ghi nhớ nhiệm vụ về nhà và tự đánh giá mức độ làm chủ kiến thức.</p>
          </div>
          <span class="badge tone-sky">{icon("duotone:graduation-cap", 16)} Tổng kết</span>
        </div>

        <div class="grid-2" style="flex:1">
          <div style="display:flex;flex-direction:column;gap:10px;min-height:0">
            <div class="card tone-sky" style="padding:12px 14px;gap:8px">
              <div style="display:flex;align-items:center;justify-content:space-between">
                <b style="font-size:14px">Video mở rộng: 5 cơ cấu biến quay thành tịnh tiến (~4 phút)</b>
                <span class="badge tone-sky">{icon("duotone:film-strip", 14)} Bấm để tải</span>
              </div>
              <div id="yt-slot" style="position:relative;aspect-ratio:16/9;max-height:200px;width:100%;border-radius:12px;overflow:hidden;background:linear-gradient(135deg,#1E3A8A,#0F766E);color:#fff;display:grid;place-items:center;cursor:pointer" onclick="loadVideo()">
                <div style="text-align:center;padding:10px">
                  <div style="width:52px;height:52px;margin:0 auto 6px;border-radius:50%;background:rgba(255,255,255,0.92);color:#DC2626;display:grid;place-items:center">{icon("regular:play", 24)}</div>
                  <div style="font-weight:800;font-size:14px">Bấm để phát video minh hoạ YouTube</div>
                  <div style="font-size:12px;opacity:.85">Chỉ tải khi bấm để giữ bài giảng nhẹ mượt</div>
                </div>
              </div>
              <a href="https://www.youtube.com/watch?v=x9luqtN8FSU" target="_blank" rel="noopener" style="font-size:12.5px;color:var(--sky-fg);font-weight:700;text-decoration:none;display:inline-flex;align-items:center;gap:5px">
                {icon("regular:youtube-logo", 16)} Mở video dự phòng trên YouTube ↗
              </a>
            </div>

            <div class="card tone-amber" style="padding:11px 14px;gap:4px">
              <b style="font-size:14px">Vận dụng &amp; Hướng dẫn về nhà</b>
              <div style="font-size:13px;line-height:1.45">
                • Tìm 2 máy móc/đồ dùng gia đình có bộ truyền hoặc biến đổi chuyển động.<br>
                • Ôn công thức <i>i</i> = <i>n</i><sub>1</sub>/<i>n</i><sub>2</sub> = <i>D</i><sub>2</sub>/<i>D</i><sub>1</sub> = <i>Z</i><sub>2</sub>/<i>Z</i><sub>1</sub> và chuẩn bị <b>Bài 8: Gia công cơ khí bằng tay</b>.
              </div>
            </div>
          </div>

          <div class="card" style="justify-content:space-between">
            <div>
              <b style="font-size:15px">Bảng tự đánh giá mức độ hiểu bài (chạm chọn từng dòng)</b>
              <table class="tbl" style="margin-top:8px" id="self-eval">
                <tr><th>Tiêu chí mục tiêu</th><th style="width:268px">Mức tự tin của em</th></tr>
                <tr><td>1. Phân biệt truyền vs biến đổi</td><td><div class="eval-grp" data-row="0" style="display:flex;gap:5px;flex-wrap:nowrap;white-space:nowrap"><button type="button" class="pill-btn eval-b" style="height:26px;font-size:11.5px;padding:0 9px">Chưa chắc</button><button type="button" class="pill-btn eval-b" style="height:26px;font-size:11.5px;padding:0 9px">Xem lại</button><button type="button" class="pill-btn eval-b" style="height:26px;font-size:11.5px;padding:0 9px">Tự tin</button></div></td></tr>
                <tr><td>2. Xác định chiều quay đai, răng, xích</td><td><div class="eval-grp" data-row="1" style="display:flex;gap:5px;flex-wrap:nowrap;white-space:nowrap"><button type="button" class="pill-btn eval-b" style="height:26px;font-size:11.5px;padding:0 9px">Chưa chắc</button><button type="button" class="pill-btn eval-b" style="height:26px;font-size:11.5px;padding:0 9px">Xem lại</button><button type="button" class="pill-btn eval-b" style="height:26px;font-size:11.5px;padding:0 9px">Tự tin</button></div></td></tr>
                <tr><td>3. Tính đúng tỉ số truyền <i>i</i></td><td><div class="eval-grp" data-row="2" style="display:flex;gap:5px;flex-wrap:nowrap;white-space:nowrap"><button type="button" class="pill-btn eval-b" style="height:26px;font-size:11.5px;padding:0 9px">Chưa chắc</button><button type="button" class="pill-btn eval-b" style="height:26px;font-size:11.5px;padding:0 9px">Xem lại</button><button type="button" class="pill-btn eval-b" style="height:26px;font-size:11.5px;padding:0 9px">Tự tin</button></div></td></tr>
                <tr><td>4. Nêu cấu tạo &amp; ứng dụng tay quay</td><td><div class="eval-grp" data-row="3" style="display:flex;gap:5px;flex-wrap:nowrap;white-space:nowrap"><button type="button" class="pill-btn eval-b" style="height:26px;font-size:11.5px;padding:0 9px">Chưa chắc</button><button type="button" class="pill-btn eval-b" style="height:26px;font-size:11.5px;padding:0 9px">Xem lại</button><button type="button" class="pill-btn eval-b" style="height:26px;font-size:11.5px;padding:0 9px">Tự tin</button></div></td></tr>
              </table>
              <div class="fb-note ok show" id="eval-sum" style="margin-top:8px">Hãy đánh dấu cả 4 tiêu chí trên để tổng kết bài học!</div>
            </div>

            <div style="border-top:1px dashed var(--line);padding-top:8px;font-size:12px;color:var(--muted);display:flex;justify-content:space-between;flex-wrap:wrap;gap:6px">
              <span>© 2026 Thầy Nông Văn Hùng &amp; Cộng đồng AI Giáo dục Đồng Nai</span>
              <span>Giọng đọc AI (CIT Voice Studio)</span>
            </div>
          </div>
        </div>
      </div>
    </section>

  </main>
</div>

<!-- BOTTOM FLOATING DOCK -->
<nav class="dock" id="dock" aria-label="Điều hướng bài giảng">
  <button type="button" class="dock-btn" id="btn-prev" aria-label="Slide trước" title="Lùi (←)">{icon("regular:caret-left", 20)}</button>
  <button type="button" class="dock-btn" id="btn-toc" aria-label="Mục lục bài học" title="Mục lục">{icon("regular:house", 19)}</button>
  <button type="button" class="dock-btn" id="btn-next" aria-label="Slide kế tiếp" title="Tiến (→)">{icon("regular:caret-right", 20)}</button>
  <span class="pos-lbl" id="pos-lbl">01 / 13</span>
  <span class="dock-sep"></span>
  <div class="dots" id="dots">{dots_html}</div>
  <span class="dock-sep"></span>
  <button type="button" class="dock-btn" id="btn-mute" aria-label="Bật hoặc tắt giọng đọc" title="Bật/Tắt tiếng">{icon("regular:speaker-high", 19)}</button>
  <button type="button" class="dock-btn" id="btn-fs" aria-label="Toàn màn hình" title="Toàn màn hình (F11)">{icon("regular:arrows-out", 18)}</button>
</nav>

<!-- MODAL: MỤC LỤC -->
<div class="modal-bg" id="modal-toc" role="dialog" aria-modal="true" aria-label="Mục lục 13 slide">
  <button type="button" class="x-close" onclick="closeToc()" aria-label="Đóng mục lục">{icon("regular:x", 22)}</button>
  <div class="toc-box" onclick="event.stopPropagation()">
    <div style="display:flex;align-items:center;justify-content:space-between;gap:10px;flex-wrap:wrap">
      <div>
        <h3 style="margin:0;font-size:20px">Mục lục Bài 7: Truyền và biến đổi chuyển động</h3>
        <div style="font-size:13px;color:var(--muted);margin-top:2px" id="toc-progress-txt">Đã xem 1 / 13 chặng</div>
      </div>
      <span class="badge tone-sky">Công nghệ 8 · KNTT</span>
    </div>
    <div class="toc-grid">{toc_items_html}</div>
  </div>
</div>

<!-- MODAL: LIGHTBOX ẢNH -->
<div class="modal-bg" id="modal-lb" role="dialog" aria-modal="true" aria-label="Phóng to hình minh hoạ">
  <button type="button" class="x-close" onclick="closeLb()" aria-label="Đóng ảnh">{icon("regular:x", 22)}</button>
  <div style="text-align:center" onclick="event.stopPropagation()">
    <img id="lb-img" class="lb-img" src="" alt="">
    <div id="lb-cap" class="lb-cap"></div>
  </div>
</div>

<!-- MODAL: PHIẾU HỌC TẬP TƯƠNG TÁC -->
<div class="modal-bg" id="modal-phieu" role="dialog" aria-modal="true" aria-label="Phiếu học tập tương tác 16:9">
  <button type="button" class="x-close" onclick="closePhieu()" aria-label="Đóng phiếu học tập">{icon("regular:x", 22)}</button>
  <div class="phieu-frame-wrap" onclick="event.stopPropagation()">
    <div class="phieu-frame-bar">
      <span>Phiếu học tập tương tác 16:9 · Tự chấm thang điểm 10 &amp; Xuất ảnh gửi Zalo</span>
      <a href="phieu-tuong-tac/Phieu_tuong_tac_Bai7_CN8_16x9.html" target="_blank" rel="noopener" style="font-size:12.5px;color:#2563EB;text-decoration:none">Mở toàn trang mới ↗</a>
    </div>
    <iframe id="phieu-iframe" src="about:blank" title="Phiếu học tập tương tác Bài 7"></iframe>
  </div>
</div>

<script>
// ================= 1. NAVIGATION & STATE =================
const TOTAL = 13;
let cur = 1;
const slides = [...document.querySelectorAll('.slide')];
const dots = [...document.querySelectorAll('.dot')];
const state = {{
  visited: JSON.parse(localStorage.getItem('b7_visited') || '{{}}'),
  done: JSON.parse(localStorage.getItem('b7_done') || '{{}}'),
  muted: localStorage.getItem('b7_muted') === '1'
}};

const ICON_SPK_ON = `{icon("regular:speaker-high", 19)}`;
const ICON_SPK_OFF = `{icon("regular:speaker-slash", 19)}`;
const ICON_FS_IN = `{icon("regular:arrows-in", 18)}`;
const ICON_FS_OUT = `{icon("regular:arrows-out", 18)}`;
const ICON_PLAY = `{icon("regular:play", 14)}`;
const ICON_PAUSE = `{icon("regular:pause", 14)}`;

function saveProgress() {{
  localStorage.setItem('b7_visited', JSON.stringify(state.visited));
  localStorage.setItem('b7_done', JSON.stringify(state.done));
}}

function markDone(n) {{
  state.done[n] = true;
  saveProgress();
  updateNavUI();
  if (n === cur) {{
    const nextBtn = document.getElementById('btn-next');
    nextBtn.classList.remove('pulse');
    void nextBtn.offsetWidth;
    nextBtn.classList.add('pulse');
  }}
}}

function updateNavUI() {{
  document.getElementById('pos-lbl').textContent = String(cur).padStart(2, '0') + ' / ' + TOTAL;
  document.getElementById('btn-prev').disabled = (cur === 1);
  document.getElementById('btn-next').disabled = (cur === TOTAL);

  const actSlide = slides[cur - 1];
  const stg = document.getElementById('hdr-stage');
  stg.textContent = actSlide.dataset.sec;
  stg.className = 'stage-pill tone-' + actSlide.dataset.color;

  dots.forEach((d, idx) => {{
    const n = idx + 1;
    d.classList.toggle('active', n === cur);
    d.classList.toggle('done', !!state.done[n]);
  }});

  document.querySelectorAll('.toc-item').forEach(it => {{
    const n = Number(it.dataset.goto);
    it.classList.toggle('cur', n === cur);
    const dn = document.getElementById('toc-done-' + n);
    if (dn) dn.textContent = state.done[n] ? '✓' : (state.visited[n] ? '•' : '');
  }});
  const vCount = Object.keys(state.visited).length;
  document.getElementById('toc-progress-txt').textContent = `Đã mở ${{vCount}} / ${{TOTAL}} chặng`;
}}

function goSlide(n, silentAudio = false) {{
  const target = Math.max(1, Math.min(TOTAL, n));
  if (target === cur && slides[cur - 1].classList.contains('active') && silentAudio) return;
  cur = target;
  slides.forEach((s, idx) => s.classList.toggle('active', idx + 1 === cur));
  state.visited[cur] = true;
  saveProgress();
  document.getElementById('btn-next').classList.remove('pulse');
  updateNavUI();
  history.replaceState(null, '', '#s' + cur);
  if (!silentAudio && audioPrimed && !state.muted) playSlideAudio(cur);
}}

document.getElementById('btn-prev').onclick = () => {{ primeAudio(); goSlide(cur - 1); }};
document.getElementById('btn-next').onclick = () => {{ primeAudio(); goSlide(cur + 1); }};
dots.forEach(d => d.onclick = () => {{ primeAudio(); goSlide(Number(d.dataset.goto)); }});

// ================= 2. SINGLE-CHANNEL SMOOTH FADE AUDIO (A34) =================
const SLIDE_AUDIO = {{
  1:'s01', 2:'s02', 3:'s03', 4:'s04', 5:'s05', 6:'s06', 7:'s07',
  8:'s08', 9:'s09', 10:'s10', 11:'s11', 12:'s12', 13:'s13'
}};
let curAudio = null;
let audioPrimed = false;
const FADE_MS = 500;

function fadeOut(aud) {{
  if (!aud) return;
  var startVol = aud.volume;
  var t0 = performance.now();
  function step(now) {{
    var p = Math.min(1, (now - t0) / FADE_MS);
    aud.volume = Math.max(0, startVol * (1 - p));
    if (p < 1) requestAnimationFrame(step);
    else {{ try {{ aud.pause(); aud.currentTime = 0; }} catch (e) {{}} }}
  }}
  requestAnimationFrame(step);
}}

function fadeIn(aud) {{
  var t0 = performance.now();
  function step(now) {{
    if (aud.paused) return;
    var p = Math.min(1, (now - t0) / FADE_MS);
    aud.volume = Math.min(0.95, 0.95 * p);
    if (p < 1) requestAnimationFrame(step);
  }}
  requestAnimationFrame(step);
}}

function playClip(name) {{
  if (state.muted || !name) return;
  if (curAudio) fadeOut(curAudio);
  var a = new Audio('assets/audio/' + name + '.mp3');
  a.volume = 0;
  curAudio = a;
  a.play().then(() => fadeIn(a)).catch(() => {{}});
}}

function playSlideAudio(n) {{
  const id = SLIDE_AUDIO[n];
  if (id) playClip(id);
}}

function playFeedbackAudio(ok) {{
  if (state.muted) return;
  const pick = ok ? (Math.random() < 0.5 ? 'ok1' : 'ok2') : (Math.random() < 0.5 ? 'bad1' : 'bad2');
  playClip(pick);
}}

function primeAudio() {{
  if (!audioPrimed) {{
    audioPrimed = true;
    if (!state.muted) playSlideAudio(cur);
  }}
}}
document.addEventListener('click', () => {{
  if (!audioPrimed) {{
    audioPrimed = true;
  }}
}}, {{ once: true }});

function updateMuteIcon() {{
  document.getElementById('btn-mute').innerHTML = state.muted ? ICON_SPK_OFF : ICON_SPK_ON;
}}
updateMuteIcon();

document.getElementById('btn-mute').onclick = () => {{
  state.muted = !state.muted;
  localStorage.setItem('b7_muted', state.muted ? '1' : '0');
  updateMuteIcon();
  if (state.muted) {{
    if (curAudio) fadeOut(curAudio);
    curAudio = null;
  }} else {{
    audioPrimed = true;
    playSlideAudio(cur);
  }}
}};

document.getElementById('btn-replay').onclick = () => {{
  audioPrimed = true;
  if (state.muted) {{
    state.muted = false;
    localStorage.setItem('b7_muted', '0');
    updateMuteIcon();
  }}
  playSlideAudio(cur);
}};

// ================= 3. OVERLAYS & KEYBOARD =================
function openToc() {{ updateNavUI(); document.getElementById('modal-toc').classList.add('open'); }}
function closeToc() {{ document.getElementById('modal-toc').classList.remove('open'); }}
document.getElementById('btn-toc').onclick = openToc;
document.getElementById('modal-toc').onclick = closeToc;
document.querySelectorAll('.toc-item').forEach(b => b.onclick = () => {{
  primeAudio(); closeToc(); goSlide(Number(b.dataset.goto));
}});

function closeLb() {{ document.getElementById('modal-lb').classList.remove('open'); }}
document.getElementById('modal-lb').onclick = closeLb;
document.querySelectorAll('img.zoomable').forEach(img => {{
  img.addEventListener('click', () => {{
    document.getElementById('lb-img').src = img.src;
    document.getElementById('lb-cap').textContent = img.alt || 'Hình minh hoạ';
    document.getElementById('modal-lb').classList.add('open');
  }});
}});

function openPhieu() {{
  const fr = document.getElementById('phieu-iframe');
  if (fr.src.endsWith('about:blank')) fr.src = 'phieu-tuong-tac/Phieu_tuong_tac_Bai7_CN8_16x9.html';
  if (curAudio) fadeOut(curAudio);
  document.getElementById('modal-phieu').classList.add('open');
}}
function closePhieu() {{ document.getElementById('modal-phieu').classList.remove('open'); }}
document.getElementById('btn-open-phieu').onclick = openPhieu;
document.getElementById('btn-top-phieu').onclick = openPhieu;
document.getElementById('modal-phieu').onclick = closePhieu;

document.getElementById('btn-fs').onclick = () => {{
  if (!document.fullscreenElement) document.documentElement.requestFullscreen?.().catch(() => {{}});
  else document.exitFullscreen?.();
}};
document.addEventListener('fullscreenchange', () => {{
  document.getElementById('btn-fs').innerHTML = document.fullscreenElement ? ICON_FS_IN : ICON_FS_OUT;
}});

document.addEventListener('keydown', e => {{
  if (e.target.tagName === 'INPUT' || e.target.tagName === 'SELECT') return;
  if (e.key === 'Escape') {{ closeToc(); closeLb(); closePhieu(); return; }}
  if (e.key === 'ArrowRight' || e.key === ' ') {{ e.preventDefault(); primeAudio(); goSlide(cur + 1); }}
  if (e.key === 'ArrowLeft') {{ primeAudio(); goSlide(cur - 1); }}
  if (e.key === 'Home') goSlide(1);
  if (e.key === 'End') goSlide(TOTAL);
}});

// Mobile swipe
let tx = 0, ty = 0;
document.addEventListener('touchstart', e => {{ tx = e.touches[0].clientX; ty = e.touches[0].clientY; }}, {{ passive: true }});
document.addEventListener('touchend', e => {{
  const dx = e.changedTouches[0].clientX - tx, dy = e.changedTouches[0].clientY - ty;
  if (Math.abs(dx) > 50 && Math.abs(dx) > Math.abs(dy) * 1.5) goSlide(dx < 0 ? cur + 1 : cur - 1);
}}, {{ passive: true }});

// ================= 4. CONFETTI FX =================
function burstConfetti() {{
  const cvs = document.getElementById('fx-confetti');
  const ctx = cvs.getContext('2d');
  cvs.width = window.innerWidth; cvs.height = window.innerHeight;
  const cols = ['#2563EB','#10B981','#F59E0B','#EC4899','#8B5CF6','#06B6D4'];
  const parts = Array.from({{ length: 65 }}, () => ({{
    x: cvs.width * (0.25 + Math.random() * 0.5),
    y: cvs.height * 0.35,
    vx: (Math.random() - 0.5) * 11,
    vy: -Math.random() * 10 - 3,
    r: 4 + Math.random() * 5,
    c: cols[Math.floor(Math.random() * cols.length)],
    a: 1
  }}));
  let frame = 0;
  function tick() {{
    ctx.clearRect(0, 0, cvs.width, cvs.height);
    parts.forEach(p => {{
      p.x += p.vx; p.y += p.vy; p.vy += 0.36; p.a -= 0.015;
      if (p.a > 0) {{
        ctx.globalAlpha = p.a; ctx.fillStyle = p.c;
        ctx.fillRect(p.x, p.y, p.r, p.r * 0.65);
      }}
    }});
    if (++frame < 75) requestAnimationFrame(tick);
    else ctx.clearRect(0, 0, cvs.width, cvs.height);
  }}
  requestAnimationFrame(tick);
}}

// ================= 5. QUIZ & INTERACTIVE CHECKS =================
document.querySelectorAll('.opt-list').forEach(box => {{
  const qid = box.dataset.quiz;
  const ans = box.dataset.ans;
  box.querySelectorAll('.opt-btn').forEach(btn => {{
    btn.addEventListener('click', () => {{
      box.querySelectorAll('.opt-btn').forEach(b => b.classList.remove('ok', 'bad', 'shake'));
      const ok = btn.dataset.v === ans;
      btn.classList.add(ok ? 'ok' : 'bad');
      if (!ok) btn.classList.add('shake');
      const fb = document.getElementById('fb-' + qid);
      if (fb) {{
        fb.className = 'fb-note show ' + (ok ? 'ok' : 'bad');
        fb.textContent = ok
          ? (qid === 's5q1' ? 'Chính xác! Vì n₁/n₂ = D₂/D₁ nên đường kính tỉ lệ nghịch với tốc độ quay.' : 'Chính xác! Em nhận diện cơ cấu rất đúng.')
          : 'Chưa đúng rồi! Em hãy quan sát lại hình và suy nghĩ thêm nhé.';
      }}
      playFeedbackAudio(ok);
      if (ok) {{
        burstConfetti();
        if (qid === 's2q1' || qid === 's2q2') markDone(2);
        if (qid === 's5q1') markDone(5);
      }}
    }});
  }});
}});

function checkSlide4() {{
  const a1 = document.getElementById('s4-1'), a2 = document.getElementById('s4-2'), a3 = document.getElementById('s4-3');
  const checks = [[a1, 'Bánh dẫn'], [a2, 'Dây đai'], [a3, 'Bánh bị dẫn']];
  let right = 0;
  checks.forEach(([el, want]) => {{
    const ok = el.value === want;
    el.classList.toggle('ok', ok); el.classList.toggle('bad', !ok);
    if (ok) right++;
  }});
  const fb = document.getElementById('fb-s4');
  const allOk = right === 3;
  fb.className = 'fb-note show ' + (allOk ? 'ok' : 'bad');
  fb.textContent = allOk ? 'Xuất sắc! 1: Bánh dẫn · 2: Dây đai · 3: Bánh bị dẫn.' : `Đúng ${{right}}/3 vị trí. Gợi ý: 2 nối giữa hai bánh là dây đai!`;
  playFeedbackAudio(allOk);
  if (allOk) {{ burstConfetti(); markDone(4); }}
}}

function checkSlide9() {{
  const checks = [['s9-1', 'Tay quay'], ['s9-2', 'Thanh truyền'], ['s9-3', 'Con trượt']];
  let right = 0;
  checks.forEach(([id, want]) => {{
    const el = document.getElementById(id);
    const ok = el.value === want;
    el.classList.toggle('ok', ok); el.classList.toggle('bad', !ok);
    if (ok) right++;
  }});
  const fb = document.getElementById('fb-s9');
  const allOk = right === 3;
  fb.className = 'fb-note show ' + (allOk ? 'ok' : 'bad');
  fb.textContent = allOk ? 'Chuẩn xác! 1: Tay quay · 2: Thanh truyền · 3: Con trượt.' : `Đúng ${{right}}/3 bộ phận. Xem lại thanh nào nối quay với trượt nhé!`;
  playFeedbackAudio(allOk);
  if (allOk) {{ burstConfetti(); markDone(9); }}
}}

function checkSlide10() {{
  const o1 = document.getElementById('s10-o1'), o2 = document.getElementById('s10-o2');
  const ok1 = o1.value === 'Tịnh tiến qua lại', ok2 = o2.value === 'Lắc';
  o1.classList.toggle('ok', ok1); o1.classList.toggle('bad', !ok1);
  o2.classList.toggle('ok', ok2); o2.classList.toggle('bad', !ok2);
  const allOk = ok1 && ok2;
  const fb = document.getElementById('fb-s10');
  fb.className = 'fb-note show ' + (allOk ? 'ok' : 'bad');
  fb.textContent = allOk ? 'Chính xác! Con trượt chuyển động tịnh tiến qua lại; thanh lắc dao động lắc.' : 'Kiểm tra lại tên đầu ra của từng cơ cấu nhé!';
  playFeedbackAudio(allOk);
  if (allOk) {{ burstConfetti(); markDone(10); }}
}}

function checkSlide11() {{
  const d1 = parseFloat(document.getElementById('p-d1').value);
  const d2 = parseFloat(document.getElementById('p-d2').value);
  const z1 = parseFloat(document.getElementById('p-z1').value);
  const z2 = parseFloat(document.getElementById('p-z2').value);
  const idaiIn = document.getElementById('p-idai');
  const irangIn = document.getElementById('p-irang');
  const uDai = parseFloat(idaiIn.value.replace(',', '.'));
  const uRang = parseFloat(irangIn.value.replace(',', '.'));
  const wantDai = d2 / d1, wantRang = z2 / z1;
  const ok1 = isFinite(uDai) && Math.abs(uDai - wantDai) < 0.02;
  const ok2 = isFinite(uRang) && Math.abs(uRang - wantRang) < 0.02;
  idaiIn.classList.toggle('ok', ok1); idaiIn.classList.toggle('bad', !ok1);
  irangIn.classList.toggle('ok', ok2); irangIn.classList.toggle('bad', !ok2);
  const allOk = ok1 && ok2;
  const fb = document.getElementById('fb-s11');
  fb.className = 'fb-note show ' + (allOk ? 'ok' : 'bad');
  fb.textContent = allOk
    ? `Tuyệt vời! i(đai) = ${{wantDai.toFixed(2).replace(/\\.?0+$/, '').replace('.', ',')}} và i(bánh răng) = ${{wantRang.toFixed(2).replace(/\\.?0+$/, '').replace('.', ',')}}. Em đã áp dụng đúng công thức!`
    : `Lưu ý công thức chuẩn: i = D₂ / D₁ = ${{(d2/d1).toFixed(2).replace(/\\.?0+$/, '')}} và i = Z₂ / Z₁ = ${{(z2/z1).toFixed(2).replace(/\\.?0+$/, '')}}.`;
  playFeedbackAudio(allOk);
  if (allOk) {{ burstConfetti(); markDone(11); }}
}}
document.getElementById('btn-prac-sample').onclick = () => {{
  document.getElementById('p-d1').value = 80;
  document.getElementById('p-d2').value = 160;
  document.getElementById('p-z1').value = 20;
  document.getElementById('p-z2').value = 40;
  document.getElementById('p-idai').value = '2';
  document.getElementById('p-irang').value = '2';
  checkSlide11();
}};

// Slide 12 Drag + Tap Sort
let pickedChip = null;
const s12Bank = document.getElementById('s12-bank');
const s12Zones = [...document.querySelectorAll('.sort-zone')];
document.querySelectorAll('.sort-chip').forEach(ch => {{
  ch.addEventListener('dragstart', e => {{ pickedChip = ch; e.dataTransfer.setData('text/plain', ch.dataset.id); }});
  ch.addEventListener('click', e => {{
    e.stopPropagation();
    document.querySelectorAll('.sort-chip').forEach(x => x.classList.remove('sel'));
    ch.classList.add('sel'); pickedChip = ch;
  }});
}});
s12Zones.forEach(z => {{
  z.addEventListener('dragover', e => {{ e.preventDefault(); z.classList.add('over'); }});
  z.addEventListener('dragleave', () => z.classList.remove('over'));
  z.addEventListener('drop', e => {{
    e.preventDefault(); z.classList.remove('over');
    const el = document.querySelector('.sort-chip[data-id="' + e.dataTransfer.getData('text/plain') + '"]');
    if (el) z.appendChild(el);
  }});
  z.addEventListener('click', () => {{
    if (pickedChip) {{ z.appendChild(pickedChip); pickedChip.classList.remove('sel'); pickedChip = null; }}
  }});
}});
function checkSlide12() {{
  let right = 0, placed = 0;
  s12Zones.forEach(z => {{
    const want = z.dataset.accept;
    z.querySelectorAll('.sort-chip').forEach(ch => {{
      placed++;
      const ok = ch.dataset.grp === want;
      ch.classList.toggle('ok', ok); ch.classList.toggle('bad', !ok);
      if (ok) right++;
    }});
  }});
  const allOk = right === 5 && placed === 5;
  const fb = document.getElementById('fb-s12');
  fb.className = 'fb-note show ' + (allOk ? 'ok' : 'bad');
  fb.textContent = allOk ? 'Xuất sắc! 5/5 thẻ đúng nhóm. Giờ em hãy mở Phiếu học tập tương tác bên phải nhé!' : `Đã xếp đúng ${{right}}/5 thẻ. Chạm thẻ rồi chạm vào ô nhóm A hoặc B.`;
  playFeedbackAudio(allOk);
  if (allOk) {{ burstConfetti(); markDone(12); }}
}}
function resetSlide12() {{
  document.querySelectorAll('.sort-chip').forEach(ch => {{ ch.classList.remove('sel', 'ok', 'bad'); s12Bank.appendChild(ch); }});
  document.getElementById('fb-s12').className = 'fb-note';
}}

// Slide 13 Video & Self-eval
function loadVideo() {{
  const slot = document.getElementById('yt-slot');
  slot.style.cursor = 'default';
  slot.onclick = null;
  slot.innerHTML = '<iframe style="width:100%;height:100%;border:0" src="https://www.youtube-nocookie.com/embed/x9luqtN8FSU?autoplay=1&rel=0" title="5 cơ cấu biến quay thành tịnh tiến" allow="accelerometer;autoplay;encrypted-media;picture-in-picture" allowfullscreen></iframe>';
}}

const evalState = [null, null, null, null];
document.querySelectorAll('.eval-grp').forEach(grp => {{
  const row = Number(grp.dataset.row);
  grp.querySelectorAll('.eval-b').forEach((btn, idx) => {{
    btn.addEventListener('click', () => {{
      grp.querySelectorAll('.eval-b').forEach(b => {{ b.style.background = ''; b.style.color = ''; b.style.borderColor = ''; }});
      const colors = [['#FEE2E2','#B91C1C','#FCA5A5'], ['#FEF3C7','#B45309','#FCD34D'], ['#DCFCE7','#15803D','#86EFAC']];
      btn.style.background = colors[idx][0]; btn.style.color = colors[idx][1]; btn.style.borderColor = colors[idx][2];
      evalState[row] = idx;
      const done = evalState.filter(x => x !== null).length;
      const conf = evalState.filter(x => x === 2).length;
      const sumEl = document.getElementById('eval-sum');
      if (done === 4) {{
        sumEl.textContent = `Đã hoàn thành tự đánh giá (4/4 tiêu chí, ${{conf}} tiêu chí Tự tin). ` + (conf >= 3 ? 'Em đã sẵn sàng làm Phiếu học tập 10 điểm!' : 'Hãy xem lại các chặng chưa chắc ở Mục lục nhé.');
        markDone(13);
      }} else {{
        sumEl.textContent = `Đã chọn ${{done}}/4 tiêu chí. Tiếp tục đánh dấu hết để hoàn thành bài học!`;
      }}
    }});
  }});
}});

// ================= 6. SVG SIMULATIONS (BELT, GEAR/CHAIN, CRANK-SLIDER, CRANK-ROCKER) =================
// 6a. Belt simulation (Slide 5)
let beltAng1 = 0, beltAng2 = 0, beltD1 = 80, beltD2 = 160, beltN1 = 60;
function updateBeltReadout() {{
  beltD1 = Number(document.getElementById('sl-d1').value);
  beltD2 = Number(document.getElementById('sl-d2').value);
  beltN1 = Number(document.getElementById('sl-n1').value);
  const iVal = beltD2 / beltD1;
  const n2Val = beltN1 * (beltD1 / beltD2);
  document.getElementById('val-d1').textContent = beltD1 + ' mm';
  document.getElementById('val-d2').textContent = beltD2 + ' mm';
  document.getElementById('val-n1').textContent = beltN1 + ' v/ph';
  document.getElementById('out-belt-i').textContent = 'i = ' + iVal.toFixed(2).replace(/\\.?0+$/, '').replace('.', ',');
  document.getElementById('out-belt-n2').textContent = 'n₂ = ' + n2Val.toFixed(1).replace(/\\.?0+$/, '').replace('.', ',') + ' v/ph';
  const r1 = 22 + (beltD1 - 40) * 0.28, r2 = 22 + (beltD2 - 40) * 0.28;
  const p1 = document.getElementById('pulley1-g'), p2 = document.getElementById('pulley2-g');
  p1.querySelector('circle').setAttribute('r', r1.toFixed(1));
  const l1 = p1.querySelectorAll('line');
  l1[0].setAttribute('x1', -r1 + 4); l1[0].setAttribute('x2', r1 - 4);
  l1[1].setAttribute('y1', -r1 + 4); l1[1].setAttribute('y2', r1 - 4);
  p2.querySelector('circle').setAttribute('r', r2.toFixed(1));
  const l2 = p2.querySelectorAll('line');
  l2[0].setAttribute('x1', -r2 + 4); l2[0].setAttribute('x2', r2 - 4);
  l2[1].setAttribute('y1', -r2 + 4); l2[1].setAttribute('y2', r2 - 4);
  document.getElementById('belt-loop').setAttribute('d', `M 125,${{98-r1}} L 335,${{98-r2}} A ${{r2}},${{r2}} 0 0 1 335,${{98+r2}} L 125,${{98+r1}} A ${{r1}},${{r1}} 0 0 1 125,${{98-r1}}`);
}}
['sl-d1','sl-d2','sl-n1'].forEach(id => document.getElementById(id).addEventListener('input', updateBeltReadout));
document.getElementById('btn-belt-preset').onclick = () => {{
  document.getElementById('sl-d1').value = 80;
  document.getElementById('sl-d2').value = 160;
  document.getElementById('sl-n1').value = 60;
  updateBeltReadout();
}};
updateBeltReadout();

// 6b. Gear/Chain simulation (Slide 8)
let gearMode = 'gear', gearAng1 = 0, gearAng2 = 0, gearZ1 = 50, gearZ2 = 20, gearN1 = 40;
function drawWheel(g, r, teeth, fill, stroke) {{
  let d = '';
  for (let k = 0; k < teeth; k++) {{
    const a1 = (k / teeth) * Math.PI * 2;
    const a2 = ((k + 0.45) / teeth) * Math.PI * 2;
    const x1 = Math.cos(a1) * (r + 5), y1 = Math.sin(a1) * (r + 5);
    const x2 = Math.cos(a2) * (r + 5), y2 = Math.sin(a2) * (r + 5);
    const x3 = Math.cos(a2) * (r - 2), y3 = Math.sin(a2) * (r - 2);
    const x4 = Math.cos(((k + 1) / teeth) * Math.PI * 2) * (r - 2), y4 = Math.sin(((k + 1) / teeth) * Math.PI * 2) * (r - 2);
    d += (k === 0 ? `M ${{x1.toFixed(1)}},${{y1.toFixed(1)}}` : ` L ${{x1.toFixed(1)}},${{y1.toFixed(1)}}`)
       + ` L ${{x2.toFixed(1)}},${{y2.toFixed(1)}} L ${{x3.toFixed(1)}},${{y3.toFixed(1)}} L ${{x4.toFixed(1)}},${{y4.toFixed(1)}}`;
  }}
  d += ' Z';
  g.innerHTML = `<path d="${{d}}" fill="${{fill}}" stroke="${{stroke}}" stroke-width="2"/><line x1="${{-r+6}}" y1="0" x2="${{r-6}}" y2="0" stroke="${{stroke}}" stroke-width="2.5"/><circle r="7" fill="${{stroke}}"/>`;
}}

function updateGearReadout() {{
  gearZ1 = Number(document.getElementById('sl-z1').value);
  gearZ2 = Number(document.getElementById('sl-z2').value);
  gearN1 = Number(document.getElementById('sl-gn1').value);
  const iVal = gearZ2 / gearZ1;
  const n2Val = gearN1 * (gearZ1 / gearZ2);
  document.getElementById('val-z1').textContent = gearZ1 + ' răng';
  document.getElementById('val-z2').textContent = gearZ2 + ' răng';
  document.getElementById('val-gn1').textContent = gearN1 + ' v/ph';
  document.getElementById('out-gear-i').textContent = 'i = ' + iVal.toFixed(2).replace(/\\.?0+$/, '').replace('.', ',');
  document.getElementById('out-gear-n2').textContent = 'n₂ = ' + n2Val.toFixed(1).replace(/\\.?0+$/, '').replace('.', ',') + ' v/ph';
  const r1 = 22 + gearZ1 * 0.65, r2 = 22 + gearZ2 * 0.65;
  const g1 = document.getElementById('gear1-g'), g2 = document.getElementById('gear2-g');
  const band = document.getElementById('chain-band');
  if (gearMode === 'gear') {{
    const cx1 = 230 - (r1 + r2) / 2 - 4, cx2 = cx1 + r1 + r2 + 6;
    g1.dataset.cx = cx1; g2.dataset.cx = cx2;
    band.style.display = 'none';
    document.getElementById('gear-dir-lbl').textContent = 'Bánh răng ăn khớp ngoài: quay NGƯỢC CHIỀU';
  }} else {{
    const cx1 = 125, cx2 = 335;
    g1.dataset.cx = cx1; g2.dataset.cx = cx2;
    band.style.display = 'block';
    band.setAttribute('d', `M ${{cx1}},${{95-r1-3}} L ${{cx2}},${{95-r2-3}} A ${{r2+3}},${{r2+3}} 0 0 1 ${{cx2}},${{95+r2+3}} L ${{cx1}},${{95+r1+3}} A ${{r1+3}},${{r1+3}} 0 0 1 ${{cx1}},${{95-r1-3}}`);
    document.getElementById('gear-dir-lbl').textContent = 'Truyền động xích: quay CÙNG CHIỀU';
  }}
  drawWheel(g1, r1, Math.max(8, Math.round(gearZ1 / 2.2)), '#DBEAFE', '#1D4ED8');
  drawWheel(g2, r2, Math.max(8, Math.round(gearZ2 / 2.2)), '#CFE8E4', '#0F766E');
}}
['sl-z1','sl-z2','sl-gn1'].forEach(id => document.getElementById(id).addEventListener('input', updateGearReadout));
document.getElementById('btn-mode-gear').onclick = () => {{
  gearMode = 'gear';
  document.getElementById('btn-mode-gear').classList.add('primary');
  document.getElementById('btn-mode-chain').classList.remove('primary');
  updateGearReadout();
}};
document.getElementById('btn-mode-chain').onclick = () => {{
  gearMode = 'chain';
  document.getElementById('btn-mode-chain').classList.add('primary');
  document.getElementById('btn-mode-gear').classList.remove('primary');
  updateGearReadout();
}};
document.getElementById('btn-bike-demo').onclick = () => {{
  gearMode = 'chain';
  document.getElementById('btn-mode-chain').classList.add('primary');
  document.getElementById('btn-mode-gear').classList.remove('primary');
  document.getElementById('sl-z1').value = 50;
  document.getElementById('sl-z2').value = 20;
  document.getElementById('sl-gn1').value = 40;
  updateGearReadout();
}};
updateGearReadout();

// 6c. Crank-Slider (Slide 9) & Crank-Rocker (Slide 10)
let csPlay = true, crPlay = true, csTh = 0, crTh = 0;
document.getElementById('btn-cs-play').onclick = function () {{
  csPlay = !csPlay;
  this.innerHTML = (csPlay ? ICON_PAUSE + ' Tạm dừng' : ICON_PLAY + ' Chạy tiếp');
}};
document.getElementById('btn-cr-play').onclick = function () {{
  crPlay = !crPlay;
  this.innerHTML = (crPlay ? ICON_PAUSE + ' Tạm dừng' : ICON_PLAY + ' Chạy tiếp');
}};

function animateMechanisms() {{
  if (cur === 5) {{
    const w1 = beltN1 * 0.04;
    const w2 = w1 * (beltD1 / beltD2);
    beltAng1 = (beltAng1 + w1) % 360;
    beltAng2 = (beltAng2 + w2) % 360;
    document.getElementById('pulley1-g').setAttribute('transform', `translate(125,98) rotate(${{beltAng1.toFixed(1)}})`);
    document.getElementById('pulley2-g').setAttribute('transform', `translate(335,98) rotate(${{beltAng2.toFixed(1)}})`);
  }}
  if (cur === 8) {{
    const w1 = gearN1 * 0.04;
    const w2 = w1 * (gearZ1 / gearZ2) * (gearMode === 'gear' ? -1 : 1);
    gearAng1 = (gearAng1 + w1) % 360;
    gearAng2 = (gearAng2 + w2) % 360;
    const g1 = document.getElementById('gear1-g'), g2 = document.getElementById('gear2-g');
    g1.setAttribute('transform', `translate(${{g1.dataset.cx || 155}},95) rotate(${{gearAng1.toFixed(1)}})`);
    g2.setAttribute('transform', `translate(${{g2.dataset.cx || 305}},95) rotate(${{gearAng2.toFixed(1)}})`);
  }}
  if (cur === 9 && csPlay) {{
    csTh += 0.04;
    const ax = 105, ay = 95, r = 50, L = 190;
    const bx = ax + r * Math.cos(csTh), by = ay + r * Math.sin(csTh);
    const dx = Math.sqrt(Math.max(1, L * L - (by - ay) * (by - ay)));
    const cx = bx + dx, cy = ay;
    document.getElementById('cs-crank').setAttribute('x2', bx.toFixed(1));
    document.getElementById('cs-crank').setAttribute('y2', by.toFixed(1));
    document.getElementById('cs-rod').setAttribute('x1', bx.toFixed(1));
    document.getElementById('cs-rod').setAttribute('y1', by.toFixed(1));
    document.getElementById('cs-rod').setAttribute('x2', cx.toFixed(1));
    document.getElementById('cs-rod').setAttribute('y2', cy.toFixed(1));
    document.getElementById('cs-slider').setAttribute('x', (cx - 27).toFixed(1));
    document.getElementById('cs-b').setAttribute('cx', bx.toFixed(1));
    document.getElementById('cs-b').setAttribute('cy', by.toFixed(1));
    document.getElementById('cs-c').setAttribute('cx', cx.toFixed(1));
    document.getElementById('cs-n1').setAttribute('cx', ((ax + bx) / 2).toFixed(1));
    document.getElementById('cs-n1').setAttribute('cy', ((ay + by) / 2).toFixed(1));
    document.getElementById('cs-t1').setAttribute('x', ((ax + bx) / 2).toFixed(1));
    document.getElementById('cs-t1').setAttribute('y', (((ay + by) / 2) + 5).toFixed(1));
    document.getElementById('cs-n2').setAttribute('cx', ((bx + cx) / 2).toFixed(1));
    document.getElementById('cs-n2').setAttribute('cy', ((by + cy) / 2).toFixed(1));
    document.getElementById('cs-t2').setAttribute('x', ((bx + cx) / 2).toFixed(1));
    document.getElementById('cs-t2').setAttribute('y', (((by + cy) / 2) + 5).toFixed(1));
    document.getElementById('cs-n3').setAttribute('cx', cx.toFixed(1));
    document.getElementById('cs-t3').setAttribute('x', cx.toFixed(1));
  }}
  if (cur === 10 && crPlay) {{
    crTh += 0.045;
    // 4-bar linkage: A(115,78), D(255,128), AD=148.6, r=28, b=172, c=88 (upper C branch)
    const ax = 115, ay = 78, dx = 255, dy = 128, r = 28, b = 172, c = 88;
    const bx = ax + r * Math.cos(crTh), by = ay + r * Math.sin(crTh);
    const bd = Math.hypot(dx - bx, dy - by);
    const cosPhi = Math.max(-0.99, Math.min(0.99, (c * c + bd * bd - b * b) / (2 * c * bd)));
    const baseA = Math.atan2(by - dy, bx - dx);
    const angC = baseA + Math.acos(cosPhi);
    const cx = dx + c * Math.cos(angC), cy = dy + c * Math.sin(angC);
    document.getElementById('cr-ab').setAttribute('x2', bx.toFixed(1));
    document.getElementById('cr-ab').setAttribute('y2', by.toFixed(1));
    document.getElementById('cr-bc').setAttribute('x1', bx.toFixed(1));
    document.getElementById('cr-bc').setAttribute('y1', by.toFixed(1));
    document.getElementById('cr-bc').setAttribute('x2', cx.toFixed(1));
    document.getElementById('cr-bc').setAttribute('y2', cy.toFixed(1));
    document.getElementById('cr-cd').setAttribute('x1', cx.toFixed(1));
    document.getElementById('cr-cd').setAttribute('y1', cy.toFixed(1));
    document.getElementById('cr-b').setAttribute('cx', bx.toFixed(1));
    document.getElementById('cr-b').setAttribute('cy', by.toFixed(1));
    document.getElementById('cr-c').setAttribute('cx', cx.toFixed(1));
    document.getElementById('cr-c').setAttribute('cy', cy.toFixed(1));
  }}
  requestAnimationFrame(animateMechanisms);
}}
requestAnimationFrame(animateMechanisms);

// ================= 7. INIT FROM HASH =================
const hMatch = location.hash.match(/^#s(\\d+)$/);
goSlide(hMatch ? Number(hMatch[1]) : 1, true);
</script>
</body>
</html>
"""

with open(OUT_HTML, "w", encoding="utf-8") as f:
    f.write(html)
print(f"DONE: Built {OUT_HTML} ({len(html):,} bytes)")
