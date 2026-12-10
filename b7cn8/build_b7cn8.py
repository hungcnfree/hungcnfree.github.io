# -*- coding: utf-8 -*-
"""
Build Bài giảng E-learning Bài 7: Truyền và biến đổi chuyển động (Công nghệ 8 - KNTT)
Phong cách trình chiếu Canva / School Pop 2026 cho màn hình lớn / TV lớp học:
- Chữ cực lớn, rõ ràng, tương phản cao (Tiêu đề 32-44px, nội dung cốt lõi 22-26px, công thức lớn nổi bật).
- Tổ chức chuẩn 4 Phần bám sát 100% SGK Kết nối tri thức (không đưa kiến thức ngoài SGK).
- Nhúng trực tiếp 5 mô hình 3D tương tác từ Xưởng Cơ Khí 3D (belt, gears, chain, engine, rocker).
- Tích hợp hộp "Lời dẫn & Câu hỏi gợi mở của Giáo viên" trên toàn bộ 17 slide kèm audio CIT Voice Studio (s01..s13, ok1..2, bad1..2).
- Dùng 100% Phosphor Icons SVG chuẩn MIT, tuyệt đối không dùng emoji.
- Bản quyền chuẩn AGENTS.md: © 2026 Thầy Nông Văn Hùng & Cộng đồng AI Giáo dục Đồng Nai.
"""
import os
import json

ROOT = r"E:\Bài giảng elearning\b7cn8"
CACHE_PATH = os.path.join(ROOT, "phosphor_cache.json")
OUT_HTML = os.path.join(ROOT, "index.html")

with open(CACHE_PATH, "r", encoding="utf-8") as f:
    ICONS = json.load(f)


def icon(key, size=22, cls=""):
    raw = ICONS[key]
    extra = f'width="{size}" height="{size}" aria-hidden="true"'
    if cls:
        extra += f' class="{cls}"'
    return raw.replace("<svg ", f"<svg {extra} ", 1)


def frac(num, den):
    return f'<span class="frac"><span class="num">{num}</span><span class="den">{den}</span></span>'


def teacher_box(slide_num, audio_id, prompt_html):
    return f'''
        <div class="teacher-bar" data-audio="{audio_id}">
          <div class="tb-badge" title="Lời dẫn và câu hỏi gợi mở của Giáo viên">
            {icon("duotone:chalkboard-teacher", 24)}
            <span>Lời dẫn &amp; Gợi mở GV</span>
          </div>
          <div class="tb-text">{prompt_html}</div>
          <button type="button" class="tb-play-btn" onclick="playTeacherClip('{audio_id}', this)" aria-label="Phát thuyết minh slide {slide_num}">
            {icon("regular:speaker-high", 19)}
            <span>Thuyết minh</span>
          </button>
        </div>'''


def embed_3d_card(mode, title, subtitle):
    url = f"./xuong-3d/index.html?embed=1&mode={mode}"
    return f'''
          <div class="embed-3d-card">
            <div class="embed-3d-head">
              <div class="embed-3d-title">
                <span class="e3d-ico">{icon("duotone:cube", 22)}</span>
                <div>
                  <strong>{title}</strong>
                  <small>{subtitle}</small>
                </div>
              </div>
              <div class="embed-3d-actions">
                <button type="button" class="e3d-btn" onclick="reload3DFrame(this)" title="Tải lại khung 3D">
                  {icon("regular:arrow-counter-clockwise", 16)}
                  <span>Tải lại</span>
                </button>
                <button type="button" class="e3d-btn primary" onclick="openXuong3D('{url}', '{title}')" title="Phóng to mô hình 3D toàn màn hình TV">
                  {icon("regular:arrows-out", 16)}
                  <span>Phóng to 3D</span>
                </button>
              </div>
            </div>
            <div class="embed-3d-stage">
              <iframe class="embed-3d" src="{url}" data-src="{url}" loading="lazy" allow="fullscreen" title="{title}"></iframe>
            </div>
          </div>'''


SLIDE_META = [
    # PHẦN 1: MỞ ĐẦU & YÊU CẦU CẦN ĐẠT
    {"n": 1, "part": 1, "sec": "PHẦN 1 · MỞ ĐẦU", "color": "sky", "audio": "s01", "auto": True,
     "title": "Trang chủ: Bài 7 – Truyền và biến đổi chuyển động"},
    {"n": 2, "part": 1, "sec": "PHẦN 1 · KHỞI ĐỘNG", "color": "amber", "audio": "s02", "auto": True,
     "title": "Tình huống chiếc xe đạp & Vì sao cần truyền chuyển động?"},

    # PHẦN 2: I. MỘT SỐ CƠ CẤU TRUYỀN CHUYỂN ĐỘNG
    {"n": 3, "part": 2, "sec": "PHẦN 2 · MỤC I", "color": "sky", "audio": "s03", "auto": True,
     "title": "I. Khái niệm truyền chuyển động & Tỉ số truyền chung"},
    {"n": 4, "part": 2, "sec": "PHẦN 2 · MỤC I.1", "color": "mint", "audio": "s04", "auto": True,
     "title": "1. Truyền động ma sát (Truyền động đai): Cấu tạo & Chiều quay"},
    {"n": 5, "part": 2, "sec": "PHẦN 2 · MỤC I.1", "color": "mint", "audio": "s05", "auto": True,
     "title": "1. Truyền động đai: Nguyên lí tỉ số truyền & Mô hình 3D"},
    {"n": 6, "part": 2, "sec": "PHẦN 2 · MỤC I.1", "color": "mint", "audio": "s06", "auto": True,
     "title": "1. Truyền động đai: Vật liệu dây đai & Ứng dụng thực tế"},
    {"n": 7, "part": 2, "sec": "PHẦN 2 · MỤC I.2", "color": "mint", "audio": "s07", "auto": True,
     "title": "2. Truyền động ăn khớp: Phân biệt Bánh răng & Xích"},
    {"n": 8, "part": 2, "sec": "PHẦN 2 · MỤC I.2", "color": "mint", "audio": "s08", "auto": True,
     "title": "2a. Truyền động bánh răng: Tỉ số truyền & Mô hình 3D"},
    {"n": 9, "part": 2, "sec": "PHẦN 2 · MỤC I.2", "color": "mint", "audio": "s08", "auto": False,
     "title": "2b. Truyền động xích: Trục xa cùng chiều & Mô hình 3D"},

    # PHẦN 3: II. MỘT SỐ CƠ CẤU BIẾN ĐỔI CHUYỂN ĐỘNG
    {"n": 10, "part": 3, "sec": "PHẦN 3 · MỤC II.1", "color": "lavender", "audio": "s09", "auto": True,
     "title": "II. Biến đổi chuyển động & 1. Cơ cấu tay quay – con trượt"},
    {"n": 11, "part": 3, "sec": "PHẦN 3 · MỤC II.1", "color": "lavender", "audio": "s09", "auto": False,
     "title": "1. Tay quay – con trượt: Nguyên lí Quay ⇄ Tịnh tiến & 3D"},
    {"n": 12, "part": 3, "sec": "PHẦN 3 · MỤC II.2", "color": "lavender", "audio": "s10", "auto": True,
     "title": "2. Cơ cấu tay quay – thanh lắc: Cấu tạo 4 khâu & Ứng dụng"},
    {"n": 13, "part": 3, "sec": "PHẦN 3 · MỤC II.2", "color": "lavender", "audio": "s10", "auto": False,
     "title": "2. Tay quay – thanh lắc: Nguyên lí Quay ⇄ Lắc & Mô hình 3D"},

    # PHẦN 4: PHIẾU HỌC TẬP TƯƠNG TÁC & THỰC HÀNH XƯỞNG 3D LẤY ĐIỂM
    {"n": 14, "part": 4, "sec": "PHẦN 4 · LUYỆN TẬP 1", "color": "pink", "audio": "s04", "auto": False,
     "title": "Bài tập 1: Nhận diện nhanh bộ phận trên sơ đồ cơ khí"},
    {"n": 15, "part": 4, "sec": "PHẦN 4 · LUYỆN TẬP 2", "color": "amber", "audio": "s11", "auto": True,
     "title": "Bài tập 2: Tính tỉ số truyền thực tế (Xe đạp & Bộ truyền đai)"},
    {"n": 16, "part": 4, "sec": "PHẦN 4 · TRẮC NGHIỆM", "color": "pink", "audio": "s12", "auto": True,
     "title": "Bài tập 3: Trắc nghiệm tự chấm chữ lớn & Phiếu tương tác 16:9"},
    {"n": 17, "part": 4, "sec": "PHẦN 4 · XƯỞNG 3D", "color": "sky", "audio": "s13", "auto": True,
     "title": "Thực hành Xưởng Cơ Khí 3D: 5 Nhiệm vụ tích điểm & Tổng kết"},
]

TOTAL_SLIDES = len(SLIDE_META)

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

slide_audio_js = ",\n  ".join(
    f"{m['n']}: {{ clip: '{m['audio']}', auto: {'true' if m['auto'] else 'false'} }}"
    for m in SLIDE_META
)

