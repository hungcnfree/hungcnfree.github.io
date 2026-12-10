# -*- coding: utf-8 -*-
"""
Nâng cấp Bài giảng E-learning Bài 7 CN8 (b7cn8) lên v2.1 — Áp dụng đầy đủ phản biện Gemini bản web:
1. Remote-First Navigation: Hợp nhất ArrowRight / PageDown / Space vào stepForward(); lùi slide (ArrowLeft/PageUp) tự hiện đủ nội dung slide trước.
2. TV Full-bleed 16:9 + Auto-hide HUD: Tối đa vùng hiển thị trên TV 65-75 inch; Topbar & Dock tự mờ (opacity 0.15) sau 3.5s không di chuột (tắt/bật được).
3. Split-Screen "Ghi vở" (65% / 35%): Bật Ghi vở (phím G) chia đôi màn hình không che sơ đồ, nền vở dòng kẻ chữ lớn dễ chép từ cuối lớp.
4. Cân bằng 3 tiết (14 slide: Tiết 14 S1-8, Tiết 15 S9-11, Tiết 16 S12-14): Bổ sung Slide 11 mới (Bảng so sánh 4 cơ cấu chuẩn SGK KNTT + 2 Câu hỏi Chốt chặn ngộ nhận).
   *Lưu ý kiểm định SGK: Giữ chuẩn tuyệt đối công thức SGK KNTT i = n1/n2 = D2/D1 = Z2/Z1 (không mắc lỗi ngược tử/mẫu).*
5. Điều khiển Audio TTS nâng cao: Phím P (Play/Pause) + thanh tiến trình audio mini ngay trên Dock.
6. Giữ trọn nút tải trực tiếp PowerPoint v9 (52 slide, 34 TTS), link về thư viện gốc hungcnfree.github.io, 4 mô phỏng SVG và Phiếu tương tác 16:9.
"""
import os
import shutil

ROOT = r"E:\Bài giảng elearning\b7cn8"
SRC_BUILD = os.path.join(ROOT, "build_b7cn8.py")
BK_BUILD = os.path.join(ROOT, "build_b7cn8_v1_backup.py")

assert os.path.exists(BK_BUILD), "Thiếu bản backup build_b7cn8_v1_backup.py!"
with open(BK_BUILD, "r", encoding="utf-8") as f:
    code = f.read()

# 1. Cập nhật SLIDE_META lên 14 slide (cân bằng Tiết 14: 8, Tiết 15: 3, Tiết 16: 3)
old_meta = '''SLIDE_META = [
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
]'''

new_meta = '''SLIDE_META = [
    {"n": 1, "tiet": 14, "sec": "TIẾT 14 · MỞ ĐẦU", "color": "sky", "title": "Bài 7: Truyền và biến đổi chuyển động"},
    {"n": 2, "tiet": 14, "sec": "TIẾT 14 · KHỞI ĐỘNG", "color": "amber", "title": "Từ bàn đạp đến bánh xe"},
    {"n": 3, "tiet": 14, "sec": "TIẾT 14 · KHÁI NIỆM", "color": "sky", "title": "Bản đồ bài học & Truyền chuyển động"},
    {"n": 4, "tiet": 14, "sec": "TIẾT 14 · PHẦN I.1", "color": "mint", "title": "Truyền động ma sát (Bộ truyền động đai)"},
    {"n": 5, "tiet": 14, "sec": "TIẾT 14 · PHẦN I.1", "color": "mint", "title": "Tỉ số truyền đai & Phòng thí nghiệm ảo"},
    {"n": 6, "tiet": 14, "sec": "TIẾT 14 · PHẦN I.1", "color": "mint", "title": "Ứng dụng bộ truyền động đai"},
    {"n": 7, "tiet": 14, "sec": "TIẾT 14 · PHẦN I.2", "color": "mint", "title": "Truyền động ăn khớp (Bánh răng & Xích)"},
    {"n": 8, "tiet": 14, "sec": "TIẾT 14 · PHẦN I.2", "color": "mint", "title": "Tỉ số truyền ăn khớp & Mô phỏng xe đạp"},
    {"n": 9, "tiet": 15, "sec": "TIẾT 15 · PHẦN II.1", "color": "lavender", "title": "Cơ cấu tay quay – con trượt"},
    {"n": 10, "tiet": 15, "sec": "TIẾT 15 · PHẦN II.2", "color": "lavender", "title": "Cơ cấu tay quay – thanh lắc"},
    {"n": 11, "tiet": 15, "sec": "TIẾT 15 · CHỐT CHẶN", "color": "lavender", "title": "So sánh 4 cơ cấu & Chẩn đoán ngộ nhận"},
    {"n": 12, "tiet": 16, "sec": "TIẾT 16 · THỰC HÀNH", "color": "amber", "title": "Thực hành: Tháo lắp & Tính tỉ số truyền"},
    {"n": 13, "tiet": 16, "sec": "TIẾT 16 · LUYỆN TẬP", "color": "pink", "title": "Phân loại & Phiếu học tập tương tác 16:9"},
    {"n": 14, "tiet": 16, "sec": "TIẾT 16 · VẬN DỤNG", "color": "sky", "title": "Mở rộng (Video), Vận dụng & Tự đánh giá"},
]'''
assert old_meta in code, "Không tìm thấy SLIDE_META cũ!"
code = code.replace(old_meta, new_meta, 1)

# 2. CSS v2.1: TV Full-bleed 16:9 + Auto-hide HUD + Split-Screen Ghi vở + Audio Progress + Chốt chặn
v21_css = """
/* ============ V2.1: POWERPOINT TV 16:9 + AUTO-HIDE HUD + SPLIT-SCREEN NOTEBOOK ============ */
:root {{
  --ppt-canvas: #0F172A;
  --ppt-navy: #0F294A;
  --ppt-t14: #1D4ED8;
  --ppt-t15: #6D28D9;
  --ppt-t16: #0F766E;
}}

html, body {{
  background: #E2E8F0 !important;
}}

.topbar {{
  height: 50px;
  padding: 0 16px;
  background: rgba(15, 23, 42, 0.94);
  border-bottom: 1px solid rgba(148, 163, 184, 0.22);
  color: #F8FAFC;
  gap: 10px;
  transition: opacity .35s ease, transform .35s ease;
}}
body.hud-idle .topbar {{
  opacity: 0.14;
}}
body.hud-idle .topbar:hover {{
  opacity: 1;
}}
body.hud-idle .dock {{
  opacity: 0.16;
}}
body.hud-idle .dock:hover {{
  opacity: 1;
}}

@media (max-width: 1440px) {{
  .topbar .brand-txt .badge, #hdr-stage {{ display: none !important; }}
}}

.topbar .brand-txt {{ color: #F8FAFC; }}
.topbar .brand-ico {{ background: #1D4ED8; color: #FFFFFF; }}
.brand-home-link {{
  display: inline-flex; align-items: center; gap: 8px;
  text-decoration: none; color: inherit;
}}
.brand-home-link:hover {{ opacity: 0.9; }}

.topbar .pill-btn {{
  background: rgba(255, 255, 255, 0.09);
  border-color: rgba(148, 163, 184, 0.28);
  color: #F8FAFC;
}}
.topbar .pill-btn:hover {{ background: rgba(255, 255, 255, 0.18); }}
.topbar .pill-btn.active-tool {{
  background: #2563EB;
  border-color: #60A5FA;
  color: #FFFFFF;
  box-shadow: 0 0 0 2px rgba(96, 165, 250, 0.35);
}}
.topbar .pill-btn.primary {{
  background: linear-gradient(135deg, #EC4899, #DB2777);
  border-color: #F472B6;
  color: #FFFFFF;
}}
.topbar .pill-btn.pptx-dl {{
  background: linear-gradient(135deg, #F59E0B, #D97706);
  border-color: #FBBF24;
  color: #FFFFFF;
  text-decoration: none;
}}
.topbar .pill-btn.pptx-dl:hover {{ filter: brightness(1.06); }}

.btn-pptx {{
  background: linear-gradient(135deg, #EA580C, #D97706);
  color: #FFFFFF;
  border: 1px solid #F59E0B;
  text-decoration: none;
  box-shadow: 0 6px 16px rgba(217, 119, 6, 0.25);
}}
.btn-pptx:hover {{ filter: brightness(1.06); transform: translateY(-1px); }}

.tiet-tabs {{
  display: inline-flex;
  align-items: center;
  gap: 4px;
  padding: 3px;
  border-radius: 999px;
  background: rgba(255, 255, 255, 0.08);
  border: 1px solid rgba(148, 163, 184, 0.24);
}}
.tiet-tab {{
  height: 28px;
  padding: 0 11px;
  border-radius: 999px;
  border: 0;
  background: transparent;
  color: #CBD5E1;
  font-size: 12px;
  font-weight: 800;
  cursor: pointer;
  transition: .16s ease;
  white-space: nowrap;
}}
.tiet-tab:hover {{ color: #FFFFFF; background: rgba(255, 255, 255, 0.12); }}
.tiet-tab.active[data-tiet="14"] {{ background: var(--ppt-t14); color: #FFFFFF; }}
.tiet-tab.active[data-tiet="15"] {{ background: var(--ppt-t15); color: #FFFFFF; }}
.tiet-tab.active[data-tiet="16"] {{ background: var(--ppt-t16); color: #FFFFFF; }}

/* Workspace Split-Screen: 100% khi bình thường, 65% / 35% khi bật Ghi vở */
.workspace-shell {{
  flex: 1;
  min-height: 0;
  display: grid;
  grid-template-columns: 1fr 0px;
  transition: grid-template-columns .28s cubic-bezier(.22, 1, .36, 1);
  overflow: hidden;
  background: #F1F5F9;
}}
body.notebook-open .workspace-shell {{
  grid-template-columns: 1fr minmax(320px, 34%);
}}

/* Sân khấu tràn viền TV 16:9 sáng rõ chống lóa ban ngày */
.stage {{
  position: relative;
  min-width: 0;
  min-height: 0;
  overflow: hidden;
}}

.slide {{
  padding: 8px 12px 58px;
}}

.slide-inner {{
  width: 100%;
  max-width: 1480px;
  height: 100%;
  max-height: calc(100dvh - 118px);
  background: #FFFFFF;
  border-radius: 14px;
  border: 1px solid #CBD5E1;
  box-shadow: 0 10px 28px rgba(15, 23, 42, 0.08);
  padding: 15px 22px 15px;
  position: relative;
  overflow: hidden;
}}

.slide-inner::before {{
  content: "";
  position: absolute;
  top: 0; left: 0; right: 0;
  height: 5px;
  background: linear-gradient(90deg, var(--ppt-t14), #38BDF8);
}}
.slide[data-tiet="15"] .slide-inner::before {{
  background: linear-gradient(90deg, var(--ppt-t15), #A78BFA);
}}
.slide[data-tiet="16"] .slide-inner::before {{
  background: linear-gradient(90deg, var(--ppt-t16), #F59E0B);
}}

.slide-head {{
  padding-bottom: 8px;
  border-bottom: 1.5px solid #E2E8F0;
}}
.slide-head h2 {{
  color: var(--ppt-navy);
  font-size: clamp(21px, 2.35vw, 31px);
}}

/* Bảng Ghi Vở Split-Screen (nền giấy vở dòng kẻ, cỡ chữ lớn cho TV) */
.notebook-pane {{
  min-width: 0;
  height: 100%;
  background:
    repeating-linear-gradient(
      to bottom,
      #FFFDF2 0px,
      #FFFDF2 33px,
      #FDE68A 34px
    );
  border-left: 3px solid #F59E0B;
  display: flex;
  flex-direction: column;
  overflow: hidden;
  opacity: 0;
  pointer-events: none;
  transition: opacity .22s ease;
}}
body.notebook-open .notebook-pane {{
  opacity: 1;
  pointer-events: auto;
}}
.nb-head {{
  padding: 12px 16px;
  background: linear-gradient(90deg, #FEF3C7, #FDE68A);
  border-bottom: 2px solid #F59E0B;
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 8px;
  font-weight: 800;
  color: #78350F;
  font-size: 15px;
  flex-shrink: 0;
}}
.nb-body {{
  padding: 14px 18px 72px;
  overflow-y: auto;
  font-size: clamp(15.5px, 1.35vw, 19px);
  line-height: 1.75;
  color: #0F172A;
}}
.nb-body ul {{ margin: 6px 0 0; padding-left: 20px; }}
.nb-body li {{ margin-bottom: 8px; }}
.nb-tag {{
  display: inline-block;
  font-size: 12px;
  font-weight: 800;
  padding: 3px 10px;
  border-radius: 999px;
  background: #0F294A;
  color: #FFFFFF;
  margin-bottom: 8px;
}}

/* Dock trình chiếu kiểu PowerPoint Presenter Bar + Audio Mini Progress */
.dock {{
  bottom: 8px;
  background: rgba(15, 23, 42, 0.92);
  border-color: rgba(148, 163, 184, 0.28);
  box-shadow: 0 12px 30px rgba(2, 6, 23, 0.35);
  transition: opacity .35s ease;
}}
.dock-btn {{
  width: 36px; height: 36px;
  background: rgba(255, 255, 255, 0.1);
  color: #F8FAFC;
}}
.dock-btn:hover:not(:disabled) {{ background: #2563EB; color: #FFFFFF; }}
.pos-lbl {{ color: #E2E8F0; }}
.dock-sep {{ background: rgba(148, 163, 184, 0.28); }}
.dot {{ background: rgba(148, 163, 184, 0.45); }}
.dot.done {{ background: #2DD4BF; }}
.dot.active {{ background: #60A5FA; }}

.step-chip {{
  display: inline-flex; align-items: center; gap: 5px;
  height: 26px; padding: 0 9px; border-radius: 999px;
  background: rgba(59, 130, 246, 0.2);
  border: 1px solid rgba(96, 165, 250, 0.45);
  color: #BFDBFE;
  font-family: var(--font-mono);
  font-size: 11.5px; font-weight: 800;
  white-space: nowrap;
}}
.aud-prog-wrap {{
  width: 66px; height: 6px; border-radius: 999px;
  background: rgba(148, 163, 184, 0.3);
  overflow: hidden;
}}
.aud-prog-fill {{
  height: 100%; width: 0%;
  background: linear-gradient(90deg, #38BDF8, #34D399);
  transition: width .12s linear;
}}

/* F5 Click-to-Reveal */
.ppt-f5-on .slide.active .ppt-step {{
  opacity: 0;
  transform: translateY(14px) scale(0.985);
  pointer-events: none;
  transition: opacity .32s ease, transform .32s cubic-bezier(.22, 1, .36, 1);
}}
.ppt-f5-on .slide.active .ppt-step.revealed {{
  opacity: 1;
  transform: none;
  pointer-events: auto;
}}

/* Bảng so sánh 4 cơ cấu (Slide 11 mới) */
.cmp-tbl {{
  width: 100%;
  border-collapse: collapse;
  font-size: clamp(12.5px, 1.12vw, 14.5px);
}}
.cmp-tbl th {{
  background: #0F294A;
  color: #FFFFFF;
  padding: 7px 9px;
  text-align: left;
  font-weight: 800;
  border: 1px solid #1E3A8A;
}}
.cmp-tbl td {{
  padding: 6px 9px;
  border: 1px solid #CBD5E1;
  vertical-align: middle;
  color: #0F172A;
}}
.cmp-tbl tr:nth-child(even) td {{ background: #F8FAFC; }}

/* Bút trỏ Laser (Phím L) */
body.laser-on, body.laser-on * {{ cursor: none !important; }}
#laser-dot {{
  position: fixed;
  width: 18px; height: 18px;
  border-radius: 999px;
  background: radial-gradient(circle, #FFFFFF 0%, #EF4444 45%, rgba(239,68,68,0) 75%);
  box-shadow: 0 0 18px 6px rgba(239, 68, 68, 0.7);
  pointer-events: none;
  transform: translate(-50%, -50%);
  z-index: 9999;
  display: none;
}}
body.laser-on #laser-dot {{ display: block; }}

@media (max-width: 860px) {{
  .tiet-tabs, .step-chip, #btn-laser, .aud-prog-wrap {{ display: none !important; }}
  .workspace-shell, body.notebook-open .workspace-shell {{ display: block; }}
  body.notebook-open .notebook-pane {{
    position: fixed; inset: 50px 0 0 0; z-index: 85;
  }}
  .slide-inner {{ border-radius: 12px; padding: 12px; max-height: none; height: auto; }}
  .slide {{ padding: 8px 8px 84px; }}
}}
@media (prefers-reduced-motion: reduce) {{
  .ppt-f5-on .slide.active .ppt-step {{ transition: none !important; transform: none !important; }}
}}
</style>
"""
assert "</style>" in code, "Không tìm thấy </style>"
code = code.replace("</style>", v21_css, 1)