html = f"""<!DOCTYPE html>
<html lang="vi">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>Bài 7: Truyền và biến đổi chuyển động · Công nghệ 8 (Kết nối tri thức)</title>
<meta name="description" content="Bài giảng E-learning Công nghệ 8 - Bài 7: Truyền và biến đổi chuyển động. Thiết kế trình chiếu Canva / School Pop 2026 chữ lớn cho TV lớp học, nhúng mô hình 3D tương tác, thuyết minh CIT Voice Studio và tích hợp Xưởng Cơ Khí 3D chấm điểm.">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E%3Crect width='64' height='64' rx='16' fill='%23DBEAFE'/%3E%3Ccircle cx='32' cy='32' r='15' fill='none' stroke='%231D4ED8' stroke-width='6'/%3E%3C/svg%3E">
<style>
:root {{
  --canvas: #EEF3F9;
  --surface: #FFFFFF;
  --surface-soft: #F8FAFC;
  --ink: #191D2B;
  --ink-strong: #0F172A;
  --muted: #475569;
  --line: #CBD5E1;
  --line-soft: #E2E8F0;

  /* School Pop 2026 High-Contrast Tokens */
  --sky-bg: #DBEAFE; --sky-fg: #1D4ED8; --sky-bd: #93C5FD;
  --mint-bg: #CFE8E4; --mint-fg: #0F766E; --mint-bd: #81C7BE;
  --lav-bg: #E2D4F3; --lav-fg: #6D28D9; --lav-bd: #C4B5FD;
  --amb-bg: #FFE7A7; --amb-fg: #9A5B08; --amb-bd: #F6C453;
  --pink-bg: #FAD6E8; --pink-fg: #B9467B; --pink-bd: #F0A8CC;

  --ok-bg: #DCFCE7; --ok-fg: #15803D; --ok-bd: #4ADE80;
  --bad-bg: #FEE2E2; --bad-fg: #B91C1C; --bad-bd: #F87171;

  --r-xl: 24px;
  --r-lg: 20px;
  --r-md: 14px;
  --shadow-card: 0 12px 32px rgba(15, 23, 42, 0.07);
  --shadow-float: 0 20px 50px rgba(15, 23, 42, 0.16);

  --font-sans: "Segoe UI", "Inter", "Roboto", system-ui, -apple-system, sans-serif;
  --font-mono: "Consolas", "JetBrains Mono", ui-monospace, monospace;
}}

* {{ box-sizing: border-box; -webkit-tap-highlight-color: transparent; }}

html, body {{
  width: 100%;
  height: 100%;
  height: 100dvh;
  margin: 0;
  padding: 0;
  overflow: hidden;
  font-family: var(--font-sans);
  color: var(--ink);
  background: var(--canvas);
}}

button, input, select {{ font-family: inherit; }}
button:focus-visible, input:focus-visible, select:focus-visible, a:focus-visible {{
  outline: 3px solid #2563EB;
  outline-offset: 2px;
}}

#fx-confetti {{
  position: fixed;
  inset: 0;
  width: 100%;
  height: 100%;
  pointer-events: none;
  z-index: 9500;
}}

/* ============ APP SHELL ============ */
.app {{
  width: 100%;
  height: 100dvh;
  display: flex;
  flex-direction: column;
  overflow: hidden;
}}

/* ============ TOPBAR ============ */
.topbar {{
  height: 56px;
  padding: 0 20px;
  background: #0F172A;
  color: #F8FAFC;
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 12px;
  border-bottom: 1px solid rgba(148, 163, 184, 0.24);
  flex-shrink: 0;
  z-index: 30;
}}

.brand-link {{
  display: inline-flex;
  align-items: center;
  gap: 10px;
  color: #F8FAFC;
  text-decoration: none;
  min-width: 0;
}}
.brand-link:hover {{ opacity: 0.92; }}

.brand-ico {{
  width: 38px;
  height: 38px;
  border-radius: 12px;
  background: linear-gradient(135deg, #2563EB, #0EA5E9);
  color: #FFFFFF;
  display: grid;
  place-items: center;
  flex-shrink: 0;
}}

.brand-title {{
  font-size: 16px;
  font-weight: 800;
  letter-spacing: -0.2px;
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
}}

.part-tabs {{
  display: inline-flex;
  align-items: center;
  gap: 5px;
  padding: 4px;
  border-radius: 999px;
  background: rgba(255, 255, 255, 0.08);
  border: 1px solid rgba(148, 163, 184, 0.25);
}}

.part-tab {{
  height: 32px;
  padding: 0 14px;
  border-radius: 999px;
  border: 0;
  background: transparent;
  color: #CBD5E1;
  font-size: 13.5px;
  font-weight: 800;
  cursor: pointer;
  transition: 0.16s ease;
  white-space: nowrap;
}}
.part-tab:hover {{ color: #FFFFFF; background: rgba(255, 255, 255, 0.12); }}
.part-tab.active[data-part="1"] {{ background: #2563EB; color: #FFFFFF; }}
.part-tab.active[data-part="2"] {{ background: #0D9488; color: #FFFFFF; }}
.part-tab.active[data-part="3"] {{ background: #7C3AED; color: #FFFFFF; }}
.part-tab.active[data-part="4"] {{ background: #DB2777; color: #FFFFFF; }}

.top-actions {{
  display: flex;
  align-items: center;
  gap: 8px;
  flex-shrink: 0;
}}

.top-btn {{
  height: 36px;
  padding: 0 13px;
  border-radius: 999px;
  border: 1px solid rgba(148, 163, 184, 0.32);
  background: rgba(255, 255, 255, 0.09);
  color: #F8FAFC;
  font-size: 13.5px;
  font-weight: 700;
  display: inline-flex;
  align-items: center;
  gap: 6px;
  cursor: pointer;
  text-decoration: none;
  transition: 0.16s ease;
  white-space: nowrap;
}}
.top-btn:hover {{ background: rgba(255, 255, 255, 0.18); transform: translateY(-1px); }}
.top-btn.active-tool {{
  background: #2563EB;
  border-color: #60A5FA;
  color: #FFFFFF;
}}
.top-btn.cta-3d {{
  background: linear-gradient(135deg, #0D9488, #059669);
  border-color: #34D399;
  color: #FFFFFF;
}}
.top-btn.cta-pptx {{
  background: linear-gradient(135deg, #D97706, #EA580C);
  border-color: #FBBF24;
  color: #FFFFFF;
}}

.laser-glyph {{
  width: 11px;
  height: 11px;
  border-radius: 50%;
  background: #EF4444;
  box-shadow: 0 0 8px #EF4444;
  display: inline-block;
}}

/* ============ WORKSPACE & SPLIT NOTEBOOK ============ */
.workspace {{
  flex: 1;
  min-height: 0;
  display: grid;
  grid-template-columns: 1fr 0px;
  transition: grid-template-columns 0.28s cubic-bezier(0.22, 1, 0.36, 1);
  overflow: hidden;
}}
body.notebook-open .workspace {{
  grid-template-columns: 1fr minmax(350px, 33%);
}}

.stage {{
  position: relative;
  min-width: 0;
  min-height: 0;
  overflow: hidden;
}}

.slide {{
  position: absolute;
  inset: 0;
  padding: 12px 18px;
  display: flex;
  align-items: center;
  justify-content: center;
  opacity: 0;
  visibility: hidden;
  pointer-events: none;
  transform: translateY(10px) scale(0.994);
  transition: opacity 0.26s ease, transform 0.26s ease, visibility 0s linear 0.26s;
}}
.slide.active {{
  opacity: 1;
  visibility: visible;
  pointer-events: auto;
  transform: none;
  transition: opacity 0.28s ease, transform 0.28s ease, visibility 0s;
}}

.slide-card {{
  width: 100%;
  max-width: 1680px;
  height: 100%;
  background: var(--surface);
  border-radius: var(--r-xl);
  border: 1.5px solid var(--line);
  box-shadow: var(--shadow-card);
  padding: clamp(16px, 2vh, 26px) clamp(20px, 2.4vw, 36px);
  display: flex;
  flex-direction: column;
  gap: clamp(12px, 1.5vh, 18px);
  position: relative;
  overflow: hidden;
}}

.slide-card::before {{
  content: "";
  position: absolute;
  top: 0; left: 0; right: 0;
  height: 6px;
  background: linear-gradient(90deg, #2563EB, #38BDF8);
}}
.slide[data-part="2"] .slide-card::before {{ background: linear-gradient(90deg, #0F766E, #2DD4BF); }}
.slide[data-part="3"] .slide-card::before {{ background: linear-gradient(90deg, #6D28D9, #A78BFA); }}
.slide[data-part="4"] .slide-card::before {{ background: linear-gradient(90deg, #DB2777, #F59E0B); }}

/* ============ SLIDE HEADER (CHỮ CỰC TO 32-44PX) ============ */
.slide-head {{
  display: flex;
  align-items: flex-start;
  justify-content: space-between;
  gap: 16px;
  padding-bottom: 10px;
  border-bottom: 2px solid var(--line-soft);
  flex-shrink: 0;
}}

.kicker-row {{
  display: flex;
  align-items: center;
  gap: 8px;
  flex-wrap: wrap;
  margin-bottom: 4px;
}}

.sec-pill {{
  display: inline-flex;
  align-items: center;
  gap: 6px;
  padding: 5px 14px;
  border-radius: 999px;
  font-size: 14px;
  font-weight: 800;
  letter-spacing: 0.3px;
}}

.slide-head h2 {{
  margin: 0;
  font-size: clamp(30px, 2.55vw, 42px);
  line-height: 1.16;
  font-weight: 900;
  color: var(--ink-strong);
  letter-spacing: -0.5px;
}}

.hero-h1 {{
  margin: 6px 0 0;
  font-size: clamp(34px, 3.1vw, 46px);
  line-height: 1.12;
  font-weight: 900;
  color: var(--ink-strong);
  letter-spacing: -0.7px;
}}

/* ============ SLIDE BODY & LARGE TYPOGRAPHY (22-26PX) ============ */
.slide-body {{
  flex: 1;
  min-height: 0;
  display: flex;
  flex-direction: column;
  gap: clamp(12px, 1.5vh, 18px);
  overflow-y: auto;
  padding-right: 2px;
}}
.slide-body::-webkit-scrollbar {{ width: 6px; }}
.slide-body::-webkit-scrollbar-thumb {{ background: #CBD5E1; border-radius: 99px; }}

.cols-2 {{
  flex: 1;
  min-height: 0;
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: clamp(14px, 1.6vw, 24px);
  align-items: stretch;
}}
.cols-2.w42 {{ grid-template-columns: 0.86fr 1.14fr; }}
.cols-2.w55 {{ grid-template-columns: 1.12fr 0.88fr; }}
.cols-2.w40 {{ grid-template-columns: 0.82fr 1.18fr; }}

.cols-3 {{
  flex: 1;
  min-height: 0;
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  gap: clamp(14px, 1.5vw, 22px);
  align-items: stretch;
}}

.panel {{
  background: var(--surface);
  border: 1.5px solid var(--line);
  border-radius: var(--r-lg);
  padding: clamp(16px, 1.8vh, 24px) clamp(18px, 1.8vw, 26px);
  display: flex;
  flex-direction: column;
  gap: 12px;
  min-height: 0;
}}
.panel.soft {{ background: var(--surface-soft); }}
.panel.tone-sky {{ background: linear-gradient(180deg, #F0F7FF 0%, #FFFFFF 100%); border-color: var(--sky-bd); }}
.panel.tone-mint {{ background: linear-gradient(180deg, #ECFDF5 0%, #FFFFFF 100%); border-color: var(--mint-bd); }}
.panel.tone-lavender {{ background: linear-gradient(180deg, #F5F3FF 0%, #FFFFFF 100%); border-color: var(--lav-bd); }}
.panel.tone-amber {{ background: linear-gradient(180deg, #FFFBEB 0%, #FFFFFF 100%); border-color: var(--amb-bd); }}
.panel.tone-pink {{ background: linear-gradient(180deg, #FDF2F8 0%, #FFFFFF 100%); border-color: var(--pink-bd); }}

.tone-sky {{ background: var(--sky-bg); color: var(--sky-fg); }}
.tone-mint {{ background: var(--mint-bg); color: var(--mint-fg); }}
.tone-lavender {{ background: var(--lav-bg); color: var(--lav-fg); }}
.tone-amber {{ background: var(--amb-bg); color: var(--amb-fg); }}
.tone-pink {{ background: var(--pink-bg); color: var(--pink-fg); }}

.panel-title {{
  display: flex;
  align-items: center;
  gap: 12px;
}}
.panel-ico {{
  width: 48px;
  height: 48px;
  border-radius: 15px;
  display: grid;
  place-items: center;
  flex-shrink: 0;
}}
.panel-title h3 {{
  margin: 0;
  font-size: clamp(22px, 1.75vw, 28px);
  line-height: 1.22;
  font-weight: 850;
  color: var(--ink-strong);
}}

.core-p {{
  margin: 0;
  font-size: clamp(20.5px, 1.5vw, 25px);
  line-height: 1.44;
  color: var(--ink);
}}

.core-list {{
  margin: 0;
  padding-left: 0;
  list-style: none;
  display: flex;
  flex-direction: column;
  gap: 10px;
}}
.core-list li {{
  position: relative;
  padding-left: 28px;
  font-size: clamp(20.5px, 1.48vw, 24.5px);
  line-height: 1.42;
  color: var(--ink);
}}
.core-list li::before {{
  content: "";
  position: absolute;
  left: 4px;
  top: 0.52em;
  width: 11px;
  height: 11px;
  border-radius: 4px;
  background: #2563EB;
}}
.panel.tone-mint .core-list li::before {{ background: #0F766E; }}
.panel.tone-lavender .core-list li::before {{ background: #6D28D9; }}
.panel.tone-amber .core-list li::before {{ background: #D97706; }}
.panel.tone-pink .core-list li::before {{ background: #DB2777; }}

/* ============ BIG FORMULA BOX (30-40PX) ============ */
.formula-hero {{
  background: #F8FAFC;
  border: 2.5px solid #2563EB;
  border-radius: 18px;
  padding: 14px 22px;
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 16px;
  flex-wrap: wrap;
  box-shadow: 0 8px 20px rgba(37, 99, 235, 0.09);
}}
.formula-hero.mint {{ border-color: #0F766E; background: #F0FDFA; }}
.formula-eq {{
  font-size: clamp(28px, 2.35vw, 38px);
  font-weight: 900;
  color: #0F294A;
  display: inline-flex;
  align-items: center;
  gap: 12px;
  line-height: 1.1;
}}
.frac {{
  display: inline-flex;
  flex-direction: column;
  align-items: center;
  vertical-align: middle;
  line-height: 1.08;
  padding: 0 4px;
}}
.frac .num {{
  border-bottom: 3px solid currentColor;
  padding: 0 8px 3px;
}}
.frac .den {{
  padding: 3px 8px 0;
}}

/* ============ SGK FIGURES & LIGHTBOX ============ */
.fig-card {{
  background: #FFFFFF;
  border: 1.5px solid var(--line);
  border-radius: 18px;
  padding: 12px;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  gap: 8px;
  position: relative;
  min-height: 0;
  flex: 1;
}}
.fig-card img {{
  max-width: 100%;
  max-height: clamp(160px, 34vh, 330px);
  width: auto;
  height: auto;
  object-fit: contain;
  border-radius: 12px;
  cursor: zoom-in;
  display: block;
}}
.fig-card.tall img {{
  max-height: clamp(200px, 43vh, 410px);
}}
.fig-card.app-photo img {{
  width: 100%;
  height: clamp(145px, 24vh, 230px);
  object-fit: cover;
}}
.fig-cap {{
  font-size: clamp(16px, 1.18vw, 19px);
  font-weight: 600;
  color: var(--muted);
  text-align: center;
  line-height: 1.32;
}}
.zoom-badge {{
  position: absolute;
  top: 10px;
  right: 10px;
  width: 34px;
  height: 34px;
  border-radius: 999px;
  background: rgba(255, 255, 255, 0.92);
  border: 1px solid var(--line);
  color: var(--ink);
  display: grid;
  place-items: center;
  pointer-events: none;
}}

/* ============ EMBEDDED 3D STAGE ============ */
.embed-3d-card {{
  background: #0F172A;
  border: 2px solid #334155;
  border-radius: 20px;
  display: flex;
  flex-direction: column;
  overflow: hidden;
  min-height: 340px;
  height: 100%;
  box-shadow: 0 14px 34px rgba(15, 23, 42, 0.18);
}}
.embed-3d-head {{
  padding: 10px 16px;
  background: #1E293B;
  border-bottom: 1px solid #334155;
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 10px;
  color: #F8FAFC;
  flex-shrink: 0;
}}
.embed-3d-title {{
  display: flex;
  align-items: center;
  gap: 10px;
  min-width: 0;
}}
.e3d-ico {{
  width: 36px;
  height: 36px;
  border-radius: 10px;
  background: rgba(45, 212, 191, 0.18);
  color: #2DD4BF;
  display: grid;
  place-items: center;
  flex-shrink: 0;
}}
.embed-3d-title strong {{
  display: block;
  font-size: 17px;
  font-weight: 800;
  color: #FFFFFF;
}}
.embed-3d-title small {{
  display: block;
  font-size: 13.5px;
  color: #94A3B8;
}}
.embed-3d-actions {{
  display: flex;
  align-items: center;
  gap: 8px;
  flex-shrink: 0;
}}
.e3d-btn {{
  height: 34px;
  padding: 0 12px;
  border-radius: 10px;
  border: 1px solid #475569;
  background: #334155;
  color: #F8FAFC;
  font-size: 13.5px;
  font-weight: 700;
  display: inline-flex;
  align-items: center;
  gap: 6px;
  cursor: pointer;
}}
.e3d-btn:hover {{ background: #475569; }}
.e3d-btn.primary {{
  background: #0D9488;
  border-color: #2DD4BF;
  color: #FFFFFF;
}}
.e3d-btn.primary:hover {{ background: #0F766E; }}

.embed-3d-stage {{
  flex: 1;
  min-height: 280px;
  position: relative;
  background: radial-gradient(circle at 50% 40%, #1E293B, #0F172A);
}}
.embed-3d {{
  position: absolute;
  inset: 0;
  width: 100%;
  height: 100%;
  border: 0;
  display: block;
}}

/* ============ TEACHER NARRATION & PROMPT BAR ============ */
.teacher-bar {{
  background: linear-gradient(90deg, #F8FAFC 0%, #EFF6FF 100%);
  border: 1.5px solid #BFDBFE;
  border-left: 6px solid #2563EB;
  border-radius: 16px;
  padding: 10px 16px;
  display: flex;
  align-items: center;
  gap: 14px;
  flex-shrink: 0;
}}
body.hide-teacher .teacher-bar {{ display: none; }}

.tb-badge {{
  display: inline-flex;
  align-items: center;
  gap: 8px;
  padding: 6px 13px;
  border-radius: 12px;
  background: #DBEAFE;
  color: #1E40AF;
  font-size: 15px;
  font-weight: 850;
  white-space: nowrap;
  flex-shrink: 0;
}}
.tb-text {{
  flex: 1;
  min-width: 0;
  font-size: clamp(17.5px, 1.24vw, 20.5px);
  line-height: 1.38;
  color: #1E293B;
  font-weight: 600;
}}
.tb-text em {{
  color: #1D4ED8;
  font-style: normal;
  font-weight: 800;
}}
.tb-play-btn {{
  height: 40px;
  padding: 0 16px;
  border-radius: 999px;
  border: 0;
  background: #2563EB;
  color: #FFFFFF;
  font-size: 15px;
  font-weight: 800;
  display: inline-flex;
  align-items: center;
  gap: 7px;
  cursor: pointer;
  flex-shrink: 0;
  box-shadow: 0 4px 12px rgba(37, 99, 235, 0.25);
  transition: 0.15s ease;
}}
.tb-play-btn:hover {{ background: #1D4ED8; transform: translateY(-1px); }}
.tb-play-btn.playing {{ background: #0F766E; }}

/* ============ BUTTONS, INPUTS & INTERACTIVE QUIZZES ============ */
.btn-lg {{
  display: inline-flex;
  align-items: center;
  justify-content: center;
  gap: 10px;
  min-height: 52px;
  padding: 12px 22px;
  border-radius: 16px;
  border: 0;
  font-size: clamp(18px, 1.3vw, 21px);
  font-weight: 850;
  cursor: pointer;
  text-decoration: none;
  transition: 0.16s ease;
}}
.btn-lg:hover {{ transform: translateY(-2px); filter: brightness(1.04); }}
.btn-blue {{ background: linear-gradient(135deg, #2563EB, #1D4ED8); color: #FFFFFF; box-shadow: 0 8px 20px rgba(37, 99, 235, 0.26); }}
.btn-mint {{ background: linear-gradient(135deg, #0D9488, #0F766E); color: #FFFFFF; box-shadow: 0 8px 20px rgba(13, 148, 136, 0.26); }}
.btn-amber {{ background: linear-gradient(135deg, #EA580C, #D97706); color: #FFFFFF; box-shadow: 0 8px 20px rgba(217, 119, 6, 0.26); }}
.btn-pink {{ background: linear-gradient(135deg, #DB2777, #BE185D); color: #FFFFFF; box-shadow: 0 8px 20px rgba(219, 39, 119, 0.26); }}
.btn-outline {{ background: #FFFFFF; color: var(--ink-strong); border: 2px solid var(--line); }}
.btn-outline:hover {{ background: #F1F5F9; }}

.opt-group {{
  display: flex;
  flex-direction: column;
  gap: 10px;
}}
.opt-choice {{
  display: flex;
  align-items: center;
  gap: 14px;
  width: 100%;
  text-align: left;
  padding: 12px 16px;
  border-radius: 15px;
  border: 2px solid var(--line);
  background: #FFFFFF;
  color: var(--ink-strong);
  font-size: clamp(19.5px, 1.38vw, 23px);
  font-weight: 700;
  line-height: 1.35;
  cursor: pointer;
  transition: 0.15s ease;
}}
.opt-choice:hover {{ border-color: #60A5FA; background: #F8FAFC; }}
.opt-key {{
  width: 38px;
  height: 38px;
  border-radius: 11px;
  background: #EFF6FF;
  color: #1D4ED8;
  font-weight: 900;
  font-size: 19px;
  display: grid;
  place-items: center;
  flex-shrink: 0;
}}
.opt-choice.ok {{ border-color: var(--ok-bd); background: var(--ok-bg); color: #14532D; }}
.opt-choice.ok .opt-key {{ background: #16A34A; color: #FFFFFF; }}
.opt-choice.bad {{ border-color: var(--bad-bd); background: var(--bad-bg); color: #7F1D1D; }}
.opt-choice.bad .opt-key {{ background: #DC2626; color: #FFFFFF; }}

.big-inp {{
  height: 48px;
  padding: 0 14px;
  border-radius: 13px;
  border: 2px solid #94A3B8;
  background: #FFFFFF;
  color: var(--ink-strong);
  font-size: clamp(19px, 1.35vw, 22.5px);
  font-weight: 750;
}}
.big-inp.ok {{ border-color: #16A34A; background: #DCFCE7; color: #14532D; }}
.big-inp.bad {{ border-color: #DC2626; background: #FEE2E2; color: #7F1D1D; }}

.fb-banner {{
  display: none;
  padding: 11px 16px;
  border-radius: 14px;
  font-size: clamp(18.5px, 1.3vw, 21.5px);
  font-weight: 750;
  line-height: 1.38;
}}
.fb-banner.show {{ display: block; }}
.fb-banner.ok {{ background: var(--ok-bg); color: var(--ok-fg); border: 1.5px solid var(--ok-bd); }}
.fb-banner.bad {{ background: var(--bad-bg); color: var(--bad-fg); border: 1.5px solid var(--bad-bd); }}

/* Comparison Table Large Font */
.big-table {{
  width: 100%;
  border-collapse: collapse;
  font-size: clamp(18.5px, 1.32vw, 22px);
}}
.big-table th {{
  background: #0F294A;
  color: #FFFFFF;
  padding: 11px 14px;
  text-align: left;
  font-weight: 850;
  border: 1px solid #1E3A8A;
}}
.big-table td {{
  padding: 11px 14px;
  border: 1.5px solid var(--line);
  color: var(--ink-strong);
  vertical-align: middle;
}}
.big-table tr:nth-child(even) td {{ background: #F8FAFC; }}

/* ============ SPLIT-SCREEN NOTEBOOK ("GHI VỞ") ============ */
.notebook-pane {{
  min-width: 0;
  height: 100%;
  background: repeating-linear-gradient(to bottom, #FFFDF5 0px, #FFFDF5 39px, #FDE68A 40px);
  border-left: 3px solid #F59E0B;
  display: flex;
  flex-direction: column;
  overflow: hidden;
  opacity: 0;
  pointer-events: none;
  transition: opacity 0.22s ease;
}}
body.notebook-open .notebook-pane {{
  opacity: 1;
  pointer-events: auto;
}}
.nb-head {{
  padding: 13px 18px;
  background: linear-gradient(90deg, #FEF3C7, #FDE68A);
  border-bottom: 2px solid #F59E0B;
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 8px;
  font-weight: 850;
  color: #78350F;
  font-size: 17px;
  flex-shrink: 0;
}}
.nb-close {{
  width: 34px;
  height: 34px;
  border-radius: 10px;
  border: 0;
  background: rgba(120, 53, 15, 0.12);
  color: #78350F;
  display: grid;
  place-items: center;
  cursor: pointer;
}}
.nb-body {{
  padding: 16px 20px 32px;
  overflow-y: auto;
  font-size: clamp(19px, 1.4vw, 22.5px);
  line-height: 1.72;
  color: #0F172A;
}}
.nb-body ul {{ margin: 10px 0 0; padding-left: 24px; }}
.nb-body li {{ margin-bottom: 10px; }}
.nb-tag {{
  display: inline-block;
  font-size: 14px;
  font-weight: 850;
  padding: 4px 12px;
  border-radius: 999px;
  background: #0F294A;
  color: #FFFFFF;
}}

/* ============ BOTTOM NAVIGATION BAR (NO OVERLAP!) ============ */
.bottombar {{
  height: 52px;
  padding: 0 20px;
  background: #0F172A;
  border-top: 1px solid rgba(148, 163, 184, 0.24);
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 14px;
  color: #F8FAFC;
  flex-shrink: 0;
  z-index: 30;
}}

.nav-cluster {{
  display: flex;
  align-items: center;
  gap: 8px;
}}

.dock-btn {{
  height: 38px;
  min-width: 38px;
  padding: 0 12px;
  border-radius: 11px;
  border: 1px solid rgba(148, 163, 184, 0.28);
  background: rgba(255, 255, 255, 0.1);
  color: #F8FAFC;
  font-size: 14px;
  font-weight: 800;
  display: inline-flex;
  align-items: center;
  justify-content: center;
  gap: 6px;
  cursor: pointer;
  transition: 0.15s ease;
}}
.dock-btn:hover:not(:disabled) {{ background: #2563EB; border-color: #60A5FA; }}
.dock-btn:disabled {{ opacity: 0.38; cursor: not-allowed; }}
.dock-btn.pulse {{ animation: pulseNext 0.9s ease 3; background: #0D9488; border-color: #5EEAD4; }}
@keyframes pulseNext {{
  0%, 100% {{ transform: scale(1); }}
  50% {{ transform: scale(1.08); box-shadow: 0 0 0 6px rgba(45, 212, 191, 0.3); }}
}}

.pos-lbl {{
  font-family: var(--font-mono);
  font-size: 15px;
  font-weight: 850;
  color: #E2E8F0;
  min-width: 68px;
  text-align: center;
}}

.dots {{
  display: flex;
  align-items: center;
  gap: 6px;
  overflow-x: auto;
  max-width: 52vw;
  padding: 4px 2px;
}}
.dot {{
  width: 11px;
  height: 11px;
  border-radius: 999px;
  border: 0;
  padding: 0;
  background: rgba(148, 163, 184, 0.42);
  cursor: pointer;
  transition: 0.18s ease;
  flex-shrink: 0;
}}
.dot.done {{ background: #2DD4BF; }}
.dot.active {{ width: 28px; background: #60A5FA; }}

.aud-prog-wrap {{
  width: 84px;
  height: 7px;
  border-radius: 999px;
  background: rgba(148, 163, 184, 0.3);
  overflow: hidden;
}}
.aud-prog-fill {{
  height: 100%;
  width: 0%;
  background: linear-gradient(90deg, #38BDF8, #34D399);
  transition: width 0.12s linear;
}}

/* ============ MODALS (TOC, LIGHTBOX, XƯỞNG 3D, PHIẾU 16:9) ============ */
.modal-bg {{
  position: fixed;
  inset: 0;
  background: rgba(15, 23, 42, 0.76);
  backdrop-filter: blur(5px);
  display: none;
  align-items: center;
  justify-content: center;
  padding: 20px;
  z-index: 9000;
}}
.modal-bg.open {{ display: flex; }}

.x-close {{
  position: fixed;
  top: 16px;
  right: 18px;
  width: 52px;
  height: 52px;
  border-radius: 999px;
  border: 2px solid #E2E8F0;
  background: #FFFFFF;
  color: #0F172A;
  display: grid;
  place-items: center;
  cursor: pointer;
  box-shadow: var(--shadow-float);
  z-index: 9010;
}}
.x-close:hover {{ background: #FEE2E2; color: #B91C1C; border-color: #FCA5A5; }}

.toc-box {{
  background: #FFFFFF;
  border-radius: 24px;
  max-width: 1120px;
  width: 100%;
  max-height: 88dvh;
  padding: 24px 28px;
  display: flex;
  flex-direction: column;
  gap: 16px;
  overflow: hidden;
  box-shadow: var(--shadow-float);
}}
.toc-grid {{
  display: grid;
  grid-template-columns: repeat(2, 1fr);
  gap: 10px;
  overflow-y: auto;
  padding-right: 4px;
}}
.toc-item {{
  display: flex;
  align-items: center;
  gap: 12px;
  padding: 11px 14px;
  border-radius: 15px;
  border: 1.5px solid var(--line-soft);
  background: #F8FAFC;
  text-align: left;
  cursor: pointer;
  transition: 0.15s ease;
}}
.toc-item:hover {{ border-color: #60A5FA; background: #EFF6FF; }}
.toc-item.cur {{ border-color: #2563EB; background: #DBEAFE; }}
.toc-num {{
  flex: 0 0 38px;
  height: 38px;
  border-radius: 11px;
  font-style: normal;
  font-weight: 900;
  font-size: 15px;
  display: grid;
  place-items: center;
}}
.toc-txt {{
  flex: 1 1 auto;
  min-width: 0;
  display: flex;
  flex-direction: column;
}}
.toc-txt b {{ font-size: 12.5px; color: var(--muted); letter-spacing: 0.3px; }}
.toc-txt small {{ font-size: 16px; font-weight: 800; color: var(--ink-strong); white-space: normal; }}
.toc-done {{ flex: 0 0 24px; color: #0F766E; display: grid; place-items: center; }}

.lb-img {{
  max-width: 92vw;
  max-height: 82dvh;
  border-radius: 16px;
  background: #FFFFFF;
  padding: 10px;
  box-shadow: var(--shadow-float);
}}
.lb-cap {{
  margin-top: 10px;
  color: #F8FAFC;
  font-size: 20px;
  font-weight: 700;
}}

.full-frame-wrap {{
  width: min(96vw, 1660px);
  height: 91dvh;
  background: #FFFFFF;
  border-radius: 22px;
  overflow: hidden;
  display: flex;
  flex-direction: column;
  box-shadow: var(--shadow-float);
}}
.full-frame-bar {{
  height: 48px;
  padding: 0 74px 0 18px;
  background: #0F172A;
  color: #F8FAFC;
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 12px;
  font-size: 16px;
  font-weight: 800;
}}
.full-frame-bar a {{
  color: #38BDF8;
  text-decoration: none;
  display: inline-flex;
  align-items: center;
  gap: 6px;
  font-size: 14.5px;
}}
.full-frame-wrap iframe {{
  flex: 1;
  width: 100%;
  border: 0;
  background: #0F172A;
}}

/* Laser Pointer */
body.laser-on, body.laser-on * {{ cursor: none !important; }}
#laser-dot {{
  position: fixed;
  width: 20px;
  height: 20px;
  border-radius: 999px;
  background: radial-gradient(circle, #FFFFFF 0%, #EF4444 45%, rgba(239, 68, 68, 0) 75%);
  box-shadow: 0 0 20px 7px rgba(239, 68, 68, 0.72);
  pointer-events: none;
  transform: translate(-50%, -50%);
  z-index: 9999;
  display: none;
}}
body.laser-on #laser-dot {{ display: block; }}

/* Shake FX */
.shake {{ animation: shakeAnim 0.32s ease; }}
@keyframes shakeAnim {{
  0%, 100% {{ transform: translateX(0); }}
  25% {{ transform: translateX(-6px); }}
  75% {{ transform: translateX(6px); }}
}}

/* ============ RESPONSIVE MOBILE / TABLET ============ */
@media (max-width: 1024px) {{
  .part-tabs {{ display: none; }}
  .cols-2, .cols-2.w42, .cols-2.w55, .cols-2.w40, .cols-3 {{
    grid-template-columns: 1fr;
  }}
  .embed-3d-card {{ min-height: 320px; }}
}}

@media (max-width: 760px) {{
  .hide-sm {{ display: none !important; }}
  .slide {{ padding: 6px; }}
  .slide-card {{ padding: 14px; border-radius: 16px; }}
  .teacher-bar {{ flex-wrap: wrap; gap: 8px; }}
  .toc-grid {{ grid-template-columns: 1fr; }}
  .dots {{ display: none; }}
  body.notebook-open .workspace {{ display: block; }}
  body.notebook-open .notebook-pane {{ position: fixed; inset: 56px 0 52px 0; z-index: 80; }}
}}

@media print {{
  html, body, .app, .workspace, .stage {{ height: auto; overflow: visible; background: #FFFFFF; }}
  .topbar, .bottombar {{ display: none; }}
  .slide {{ position: static; opacity: 1; visibility: visible; pointer-events: auto; transform: none; page-break-after: always; }}
  .slide-card {{ height: auto; box-shadow: none; }}
}}
</style>
</head>
<body>

<canvas id="fx-confetti"></canvas>

<div class="app">
  <!-- TOPBAR -->
  <header class="topbar">
    <a href="https://hungcnfree.github.io/" class="brand-link" title="Thư viện Học liệu số Công nghệ">
      <div class="brand-ico">{icon("duotone:gear-six", 23)}</div>
      <span class="brand-title">Bài 7: Truyền và biến đổi chuyển động · CN8</span>
    </a>

    <div class="part-tabs" role="tablist" aria-label="Chuyển nhanh 4 phần bài học">
      <button type="button" class="part-tab active" data-part="1" onclick="jumpPart(1)">Phần 1 · Mở đầu</button>
      <button type="button" class="part-tab" data-part="2" onclick="jumpPart(2)">Phần 2 · I. Truyền chuyển động</button>
      <button type="button" class="part-tab" data-part="3" onclick="jumpPart(3)">Phần 3 · II. Biến đổi chuyển động</button>
      <button type="button" class="part-tab" data-part="4" onclick="jumpPart(4)">Phần 4 · Luyện tập &amp; Xưởng 3D</button>
    </div>

    <div class="top-actions">
      <button type="button" class="top-btn active-tool" id="btn-toggle-tb" title="Ẩn/hiện hộp Lời dẫn Giáo viên (Phím T)">
        {icon("duotone:chalkboard-teacher", 18)}
        <span class="hide-sm">Lời dẫn GV</span>
      </button>
      <button type="button" class="top-btn" id="btn-notebook" title="Chia đôi màn hình Ghi vở chuẩn SGK (Phím G)">
        {icon("regular:note-pencil", 17)}
        <span class="hide-sm">Ghi vở</span>
      </button>
      <button type="button" class="top-btn hide-sm" id="btn-laser" title="Bút trỏ Laser trên TV (Phím L)">
        <span class="laser-glyph"></span>
        <span>Laser</span>
      </button>
      <button type="button" class="top-btn cta-3d" onclick="openXuong3D('./xuong-3d/index.html', 'Xưởng Cơ Khí Truyền Chuyển Động 3D — Thực hành & Tích điểm')" title="Mở Xưởng Cơ Khí Truyền Chuyển Động 3D">
        {icon("duotone:cube", 18)}
        <span class="hide-sm">Xưởng 3D</span>
      </button>
      <a class="top-btn cta-pptx" href="./downloads/b7_truyen_va_bien_doi_chuyen_dong_audio_v9.pptx" download="Bai7_Truyen_va_bien_doi_chuyen_dong_CN8_52Slide_TTS.pptx" title="Tải Bài giảng PowerPoint 52 Slide có thuyết minh (.PPTX)">
        {icon("regular:download-simple", 18)}
        <span class="hide-sm">Tải PPTX</span>
      </a>
    </div>
  </header>

  <!-- WORKSPACE -->
  <div class="workspace">
    <main class="stage" id="stage">

      <!-- ==================== SLIDE 1: TRANG CHỦ / MỞ ĐẦU & HỌC LIỆU ==================== -->
      <section class="slide active" data-slide="1" data-part="1" data-sec="PHẦN 1 · MỞ ĐẦU" data-color="sky">
        <div class="slide-card">
          <div class="slide-body">
            <div class="cols-2 w55">
              <!-- Cột trái: Giới thiệu bài & Yêu cầu cần đạt CTGDPT 2018 -->
              <div class="panel tone-sky" style="justify-content:space-between">
                <div>
                  <div class="kicker-row">
                    <span class="sec-pill tone-sky">{icon("regular:book-open", 17)} CÔNG NGHỆ 8 · KẾT NỐI TRI THỨC VỚI CUỘC SỐNG</span>
                    <span class="sec-pill tone-mint">CHƯƠNG II · CƠ KHÍ</span>
                  </div>
                  <h1 class="hero-h1">BÀI 7: TRUYỀN VÀ BIẾN ĐỔI<br>CHUYỂN ĐỘNG</h1>
                  <p class="core-p" style="margin-top:10px;color:var(--muted)">
                    Khám phá nguyên lí vận hành của các cơ cấu cơ khí từ chiếc xe đạp quen thuộc đến máy móc hiện đại.
                  </p>
                </div>

                <div class="panel" style="background:#FFFFFF;border-width:2px;border-color:#93C5FD;padding:16px 20px">
                  <div class="panel-title">
                    <div class="panel-ico tone-sky">{icon("duotone:target", 28)}</div>
                    <h3>Yêu cầu cần đạt (CTGDPT 2018)</h3>
                  </div>
                  <ul class="core-list">
                    <li><b>Nhận biết &amp; Trình bày:</b> Nêu được nội dung cơ bản, cấu tạo và nguyên lí làm việc của một số cơ cấu truyền và biến đổi chuyển động.</li>
                    <li><b>Thực hành &amp; Tính toán:</b> Tháo lắp và tính toán được tỉ số truyền (<b><i>i</i></b>) của một số bộ truyền và biến đổi chuyển động.</li>
                  </ul>
                </div>

                <div style="display:flex;gap:12px;flex-wrap:wrap">
                  <button type="button" class="btn-lg btn-blue" onclick="goSlide(2)">
                    {icon("duotone:rocket-launch", 24)}
                    <span>Bắt đầu bài học ngay</span>
                  </button>
                  <button type="button" class="btn-lg btn-outline" onclick="openToc()">
                    {icon("duotone:compass", 23)}
                    <span>Mục lục 4 Phần ({TOTAL_SLIDES} Slide)</span>
                  </button>
                </div>
              </div>

              <!-- Cột phải: Tình huống khởi động xe đạp + Học liệu & Công cụ đi kèm -->
              <div style="display:flex;flex-direction:column;gap:14px;min-height:0">
                <div class="panel tone-amber" style="flex:1;padding:14px 18px;flex-direction:row;align-items:center;gap:16px">
                  <img src="assets/img/xe_dap.jpg" alt="Tình huống khởi động chiếc xe đạp" class="zoomable" style="width:42%;max-height:190px;object-fit:contain;border-radius:14px;background:#fff;padding:6px;border:1px solid var(--amb-bd);cursor:zoom-in">
                  <div style="flex:1">
                    <span class="sec-pill tone-amber" style="margin-bottom:6px">{icon("duotone:bicycle", 18)} Tình huống khởi động</span>
                    <p class="core-p" style="font-weight:750;color:#78350F">
                      Bàn đạp nằm ở giữa khung xe, nhờ cơ cấu nào chuyển động quay truyền được tới bánh sau để đẩy xe tiến lên?
                    </p>
                  </div>
                </div>

                <div class="panel tone-mint" style="border-width:2px;border-color:#2DD4BF;padding:16px 20px">
                  <div class="panel-title">
                    <div class="panel-ico tone-mint">{icon("duotone:sparkle", 28)}</div>
                    <h3>Học liệu &amp; Công cụ thực hành đi kèm</h3>
                  </div>
                  <div style="display:flex;flex-direction:column;gap:10px">
                    <div style="display:flex;gap:8px;flex-wrap:wrap">
                      <button type="button" class="btn-lg btn-mint" style="flex:1" onclick="openXuong3D('./xuong-3d/index.html', 'Xưởng Cơ Khí Truyền Chuyển Động 3D — Thực hành & Tích điểm')">
                        {icon("duotone:cube", 25)}
                        <span>Xưởng Cơ Khí Truyền Chuyển Động 3D (Thực hành &amp; Tích điểm)</span>
                      </button>
                      <a href="./xuong-3d/index.html" target="_blank" rel="noopener" class="btn-lg btn-outline" style="padding:12px 14px" title="Mở Xưởng 3D ở tab mới">
                        {icon("regular:arrow-square-out", 22)}
                      </a>
                    </div>
                    <a class="btn-lg btn-amber" href="./downloads/b7_truyen_va_bien_doi_chuyen_dong_audio_v9.pptx" download="Bai7_Truyen_va_bien_doi_chuyen_dong_CN8_52Slide_TTS.pptx">
                      {icon("regular:download-simple", 24)}
                      <span>Tải Bài giảng PowerPoint 52 Slide có thuyết minh (.PPTX)</span>
                    </a>
                  </div>
                </div>
              </div>
            </div>
          </div>
          {teacher_box(1, "s01", "Chào mừng các em đến với <em>Bài 7: Truyền và biến đổi chuyển động</em>! Quan sát chiếc xe đạp trên màn hình: theo các em, bộ phận nào đã kết nối bàn đạp ở giữa xe với bánh xe phía sau?")}
        </div>
      </section>

      <!-- ==================== SLIDE 2: KHỞI ĐỘNG XE ĐẠP & VÌ SAO CẦN TRUYỀN CHUYỂN ĐỘNG ==================== -->
      <section class="slide" data-slide="2" data-part="1" data-sec="PHẦN 1 · KHỞI ĐỘNG" data-color="amber">
        <div class="slide-card">
          <div class="slide-head">
            <div>
              <div class="kicker-row"><span class="sec-pill tone-amber">{icon("duotone:bicycle", 18)} PHẦN 1 · KHỞI ĐỘNG BÀI HỌC</span></div>
              <h2>Từ bàn đạp xe đạp: Vì sao cần truyền chuyển động?</h2>
            </div>
          </div>
          <div class="slide-body">
            <div class="cols-2">
              <div class="panel soft" style="justify-content:space-between">
                <div class="fig-card tall">
                  <img src="assets/img/xe_dap.jpg" alt="Cơ cấu truyền chuyển động trên xe đạp" class="zoomable">
                  <span class="zoom-badge">{icon("regular:magnifying-glass-plus", 18)}</span>
                  <div class="fig-cap">Hình mở đầu SGK: Bàn đạp → Đĩa xích → Dây xích → Đĩa líp → Bánh sau quay.</div>
                </div>
                <div class="panel tone-mint" style="padding:14px 18px">
                  <p class="core-p"><b>Hai lí do cốt lõi cần truyền chuyển động:</b><br>
                  1. Các bộ phận máy thường <b>đặt xa nhau</b>.<br>
                  2. Các bộ phận cần <b>tốc độ quay khác nhau</b> từ cùng một nguồn dẫn.</p>
                </div>
              </div>

              <div class="panel tone-amber" style="justify-content:space-between">
                <div>
                  <div class="panel-title">
                    <div class="panel-ico tone-amber">{icon("duotone:lightning", 28)}</div>
                    <h3>Câu hỏi khám phá nhanh</h3>
                  </div>
                  <p class="core-p" style="font-weight:800;margin:10px 0 12px">
                    Trên chiếc xe đạp, cụm bộ phận nào làm nhiệm vụ truyền chuyển động quay từ bàn đạp tới bánh sau?
                  </p>
                  <div class="opt-group" data-q="s2q1" data-ans="a">
                    <button type="button" class="opt-choice" data-v="a"><span class="opt-key">A</span><span>Bộ truyền động xích (đĩa xích – dây xích – líp)</span></button>
                    <button type="button" class="opt-choice" data-v="b"><span class="opt-key">B</span><span>Bộ truyền động đai (bánh đai – dây đai cao su)</span></button>
                    <button type="button" class="opt-choice" data-v="c"><span class="opt-key">C</span><span>Cơ cấu tay quay – con trượt</span></button>
                  </div>
                </div>
                <div class="fb-banner" id="fb-s2q1"></div>
              </div>
            </div>
          </div>
          {teacher_box(2, "s02", "Nếu ta lắp bàn đạp gắn thẳng vào trục bánh sau mà bỏ đĩa xích và líp đi, người đạp sẽ gặp khó khăn gì? <em>Gợi ý: Hãy so sánh số vòng quay của chân với số vòng quay của bánh xe!</em>")}
        </div>
      </section>

      <!-- ==================== SLIDE 3: I. KHÁI NIỆM TRUYỀN CHUYỂN ĐỘNG & TỈ SỐ TRUYỀN CHUNG ==================== -->
      <section class="slide" data-slide="3" data-part="2" data-sec="PHẦN 2 · MỤC I" data-color="sky">
        <div class="slide-card">
          <div class="slide-head">
            <div>
              <div class="kicker-row"><span class="sec-pill tone-sky">{icon("duotone:arrows-clockwise", 18)} PHẦN 2 · I. MỘT SỐ CƠ CẤU TRUYỀN CHUYỂN ĐỘNG</span></div>
              <h2>Khái niệm truyền chuyển động &amp; Tỉ số truyền chung</h2>
            </div>
          </div>
          <div class="slide-body">
            <div class="panel tone-sky" style="flex-direction:row;align-items:center;justify-content:space-between;gap:24px;flex-wrap:wrap">
              <div style="flex:1.2;min-width:300px">
                <div class="panel-title" style="margin-bottom:8px">
                  <div class="panel-ico tone-sky">{icon("duotone:link", 28)}</div>
                  <h3>Truyền chuyển động là gì?</h3>
                </div>
                <p class="core-p">
                  Là sự <b>truyền và biến đổi tốc độ</b> giữa các bộ phận của máy đặt xa nhau (giữ nguyên dạng chuyển động quay từ vật dẫn sang vật bị dẫn).
                </p>
              </div>
              <div class="formula-hero" style="flex:0.85;min-width:290px">
                <div class="formula-eq">
                  <i>i</i> = {frac("<i>n</i><sub>1</sub>", "<i>n</i><sub>2</sub>")}
                </div>
                <div style="font-size:18px;font-weight:700;color:#1E3A8A;line-height:1.35">
                  <i>n</i><sub>1</sub>: tốc độ bánh dẫn (vòng/phút)<br>
                  <i>n</i><sub>2</sub>: tốc độ bánh bị dẫn (vòng/phút)
                </div>
              </div>
            </div>

            <div class="cols-2">
              <div class="panel tone-mint" style="justify-content:space-between">
                <div>
                  <div class="panel-title">
                    <div class="panel-ico tone-mint">{icon("duotone:arrows-clockwise", 28)}</div>
                    <h3>1. Truyền động ma sát</h3>
                  </div>
                  <ul class="core-list" style="margin-top:10px">
                    <li>Truyền chuyển động từ vật dẫn tới vật bị dẫn <b>nhờ lực ma sát</b>.</li>
                    <li>Đại diện điển hình: <b>Bộ truyền động đai</b>.</li>
                  </ul>
                </div>
                <button type="button" class="btn-lg btn-mint" onclick="goSlide(4)">
                  <span>Tìm hiểu Truyền động đai</span>
                  {icon("regular:caret-right", 20)}
                </button>
              </div>

              <div class="panel tone-lavender" style="justify-content:space-between">
                <div>
                  <div class="panel-title">
                    <div class="panel-ico tone-lavender">{icon("duotone:gear-six", 28)}</div>
                    <h3>2. Truyền động ăn khớp</h3>
                  </div>
                  <ul class="core-list" style="margin-top:10px">
                    <li>Truyền chuyển động nhờ <b>sự ăn khớp của các răng</b> trên bánh răng hoặc đĩa xích.</li>
                    <li>Đại diện điển hình: <b>Truyền động bánh răng</b> và <b>Truyền động xích</b>.</li>
                  </ul>
                </div>
                <button type="button" class="btn-lg btn-blue" onclick="goSlide(7)">
                  <span>Tìm hiểu Bánh răng &amp; Xích</span>
                  {icon("regular:caret-right", 20)}
                </button>
              </div>
            </div>
          </div>
          {teacher_box(3, "s03", "Nhìn vào công thức <em>i = n₁ / n₂</em>: chỉ số 1 luôn dành cho vật dẫn, chỉ số 2 cho vật bị dẫn. Đố các em: khi <em>i &gt; 1</em> thì bộ truyền đang giảm tốc hay tăng tốc?")}
        </div>
      </section>

      <!-- ==================== SLIDE 4: 1. TRUYỀN ĐỘNG ĐAI - CẤU TẠO & CHIỀU QUAY ==================== -->
      <section class="slide" data-slide="4" data-part="2" data-sec="PHẦN 2 · MỤC I.1" data-color="mint">
        <div class="slide-card">
          <div class="slide-head">
            <div>
              <div class="kicker-row"><span class="sec-pill tone-mint">{icon("duotone:arrows-clockwise", 18)} I.1 TRUYỀN ĐỘNG MA SÁT</span></div>
              <h2>Bộ truyền động đai: Khái niệm, Cấu tạo &amp; Chiều quay</h2>
            </div>
          </div>
          <div class="slide-body">
            <div class="cols-2 w55">
              <div class="panel tone-mint" style="justify-content:center">
                <ul class="core-list">
                  <li><b>Khái niệm:</b> Truyền chuyển động quay giữa hai trục đặt xa nhau nhờ <b>lực ma sát</b> giữa dây đai và bánh đai.</li>
                  <li><b>Cấu tạo 3 bộ phận:</b><br>
                    (1) <b>Bánh dẫn</b> đường kính <i>D</i><sub>1</sub> · (2) <b>Bánh bị dẫn</b> đường kính <i>D</i><sub>2</sub> · (3) <b>Dây đai</b> mắc căng qua hai bánh.</li>
                  <li><b>Quy tắc chiều quay:</b><br>
                    • Mắc <b>đai thẳng</b> (Hình 7.2a) → hai bánh quay <b>cùng chiều</b>.<br>
                    • Mắc <b>đai chéo</b> (Hình 7.2b) → hai bánh quay <b>ngược chiều</b>.</li>
                </ul>
              </div>

              <div class="fig-card tall">
                <img src="assets/img/h7_2_dai.png" alt="Hình 7.2 Bộ truyền động đai nhánh thẳng và nhánh chéo" class="zoomable">
                <span class="zoom-badge">{icon("regular:magnifying-glass-plus", 18)}</span>
                <div class="fig-cap">Hình 7.2 SGK: a) Nhánh dây song song (cùng chiều) · b) Nhánh dây bắt chéo (ngược chiều).</div>
              </div>
            </div>
          </div>
          {teacher_box(4, "s04", "Quan sát Hình 7.2a và 7.2b: chỉ bằng thao tác mắc chéo dây đai, ta đổi ngược được chiều quay của bánh bị dẫn. <em>Câu hỏi gợi mở:</em> Nếu dùng lâu ngày dây đai bị giãn chùng, điều gì sẽ xảy ra?")}
        </div>
      </section>

      <!-- ==================== SLIDE 5: 1. TRUYỀN ĐỘNG ĐAI - TỈ SỐ TRUYỀN & MÔ HÌNH 3D ==================== -->
      <section class="slide" data-slide="5" data-part="2" data-sec="PHẦN 2 · MỤC I.1" data-color="mint">
        <div class="slide-card">
          <div class="slide-head">
            <div>
              <div class="kicker-row"><span class="sec-pill tone-mint">{icon("duotone:cube", 18)} I.1 NGUYÊN LÍ &amp; MÔ HÌNH 3D TƯƠNG TÁC</span></div>
              <h2>Nguyên lí tỉ số truyền đai &amp; Thực nghiệm 3D</h2>
            </div>
          </div>
          <div class="slide-body">
            <div class="cols-2 w40">
              <div class="panel tone-mint" style="justify-content:space-between">
                <div class="formula-hero mint">
                  <div class="formula-eq">
                    <i>i</i> = {frac("<i>n</i><sub>1</sub>", "<i>n</i><sub>2</sub>")} = {frac("<i>D</i><sub>2</sub>", "<i>D</i><sub>1</sub>")}
                  </div>
                </div>
                <ul class="core-list">
                  <li><i>D</i><sub>1</sub>, <i>D</i><sub>2</sub> là đường kính bánh dẫn và bánh bị dẫn.</li>
                  <li><b>Quy luật vàng:</b> Đường kính và tốc độ quay <b>tỉ lệ nghịch</b> — bánh nào có đường kính <b>nhỏ hơn</b> sẽ quay <b>nhanh hơn</b>!</li>
                </ul>
                <div class="panel" style="padding:12px 14px;gap:8px;background:#FFFFFF">
                  <div style="font-size:19px;font-weight:800">Chốt nhanh (SGK tr.38): Nếu <i>D</i><sub>2</sub> &gt; <i>D</i><sub>1</sub> thì bánh nào quay nhanh hơn?</div>
                  <div style="display:grid;grid-template-columns:1fr 1fr;gap:8px" class="opt-group" data-q="s5q" data-ans="a">
                    <button type="button" class="opt-choice" data-v="a" style="padding:9px 12px"><span class="opt-key">A</span><span>Bánh dẫn <i>D</i><sub>1</sub></span></button>
                    <button type="button" class="opt-choice" data-v="b" style="padding:9px 12px"><span class="opt-key">B</span><span>Bánh bị dẫn <i>D</i><sub>2</sub></span></button>
                  </div>
                  <div class="fb-banner" id="fb-s5q"></div>
                </div>
              </div>

              {embed_3d_card("belt", "Mô hình 3D: Bộ truyền động đai", "Kéo chuột xoay 360° · Quan sát tốc độ bánh nhỏ và bánh lớn")}
            </div>
          </div>
          {teacher_box(5, "s05", "Các em hãy quan sát mô hình 3D bộ truyền động đai bên phải: chú ý công thức <em>i = n₁/n₂ = D₂/D₁</em> (chỉ số đường kính ngược với chỉ số tốc độ!). Bánh nhỏ quay mấy vòng thì bánh lớn mới quay hết một vòng?")}
        </div>
      </section>

      <!-- ==================== SLIDE 6: 1. TRUYỀN ĐỘNG ĐAI - VẬT LIỆU & ỨNG DỤNG ==================== -->
      <section class="slide" data-slide="6" data-part="2" data-sec="PHẦN 2 · MỤC I.1" data-color="mint">
        <div class="slide-card">
          <div class="slide-head">
            <div>
              <div class="kicker-row"><span class="sec-pill tone-mint">{icon("duotone:wrench", 18)} I.1 VẬT LIỆU &amp; ỨNG DỤNG THỰC TẾ</span></div>
              <h2>Vật liệu dây đai &amp; Ứng dụng bộ truyền động đai</h2>
            </div>
          </div>
          <div class="slide-body">
            <div class="panel tone-amber" style="padding:14px 20px">
              <p class="core-p">
                <b>Vật liệu chế tạo dây đai (SGK):</b> Dây đai thường được làm bằng <b>da thuộc</b>, <b>vải dệt nhiều lớp</b> hoặc <b>vải đúc với cao su</b> để vừa bền dẻo, vừa tạo ma sát bám tốt. Ưu điểm: cấu tạo đơn giản, làm việc êm, truyền động giữa hai trục xa nhau.
              </p>
            </div>

            <div class="cols-3">
              <div class="fig-card app-photo">
                <img src="assets/img/ud_may_khau.jpg" alt="Bộ truyền động đai trong máy khâu" class="zoomable">
                <span class="zoom-badge">{icon("regular:magnifying-glass-plus", 18)}</span>
                <div class="fig-cap"><b>Máy khâu</b> — truyền êm từ bàn đạp/động cơ lên trục kim.</div>
              </div>
              <div class="fig-card app-photo">
                <img src="assets/img/maykhoan.jpg" alt="Bộ truyền động đai trong máy khoan bàn" class="zoomable">
                <span class="zoom-badge">{icon("regular:magnifying-glass-plus", 18)}</span>
                <div class="fig-cap"><b>Máy khoan bàn, máy tiện</b> — thay đổi nhiều cấp tốc độ mũi khoan.</div>
              </div>
              <div class="fig-card app-photo">
                <img src="assets/img/ud_o_to_dai.jpg" alt="Dây đai trong động cơ ô tô và máy kéo" class="zoomable">
                <span class="zoom-badge">{icon("regular:magnifying-glass-plus", 18)}</span>
                <div class="fig-cap"><b>Ô tô, máy kéo, máy xay xát</b> — dẫn động quạt gió, máy phát điện.</div>
              </div>
            </div>
          </div>
          {teacher_box(6, "s06", "Vì sao trong máy khâu gia đình hay máy khoan bàn người ta lại ưu tiên dùng dây đai cao su mà không dùng cặp bánh răng thép? <em>Gợi ý: Hãy nghĩ đến độ êm và khoảng cách giữa hai trục!</em>")}
        </div>
      </section>

      <!-- ==================== SLIDE 7: 2. TRUYỀN ĐỘNG ĂN KHỚP - SO SÁNH BÁNH RĂNG & XÍCH ==================== -->
      <section class="slide" data-slide="7" data-part="2" data-sec="PHẦN 2 · MỤC I.2" data-color="mint">
        <div class="slide-card">
          <div class="slide-head">
            <div>
              <div class="kicker-row"><span class="sec-pill tone-mint">{icon("duotone:gear-six", 18)} I.2 TRUYỀN ĐỘNG ĂN KHỚP</span></div>
              <h2>Phân biệt Truyền động bánh răng &amp; Truyền động xích</h2>
            </div>
          </div>
          <div class="slide-body">
            <div class="cols-2">
              <div class="panel tone-sky" style="justify-content:space-between">
                <div>
                  <div class="panel-title">
                    <div class="panel-ico tone-sky">{icon("duotone:gear", 28)}</div>
                    <h3>a) Truyền động bánh răng</h3>
                  </div>
                  <ul class="core-list" style="margin-top:8px">
                    <li><b>Cấu tạo:</b> Bánh dẫn (<i>Z</i><sub>1</sub>) và bánh bị dẫn (<i>Z</i><sub>2</sub>) ăn khớp trực tiếp.</li>
                    <li><b>Khoảng cách trục:</b> Hai trục đặt <b>gần nhau</b> (song song hoặc vuông góc).</li>
                    <li><b>Chiều quay:</b> Cặp bánh răng ăn khớp ngoài quay <b>ngược chiều nhau</b>.</li>
                  </ul>
                </div>
                <div class="fig-card" style="max-height:200px">
                  <img src="assets/img/h7_3_an_khop.png" alt="Hình 7.3a Truyền động bánh răng" class="zoomable" style="max-height:145px">
                  <span class="zoom-badge">{icon("regular:magnifying-glass-plus", 18)}</span>
                  <div class="fig-cap">Hình 7.3a SGK: Hai bánh răng quay ngược chiều.</div>
                </div>
              </div>

              <div class="panel tone-mint" style="justify-content:space-between">
                <div>
                  <div class="panel-title">
                    <div class="panel-ico tone-mint">{icon("duotone:link", 28)}</div>
                    <h3>b) Truyền động xích</h3>
                  </div>
                  <ul class="core-list" style="margin-top:8px">
                    <li><b>Cấu tạo:</b> Đĩa dẫn (<i>Z</i><sub>1</sub>), đĩa bị dẫn (<i>Z</i><sub>2</sub>) và dây xích ăn khớp.</li>
                    <li><b>Khoảng cách trục:</b> Truyền chuyển động giữa hai trục <b>đặt xa nhau</b>.</li>
                    <li><b>Chiều quay:</b> Đĩa bị dẫn quay <b>cùng chiều</b> với đĩa dẫn.</li>
                  </ul>
                </div>
                <div class="fig-card" style="max-height:200px">
                  <img src="assets/img/h7_3b_xich.png" alt="Hình 7.3b Truyền động xích" class="zoomable" style="max-height:145px">
                  <span class="zoom-badge">{icon("regular:magnifying-glass-plus", 18)}</span>
                  <div class="fig-cap">Hình 7.3b SGK: Hai đĩa xích quay cùng chiều.</div>
                </div>
              </div>
            </div>
          </div>
          {teacher_box(7, "s07", "Hãy ghi nhớ điểm khác biệt then chốt này: cùng là truyền động ăn khớp không bị trượt, nhưng <em>bánh răng dùng cho hai trục gần nhau và quay ngược chiều</em>, còn <em>xích dùng cho hai trục xa nhau và quay cùng chiều</em>!")}
        </div>
      </section>

      <!-- ==================== SLIDE 8: 2A. TRUYỀN ĐỘNG BÁNH RĂNG - TỈ SỐ TRUYỀN & MÔ HÌNH 3D ==================== -->
      <section class="slide" data-slide="8" data-part="2" data-sec="PHẦN 2 · MỤC I.2" data-color="mint">
        <div class="slide-card">
          <div class="slide-head">
            <div>
              <div class="kicker-row"><span class="sec-pill tone-sky">{icon("duotone:cube", 18)} I.2A BÁNH RĂNG &amp; MÔ HÌNH 3D</span></div>
              <h2>Truyền động bánh răng: Tỉ số truyền &amp; Mô hình 3D</h2>
            </div>
          </div>
          <div class="slide-body">
            <div class="cols-2 w40">
              <div class="panel tone-sky" style="justify-content:space-between">
                <div class="formula-hero">
                  <div class="formula-eq">
                    <i>i</i> = {frac("<i>n</i><sub>1</sub>", "<i>n</i><sub>2</sub>")} = {frac("<i>Z</i><sub>2</sub>", "<i>Z</i><sub>1</sub>")}
                  </div>
                </div>
                <ul class="core-list">
                  <li><i>Z</i><sub>1</sub>: số răng bánh dẫn · <i>Z</i><sub>2</sub>: số răng bánh bị dẫn.</li>
                  <li>Bánh răng nào có <b>số răng ít hơn</b> thì quay <b>nhanh hơn</b>.</li>
                  <li><b>Ứng dụng:</b> Đồng hồ cơ, hộp số xe máy, ô tô, máy công cụ.</li>
                </ul>
                <div class="fig-card" style="max-height:165px;padding:8px">
                  <img src="assets/img/ud_hop_so_xe_may.png" alt="Bánh răng trong hộp số xe máy" class="zoomable" style="max-height:115px">
                  <div class="fig-cap">Ứng dụng cặp bánh răng trong hộp số và đồng hồ.</div>
                </div>
              </div>

              {embed_3d_card("gears", "Mô hình 3D: Truyền động bánh răng", "Quan sát sự ăn khớp trực tiếp và chiều quay ngược nhau")}
            </div>
          </div>
          {teacher_box(8, "s08", "Quan sát mô hình 3D bánh răng: mỗi khi bánh dẫn đẩy đi 1 răng thì bánh bị dẫn cũng tiến đúng 1 răng. Vì vậy tỉ số truyền <em>i = Z₂ / Z₁</em> luôn chính xác tuyệt đối, không lo bị trượt như dây đai!")}
        </div>
      </section>

      <!-- ==================== SLIDE 9: 2B. TRUYỀN ĐỘNG XÍCH - MÔ HÌNH 3D & ỨNG DỤNG ==================== -->
      <section class="slide" data-slide="9" data-part="2" data-sec="PHẦN 2 · MỤC I.2" data-color="mint">
        <div class="slide-card">
          <div class="slide-head">
            <div>
              <div class="kicker-row"><span class="sec-pill tone-mint">{icon("duotone:cube", 18)} I.2B TRUYỀN ĐỘNG XÍCH &amp; MÔ HÌNH 3D</span></div>
              <h2>Truyền động xích: Tỉ số truyền trục xa &amp; Mô hình 3D</h2>
            </div>
          </div>
          <div class="slide-body">
            <div class="cols-2 w40">
              <div class="panel tone-mint" style="justify-content:space-between">
                <div class="formula-hero mint">
                  <div class="formula-eq">
                    <i>i</i> = {frac("<i>n</i><sub>1</sub>", "<i>n</i><sub>2</sub>")} = {frac("<i>Z</i><sub>2</sub>", "<i>Z</i><sub>1</sub>")}
                  </div>
                </div>
                <ul class="core-list">
                  <li>Đĩa dẫn <i>Z</i><sub>1</sub> răng kéo dây xích làm đĩa bị dẫn <i>Z</i><sub>2</sub> răng quay <b>cùng chiều</b>.</li>
                  <li>Ví dụ xe đạp: Đĩa xích <i>Z</i><sub>1</sub> = 50 răng, líp <i>Z</i><sub>2</sub> = 20 răng → <b><i>i</i> = 20/50 = 0,4</b> (líp quay nhanh gấp 2,5 lần đĩa!).</li>
                  <li><b>Ứng dụng:</b> Xe đạp, xe máy, máy nâng chuyển.</li>
                </ul>
                <div class="fig-card" style="max-height:160px;padding:8px">
                  <img src="assets/img/ud_xich_xe_may.jpg" alt="Bộ truyền động xích trên xe máy" class="zoomable" style="max-height:110px">
                  <div class="fig-cap">Bộ nhông – xích – đĩa truyền lực mạnh mẽ trên xe đạp, xe máy.</div>
                </div>
              </div>

              {embed_3d_card("chain", "Mô hình 3D: Bộ truyền động xích", "Quan sát các mắt xích ăn khớp kéo hai đĩa quay cùng chiều")}
            </div>
          </div>
          {teacher_box(9, "s08", "Trên xe đạp địa hình có nhiều tầng líp to nhỏ khác nhau: khi lên dốc cao, người đi xe nên chuyển xích sang tầng líp nhiều răng (líp to) hay ít răng (líp nhỏ) để đạp nhẹ chân hơn?")}
        </div>
      </section>

      <!-- ==================== SLIDE 10: PHẦN 3 - II. BIẾN ĐỔI CHUYỂN ĐỘNG & 1. TAY QUAY CON TRƯỢT ==================== -->
      <section class="slide" data-slide="10" data-part="3" data-sec="PHẦN 3 · MỤC II.1" data-color="lavender">
        <div class="slide-card">
          <div class="slide-head">
            <div>
              <div class="kicker-row"><span class="sec-pill tone-lavender">{icon("duotone:gear", 18)} PHẦN 3 · II. MỘT SỐ CƠ CẤU BIẾN ĐỔI CHUYỂN ĐỘNG</span></div>
              <h2>Khái niệm &amp; 1. Cơ cấu tay quay – con trượt</h2>
            </div>
          </div>
          <div class="slide-body">
            <div class="panel tone-lavender" style="padding:13px 20px">
              <p class="core-p">
                <b>Khái niệm biến đổi chuyển động:</b> Là cơ cấu biến đổi một dạng chuyển động ban đầu thành dạng chuyển động khác (ví dụ: biến chuyển động <b>quay</b> thành <b>tịnh tiến</b> hoặc <b>lắc</b>, và ngược lại).
              </p>
            </div>

            <div class="cols-2 w55">
              <div class="panel soft" style="justify-content:center">
                <div class="panel-title">
                  <div class="panel-ico tone-lavender">{icon("duotone:wrench", 28)}</div>
                  <h3>Cấu tạo 4 bộ phận &amp; Ứng dụng</h3>
                </div>
                <ul class="core-list">
                  <li><b>4 bộ phận chính:</b> (1) <b>Tay quay</b> · (2) <b>Thanh truyền</b> · (3) <b>Con trượt</b> · (4) <b>Giá đỡ</b>.</li>
                  <li><b>Khớp nối:</b> Con trượt và giá đỡ nối bằng <b>khớp tịnh tiến</b>; các chi tiết còn lại nối bằng <b>khớp quay</b>.</li>
                  <li><b>Ứng dụng:</b> Động cơ đốt trong (ô tô, xe máy), máy khâu (trục kim), máy cưa gỗ, máy hơi nước.</li>
                </ul>
              </div>

              <div style="display:grid;grid-template-columns:1fr 1fr;gap:12px;min-height:0">
                <div class="fig-card">
                  <img src="assets/img/h7_4_tay_quay_con_truot.png" alt="Hình 7.4a Sơ đồ cơ cấu tay quay con trượt" class="zoomable">
                  <span class="zoom-badge">{icon("regular:magnifying-glass-plus", 18)}</span>
                  <div class="fig-cap">Hình 7.4a SGK: Sơ đồ 4 bộ phận cơ cấu tay quay – con trượt.</div>
                </div>
                <div class="fig-card">
                  <img src="assets/img/h7_4_xi_lanh.png" alt="Hình 7.4b Cơ cấu pít tông xi lanh trong động cơ" class="zoomable">
                  <span class="zoom-badge">{icon("regular:magnifying-glass-plus", 18)}</span>
                  <div class="fig-cap">Hình 7.4b SGK: Pít-tông (con trượt) trượt trong xi-lanh (giá đỡ).</div>
                </div>
              </div>
            </div>
          </div>
          {teacher_box(10, "s09", "Đối chiếu Hình 7.4a sang Hình 7.4b trong động cơ xe máy: theo các em, chi tiết <em>pít-tông</em> đóng vai trò là bộ phận nào trong 4 bộ phận của cơ cấu tay quay – con trượt?")}
        </div>
      </section>

      <!-- ==================== SLIDE 11: 1. TAY QUAY CON TRƯỢT - NGUYÊN LÍ & MÔ HÌNH 3D ==================== -->
      <section class="slide" data-slide="11" data-part="3" data-sec="PHẦN 3 · MỤC II.1" data-color="lavender">
        <div class="slide-card">
          <div class="slide-head">
            <div>
              <div class="kicker-row"><span class="sec-pill tone-lavender">{icon("duotone:cube", 18)} II.1 NGUYÊN LÍ &amp; MÔ HÌNH 3D TƯƠNG TÁC</span></div>
              <h2>Cơ cấu tay quay – con trượt: Quay ⇄ Tịnh tiến (3D)</h2>
            </div>
          </div>
          <div class="slide-body">
            <div class="cols-2 w40">
              <div class="panel tone-lavender" style="justify-content:space-between">
                <div>
                  <div class="panel-title">
                    <div class="panel-ico tone-lavender">{icon("duotone:arrows-clockwise", 28)}</div>
                    <h3>Nguyên lí làm việc</h3>
                  </div>
                  <ul class="core-list" style="margin-top:12px">
                    <li>Khi <b>tay quay</b> quay tròn quanh trục cố định, đầu thanh truyền chuyển động tròn làm <b>con trượt chuyển động tịnh tiến qua lại</b> trên giá đỡ.</li>
                    <li><b>Tính thuận nghịch:</b> Biến đổi được <b>chuyển động quay → tịnh tiến</b> (máy khâu, máy cưa) và ngược lại <b>tịnh tiến → quay</b> (động cơ đốt trong).</li>
                  </ul>
                </div>

                <div class="panel" style="background:#FFFFFF;padding:13px 16px;gap:8px">
                  <div style="font-size:19.5px;font-weight:800">Kiểm tra nhanh: Chuyển động đầu ra của con trượt là dạng nào?</div>
                  <div class="opt-group" data-q="s11q" data-ans="b" style="display:grid;grid-template-columns:1fr 1fr;gap:8px">
                    <button type="button" class="opt-choice" data-v="a" style="padding:10px 12px"><span class="opt-key">A</span><span>Lắc qua lại</span></button>
                    <button type="button" class="opt-choice" data-v="b" style="padding:10px 12px"><span class="opt-key">B</span><span>Tịnh tiến qua lại</span></button>
                  </div>
                  <div class="fb-banner" id="fb-s11q"></div>
                </div>
              </div>

              {embed_3d_card("engine", "Mô hình 3D: Cơ cấu tay quay – con trượt", "Quan sát tay quay tròn đều dẫn động con trượt tịnh tiến thẳng")}
            </div>
          </div>
          {teacher_box(11, "s09", "Quan sát chuyển động trên mô hình 3D: khi tay quay quay trọn 1 vòng tròn (360°), con trượt đã trượt đi và trượt về tổng cộng mấy lượt trên rãnh giá đỡ?")}
        </div>
      </section>

      <!-- ==================== SLIDE 12: 2. CƠ CẤU TAY QUAY - THANH LẮC (CẤU TẠO & ỨNG DỤNG) ==================== -->
      <section class="slide" data-slide="12" data-part="3" data-sec="PHẦN 3 · MỤC II.2" data-color="lavender">
        <div class="slide-card">
          <div class="slide-head">
            <div>
              <div class="kicker-row"><span class="sec-pill tone-lavender">{icon("duotone:gear", 18)} II.2 CƠ CẤU TAY QUAY – THANH LẮC</span></div>
              <h2>2. Cơ cấu tay quay – thanh lắc: Cấu tạo &amp; Ứng dụng</h2>
            </div>
          </div>
          <div class="slide-body">
            <div class="cols-2 w55">
              <div class="panel tone-lavender" style="justify-content:center">
                <ul class="core-list">
                  <li><b>Cấu tạo 4 bộ phận (4 khâu):</b><br>
                    • <b>Tay quay <i>AB</i></b> (quay tròn quanh trục <i>A</i>)<br>
                    • <b>Thanh truyền <i>BC</i></b><br>
                    • <b>Thanh lắc <i>CD</i></b> (lắc qua lại quanh trục <i>D</i>)<br>
                    • <b>Giá đỡ <i>AD</i></b> cố định.</li>
                  <li><b>Đặc điểm khớp nối:</b> Tất cả các chi tiết đều nối với nhau bằng <b>khớp quay</b>.</li>
                  <li><b>Ứng dụng thực tế:</b> Cần gạt mưa ô tô, bàn đạp máy khâu đạp chân, máy dệt, xe tự đẩy.</li>
                </ul>
              </div>

              <div style="display:grid;grid-template-columns:1fr 1fr;gap:12px;min-height:0">
                <div class="fig-card">
                  <img src="assets/img/h7_5_may_khau.png" alt="Hình 7.5b Máy khâu đạp chân" class="zoomable">
                  <span class="zoom-badge">{icon("regular:magnifying-glass-plus", 18)}</span>
                  <div class="fig-cap">Hình 7.5b SGK: Bàn đạp (1) là <b>thanh lắc</b>; Vô lăng dẫn (3) là <b>tay quay</b>.</div>
                </div>
                <div class="fig-card app-photo">
                  <img src="assets/img/gatnuoc.jpg" alt="Cần gạt mưa kính ô tô" class="zoomable">
                  <span class="zoom-badge">{icon("regular:magnifying-glass-plus", 18)}</span>
                  <div class="fig-cap">Cần gạt mưa ô tô: động cơ quay tròn làm cần gạt lắc qua lại.</div>
                </div>
              </div>
            </div>
          </div>
          {teacher_box(12, "s10", "Trên chiếc máy khâu đạp chân (Hình 7.5b): người thợ dùng chân nhấn bàn đạp lắc qua lắc lại để làm vô lăng lớn quay tròn đều. Vậy ở đây chuyển động được biến đổi theo chiều nào?")}
        </div>
      </section>

      <!-- ==================== SLIDE 13: 2. TAY QUAY - THANH LẮC (NGUYÊN LÍ & MÔ HÌNH 3D) ==================== -->
      <section class="slide" data-slide="13" data-part="3" data-sec="PHẦN 3 · MỤC II.2" data-color="lavender">
        <div class="slide-card">
          <div class="slide-head">
            <div>
              <div class="kicker-row"><span class="sec-pill tone-lavender">{icon("duotone:cube", 18)} II.2 NGUYÊN LÍ &amp; MÔ HÌNH 3D TƯƠNG TÁC</span></div>
              <h2>Cơ cấu tay quay – thanh lắc: Quay ⇄ Lắc qua lại (3D)</h2>
            </div>
          </div>
          <div class="slide-body">
            <div class="cols-2 w40">
              <div class="panel tone-lavender" style="justify-content:space-between">
                <ul class="core-list">
                  <li><b>Nguyên lí:</b> Khi tay quay <i>AB</i> quay đều quanh trục <i>A</i>, thông qua thanh truyền <i>BC</i> làm thanh lắc <i>CD</i> <b>lắc qua lắc lại</b> quanh trục <i>D</i> một góc xác định.</li>
                  <li><b>Tính thuận nghịch:</b> Biến đổi <b>quay → lắc</b> (gạt mưa ô tô) hoặc <b>lắc → quay</b> (bàn đạp máy khâu).</li>
                </ul>
                <div class="fig-card" style="max-height:205px;padding:10px">
                  <img src="assets/img/h7_5a_tay_quay_thanh_lac.png" alt="Hình 7.5a Sơ đồ cơ cấu tay quay thanh lắc ABCD" class="zoomable" style="max-height:150px">
                  <span class="zoom-badge">{icon("regular:magnifying-glass-plus", 18)}</span>
                  <div class="fig-cap">Hình 7.5a SGK: Sơ đồ động cơ cấu 4 khâu bản lề <i>ABCD</i>.</div>
                </div>
              </div>

              {embed_3d_card("rocker", "Mô hình 3D: Cơ cấu tay quay – thanh lắc", "Quan sát khâu AB quay tròn trọn vòng còn khâu CD lắc một góc")}
            </div>
          </div>
          {teacher_box(13, "s10", "So sánh trực tiếp hai mô hình 3D vừa xem: điểm khác nhau dễ thấy nhất giữa chuyển động của <em>con trượt</em> và chuyển động của <em>thanh lắc CD</em> là gì?")}
        </div>
      </section>

      <!-- ==================== SLIDE 14: PHẦN 4 - BÀI TẬP 1: NHẬN DIỆN BỘ PHẬN ==================== -->
      <section class="slide" data-slide="14" data-part="4" data-sec="PHẦN 4 · LUYỆN TẬP 1" data-color="pink">
        <div class="slide-card">
          <div class="slide-head">
            <div>
              <div class="kicker-row"><span class="sec-pill tone-pink">{icon("duotone:check-square-offset", 18)} PHẦN 4 · PHIẾU HỌC TẬP TƯƠNG TÁC TRÊN LỚP</span></div>
              <h2>Bài tập 1: Nhận diện bộ phận trên sơ đồ cơ khí</h2>
            </div>
          </div>
          <div class="slide-body">
            <div class="cols-2">
              <!-- Sơ đồ 1: Bộ truyền động đai -->
              <div class="panel tone-mint" style="justify-content:space-between">
                <div class="panel-title">
                  <div class="panel-ico tone-mint">{icon("duotone:arrows-clockwise", 26)}</div>
                  <h3>A. Bộ truyền động đai (1, 2, 3)</h3>
                </div>
                <div style="background:#FFFFFF;border:1.5px solid var(--line);border-radius:16px;padding:8px">
                  <svg viewBox="0 0 460 190" style="width:100%;max-height:165px;display:block" role="img" aria-label="Sơ đồ truyền động đai đánh số 1 2 3">
                    <path d="M115,52 L325,26 A70,70 0 0 1 325,166 L115,140 A44,44 0 0 1 115,52" fill="none" stroke="#D97706" stroke-width="9"/>
                    <circle cx="115" cy="96" r="44" fill="#DBEAFE" stroke="#1D4ED8" stroke-width="5"/>
                    <circle cx="325" cy="96" r="70" fill="#CFE8E4" stroke="#0F766E" stroke-width="5"/>
                    <g font-family="Segoe UI,Arial" font-size="17" font-weight="900" text-anchor="middle">
                      <circle cx="115" cy="96" r="18" fill="#fff" stroke="#1D4ED8" stroke-width="3"/><text x="115" y="102" fill="#1D4ED8">1</text>
                      <circle cx="220" cy="38" r="18" fill="#fff" stroke="#D97706" stroke-width="3"/><text x="220" y="44" fill="#D97706">2</text>
                      <circle cx="325" cy="96" r="18" fill="#fff" stroke="#0F766E" stroke-width="3"/><text x="325" y="102" fill="#0F766E">3</text>
                    </g>
                  </svg>
                </div>
                <div style="display:grid;grid-template-columns:repeat(3,1fr);gap:8px">
                  <select class="big-inp" id="id-b1"><option value="">1: Chọn...</option><option>Bánh dẫn</option><option>Dây đai</option><option>Bánh bị dẫn</option></select>
                  <select class="big-inp" id="id-b2"><option value="">2: Chọn...</option><option>Bánh dẫn</option><option>Dây đai</option><option>Bánh bị dẫn</option></select>
                  <select class="big-inp" id="id-b3"><option value="">3: Chọn...</option><option>Bánh dẫn</option><option>Dây đai</option><option>Bánh bị dẫn</option></select>
                </div>
              </div>

              <!-- Sơ đồ 2: Cơ cấu tay quay - con trượt -->
              <div class="panel tone-lavender" style="justify-content:space-between">
                <div class="panel-title">
                  <div class="panel-ico tone-lavender">{icon("duotone:gear", 26)}</div>
                  <h3>B. Cơ cấu tay quay – con trượt (1, 2, 3)</h3>
                </div>
                <div style="background:#FFFFFF;border:1.5px solid var(--line);border-radius:16px;padding:8px">
                  <svg viewBox="0 0 460 190" style="width:100%;max-height:165px;display:block" role="img" aria-label="Sơ đồ tay quay con trượt đánh số 1 2 3">
                    <line x1="275" y1="74" x2="435" y2="74" stroke="#94A3B8" stroke-width="5"/>
                    <line x1="275" y1="130" x2="435" y2="130" stroke="#94A3B8" stroke-width="5"/>
                    <circle cx="105" cy="102" r="50" fill="none" stroke="#6D28D9" stroke-width="3" stroke-dasharray="6 5"/>
                    <line x1="105" y1="102" x2="143" y2="68" stroke="#6D28D9" stroke-width="8" stroke-linecap="round"/>
                    <line x1="143" y1="68" x2="305" y2="102" stroke="#D97706" stroke-width="8" stroke-linecap="round"/>
                    <rect x="298" y="78" width="66" height="48" rx="8" fill="#E2D4F3" stroke="#6D28D9" stroke-width="5"/>
                    <g font-family="Segoe UI,Arial" font-size="17" font-weight="900" text-anchor="middle">
                      <circle cx="105" cy="102" r="18" fill="#fff" stroke="#6D28D9" stroke-width="3"/><text x="105" y="108" fill="#6D28D9">1</text>
                      <circle cx="224" cy="82" r="18" fill="#fff" stroke="#D97706" stroke-width="3"/><text x="224" y="88" fill="#D97706">2</text>
                      <circle cx="331" cy="102" r="18" fill="#fff" stroke="#6D28D9" stroke-width="3"/><text x="331" y="108" fill="#6D28D9">3</text>
                    </g>
                  </svg>
                </div>
                <div style="display:grid;grid-template-columns:repeat(3,1fr);gap:8px">
                  <select class="big-inp" id="id-c1"><option value="">1: Chọn...</option><option>Tay quay</option><option>Thanh truyền</option><option>Con trượt</option></select>
                  <select class="big-inp" id="id-c2"><option value="">2: Chọn...</option><option>Tay quay</option><option>Thanh truyền</option><option>Con trượt</option></select>
                  <select class="big-inp" id="id-c3"><option value="">3: Chọn...</option><option>Tay quay</option><option>Thanh truyền</option><option>Con trượt</option></select>
                </div>
              </div>
            </div>

            <div style="display:flex;align-items:center;gap:14px;flex-wrap:wrap">
              <button type="button" class="btn-lg btn-blue" onclick="checkPartIdentify()">
                {icon("regular:check-circle", 22)}
                <span>Chấm điểm nhận diện (6 vị trí)</span>
              </button>
              <div class="fb-banner" id="fb-identify" style="flex:1;margin:0"></div>
            </div>
          </div>
          {teacher_box(14, "s04", "Mời hai bạn đại diện lên màn hình tương tác (hoặc đọc to đáp án tại chỗ) gọi tên nhanh 6 vị trí đánh số ở hai sơ đồ A và B!")}
        </div>
      </section>

      <!-- ==================== SLIDE 15: PHẦN 4 - BÀI TẬP 2: TÍNH TỈ SỐ TRUYỀN THỰC TẾ ==================== -->
      <section class="slide" data-slide="15" data-part="4" data-sec="PHẦN 4 · LUYỆN TẬP 2" data-color="amber">
        <div class="slide-card">
          <div class="slide-head">
            <div>
              <div class="kicker-row"><span class="sec-pill tone-amber">{icon("duotone:lightning", 18)} PHẦN 4 · BÀI TOÁN TÍNH TỈ SỐ TRUYỀN THỰC TẾ</span></div>
              <h2>Bài tập 2: Vận dụng công thức tính tỉ số truyền <i>i</i></h2>
            </div>
          </div>
          <div class="slide-body">
            <div class="cols-3">
              <!-- Bài toán 1: Xe đạp Z1=50, Z2=20 -->
              <div class="panel tone-sky" style="justify-content:space-between">
                <div>
                  <span class="sec-pill tone-sky" style="margin-bottom:8px">Bài toán 1 · Xe đạp</span>
                  <p class="core-p">
                    Đĩa xích xe đạp có <b><i>Z</i><sub>1</sub> = 50 răng</b>, đĩa líp có <b><i>Z</i><sub>2</sub> = 20 răng</b>. Tính tỉ số truyền <i>i</i> = <i>Z</i><sub>2</sub> / <i>Z</i><sub>1</sub>:
                  </p>
                </div>
                <div style="display:flex;align-items:center;gap:10px">
                  <b style="font-size:24px"><i>i</i> =</b>
                  <input type="text" class="big-inp" id="math-1" placeholder="Nhập số (vd: 0,4)" style="flex:1">
                </div>
              </div>

              <!-- Bài toán 2: Truyền đai n1=60, n2=40 -->
              <div class="panel tone-mint" style="justify-content:space-between">
                <div>
                  <span class="sec-pill tone-mint" style="margin-bottom:8px">Bài toán 2 · Tốc độ đai</span>
                  <p class="core-p">
                    Bộ truyền đai có bánh dẫn quay <b><i>n</i><sub>1</sub> = 60 vòng/phút</b>, bánh bị dẫn quay <b><i>n</i><sub>2</sub> = 40 vòng/phút</b>. Tính <i>i</i> = <i>n</i><sub>1</sub> / <i>n</i><sub>2</sub>:
                  </p>
                </div>
                <div style="display:flex;align-items:center;gap:10px">
                  <b style="font-size:24px"><i>i</i> =</b>
                  <input type="text" class="big-inp" id="math-2" placeholder="Nhập số (vd: 1,5)" style="flex:1">
                </div>
              </div>

              <!-- Bài toán 3: Đường kính đai D1=80, D2=160 -->
              <div class="panel tone-amber" style="justify-content:space-between">
                <div>
                  <span class="sec-pill tone-amber" style="margin-bottom:8px">Bài toán 3 · Đường kính đai</span>
                  <p class="core-p">
                    Bộ truyền đai có bánh dẫn <b><i>D</i><sub>1</sub> = 80 mm</b>, bánh bị dẫn <b><i>D</i><sub>2</sub> = 160 mm</b>. Tính <i>i</i> = <i>D</i><sub>2</sub> / <i>D</i><sub>1</sub>:
                  </p>
                </div>
                <div style="display:flex;align-items:center;gap:10px">
                  <b style="font-size:24px"><i>i</i> =</b>
                  <input type="text" class="big-inp" id="math-3" placeholder="Nhập số (vd: 2)" style="flex:1">
                </div>
              </div>
            </div>

            <div style="display:flex;align-items:center;gap:12px;flex-wrap:wrap">
              <button type="button" class="btn-lg btn-mint" onclick="checkRatioMath()">
                {icon("regular:check-circle", 22)}
                <span>Kiểm tra đáp số 3 bài toán</span>
              </button>
              <button type="button" class="btn-lg btn-outline" onclick="fillRatioSample()">
                {icon("duotone:sparkle", 22)}
                <span>Hiện lời giải mẫu trên TV</span>
              </button>
              <div class="fb-banner" id="fb-math" style="flex:1;margin:0"></div>
            </div>
          </div>
          {teacher_box(15, "s11", "Trước khi đặt bút tính, các em hãy kiểm tra xem đề bài cho <em>tốc độ quay n</em> hay cho <em>đường kính D / số răng Z</em> để tránh đảo nhầm tử số và mẫu số nhé!")}
        </div>
      </section>

      <!-- ==================== SLIDE 16: PHẦN 4 - TRẮC NGHIỆM TỰ CHẤM CHỮ LỚN & PHIẾU 16:9 ==================== -->
      <section class="slide" data-slide="16" data-part="4" data-sec="PHẦN 4 · TRẮC NGHIỆM" data-color="pink">
        <div class="slide-card">
          <div class="slide-head">
            <div>
              <div class="kicker-row"><span class="sec-pill tone-pink">{icon("duotone:trophy", 18)} PHẦN 4 · CHINH PHỤC CÂU HỎI TRẮC NGHIỆM TRỌNG TÂM</span></div>
              <h2>Bài tập 3: Trắc nghiệm tự chấm trên màn hình lớn</h2>
            </div>
            <button type="button" class="btn-lg btn-pink" style="min-height:44px;padding:8px 18px;font-size:17px" onclick="openPhieu()">
              {icon("duotone:clipboard-text", 21)}
              <span>Mở Phiếu tương tác 16:9 (Xuất ảnh Zalo)</span>
            </button>
          </div>
          <div class="slide-body">
            <div class="panel tone-pink" style="flex:1;justify-content:space-between" id="quiz-arena">
              <div style="display:flex;align-items:center;justify-content:space-between;gap:12px;flex-wrap:wrap">
                <span class="sec-pill tone-pink" id="qz-progress" style="font-size:17px">Câu 1 / 6</span>
                <span class="sec-pill tone-mint" id="qz-score" style="font-size:17px">Điểm đúng: 0 / 6</span>
              </div>

              <div id="qz-question" style="font-size:clamp(24px,2vw,31px);font-weight:850;color:var(--ink-strong);line-height:1.34"></div>

              <div id="qz-options" style="display:grid;grid-template-columns:1fr 1fr;gap:12px"></div>

              <div style="display:flex;align-items:center;justify-content:space-between;gap:12px;flex-wrap:wrap">
                <div class="fb-banner" id="qz-feedback" style="flex:1;margin:0"></div>
                <div style="display:flex;gap:10px">
                  <button type="button" class="btn-lg btn-outline" id="qz-prev" onclick="stepQuiz(-1)" style="min-height:46px;padding:8px 16px">Câu trước</button>
                  <button type="button" class="btn-lg btn-blue" id="qz-next" onclick="stepQuiz(1)" style="min-height:46px;padding:8px 18px">Câu tiếp theo</button>
                </div>
              </div>
            </div>
          </div>
          {teacher_box(16, "s12", "Cả lớp cùng giơ thẻ đáp án A, B, C hoặc D cho từng câu hỏi trên màn hình! Sau khi chọn, chúng ta sẽ phân tích ngắn gọn vì sao phương án đó chính xác.")}
        </div>
      </section>

      <!-- ==================== SLIDE 17: THỰC HÀNH XƯỞNG CƠ KHÍ 3D LẤY ĐIỂM & TỔNG KẾT ==================== -->
      <section class="slide" data-slide="17" data-part="4" data-sec="PHẦN 4 · XƯỞNG 3D" data-color="sky">
        <div class="slide-card">
          <div class="slide-head">
            <div>
              <div class="kicker-row"><span class="sec-pill tone-mint">{icon("duotone:cube", 18)} PHẦN 4 · THỰC HÀNH LẤY ĐIỂM &amp; TỔNG KẾT BÀI 7</span></div>
              <h2>Vào Xưởng Cơ Khí Truyền Chuyển Động 3D — Ghi danh &amp; Tích điểm!</h2>
            </div>
          </div>
          <div class="slide-body">
            <div class="cols-2 w55">
              <!-- Thẻ CTA chính dẫn vào Xưởng Cơ Khí 3D -->
              <div class="panel tone-mint" style="border-width:2.5px;border-color:#0D9488;justify-content:space-between">
                <div>
                  <div class="panel-title">
                    <div class="panel-ico tone-mint" style="width:56px;height:56px">{icon("duotone:cube", 34)}</div>
                    <div>
                      <span class="sec-pill tone-mint">HOẠT ĐỘNG TRỌNG TÂM LẤY ĐIỂM THANG 10</span>
                      <h3 style="margin-top:4px">Xưởng Cơ Khí Truyền Chuyển Động 3D</h3>
                    </div>
                  </div>
                  <ul class="core-list" style="margin-top:14px">
                    <li><b>Bước 1 – Ghi danh:</b> Chọn đúng <b>Lớp – Họ và tên</b> của em khi vào xưởng.</li>
                    <li><b>Bước 2 – Thử thách:</b> Hoàn thành <b>5 nhiệm vụ tháo lắp, đo kiểm &amp; sáng tạo</b> bộ truyền và biến đổi chuyển động 3D.</li>
                    <li><b>Bước 3 – Lưu điểm:</b> Hệ thống tự động chấm thang điểm 10 và <b>lưu kết quả trực tiếp vào Google Sheets của Thầy</b>!</li>
                  </ul>
                </div>

                <div style="display:flex;gap:12px;flex-wrap:wrap">
                  <button type="button" class="btn-lg btn-mint" style="flex:1;min-height:58px;font-size:21px" onclick="openXuong3D('./xuong-3d/index.html', 'Xưởng Cơ Khí Truyền Chuyển Động 3D — Thực hành & Tích điểm')">
                    {icon("duotone:rocket-launch", 26)}
                    <span>Mở Xưởng Cơ Khí 3D ngay tại đây</span>
                  </button>
                  <a href="./xuong-3d/index.html" target="_blank" rel="noopener" class="btn-lg btn-blue" style="min-height:58px">
                    {icon("regular:arrow-square-out", 22)}
                    <span>Mở Tab mới</span>
                  </a>
                </div>
              </div>

              <!-- Cột phải: Bảng tóm tắt công thức + Tải học liệu + Dặn dò Bài 8 + Bản quyền -->
              <div style="display:flex;flex-direction:column;gap:12px;justify-content:space-between">
                <div class="panel tone-sky" style="padding:15px 20px">
                  <div class="panel-title">
                    <div class="panel-ico tone-sky">{icon("duotone:graduation-cap", 26)}</div>
                    <h3>Ghi nhớ cốt lõi &amp; Chuẩn bị bài mới</h3>
                  </div>
                  <ul class="core-list">
                    <li><b>Tỉ số truyền chuẩn SGK:</b> <i>i</i> = <i>n</i><sub>1</sub>/<i>n</i><sub>2</sub> = <i>D</i><sub>2</sub>/<i>D</i><sub>1</sub> = <i>Z</i><sub>2</sub>/<i>Z</i><sub>1</sub>.</li>
                    <li><b>Biến đổi chuyển động:</b> Tay quay – con trượt (Quay ⇄ Tịnh tiến); Tay quay – thanh lắc (Quay ⇄ Lắc).</li>
                    <li><b>Dặn dò về nhà:</b> Quan sát các cơ cấu cơ khí trong gia đình và đọc trước <b>Bài 8: Gia công cơ khí bằng tay</b>.</li>
                  </ul>
                </div>

                <div class="panel soft" style="padding:14px 20px;gap:10px">
                  <div style="display:flex;gap:10px;flex-wrap:wrap">
                    <button type="button" class="btn-lg btn-pink" style="flex:1" onclick="openPhieu()">
                      {icon("duotone:clipboard-text", 22)}
                      <span>Phiếu tương tác 16:9</span>
                    </button>
                    <a class="btn-lg btn-amber" style="flex:1" href="./downloads/b7_truyen_va_bien_doi_chuyen_dong_audio_v9.pptx" download="Bai7_Truyen_va_bien_doi_chuyen_dong_CN8_52Slide_TTS.pptx">
                      {icon("regular:download-simple", 22)}
                      <span>Tải PPTX 52 Slide</span>
                    </a>
                  </div>
                  <div style="border-top:1.5px dashed var(--line);padding-top:8px;font-size:15px;font-weight:700;color:var(--muted);text-align:center">
                    © 2026 Thầy Nông Văn Hùng &amp; Cộng đồng AI Giáo dục Đồng Nai
                  </div>
                </div>
              </div>
            </div>
          </div>
          {teacher_box(17, "s13", "Bài học hôm nay đến đây là kết thúc! Ngay bây giờ hoặc khi về nhà, các em hãy vào <em>Xưởng Cơ Khí Truyền Chuyển Động 3D</em> để ghi danh và chinh phục điểm 10 thực hành nhé!")}
        </div>
      </section>

    </main>

    <!-- KHUNG GHI VỞ CHUẨN SGK (CHIA ĐÔI MÀN HÌNH) -->
    <aside class="notebook-pane" id="notebook-pane" aria-label="Nội dung ghi vở chuẩn SGK">
      <div class="nb-head">
        <span style="display:inline-flex;align-items:center;gap:8px">{icon("regular:note-pencil", 20)} GHI VỞ TRỌNG TÂM SGK</span>
        <button type="button" class="nb-close" onclick="toggleNotebook(false)" aria-label="Đóng khung ghi vở">{icon("regular:x", 18)}</button>
      </div>
      <div class="nb-body" id="nb-body"></div>
    </aside>
  </div>

  <!-- BOTTOM NAVIGATION BAR -->
  <nav class="bottombar" aria-label="Điều hướng slide">
    <div class="nav-cluster">
      <button type="button" class="dock-btn" id="btn-prev" aria-label="Slide trước" title="Lùi slide (←)">
        {icon("regular:caret-left", 20)}
        <span class="hide-sm">Lùi</span>
      </button>
      <button type="button" class="dock-btn" id="btn-toc" aria-label="Mục lục bài giảng" title="Mở mục lục">
        {icon("regular:house", 19)}
      </button>
      <button type="button" class="dock-btn" id="btn-next" aria-label="Slide tiếp theo" title="Tiến slide (→)">
        <span class="hide-sm">Tiến</span>
        {icon("regular:caret-right", 20)}
      </button>
      <span class="pos-lbl" id="pos-lbl">01 / {TOTAL_SLIDES}</span>
    </div>

    <div class="dots" id="dots">{dots_html}</div>

    <div class="nav-cluster">
      <div class="aud-prog-wrap hide-sm" title="Tiến độ âm thanh thuyết minh"><div class="aud-prog-fill" id="aud-prog-fill"></div></div>
      <button type="button" class="dock-btn" id="btn-replay" title="Phát / Tạm dừng thuyết minh slide (Phím P)">
        {icon("regular:play", 17)}
      </button>
      <button type="button" class="dock-btn" id="btn-mute" aria-label="Bật hoặc tắt âm thanh" title="Bật/Tắt tiếng">
        {icon("regular:speaker-high", 19)}
      </button>
      <button type="button" class="dock-btn" id="btn-fs" aria-label="Toàn màn hình" title="Toàn màn hình (F11)">
        {icon("regular:arrows-out", 18)}
      </button>
    </div>
  </nav>
</div>

<div id="laser-dot" aria-hidden="true"></div>

<!-- MODAL 1: MỤC LỤC -->
<div class="modal-bg" id="modal-toc" role="dialog" aria-modal="true" aria-label="Mục lục bài học">
  <button type="button" class="x-close" onclick="closeToc()" aria-label="Đóng mục lục">{icon("regular:x", 24)}</button>
  <div class="toc-box" onclick="event.stopPropagation()">
    <div style="display:flex;align-items:center;justify-content:space-between;gap:12px;flex-wrap:wrap">
      <div>
        <h3 style="margin:0;font-size:24px;font-weight:900">Mục lục Bài 7: Truyền và biến đổi chuyển động</h3>
        <div style="font-size:15px;color:var(--muted);margin-top:3px" id="toc-progress-txt">Đã mở 1 / {TOTAL_SLIDES} slide</div>
      </div>
      <span class="sec-pill tone-sky">Công nghệ 8 · Kết nối tri thức</span>
    </div>
    <div class="toc-grid">{toc_items_html}</div>
  </div>
</div>

<!-- MODAL 2: LIGHTBOX PHÓNG TO ẢNH SGK -->
<div class="modal-bg" id="modal-lb" role="dialog" aria-modal="true" aria-label="Phóng to hình ảnh">
  <button type="button" class="x-close" onclick="closeLb()" aria-label="Đóng ảnh">{icon("regular:x", 24)}</button>
  <div style="text-align:center" onclick="event.stopPropagation()">
    <img id="lb-img" class="lb-img" src="" alt="">
    <div id="lb-cap" class="lb-cap"></div>
  </div>
</div>

<!-- MODAL 3: XƯỞNG CƠ KHÍ TRUYỀN CHUYỂN ĐỘNG 3D TOÀN MÀN HÌNH -->
<div class="modal-bg" id="modal-xuong3d" role="dialog" aria-modal="true" aria-label="Xưởng Cơ Khí Truyền Chuyển Động 3D">
  <button type="button" class="x-close" onclick="closeXuong3D()" aria-label="Đóng Xưởng 3D">{icon("regular:x", 24)}</button>
  <div class="full-frame-wrap" onclick="event.stopPropagation()">
    <div class="full-frame-bar">
      <span id="xuong3d-modal-title">Xưởng Cơ Khí Truyền Chuyển Động 3D — Thực hành &amp; Tích điểm</span>
      <a id="xuong3d-ext-link" href="./xuong-3d/index.html" target="_blank" rel="noopener">
        <span>Mở toàn trang ở Tab mới</span>
        {icon("regular:arrow-square-out", 17)}
      </a>
    </div>
    <iframe id="xuong3d-iframe" src="about:blank" allow="fullscreen" title="Xưởng Cơ Khí Truyền Chuyển Động 3D"></iframe>
  </div>
</div>

<!-- MODAL 4: PHIẾU HỌC TẬP TƯƠNG TÁC 16:9 -->
<div class="modal-bg" id="modal-phieu" role="dialog" aria-modal="true" aria-label="Phiếu học tập tương tác 16:9">
  <button type="button" class="x-close" onclick="closePhieu()" aria-label="Đóng phiếu học tập">{icon("regular:x", 24)}</button>
  <div class="full-frame-wrap" onclick="event.stopPropagation()">
    <div class="full-frame-bar">
      <span>Phiếu học tập tương tác 16:9 · Tự chấm thang điểm 10 &amp; Xuất ảnh gửi Zalo</span>
      <a href="./phieu-tuong-tac/Phieu_tuong_tac_Bai7_CN8_16x9.html" target="_blank" rel="noopener">
        <span>Mở toàn trang ở Tab mới</span>
        {icon("regular:arrow-square-out", 17)}
      </a>
    </div>
    <iframe id="phieu-iframe" src="about:blank" title="Phiếu học tập tương tác Bài 7"></iframe>
  </div>
</div>

<script>
// ================= 1. STATE & SVG ICONS =================
const TOTAL = {TOTAL_SLIDES};
let cur = 1;
const slides = [...document.querySelectorAll('.slide')];
const dots = [...document.querySelectorAll('.dot')];

const state = {{
  visited: JSON.parse(localStorage.getItem('b7_v3_visited') || '{{}}'),
  done: JSON.parse(localStorage.getItem('b7_v3_done') || '{{}}'),
  muted: localStorage.getItem('b7_v3_muted') === '1',
  showTeacher: localStorage.getItem('b7_v3_tb') !== '0'
}};

const SVG_SPK_ON = `{icon("regular:speaker-high", 19)}`;
const SVG_SPK_OFF = `{icon("regular:speaker-slash", 19)}`;
const SVG_PLAY = `{icon("regular:play", 17)}`;
const SVG_PAUSE = `{icon("regular:pause", 17)}`;
const SVG_FS_OUT = `{icon("regular:arrows-out", 18)}`;
const SVG_FS_IN = `{icon("regular:arrows-in", 18)}`;
const SVG_CHECK = `{icon("regular:check-circle", 20)}`;

function saveProgress() {{
  localStorage.setItem('b7_v3_visited', JSON.stringify(state.visited));
  localStorage.setItem('b7_v3_done', JSON.stringify(state.done));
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

// ================= 2. 3D IFRAME RESIZE & RELOAD HELPER =================
// Giữ nguyên thuộc tính src chuẩn của cả 5 mô hình 3D để nạp sẵn tức thì khi chuyển slide trên TV
function sync3DFramesForSlide(activeSlideIdx) {{
  const sl = slides[activeSlideIdx - 1];
  if (!sl) return;
  sl.querySelectorAll('iframe.embed-3d').forEach(fr => {{
    try {{
      fr.contentWindow?.dispatchEvent(new Event('resize'));
    }} catch (e) {{}}
  }});
}}

function reload3DFrame(btn) {{
  const card = btn.closest('.embed-3d-card');
  const fr = card ? card.querySelector('iframe.embed-3d') : null;
  if (fr && fr.dataset.src) {{
    fr.setAttribute('src', 'about:blank');
    setTimeout(() => fr.setAttribute('src', fr.dataset.src), 60);
  }}
}}

// ================= 3. SMOOTH FADE AUDIO CONTROLLER =================
const SLIDE_AUDIO = {{
  {slide_audio_js}
}};

let curAudio = null;
let curClipId = '';
let audioPrimed = false;
const FADE_MS = 420;

function fadeOut(aud) {{
  if (!aud) return;
  const startVol = aud.volume;
  const t0 = performance.now();
  function step(now) {{
    const p = Math.min(1, (now - t0) / FADE_MS);
    aud.volume = Math.max(0, startVol * (1 - p));
    if (p < 1) requestAnimationFrame(step);
    else {{ try {{ aud.pause(); aud.currentTime = 0; }} catch (e) {{}} }}
  }}
  requestAnimationFrame(step);
}}

function fadeIn(aud) {{
  const t0 = performance.now();
  function step(now) {{
    if (aud.paused) return;
    const p = Math.min(1, (now - t0) / FADE_MS);
    aud.volume = Math.min(0.96, 0.96 * p);
    if (p < 1) requestAnimationFrame(step);
  }}
  requestAnimationFrame(step);
}}

function syncPlayButtonsUI(isPlaying) {{
  document.getElementById('btn-replay').innerHTML = isPlaying ? SVG_PAUSE : SVG_PLAY;
  document.querySelectorAll('.tb-play-btn').forEach(b => {{
    b.classList.toggle('playing', false);
    const sp = b.querySelector('span');
    if (sp) sp.textContent = 'Thuyết minh';
  }});
  if (isPlaying) {{
    const actBtn = slides[cur - 1]?.querySelector('.tb-play-btn');
    if (actBtn) {{
      actBtn.classList.add('playing');
      const sp = actBtn.querySelector('span');
      if (sp) sp.textContent = 'Đang đọc...';
    }}
  }}
}}

function playClip(name) {{
  if (state.muted || !name) return;
  if (curAudio) fadeOut(curAudio);
  const a = new Audio('assets/audio/' + name + '.mp3');
  a.volume = 0;
  curAudio = a;
  curClipId = name;
  a.addEventListener('ended', () => syncPlayButtonsUI(false));
  a.addEventListener('pause', () => syncPlayButtonsUI(false));
  a.addEventListener('play', () => syncPlayButtonsUI(true));
  a.play().then(() => fadeIn(a)).catch(() => syncPlayButtonsUI(false));
}}

function playSlideAudio(n, forcePlay = false) {{
  const cfg = SLIDE_AUDIO[n];
  if (!cfg || !cfg.clip) return;
  if (!forcePlay && !cfg.auto) return;
  playClip(cfg.clip);
}}

function playTeacherClip(clipId) {{
  audioPrimed = true;
  if (state.muted) {{
    state.muted = false;
    localStorage.setItem('b7_v3_muted', '0');
    updateMuteIcon();
  }}
  if (curAudio && !curAudio.paused && curClipId === clipId) {{
    curAudio.pause();
    syncPlayButtonsUI(false);
    return;
  }}
  playClip(clipId);
}}

function playFeedbackAudio(ok) {{
  if (state.muted) return;
  const pick = ok ? (Math.random() < 0.5 ? 'ok1' : 'ok2') : (Math.random() < 0.5 ? 'bad1' : 'bad2');
  playClip(pick);
}}

function primeAudio() {{
  if (!audioPrimed) audioPrimed = true;
}}
document.addEventListener('click', () => {{ audioPrimed = true; }}, {{ once: true }});

function updateMuteIcon() {{
  document.getElementById('btn-mute').innerHTML = state.muted ? SVG_SPK_OFF : SVG_SPK_ON;
}}

document.getElementById('btn-mute').onclick = () => {{
  state.muted = !state.muted;
  localStorage.setItem('b7_v3_muted', state.muted ? '1' : '0');
  updateMuteIcon();
  if (state.muted) {{
    if (curAudio) fadeOut(curAudio);
    curAudio = null;
    syncPlayButtonsUI(false);
  }} else {{
    audioPrimed = true;
    playSlideAudio(cur, true);
  }}
}};

function togglePlayPauseAudio() {{
  audioPrimed = true;
  if (state.muted) {{
    state.muted = false;
    localStorage.setItem('b7_v3_muted', '0');
    updateMuteIcon();
  }}
  if (curAudio && !curAudio.paused) {{
    curAudio.pause();
  }} else if (curAudio && curAudio.paused && curAudio.currentTime > 0 && curAudio.currentTime < curAudio.duration) {{
    curAudio.play().catch(() => {{}});
  }} else {{
    playSlideAudio(cur, true);
  }}
}}
document.getElementById('btn-replay').onclick = togglePlayPauseAudio;

setInterval(() => {{
  const fill = document.getElementById('aud-prog-fill');
  if (!fill) return;
  if (curAudio && curAudio.duration && !isNaN(curAudio.duration)) {{
    fill.style.width = Math.min(100, (curAudio.currentTime / curAudio.duration) * 100).toFixed(1) + '%';
  }} else {{
    fill.style.width = '0%';
  }}
}}, 150);

// ================= 4. NAVIGATION & GHI VỞ CHUẨN SGK =================
const NOTEBOOK_SGK = {{
  1: {{ tag: 'Phần 1 · Mở đầu', items: [
    '<b>Bài 7: Truyền và biến đổi chuyển động</b> (Công nghệ 8 – Kết nối tri thức).',
    'Nắm vững cấu tạo, nguyên lí làm việc và công thức tính tỉ số truyền của các cơ cấu cơ khí.'
  ]}},
  2: {{ tag: 'Phần 1 · Khởi động', items: [
    'Trên xe đạp, <b>bộ truyền động xích</b> (đĩa xích – xích – líp) truyền chuyển động quay từ bàn đạp tới bánh sau.',
    'Cần truyền chuyển động vì các bộ phận máy thường đặt xa nhau và có tốc độ quay khác nhau.'
  ]}},
  3: {{ tag: 'I. Một số cơ cấu truyền chuyển động', items: [
    '<b>Khái niệm:</b> Truyền và biến đổi tốc độ giữa các bộ phận của máy đặt xa nhau.',
    '<b>Tỉ số truyền chung:</b> <b>i = n₁ / n₂</b> (n₁: tốc độ bánh dẫn, n₂: tốc độ bánh bị dẫn).'
  ]}},
  4: {{ tag: 'I.1 Truyền động ma sát (Truyền động đai)', items: [
    '<b>Khái niệm:</b> Truyền chuyển động nhờ lực ma sát giữa dây đai và bánh đai.',
    '<b>Cấu tạo:</b> Bánh dẫn (D₁), bánh bị dẫn (D₂) và dây đai.',
    '<b>Chiều quay:</b> Đai mắc thẳng → quay <b>cùng chiều</b>; đai mắc chéo → quay <b>ngược chiều</b>.'
  ]}},
  5: {{ tag: 'I.1 Nguyên lí tỉ số truyền đai', items: [
    '<b>Công thức:</b> <b>i = n₁ / n₂ = D₂ / D₁</b>.',
    'Đường kính và tốc độ quay tỉ lệ nghịch: bánh nào có đường kính lớn hơn sẽ quay chậm hơn.'
  ]}},
  6: {{ tag: 'I.1 Vật liệu & Ứng dụng truyền động đai', items: [
    '<b>Dây đai:</b> Làm từ da thuộc, vải dệt nhiều lớp hoặc vải đúc với cao su.',
    '<b>Ứng dụng:</b> Máy khâu, máy khoan, máy tiện, máy xay xát, ô tô, máy kéo.'
  ]}},
  7: {{ tag: 'I.2 Truyền động ăn khớp', items: [
    '<b>Truyền động bánh răng:</b> Hai trục đặt <b>gần nhau</b> (song song hoặc vuông góc), hai bánh răng ăn khớp ngoài quay <b>ngược chiều</b>.',
    '<b>Truyền động xích:</b> Đĩa dẫn, đĩa bị dẫn và xích; truyền giữa hai trục <b>xa nhau</b>, quay <b>cùng chiều</b>.'
  ]}},
  8: {{ tag: 'I.2a Công thức truyền động bánh răng', items: [
    '<b>Công thức:</b> <b>i = n₁ / n₂ = Z₂ / Z₁</b> (Z₁, Z₂ là số răng bánh dẫn, bánh bị dẫn).',
    'Bánh răng nào có số răng ít hơn thì quay nhanh hơn. Ứng dụng: đồng hồ, hộp số xe máy.'
  ]}},
  9: {{ tag: 'I.2b Truyền động xích', items: [
    '<b>Công thức:</b> <b>i = n₁ / n₂ = Z₂ / Z₁</b> (hai đĩa xích quay cùng chiều).',
    '<b>Ứng dụng:</b> Xe đạp, xe máy, máy nâng chuyển.'
  ]}},
  10: {{ tag: 'II. Một số cơ cấu biến đổi chuyển động', items: [
    '<b>Khái niệm:</b> Biến đổi từ một dạng chuyển động ban đầu thành dạng chuyển động khác.',
    '<b>1. Cơ cấu tay quay – con trượt:</b> Gồm 4 bộ phận: tay quay, thanh truyền, con trượt, giá đỡ.'
  ]}},
  11: {{ tag: 'II.1 Nguyên lí Tay quay – con trượt', items: [
    '<b>Nguyên lí:</b> Biến chuyển động quay thành chuyển động tịnh tiến qua lại (và ngược lại).',
    '<b>Ứng dụng:</b> Động cơ đốt trong, máy khâu, máy cưa gỗ, máy hơi nước.'
  ]}},
  12: {{ tag: 'II.2 Cơ cấu tay quay – thanh lắc', items: [
    '<b>Cấu tạo 4 bộ phận:</b> Tay quay AB, thanh truyền BC, thanh lắc CD, giá đỡ AD (nối toàn bộ bằng khớp quay).',
    '<b>Ứng dụng:</b> Cần gạt mưa ô tô, bàn đạp máy khâu, máy dệt.'
  ]}},
  13: {{ tag: 'II.2 Nguyên lí Tay quay – thanh lắc', items: [
    '<b>Nguyên lí:</b> Khi tay quay AB quay đều quanh trục A, qua thanh truyền BC làm thanh lắc CD lắc qua lại quanh trục D một góc xác định (và ngược lại).'
  ]}},
  14: {{ tag: 'Phần 4 · Nhận diện bộ phận', items: [
    'Bộ truyền đai: (1) Bánh dẫn – (2) Dây đai – (3) Bánh bị dẫn.',
    'Tay quay – con trượt: (1) Tay quay – (2) Thanh truyền – (3) Con trượt – (4) Giá đỡ.'
  ]}},
  15: {{ tag: 'Phần 4 · Bài toán tỉ số truyền mẫu', items: [
    'Xe đạp Z₁ = 50, Z₂ = 20 → <b>i = Z₂ / Z₁ = 20 / 50 = 0,4</b>.',
    'Truyền đai n₁ = 60, n₂ = 40 → <b>i = n₁ / n₂ = 60 / 40 = 1,5</b>.',
    'Truyền đai D₁ = 80, D₂ = 160 → <b>i = D₂ / D₁ = 160 / 80 = 2</b>.'
  ]}},
  16: {{ tag: 'Phần 4 · Củng cố trắc nghiệm', items: [
    'Hoàn thành 6 câu trắc nghiệm trọng tâm và Phiếu học tập tương tác 16:9.'
  ]}},
  17: {{ tag: 'Phần 4 · Thực hành Xưởng 3D & Dặn dò', items: [
    'Vào <b>Xưởng Cơ Khí Truyền Chuyển Động 3D</b> chọn Lớp – Họ tên, làm 5 nhiệm vụ lấy điểm 10.',
    'Xem trước <b>Bài 8: Gia công cơ khí bằng tay</b>.'
  ]}}
}};

function renderNotebook() {{
  const data = NOTEBOOK_SGK[cur] || NOTEBOOK_SGK[1];
  const box = document.getElementById('nb-body');
  if (!box) return;
  box.innerHTML = `<span class="nb-tag">${{data.tag}}</span><ul>` + data.items.map(x => `<li>${{x}}</li>`).join('') + '</ul>';
}}

function toggleNotebook(force) {{
  const next = typeof force === 'boolean' ? force : !document.body.classList.contains('notebook-open');
  document.body.classList.toggle('notebook-open', next);
  document.getElementById('btn-notebook').classList.toggle('active-tool', next);
  if (next) renderNotebook();
}}
document.getElementById('btn-notebook').onclick = () => toggleNotebook();

function applyTeacherBarVisibility() {{
  document.body.classList.toggle('hide-teacher', !state.showTeacher);
  document.getElementById('btn-toggle-tb').classList.toggle('active-tool', state.showTeacher);
}}
document.getElementById('btn-toggle-tb').onclick = () => {{
  state.showTeacher = !state.showTeacher;
  localStorage.setItem('b7_v3_tb', state.showTeacher ? '1' : '0');
  applyTeacherBarVisibility();
}};

function updateNavUI() {{
  document.getElementById('pos-lbl').textContent = String(cur).padStart(2, '0') + ' / ' + String(TOTAL).padStart(2, '0');
  document.getElementById('btn-prev').disabled = (cur === 1);
  document.getElementById('btn-next').disabled = (cur === TOTAL);

  const actSlide = slides[cur - 1];
  const p = Number(actSlide?.dataset.part || 1);
  document.querySelectorAll('.part-tab').forEach(b => b.classList.toggle('active', Number(b.dataset.part) === p));

  dots.forEach((d, idx) => {{
    const n = idx + 1;
    d.classList.toggle('active', n === cur);
    d.classList.toggle('done', !!state.done[n]);
  }});

  document.querySelectorAll('.toc-item').forEach(it => {{
    const n = Number(it.dataset.goto);
    it.classList.toggle('cur', n === cur);
    const dn = document.getElementById('toc-done-' + n);
    if (dn) dn.innerHTML = state.done[n] ? SVG_CHECK : '';
  }});

  const vCount = Object.keys(state.visited).length;
  document.getElementById('toc-progress-txt').textContent = `Đã mở ${{vCount}} / ${{TOTAL}} slide`;
}}

function goSlide(n, silentAudio = false) {{
  const target = Math.max(1, Math.min(TOTAL, n));
  cur = target;
  slides.forEach((s, idx) => s.classList.toggle('active', idx + 1 === cur));
  state.visited[cur] = true;
  saveProgress();
  document.getElementById('btn-next').classList.remove('pulse');
  updateNavUI();
  sync3DFramesForSlide(cur);
  if (document.body.classList.contains('notebook-open')) renderNotebook();
  history.replaceState(null, '', '#s' + cur);
  syncPlayButtonsUI(false);
  if (!silentAudio && audioPrimed && !state.muted) {{
    playSlideAudio(cur, false);
  }}
}}

function jumpPart(part) {{
  primeAudio();
  const map = {{ 1: 1, 2: 3, 3: 10, 4: 14 }};
  goSlide(map[part] || 1);
}}

document.getElementById('btn-prev').onclick = () => {{ primeAudio(); goSlide(cur - 1); }};
document.getElementById('btn-next').onclick = () => {{ primeAudio(); goSlide(cur + 1); }};
dots.forEach(d => d.onclick = () => {{ primeAudio(); goSlide(Number(d.dataset.goto)); }});

// ================= 5. MODALS, LASER & KEYBOARD =================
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
    document.getElementById('lb-cap').textContent = img.alt || 'Hình minh hoạ SGK';
    document.getElementById('modal-lb').classList.add('open');
  }});
}});

function openXuong3D(url, titleTxt) {{
  const fr = document.getElementById('xuong3d-iframe');
  fr.src = url || './xuong-3d/index.html';
  document.getElementById('xuong3d-modal-title').textContent = titleTxt || 'Xưởng Cơ Khí Truyền Chuyển Động 3D';
  document.getElementById('xuong3d-ext-link').href = url || './xuong-3d/index.html';
  if (curAudio) fadeOut(curAudio);
  document.getElementById('modal-xuong3d').classList.add('open');
}}
function closeXuong3D() {{
  document.getElementById('modal-xuong3d').classList.remove('open');
  document.getElementById('xuong3d-iframe').src = 'about:blank';
}}
document.getElementById('modal-xuong3d').onclick = closeXuong3D;

function openPhieu() {{
  const fr = document.getElementById('phieu-iframe');
  if (fr.src.endsWith('about:blank')) fr.src = './phieu-tuong-tac/Phieu_tuong_tac_Bai7_CN8_16x9.html';
  if (curAudio) fadeOut(curAudio);
  document.getElementById('modal-phieu').classList.add('open');
}}
function closePhieu() {{ document.getElementById('modal-phieu').classList.remove('open'); }}
document.getElementById('modal-phieu').onclick = closePhieu;

let laserOn = false;
function toggleLaser() {{
  laserOn = !laserOn;
  document.body.classList.toggle('laser-on', laserOn);
  document.getElementById('btn-laser').classList.toggle('active-tool', laserOn);
}}
document.getElementById('btn-laser').onclick = toggleLaser;
document.addEventListener('mousemove', e => {{
  if (!laserOn) return;
  const dot = document.getElementById('laser-dot');
  dot.style.left = e.clientX + 'px';
  dot.style.top = e.clientY + 'px';
}});

document.getElementById('btn-fs').onclick = () => {{
  if (!document.fullscreenElement) document.documentElement.requestFullscreen?.().catch(() => {{}});
  else document.exitFullscreen?.();
}};
document.addEventListener('fullscreenchange', () => {{
  document.getElementById('btn-fs').innerHTML = document.fullscreenElement ? SVG_FS_IN : SVG_FS_OUT;
}});

document.addEventListener('keydown', e => {{
  if (['INPUT', 'SELECT', 'TEXTAREA'].includes(e.target.tagName)) return;
  if (e.key === 'Escape') {{
    closeToc(); closeLb(); closeXuong3D(); closePhieu();
    return;
  }}
  if (document.querySelector('.modal-bg.open')) return;
  if (e.key === 'ArrowRight' || e.key === 'PageDown' || e.key === ' ') {{
    e.preventDefault(); primeAudio(); if (cur < TOTAL) goSlide(cur + 1);
  }} else if (e.key === 'ArrowLeft' || e.key === 'PageUp') {{
    e.preventDefault(); primeAudio(); if (cur > 1) goSlide(cur - 1);
  }} else if (e.key === 'Home') {{
    e.preventDefault(); goSlide(1);
  }} else if (e.key === 'End') {{
    e.preventDefault(); goSlide(TOTAL);
  }} else if (e.key === 'g' || e.key === 'G') {{
    e.preventDefault(); toggleNotebook();
  }} else if (e.key === 'l' || e.key === 'L') {{
    e.preventDefault(); toggleLaser();
  }} else if (e.key === 'p' || e.key === 'P') {{
    e.preventDefault(); togglePlayPauseAudio();
  }} else if (e.key === 't' || e.key === 'T') {{
    e.preventDefault(); document.getElementById('btn-toggle-tb').click();
  }}
}});

let tx = 0, ty = 0;
document.addEventListener('touchstart', e => {{ tx = e.touches[0].clientX; ty = e.touches[0].clientY; }}, {{ passive: true }});
document.addEventListener('touchend', e => {{
  if (document.querySelector('.modal-bg.open')) return;
  const dx = e.changedTouches[0].clientX - tx, dy = e.changedTouches[0].clientY - ty;
  if (Math.abs(dx) > 55 && Math.abs(dx) > Math.abs(dy) * 1.6) {{
    primeAudio();
    goSlide(dx < 0 ? cur + 1 : cur - 1);
  }}
}}, {{ passive: true }});

// ================= 6. CONFETTI & INLINE INTERACTIONS =================
function burstConfetti() {{
  const cvs = document.getElementById('fx-confetti');
  const ctx = cvs.getContext('2d');
  cvs.width = window.innerWidth; cvs.height = window.innerHeight;
  const cols = ['#2563EB', '#0D9488', '#F59E0B', '#DB2777', '#7C3AED', '#06B6D4'];
  const parts = Array.from({{ length: 70 }}, () => ({{
    x: cvs.width * (0.25 + Math.random() * 0.5),
    y: cvs.height * 0.35,
    vx: (Math.random() - 0.5) * 12,
    vy: -Math.random() * 11 - 3,
    r: 5 + Math.random() * 5,
    c: cols[Math.floor(Math.random() * cols.length)],
    a: 1
  }}));
  let frame = 0;
  function tick() {{
    ctx.clearRect(0, 0, cvs.width, cvs.height);
    parts.forEach(p => {{
      p.x += p.vx; p.y += p.vy; p.vy += 0.36; p.a -= 0.014;
      if (p.a > 0) {{
        ctx.globalAlpha = p.a; ctx.fillStyle = p.c;
        ctx.fillRect(p.x, p.y, p.r, p.r * 0.65);
      }}
    }});
    if (++frame < 76) requestAnimationFrame(tick);
    else ctx.clearRect(0, 0, cvs.width, cvs.height);
  }}
  requestAnimationFrame(tick);
}}

const INLINE_FB = {{
  s2q1: {{
    ok: 'Chính xác! Bộ truyền động xích gồm đĩa xích, dây xích và líp truyền chuyển động quay tới bánh sau.',
    bad: 'Chưa đúng! Hãy nhìn kĩ bộ phận có răng và mắt xích nối bàn đạp với trục bánh sau xe đạp nhé.'
  }},
  s5q: {{
    ok: 'Chính xác! Vì D₁ < D₂ và tốc độ tỉ lệ nghịch với đường kính nên bánh dẫn D₁ nhỏ hơn sẽ quay nhanh hơn.',
    bad: 'Nhớ quy luật tỉ lệ nghịch: bánh nào có đường kính nhỏ hơn sẽ quay nhanh hơn!'
  }},
  s11q: {{
    ok: 'Chính xác! Con trượt chuyển động tịnh tiến qua lại dọc theo rãnh của giá đỡ.',
    bad: 'Chưa đúng! Lắc qua lại là đầu ra của thanh lắc; còn con trượt chạy thẳng tịnh tiến qua lại.'
  }}
}};

document.querySelectorAll('.opt-group[data-q]').forEach(grp => {{
  const qid = grp.dataset.q;
  const ans = grp.dataset.ans;
  grp.querySelectorAll('.opt-choice').forEach(btn => {{
    btn.addEventListener('click', () => {{
      grp.querySelectorAll('.opt-choice').forEach(b => b.classList.remove('ok', 'bad', 'shake'));
      const ok = btn.dataset.v === ans;
      btn.classList.add(ok ? 'ok' : 'bad');
      if (!ok) btn.classList.add('shake');
      const fb = document.getElementById('fb-' + qid);
      if (fb && INLINE_FB[qid]) {{
        fb.className = 'fb-banner show ' + (ok ? 'ok' : 'bad');
        fb.textContent = ok ? INLINE_FB[qid].ok : INLINE_FB[qid].bad;
      }}
      playFeedbackAudio(ok);
      if (ok) {{
        burstConfetti();
        markDone(cur);
      }}
    }});
  }});
}});

// Slide 14: Nhận diện 6 vị trí bộ phận
function checkPartIdentify() {{
  const pairs = [
    ['id-b1', 'Bánh dẫn'], ['id-b2', 'Dây đai'], ['id-b3', 'Bánh bị dẫn'],
    ['id-c1', 'Tay quay'], ['id-c2', 'Thanh truyền'], ['id-c3', 'Con trượt']
  ];
  let right = 0;
  pairs.forEach(([id, want]) => {{
    const el = document.getElementById(id);
    const ok = el.value === want;
    el.classList.toggle('ok', ok);
    el.classList.toggle('bad', !ok);
    if (ok) right++;
  }});
  const allOk = right === 6;
  const fb = document.getElementById('fb-identify');
  fb.className = 'fb-banner show ' + (allOk ? 'ok' : 'bad');
  fb.textContent = allOk
    ? 'Xuất sắc! Em đã nhận diện chính xác cả 6/6 bộ phận của hai cơ cấu.'
    : `Đã đúng ${{right}}/6 vị trí. Em hãy kiểm tra lại các ô màu đỏ nhé!`;
  playFeedbackAudio(allOk);
  if (allOk) {{ burstConfetti(); markDone(14); }}
}}

// Slide 15: 3 bài toán tỉ số truyền thực tế
function parseVNFloat(val) {{
  if (!val) return NaN;
  return parseFloat(String(val).trim().replace(',', '.'));
}}

function checkRatioMath() {{
  const targets = [
    ['math-1', 0.4],
    ['math-2', 1.5],
    ['math-3', 2.0]
  ];
  let right = 0;
  targets.forEach(([id, want]) => {{
    const el = document.getElementById(id);
    const v = parseVNFloat(el.value);
    const ok = isFinite(v) && Math.abs(v - want) < 0.02;
    el.classList.toggle('ok', ok);
    el.classList.toggle('bad', !ok);
    if (ok) right++;
  }});
  const allOk = right === 3;
  const fb = document.getElementById('fb-math');
  fb.className = 'fb-banner show ' + (allOk ? 'ok' : 'bad');
  fb.textContent = allOk
    ? 'Tuyệt vời! Bài 1: i = 20/50 = 0,4 · Bài 2: i = 60/40 = 1,5 · Bài 3: i = 160/80 = 2.'
    : `Đúng ${{right}}/3 bài toán. Nhớ: i = n₁/n₂ = D₂/D₁ = Z₂/Z₁!`;
  playFeedbackAudio(allOk);
  if (allOk) {{ burstConfetti(); markDone(15); }}
}}

function fillRatioSample() {{
  document.getElementById('math-1').value = '0,4';
  document.getElementById('math-2').value = '1,5';
  document.getElementById('math-3').value = '2';
  checkRatioMath();
}}

// Slide 16: Trắc nghiệm tự chấm chữ lớn (6 câu trọng tâm từ Phiếu học tập & Kịch bản)
const QUIZ_BANK = [
  {{
    q: 'Câu 1. Cấu tạo của cơ cấu tay quay – thanh lắc KHÔNG có bộ phận nào sau đây?',
    opts: ['Con trượt', 'Thanh truyền', 'Tay quay', 'Giá đỡ'],
    ans: 0,
    exp: 'Đúng! Cơ cấu tay quay – thanh lắc gồm tay quay AB, thanh truyền BC, thanh lắc CD và giá đỡ AD (không có con trượt).'
  }},
  {{
    q: 'Câu 2. Dây đai trong bộ truyền động đai thường được làm bằng chất liệu gì?',
    opts: ['Da thuộc', 'Vải dệt nhiều lớp', 'Vải đúc với cao su', 'Cả 3 chất liệu trên đều đúng'],
    ans: 3,
    exp: 'Chính xác! Theo SGK, dây đai thường làm từ da thuộc, vải dệt nhiều lớp hoặc vải đúc với cao su.'
  }},
  {{
    q: 'Câu 3. Để truyền chuyển động quay giữa các trục song song hoặc vuông góc đặt gần nhau, ta dùng cơ cấu nào?',
    opts: ['Bộ truyền động xích', 'Bộ truyền động đai', 'Bộ truyền động bánh răng', 'Cơ cấu tay quay – thanh lắc'],
    ans: 2,
    exp: 'Chính xác! Bộ truyền động bánh răng dùng cho các trục đặt gần nhau (song song hoặc vuông góc).'
  }},
  {{
    q: 'Câu 4. Đĩa xích của xe đạp có Z₁ = 50 răng, đĩa líp có Z₂ = 20 răng. Tỉ số truyền i bằng bao nhiêu?',
    opts: ['i = 2,5', 'i = 0,4', 'i = 2', 'i = 1,5'],
    ans: 1,
    exp: 'Chuẩn xác! Áp dụng i = Z₂ / Z₁ = 20 / 50 = 0,4 (đĩa líp quay nhanh gấp 2,5 lần đĩa xích).'
  }},
  {{
    q: 'Câu 5. Khi tỉ số truyền i < 1, bánh bị dẫn quay như thế nào so với bánh dẫn?',
    opts: ['Quay nhanh hơn bánh dẫn', 'Quay chậm hơn bánh dẫn', 'Quay cùng tốc độ với bánh dẫn', 'Đứng yên không quay'],
    ans: 0,
    exp: 'Chính xác! Vì i = n₁ / n₂ < 1 nên n₂ > n₁, nghĩa là bánh bị dẫn quay nhanh hơn bánh dẫn.'
  }},
  {{
    q: 'Câu 6. Trong máy khâu, cơ cấu nào biến chuyển động quay thành chuyển động lên xuống của kim máy khâu?',
    opts: ['Bộ truyền động xích', 'Bộ truyền động bánh răng', 'Cơ cấu tay quay – con trượt', 'Bộ truyền động đai'],
    ans: 2,
    exp: 'Xuất sắc! Kim máy khâu chuyển động tịnh tiến lên xuống nhờ cơ cấu tay quay – con trượt.'
  }}
];

let qIdx = 0;
const qPicked = new Array(QUIZ_BANK.length).fill(null);

function renderQuizCard() {{
  const item = QUIZ_BANK[qIdx];
  const keys = ['A', 'B', 'C', 'D'];
  document.getElementById('qz-progress').textContent = `Câu ${{qIdx + 1}} / ${{QUIZ_BANK.length}}`;
  const score = qPicked.reduce((acc, v, i) => acc + (v === QUIZ_BANK[i].ans ? 1 : 0), 0);
  document.getElementById('qz-score').textContent = `Điểm đúng: ${{score}} / ${{QUIZ_BANK.length}}`;
  document.getElementById('qz-question').textContent = item.q;

  const box = document.getElementById('qz-options');
  box.innerHTML = '';
  item.opts.forEach((txt, idx) => {{
    const btn = document.createElement('button');
    btn.type = 'button';
    btn.className = 'opt-choice';
    if (qPicked[qIdx] !== null) {{
      if (idx === item.ans) btn.classList.add('ok');
      else if (idx === qPicked[qIdx]) btn.classList.add('bad');
    }}
    btn.innerHTML = `<span class="opt-key">${{keys[idx]}}</span><span>${{txt}}</span>`;
    btn.onclick = () => selectQuizOpt(idx);
    box.appendChild(btn);
  }});

  const fb = document.getElementById('qz-feedback');
  if (qPicked[qIdx] === null) {{
    fb.className = 'fb-banner';
    fb.textContent = '';
  }} else {{
    const ok = qPicked[qIdx] === item.ans;
    fb.className = 'fb-banner show ' + (ok ? 'ok' : 'bad');
    fb.textContent = ok ? item.exp : 'Chưa chính xác! ' + item.exp;
  }}

  document.getElementById('qz-prev').disabled = (qIdx === 0);
  document.getElementById('qz-next').disabled = (qIdx === QUIZ_BANK.length - 1);
}}

function selectQuizOpt(idx) {{
  qPicked[qIdx] = idx;
  const ok = idx === QUIZ_BANK[qIdx].ans;
  renderQuizCard();
  playFeedbackAudio(ok);
  if (ok) burstConfetti();
  const totalAnswered = qPicked.filter(x => x !== null).length;
  if (totalAnswered === QUIZ_BANK.length) markDone(16);
}}

function stepQuiz(delta) {{
  qIdx = Math.max(0, Math.min(QUIZ_BANK.length - 1, qIdx + delta));
  renderQuizCard();
}}

// ================= 7. BOOTSTRAP =================
updateMuteIcon();
applyTeacherBarVisibility();
renderQuizCard();

const initHash = location.hash.match(/^#s(\\d+)$/);
const startSlide = initHash ? Math.max(1, Math.min(TOTAL, Number(initHash[1]))) : 1;
goSlide(startSlide, true);
renderNotebook();
</script>
</body>
</html>
"""

with open(OUT_HTML, "w", encoding="utf-8") as f:
    f.write(html)

print(f"[OK] Built {OUT_HTML} ({len(html):,} chars, {TOTAL_SLIDES} slides)")