# 3. Cập nhật Brand (link về thư viện gốc) + Topbar + bọc workspace-shell với notebook-pane Split-Screen
old_brand = '''    <div class="brand">
      <div class="brand-ico">{icon("duotone:gear-six", 20)}</div>
      <div class="brand-txt">
        <span>Bài 7: Truyền và biến đổi chuyển động</span>
        <span class="badge tone-sky hide-sm">Công nghệ 8 · KNTT</span>
      </div>
    </div>'''

new_brand = '''    <div class="brand">
      <a href="https://hungcnfree.github.io/" class="brand-home-link" title="Quay về Thư viện Học liệu số Công nghệ Vui">
        <div class="brand-ico">{icon("duotone:gear-six", 20)}</div>
        <div class="brand-txt">
          <span>Bài 7: Truyền và biến đổi chuyển động</span>
          <span class="badge tone-sky hide-sm">Công nghệ 8 · KNTT</span>
        </div>
      </a>
    </div>'''
assert old_brand in code, "Không tìm thấy brand cũ!"
code = code.replace(old_brand, new_brand, 1)

old_topbar = '''    <div class="stage-pill tone-sky" id="hdr-stage">MỞ ĐẦU</div>

    <div class="top-actions">
      <button type="button" class="pill-btn" id="btn-replay" title="Nghe lại lời giảng slide hiện tại">
        {icon("regular:arrow-counter-clockwise", 16)}
        <span class="hide-sm">Nghe lại</span>
      </button>
      <button type="button" class="pill-btn primary" id="btn-top-phieu" title="Mở Phiếu học tập tương tác 16:9">
        {icon("duotone:clipboard-text", 17)}
        <span class="hide-sm">Phiếu bài tập</span>
      </button>
    </div>'''

new_topbar = '''    <div style="display:flex;align-items:center;gap:8px;min-width:0">
      <div class="tiet-tabs" role="tablist" aria-label="Chuyển nhanh theo tiết dạy">
        <button type="button" class="tiet-tab active" data-tiet="14" onclick="jumpTiet(14)" title="Tiết 14: Khởi động & Truyền chuyển động (Slide 1–8)">Tiết 14</button>
        <button type="button" class="tiet-tab" data-tiet="15" onclick="jumpTiet(15)" title="Tiết 15: Biến đổi chuyển động & Chốt chặn (Slide 9–11)">Tiết 15</button>
        <button type="button" class="tiet-tab" data-tiet="16" onclick="jumpTiet(16)" title="Tiết 16: Thực hành, Phiếu & Vận dụng (Slide 12–14)">Tiết 16</button>
      </div>
      <div class="stage-pill tone-sky hide-sm" id="hdr-stage">TIẾT 14 · MỞ ĐẦU</div>
    </div>

    <div class="top-actions">
      <button type="button" class="pill-btn active-tool" id="btn-f5-mode" title="Bật/tắt trình chiếu từng bước kiểu PowerPoint F5 (Phím F)">
        <span class="hide-sm">F5 Từng bước</span>
      </button>
      <button type="button" class="pill-btn" id="btn-notebook" title="Chia đôi màn hình Ghi vở chuẩn SGK (Phím G)">
        {icon("regular:book-open", 16)}
        <span class="hide-sm">Ghi vở</span>
      </button>
      <button type="button" class="pill-btn" id="btn-laser" title="Bật/tắt bút trỏ Laser trình chiếu TV (Phím L)">
        <span>●</span>
        <span class="hide-sm">Laser</span>
      </button>
      <button type="button" class="pill-btn" id="btn-replay" title="Nghe lại / Tạm dừng thoại slide (Phím P)">
        {icon("regular:arrow-counter-clockwise", 16)}
        <span class="hide-sm">Thoại</span>
      </button>
      <a class="pill-btn pptx-dl" href="downloads/b7_truyen_va_bien_doi_chuyen_dong_audio_v9.pptx" download="Bai7_Truyen_va_bien_doi_chuyen_dong_CN8_v9_TTS.pptx" title="Tải trực tiếp file PowerPoint v9 (52 slide · 34 audio TTS nhúng)">
        <span>📥</span>
        <span class="hide-sm">PPTX v9</span>
      </a>
      <button type="button" class="pill-btn primary" id="btn-top-phieu" title="Mở Phiếu học tập tương tác 16:9">
        {icon("duotone:clipboard-text", 17)}
        <span class="hide-sm">Phiếu bài tập</span>
      </button>
    </div>'''
assert old_topbar in code, "Không tìm thấy topbar cũ!"
code = code.replace(old_topbar, new_topbar, 1)

# Bọc <main class="stage"> bên trong <div class="workspace-shell"> kèm Split-Screen Notebook pane
code = code.replace(
    '  <!-- SLIDES STAGE -->\n  <main class="stage" id="stage">',
    '  <!-- WORKSPACE SPLIT-SCREEN (SLIDE + GHI VỞ) -->\n  <div class="workspace-shell">\n  <main class="stage" id="stage">',
    1,
)
code = code.replace(
    '  </main>\n</div>',
    '''  </main>
  <aside class="notebook-pane" id="notebook-pane" aria-label="Nội dung ghi vở chuẩn SGK">
    <div class="nb-head">
      <span>✎ GHI VỞ CHUẨN SGK (CHIA ĐÔI)</span>
      <button type="button" onclick="toggleNotebook(false)" style="border:0;background:transparent;font-size:18px;font-weight:800;cursor:pointer;color:#78350F" aria-label="Đóng khung ghi vở">✕</button>
    </div>
    <div class="nb-body" id="nb-body"></div>
  </aside>
  </div>
</div>
<div id="laser-dot" aria-hidden="true"></div>''',
    1,
)

# 4. Cập nhật Slide 1 (YCCĐ SGK + phân bổ 14 slide + nút tải PPTX v9)
old_s1_badges = '''                <span class="badge tone-sky">CÔNG NGHỆ 8 · KẾT NỐI TRI THỨC</span>
                <span class="badge tone-mint">Tuần 14 – 16 · Tiết 14 – 16</span>'''
new_s1_badges = '''                <span class="badge tone-sky">CÔNG NGHỆ 8 · KẾT NỐI TRI THỨC</span>
                <span class="badge tone-mint">Tuần 14 – 16 · Tiết 14 – 16</span>
                <span class="badge tone-amber">HTML5 v2.1 · PPTX v9 · 09/12/2026</span>'''
assert old_s1_badges in code
code = code.replace(old_s1_badges, new_s1_badges, 1)

old_s1_cta = '''                <button type="button" class="btn btn-soft" onclick="openToc()">
                  {icon("regular:book-open", 18)}
                  <span>Xem 13 chặng học</span>
                </button>'''
new_s1_cta = '''                <button type="button" class="btn btn-soft" onclick="openToc()">
                  {icon("regular:book-open", 18)}
                  <span>Xem 14 chặng học</span>
                </button>
                <a class="btn btn-pptx" href="downloads/b7_truyen_va_bien_doi_chuyen_dong_audio_v9.pptx" download="Bai7_Truyen_va_bien_doi_chuyen_dong_CN8_v9_TTS.pptx" title="Tải trực tiếp file PowerPoint bản v9 (52 slide, 34 audio TTS nhúng, chuẩn YCCĐ SGK)">
                  <span>📥 Tải PowerPoint v9 (Có TTS)</span>
                </a>'''
assert old_s1_cta in code
code = code.replace(old_s1_cta, new_s1_cta, 1)

old_s1_goals = '''        <div class="grid-3">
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
        </div>'''

new_s1_goals = '''        <div class="grid-3">
          <div class="card tone-sky" style="padding:13px 16px">
            <div class="card-title-row">
              <div class="icon-box tone-sky">{icon("duotone:target", 24)}</div>
              <h3>YCCĐ 1 · Kiến thức cốt lõi</h3>
            </div>
            <p style="margin:0;font-size:14px;color:var(--ink)">Trình bày được nội dung cơ bản của truyền và biến đổi chuyển động; cấu tạo, nguyên lí làm việc của một số cơ cấu truyền và biến đổi chuyển động.</p>
          </div>
          <div class="card tone-mint" style="padding:13px 16px">
            <div class="card-title-row">
              <div class="icon-box tone-mint">{icon("duotone:wrench", 24)}</div>
              <h3>YCCĐ 2 · Thực hành &amp; Tính toán</h3>
            </div>
            <p style="margin:0;font-size:14px;color:var(--ink)">Tháo lắp và tính toán được tỉ số truyền (<i>i</i> = <i>n</i><sub>1</sub>/<i>n</i><sub>2</sub> = <i>D</i><sub>2</sub>/<i>D</i><sub>1</sub> = <i>Z</i><sub>2</sub>/<i>Z</i><sub>1</sub>) của một số bộ truyền và biến đổi chuyển động.</p>
          </div>
          <div class="card tone-amber" style="padding:13px 16px">
            <div class="card-title-row">
              <div class="icon-box tone-amber">{icon("duotone:graduation-cap", 24)}</div>
              <h3>Phân bổ 3 tiết dạy (14 slide)</h3>
            </div>
            <p style="margin:0;font-size:13.5px;color:var(--ink)"><b>Tiết 14:</b> Khởi động &amp; Phần I (S1–8)<br><b>Tiết 15:</b> Phần II &amp; So sánh – Chốt chặn (S9–11)<br><b>Tiết 16:</b> Thực hành, Phiếu &amp; Vận dụng (S12–14)</p>
          </div>
        </div>'''
assert old_s1_goals in code
code = code.replace(old_s1_goals, new_s1_goals, 1)

# 5. Gắn data-tiet + Chèn Slide 11 MỚI (So sánh 4 cơ cấu & 2 Câu hỏi Chốt chặn ngộ nhận) và dời Slide 11-13 -> 12-14
slide_11_new = '''
    <!-- SLIDE 11 (MỚI - TIẾT 15): BẢNG SO SÁNH 4 CƠ CẤU & CHỐT CHẶN NGỘ NHẬN -->
    <section class="slide" data-slide="11" data-tiet="15" data-sec="TIẾT 15 · CHỐT CHẶN" data-color="lavender">
      <div class="slide-inner">
        <div class="slide-head">
          <div>
            <h2>Tổng hợp so sánh 4 cơ cấu &amp; Chốt chặn ngộ nhận</h2>
            <p class="slide-lead">Đối chiếu nhanh bản chất Truyền vs Biến đổi chuyển động và vượt qua 2 bẫy tư duy thường gặp.</p>
          </div>
          <span class="badge tone-lavender">{icon("duotone:target", 16)} Chốt kiến thức Tiết 15</span>
        </div>

        <div class="card" style="padding:10px 14px">
          <table class="cmp-tbl">
            <thead>
              <tr>
                <th>Cơ cấu</th>
                <th>Nhóm &amp; Dạng chuyển động</th>
                <th>Nguyên lí / Đặc điểm chiều quay</th>
                <th>Công thức tỉ số truyền (SGK KNTT)</th>
                <th>Ứng dụng tiêu biểu</th>
              </tr>
            </thead>
            <tbody>
              <tr>
                <td><b>1. Truyền động đai</b></td>
                <td>Truyền (Quay → Quay)</td>
                <td>Nhờ <b>lực ma sát</b> (có thể trượt); đai thẳng cùng chiều, đai chéo ngược chiều</td>
                <td><b><i>i</i> = <i>n</i><sub>1</sub>/<i>n</i><sub>2</sub> = <i>D</i><sub>2</sub>/<i>D</i><sub>1</sub></b></td>
                <td>Máy khâu, máy khoan, máy xay xát</td>
              </tr>
              <tr>
                <td><b>2. Bánh răng &amp; Xích</b></td>
                <td>Truyền (Quay → Quay)</td>
                <td>Nhờ <b>ăn khớp</b> (không trượt); bánh răng <b>ngược chiều</b>, xích <b>cùng chiều</b></td>
                <td><b><i>i</i> = <i>n</i><sub>1</sub>/<i>n</i><sub>2</sub> = <i>Z</i><sub>2</sub>/<i>Z</i><sub>1</sub></b></td>
                <td>Đồng hồ, hộp số xe máy; xe đạp, xe máy</td>
              </tr>
              <tr>
                <td><b>3. Tay quay – con trượt</b></td>
                <td>Biến đổi (Quay ↔ Tịnh tiến)</td>
                <td>Con trượt – giá đỡ nối <b>khớp tịnh tiến</b>; các chi tiết khác khớp quay</td>
                <td>Không tính <i>i</i> quay</td>
                <td>Động cơ đốt trong, máy hơi nước, máy cưa gỗ</td>
              </tr>
              <tr>
                <td><b>4. Tay quay – thanh lắc</b></td>
                <td>Biến đổi (Quay ↔ Lắc)</td>
                <td>Tất cả 4 chi tiết đều nối với nhau bằng <b>khớp quay</b></td>
                <td>Không tính <i>i</i> quay</td>
                <td>Bàn đạp máy khâu, máy dệt, cần gạt nước</td>
              </tr>
            </tbody>
          </table>
        </div>

        <div class="grid-2" style="flex:1">
          <div class="card tone-amber" style="padding:11px 14px;justify-content:space-between">
            <div>
              <span class="badge tone-amber" style="margin-bottom:5px">Bẫy ngộ nhận 1 · Công thức tỉ số truyền</span>
              <div style="font-weight:800;font-size:14.5px">Bánh dẫn có <i>D</i><sub>1</sub> = 60 mm, bánh bị dẫn có <i>D</i><sub>2</sub> = 120 mm. Tỉ số truyền <i>i</i> và tốc độ quay là:</div>
              <div class="opt-list" data-hinge="h1" data-ans="b">
                <button type="button" class="opt-btn" data-v="a"><span class="opt-key">A</span><i>i</i> = 0,5 (lấy <i>D</i><sub>1</sub>/<i>D</i><sub>2</sub>) → bánh bị dẫn quay nhanh gấp đôi</button>
                <button type="button" class="opt-btn" data-v="b"><span class="opt-key">B</span><i>i</i> = 2 (lấy <i>D</i><sub>2</sub>/<i>D</i><sub>1</sub>) → bánh bị dẫn quay chậm bằng một nửa</button>
                <button type="button" class="opt-btn" data-v="c"><span class="opt-key">C</span><i>i</i> = 2 → hai bánh quay cùng tốc độ</button>
              </div>
            </div>
            <div class="fb-note" id="fb-h1"></div>
          </div>

          <div class="card tone-lavender" style="padding:11px 14px;justify-content:space-between">
            <div>
              <span class="badge tone-lavender" style="margin-bottom:5px">Bẫy ngộ nhận 2 · Truyền hay Biến đổi?</span>
              <div style="font-weight:800;font-size:14.5px">Khi đạp xe, bộ truyền động xích (đĩa – xích – líp) có biến đổi chuyển động quay thành tịnh tiến không?</div>
              <div class="opt-list" data-hinge="h2" data-ans="a">
                <button type="button" class="opt-btn" data-v="a"><span class="opt-key">A</span>Không — xích chỉ <b>truyền</b> chuyển động quay cùng chiều từ đĩa tới líp</button>
                <button type="button" class="opt-btn" data-v="b"><span class="opt-key">B</span>Có — vì xe đạp tiến thẳng về phía trước</button>
                <button type="button" class="opt-btn" data-v="c"><span class="opt-key">C</span>Có — biến chuyển động quay thành chuyển động lắc</button>
              </div>
            </div>
            <div class="fb-note" id="fb-h2"></div>
          </div>
        </div>
      </div>
    </section>
'''

# Đánh số lại Slide 11->12, 12->13, 13->14 và chèn slide_11_new vào trước Slide Thực hành
assert '<!-- SLIDE 11: III. THỰC HÀNH -->' in code
code = code.replace('data-slide="13" data-sec="TỔNG KẾT"', 'data-slide="14" data-tiet="16" data-sec="TIẾT 16 · VẬN DỤNG"', 1)
code = code.replace('data-slide="12" data-sec="PHIẾU HỌC TẬP"', 'data-slide="13" data-tiet="16" data-sec="TIẾT 16 · LUYỆN TẬP"', 1)
code = code.replace('data-slide="11" data-sec="PHẦN III"', 'data-slide="12" data-tiet="16" data-sec="TIẾT 16 · THỰC HÀNH"', 1)
code = code.replace('<!-- SLIDE 11: III. THỰC HÀNH -->', slide_11_new + '\n    <!-- SLIDE 12: III. THỰC HÀNH -->', 1)

# Gắn data-tiet cho Slide 1–10
for old_s, new_s in [
    ('data-slide="1" data-sec="MỞ ĐẦU"', 'data-slide="1" data-tiet="14" data-sec="TIẾT 14 · MỞ ĐẦU"'),
    ('data-slide="2" data-sec="KHỞI ĐỘNG"', 'data-slide="2" data-tiet="14" data-sec="TIẾT 14 · KHỞI ĐỘNG"'),
    ('data-slide="3" data-sec="KHÁI NIỆM"', 'data-slide="3" data-tiet="14" data-sec="TIẾT 14 · KHÁI NIỆM"'),
    ('data-slide="4" data-sec="PHẦN I · 1"', 'data-slide="4" data-tiet="14" data-sec="TIẾT 14 · PHẦN I.1"'),
    ('data-slide="5" data-sec="PHẦN I · 1"', 'data-slide="5" data-tiet="14" data-sec="TIẾT 14 · PHẦN I.1"'),
    ('data-slide="6" data-sec="PHẦN I · 1"', 'data-slide="6" data-tiet="14" data-sec="TIẾT 14 · PHẦN I.1"'),
    ('data-slide="7" data-sec="PHẦN I · 2"', 'data-slide="7" data-tiet="14" data-sec="TIẾT 14 · PHẦN I.2"'),
    ('data-slide="8" data-sec="PHẦN I · 2"', 'data-slide="8" data-tiet="14" data-sec="TIẾT 14 · PHẦN I.2"'),
    ('data-slide="9" data-sec="PHẦN II · 1"', 'data-slide="9" data-tiet="15" data-sec="TIẾT 15 · PHẦN II.1"'),
    ('data-slide="10" data-sec="PHẦN II · 2"', 'data-slide="10" data-tiet="15" data-sec="TIẾT 15 · PHẦN II.2"'),
]:
    assert old_s in code, f"Thiếu {old_s}"
    code = code.replace(old_s, new_s, 1)

# 6. Cập nhật Dock (Step chip + Audio Progress bar + TOTAL = 14 + SLIDE_AUDIO mapping)
code = code.replace('<span class="pos-lbl" id="pos-lbl">01 / 13</span>',
                    '<span class="pos-lbl" id="pos-lbl">01 / 14</span>\n  <span class="step-chip" id="step-chip" title="Nhịp xuất hiện F5">Bước 1/1</span>', 1)
code = code.replace('<button type="button" class="dock-btn" id="btn-mute"',
                    '<div class="aud-prog-wrap" title="Tiến độ lời đọc TTS"><div class="aud-prog-fill" id="aud-prog-fill"></div></div>\n  <button type="button" class="dock-btn" id="btn-mute"', 1)

code = code.replace('const TOTAL = 13;', 'const TOTAL = 14;', 1)
code = code.replace(
    "  1:'s01', 2:'s02', 3:'s03', 4:'s04', 5:'s05', 6:'s06', 7:'s07',\n  8:'s08', 9:'s09', 10:'s10', 11:'s11', 12:'s12', 13:'s13'",
    "  1:'s01', 2:'s02', 3:'s03', 4:'s04', 5:'s05', 6:'s06', 7:'s07',\n  8:'s08', 9:'s09', 10:'s10', 11:'', 12:'s11', 13:'s12', 14:'s13'",
    1,
)

# 7. Bổ sung JS v2.1: Remote-First Navigation, Auto-hide HUD, Split-Screen Ghi vở 14 slide, Hinge Questions, Audio Play/Pause (P) & Progress
v21_js = '''
// ================= 8. POWERPOINT TV v2.1 CONTROLLER (GEMINI REVIEW APPLIED) =================
const NOTEBOOK_SGK = {{
  1: {{ tag: 'Tiết 14 · Mở đầu', items: [
    '<b>Bài 7: Truyền và biến đổi chuyển động</b> (3 tiết: Tuần 14–16).',
    'YCCĐ 1: Trình bày được nội dung cơ bản, cấu tạo, nguyên lí làm việc của cơ cấu truyền và biến đổi chuyển động.',
    'YCCĐ 2: Tháo lắp và tính toán được tỉ số truyền của một số bộ truyền và biến đổi chuyển động.'
  ]}},
  2: {{ tag: 'Tiết 14 · Khởi động', items: [
    'Ở xe đạp, bộ phận truyền chuyển động từ bàn đạp đến bánh sau là <b>bộ truyền động xích</b> (đĩa xích – xích – líp).',
    'Vì các bộ phận máy đặt xa nhau và cần tốc độ quay khác nhau nên cần cơ cấu truyền và biến đổi chuyển động.'
  ]}},
  3: {{ tag: 'Tiết 14 · Khái niệm', items: [
    '<b>I. Một số cơ cấu truyền chuyển động</b>',
    'Truyền chuyển động là truyền và biến đổi tốc độ giữa các bộ phận của máy đặt xa nhau.',
    'Gồm 2 dạng phổ biến: <b>Truyền động ma sát</b> (truyền động đai) và <b>Truyền động ăn khớp</b> (bánh răng, xích).'
  ]}},
  4: {{ tag: 'Tiết 14 · I.1 Truyền động ma sát', items: [
    '<b>1. Truyền động ma sát (Bộ truyền động đai)</b>',
    'Cấu tạo: Bánh dẫn (1), bánh bị dẫn (2) và dây đai mắc căng trên hai bánh.',
    'Nguyên lí: Nhờ lực ma sát; mắc đai thẳng → quay <b>cùng chiều</b>, mắc đai chéo → quay <b>ngược chiều</b>.'
  ]}},
  5: {{ tag: 'Tiết 14 · Công thức tỉ số truyền đai', items: [
    'Công thức tỉ số truyền đai (SGK KNTT): <b>i = n₁ / n₂ = D₂ / D₁</b>.',
    'Đường kính và tốc độ quay tỉ lệ nghịch: bánh có đường kính lớn hơn quay chậm hơn.'
  ]}},
  6: {{ tag: 'Tiết 14 · Ứng dụng truyền động đai', items: [
    'Ứng dụng: Máy khâu, máy khoan bàn, máy tiện, máy xay xát, máy kéo, ô tô...',
    'Dây đai làm từ da thuộc, vải dệt nhiều lớp hoặc vải đúc cao su.'
  ]}},
  7: {{ tag: 'Tiết 14 · I.2 Truyền động ăn khớp', items: [
    '<b>2. Truyền động ăn khớp (Bánh răng &amp; Xích)</b>',
    'Bánh răng: Bánh dẫn và bánh bị dẫn ăn khớp trực tiếp → quay <b>ngược chiều</b>.',
    'Truyền động xích: Đĩa dẫn, đĩa bị dẫn và xích → quay <b>cùng chiều</b>.'
  ]}},
  8: {{ tag: 'Tiết 14 · Công thức truyền động ăn khớp', items: [
    'Công thức tỉ số truyền ăn khớp (SGK KNTT): <b>i = n₁ / n₂ = Z₂ / Z₁</b>.',
    'Bánh răng hoặc đĩa xích nào có số răng ít hơn thì quay nhanh hơn.',
    'Ứng dụng: Bánh răng (đồng hồ, hộp số xe máy); Xích (xe đạp, xe máy, xe nâng).'
  ]}},
  9: {{ tag: 'Tiết 15 · II.1 Tay quay – con trượt', items: [
    '<b>II. Một số cơ cấu biến đổi chuyển động</b>',
    '<b>1. Cơ cấu tay quay – con trượt:</b> Biến chuyển động quay thành tịnh tiến và ngược lại.',
    'Cấu tạo: Tay quay (1), thanh truyền (2), con trượt (3), giá đỡ (4). Con trượt – giá đỡ nối khớp tịnh tiến.',
    'Ứng dụng: Động cơ đốt trong, máy hơi nước, máy cưa gỗ, máy khâu đạp chân.'
  ]}},
  10: {{ tag: 'Tiết 15 · II.2 Tay quay – thanh lắc', items: [
    '<b>2. Cơ cấu tay quay – thanh lắc:</b> Biến chuyển động quay thành chuyển động lắc và ngược lại.',
    'Cấu tạo: Tay quay AB, thanh truyền BC, thanh lắc CD, giá đỡ AD (tất cả nối bằng khớp quay).',
    'Ứng dụng: Bàn đạp máy khâu (tay quay = vô lăng dẫn, thanh lắc = bàn đạp), máy dệt, cần gạt nước.'
  ]}},
  11: {{ tag: 'Tiết 15 · Ghi nhớ chống nhầm lẫn', items: [
    '<b>Truyền chuyển động</b> giữ nguyên dạng quay (quay → quay); <b>Biến đổi chuyển động</b> đổi dạng (quay ↔ tịnh tiến / lắc).',
    'Nhớ đúng công thức SGK KNTT: <b>i = n₁/n₂ = D₂/D₁ = Z₂/Z₁</b> (chỉ số 1 là dẫn, 2 là bị dẫn — đường kính/số răng đặt ngược với tốc độ!).'
  ]}},
  12: {{ tag: 'Tiết 16 · Thực hành (SGK tr.41)', items: [
    '<b>III. Thực hành: Tháo lắp và tính tỉ số truyền</b>',
    'Bước 1: Đo D₁, D₂ và đếm Z₁, Z₂ trên bộ mô hình.',
    'Bước 2: Lắp ráp đúng trình tự, bảo đảm an toàn.',
    'Bước 3: Quay thử, đếm vòng quay thực tế và tính tỉ số truyền ghi bảng.'
  ]}},
  13: {{ tag: 'Tiết 16 · Luyện tập & Phiếu tương tác', items: [
    'Hoàn thành bài tập phân loại 4 cơ cấu và làm Phiếu học tập tương tác 16:9 (thang 10) gửi ảnh Zalo cho GV.'
  ]}},
  14: {{ tag: 'Tiết 16 · Vận dụng & Dặn dò', items: [
    'Tìm hiểu ứng dụng cơ cấu truyền và biến đổi chuyển động trong thiết bị gia đình.',
    'Ôn công thức tỉ số truyền và chuẩn bị trước <b>Bài 8: Gia công cơ khí bằng tay</b>.'
  ]}}
}};

// Xử lý 2 câu hỏi Chốt chặn ngộ nhận (Slide 11 mới)
const HINGE_FEEDBACK = {{
  h1: {{
    ok: 'Chính xác! Theo SGK KNTT, i = D₂/D₁ = 120/60 = 2. Vì i > 1 nên bánh bị dẫn lớn hơn sẽ quay chậm bằng một nửa bánh dẫn.',
    bad: 'Cẩn thận bẫy lộn ngược tử và mẫu! Đường kính và tốc độ quay tỉ lệ nghịch: i = n₁/n₂ = D₂/D₁ = 120/60 = 2 (bánh lớn quay chậm hơn).'
  }},
  h2: {{
    ok: 'Chính xác! Bộ truyền động xích chỉ truyền chuyển động quay cùng chiều từ đĩa xích sang líp (quay → quay).',
    bad: 'Chưa đúng! Bộ truyền xích thuộc nhóm Truyền chuyển động (giữ nguyên dạng quay từ đĩa sang líp), không phải cơ cấu biến đổi chuyển động.'
  }}
}};

document.querySelectorAll('.opt-list[data-hinge]').forEach(list => {{
  const hid = list.dataset.hinge;
  const ans = list.dataset.ans;
  const fb = document.getElementById('fb-' + hid);
  list.querySelectorAll('.opt-btn').forEach(btn => {{
    btn.addEventListener('click', () => {{
      const ok = btn.dataset.v === ans;
      list.querySelectorAll('.opt-btn').forEach(b => b.classList.remove('correct', 'wrong'));
      btn.classList.add(ok ? 'correct' : 'wrong');
      if (fb) {{
        fb.textContent = ok ? HINGE_FEEDBACK[hid].ok : HINGE_FEEDBACK[hid].bad;
        fb.className = 'fb-note show ' + (ok ? 'ok' : 'bad');
      }}
      playFeedbackAudio(ok);
      if (ok) markDone(11);
    }});
  }});
}});

let f5Mode = localStorage.getItem('b7_f5') !== '0';
let stepIdx = 0;
let stepEls = [];
let laserOn = false;

function initSlideSteps(slideEl) {{
  const inner = slideEl.querySelector('.slide-inner');
  if (!inner) return [];
  const children = [...inner.children].filter(el => !el.classList.contains('slide-head'));
  const targets = [];
  children.forEach(ch => {{
    if (ch.classList.contains('grid-2') || ch.classList.contains('grid-3') || ch.classList.contains('grid-4')) {{
      [...ch.children].forEach(c => targets.push(c));
    }} else {{
      targets.push(ch);
    }}
  }});
  targets.forEach(el => el.classList.add('ppt-step'));
  return targets;
}}

function syncF5ForCurrentSlide(revealAll = false) {{
  const actSlide = slides[cur - 1];
  stepEls = initSlideSteps(actSlide);
  document.body.classList.toggle('ppt-f5-on', f5Mode);
  if (!f5Mode || revealAll || cur === 1 || stepEls.length <= 1) {{
    stepEls.forEach(el => el.classList.add('revealed'));
    stepIdx = stepEls.length;
  }} else {{
    stepIdx = 1;
    stepEls.forEach((el, i) => el.classList.toggle('revealed', i < stepIdx));
  }}
  updateStepChip();
}}

function updateStepChip() {{
  const chip = document.getElementById('step-chip');
  if (!chip) return;
  chip.textContent = !f5Mode ? 'Hiện hết' : `Bước ${{Math.min(stepIdx, Math.max(1, stepEls.length))}}/${{Math.max(1, stepEls.length)}}`;
}}

// Remote-First Navigation: mở từng bước rồi mới chuyển slide; lùi slide tự hiện đủ nội dung
function stepForward() {{
  primeAudio();
  if (f5Mode && stepIdx < stepEls.length) {{
    stepEls[stepIdx].classList.add('revealed');
    stepIdx++;
    updateStepChip();
    return;
  }}
  if (cur < TOTAL) goSlide(cur + 1);
}}

function stepBackward() {{
  primeAudio();
  if (f5Mode && stepIdx > 1) {{
    stepIdx--;
    stepEls[stepIdx].classList.remove('revealed');
    updateStepChip();
    return;
  }}
  if (cur > 1) {{
    goSlide(cur - 1);
    syncF5ForCurrentSlide(true); // Tự hiện đủ toàn bộ khối khi lùi slide để GV giảng lại ngay
  }}
}}

function jumpTiet(tiet) {{
  primeAudio();
  const map = {{ 14: 1, 15: 9, 16: 12 }};
  goSlide(map[tiet] || 1);
}}

function updateTietTabs() {{
  const actSlide = slides[cur - 1];
  const t = Number(actSlide?.dataset.tiet || 14);
  document.querySelectorAll('.tiet-tab').forEach(b => b.classList.toggle('active', Number(b.dataset.tiet) === t));
}}

function renderNotebook() {{
  const data = NOTEBOOK_SGK[cur] || NOTEBOOK_SGK[1];
  const box = document.getElementById('nb-body');
  if (!box) return;
  box.innerHTML = `<span class="nb-tag">${{data.tag}}</span><ul>` + data.items.map(x => `<li>${{x}}</li>`).join('') + '</ul>';
}}

function toggleNotebook(force) {{
  const btn = document.getElementById('btn-notebook');
  const next = typeof force === 'boolean' ? force : !document.body.classList.contains('notebook-open');
  document.body.classList.toggle('notebook-open', next);
  btn.classList.toggle('active-tool', next);
  if (next) renderNotebook();
}}

function toggleF5Mode() {{
  f5Mode = !f5Mode;
  localStorage.setItem('b7_f5', f5Mode ? '1' : '0');
  document.getElementById('btn-f5-mode').classList.toggle('active-tool', f5Mode);
  syncF5ForCurrentSlide(!f5Mode);
}}

function toggleLaser(force) {{
  laserOn = typeof force === 'boolean' ? force : !laserOn;
  document.body.classList.toggle('laser-on', laserOn);
  document.getElementById('btn-laser').classList.toggle('active-tool', laserOn);
}}

// Auto-hide HUD sau 3.5 giây không di chuột
let hudTimer = null;
function wakeHud() {{
  document.body.classList.remove('hud-idle');
  if (hudTimer) clearTimeout(hudTimer);
  hudTimer = setTimeout(() => {{
    if (!document.querySelector('.modal-bg.open')) {{
      document.body.classList.add('hud-idle');
    }}
  }}, 3500);
}}
['mousemove', 'mousedown', 'keydown', 'touchstart'].forEach(ev => document.addEventListener(ev, wakeHud, {{ passive: true }}));

// Audio mini progress + Play/Pause (Phím P)
function togglePlayPauseAudio() {{
  if (curAudio && !curAudio.paused) {{
    curAudio.pause();
  }} else if (curAudio && curAudio.paused && curAudio.currentTime > 0 && curAudio.currentTime < curAudio.duration) {{
    curAudio.play().catch(() => {{}});
  }} else {{
    audioPrimed = true;
    playSlideAudio(cur);
  }}
}}
setInterval(() => {{
  const fill = document.getElementById('aud-prog-fill');
  if (!fill) return;
  if (curAudio && curAudio.duration && !isNaN(curAudio.duration)) {{
    fill.style.width = Math.min(100, (curAudio.currentTime / curAudio.duration) * 100).toFixed(1) + '%';
  }} else {{
    fill.style.width = '0%';
  }}
}}, 150);

document.addEventListener('mousemove', e => {{
  if (!laserOn) return;
  const dot = document.getElementById('laser-dot');
  dot.style.left = e.clientX + 'px';
  dot.style.top = e.clientY + 'px';
}});

document.getElementById('btn-f5-mode').onclick = toggleF5Mode;
document.getElementById('btn-notebook').onclick = () => toggleNotebook();
document.getElementById('btn-laser').onclick = () => toggleLaser();
document.getElementById('btn-f5-mode').classList.toggle('active-tool', f5Mode);
document.getElementById('btn-next').onclick = stepForward;
document.getElementById('btn-prev').onclick = stepBackward;

const _origGoSlide = goSlide;
goSlide = function(n, silentAudio = false) {{
  _origGoSlide(n, silentAudio);
  updateTietTabs();
  syncF5ForCurrentSlide(false);
  if (document.body.classList.contains('notebook-open')) renderNotebook();
}};

// Remote-First Keyboard Handler (capture phase)
document.addEventListener('keydown', e => {{
  if (['INPUT', 'SELECT', 'TEXTAREA'].includes(e.target.tagName)) return;
  if (document.querySelector('.modal-bg.open')) return;
  if (e.key === 'f' || e.key === 'F') {{ e.preventDefault(); toggleF5Mode(); }}
  else if (e.key === 'g' || e.key === 'G') {{ e.preventDefault(); toggleNotebook(); }}
  else if (e.key === 'l' || e.key === 'L') {{ e.preventDefault(); toggleLaser(); }}
  else if (e.key === 'p' || e.key === 'P') {{ e.preventDefault(); togglePlayPauseAudio(); }}
  else if (e.key === 'ArrowRight' || e.key === 'PageDown' || e.key === ' ') {{
    e.preventDefault();
    e.stopImmediatePropagation();
    stepForward();
  }} else if (e.key === 'ArrowLeft' || e.key === 'PageUp') {{
    e.preventDefault();
    e.stopImmediatePropagation();
    stepBackward();
  }}
}}, true);

updateTietTabs();
syncF5ForCurrentSlide(false);
renderNotebook();
'''
assert "</script>" in code
code = code.replace("</script>", v21_js + "\n</script>", 1)

with open(SRC_BUILD, "w", encoding="utf-8") as f:
    f.write(code)

print("Đã tạo build_b7cn8.py v2.1 (áp dụng phản biện Gemini web) thành công!")
