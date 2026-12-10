# -*- coding: utf-8 -*-
"""
Nâng cấp Bài giảng E-learning Bài 7 CN8 (b7cn8) sang v2:
- Bảo toàn bản gốc (backup build_b7cn8.py và index.html)
- Áp dụng giao diện cảm hứng PowerPoint tương tác 16:9 (sân khấu tối thanh lịch ôm khung slide trắng sắc nét)
- Chuẩn hóa 100% YCCĐ SGK Công nghệ 8 (KNTT) & gắn nhãn phân tiết rõ ràng: Tiết 14 (S1-8), Tiết 15 (S9-10), Tiết 16 (S11-13)
- Bổ sung chế độ trình chiếu từng bước kiểu F5 (Click-to-Reveal), khung Ghi vở cốt lõi (phím G), Bút trỏ Laser (phím L)
- Bảo toàn 100% mô phỏng SVG tương tác, 13 thoại TTS + 4 clip phản hồi, và Phiếu học tập tương tác 16:9
"""
import os
import shutil

ROOT = r"E:\Bài giảng elearning\b7cn8"
SRC_BUILD = os.path.join(ROOT, "build_b7cn8.py")
SRC_HTML = os.path.join(ROOT, "index.html")
BK_BUILD = os.path.join(ROOT, "build_b7cn8_v1_backup.py")
BK_HTML = os.path.join(ROOT, "index_v1_backup.html")

if not os.path.exists(BK_BUILD):
    shutil.copy2(SRC_BUILD, BK_BUILD)
if not os.path.exists(BK_HTML) and os.path.exists(SRC_HTML):
    shutil.copy2(SRC_HTML, BK_HTML)

with open(BK_BUILD, "r", encoding="utf-8") as f:
    code = f.read()

# 1. Cập nhật SLIDE_META có thêm thông tin Tiết (14, 15, 16)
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
    {"n": 11, "tiet": 16, "sec": "TIẾT 16 · THỰC HÀNH", "color": "amber", "title": "Thực hành: Tháo lắp & Tính tỉ số truyền"},
    {"n": 12, "tiet": 16, "sec": "TIẾT 16 · LUYỆN TẬP", "color": "pink", "title": "Phân loại & Phiếu học tập tương tác 16:9"},
    {"n": 13, "tiet": 16, "sec": "TIẾT 16 · VẬN DỤNG", "color": "sky", "title": "Mở rộng (Video), Vận dụng & Tự đánh giá"},
]'''

assert old_meta in code, "Không tìm thấy SLIDE_META cũ!"
code = code.replace(old_meta, new_meta, 1)

# 2. Chèn CSS nâng cấp phong cách PowerPoint Tương Tác 16:9 ngay trước </style>
ppt_css = """
/* ============ V2: POWERPOINT INTERACTIVE 16:9 THEME ============ */
:root {{
  --ppt-canvas: #0F172A;
  --ppt-navy: #0F294A;
  --ppt-t14: #1D4ED8;
  --ppt-t15: #6D28D9;
  --ppt-t16: #0F766E;
}}

html, body {{
  background:
    radial-gradient(1200px 600px at 15% -10%, #1E293B 0%, transparent 60%),
    radial-gradient(1000px 550px at 85% 110%, #172554 0%, transparent 55%),
    var(--ppt-canvas) !important;
}}

.topbar {{
  height: 52px;
  background: rgba(15, 23, 42, 0.94);
  border-bottom: 1px solid rgba(148, 163, 184, 0.2);
  color: #F8FAFC;
  gap: 10px;
}}
@media (max-width: 1440px) {{
  .topbar .brand-txt .badge, #hdr-stage {{ display: none !important; }}
}}
.topbar .brand-txt {{ color: #F8FAFC; }}
.topbar .brand-ico {{ background: #1D4ED8; color: #FFFFFF; }}
.topbar .pill-btn {{
  background: rgba(255, 255, 255, 0.08);
  border-color: rgba(148, 163, 184, 0.28);
  color: #F8FAFC;
}}
.topbar .pill-btn:hover {{ background: rgba(255, 255, 255, 0.16); }}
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
.brand-home-link {{
  display: inline-flex;
  align-items: center;
  gap: 8px;
  text-decoration: none;
  color: inherit;
}}
.brand-home-link:hover {{ opacity: 0.9; }}

.tiet-tabs {{
  display: inline-flex;
  align-items: center;
  gap: 4px;
  padding: 3px;
  border-radius: 999px;
  background: rgba(255, 255, 255, 0.08);
  border: 1px solid rgba(148, 163, 184, 0.22);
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
  letter-spacing: .2px;
  cursor: pointer;
  transition: .16s ease;
  white-space: nowrap;
}}
.tiet-tab:hover {{ color: #FFFFFF; background: rgba(255, 255, 255, 0.1); }}
.tiet-tab.active[data-tiet="14"] {{ background: var(--ppt-t14); color: #FFFFFF; }}
.tiet-tab.active[data-tiet="15"] {{ background: var(--ppt-t15); color: #FFFFFF; }}
.tiet-tab.active[data-tiet="16"] {{ background: var(--ppt-t16); color: #FFFFFF; }}

/* Sân khấu slide chuẩn khung PowerPoint 16:9 */
.stage {{
  display: flex;
  align-items: center;
  justify-content: center;
  padding: 10px 18px 66px;
}}

.slide {{
  padding: 10px 18px 66px;
}}

.slide-inner {{
  width: min(100%, 1260px);
  height: 100%;
  max-height: 700px;
  background: #FFFFFF;
  border-radius: 18px;
  border: 1px solid rgba(255, 255, 255, 0.22);
  box-shadow: 0 24px 60px rgba(2, 6, 23, 0.55), 0 0 0 1px rgba(15, 23, 42, 0.12);
  padding: 16px 24px 16px;
  position: relative;
  overflow: hidden;
}}

/* Thanh màu định danh Tiết ở mép trên cùng mỗi slide PowerPoint */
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
}}

/* Dock trình chiếu kiểu PowerPoint Presenter Bar */
.dock {{
  background: rgba(15, 23, 42, 0.92);
  border-color: rgba(148, 163, 184, 0.28);
  box-shadow: 0 14px 36px rgba(2, 6, 23, 0.55);
}}
.dock-btn {{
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
  display: inline-flex;
  align-items: center;
  gap: 5px;
  height: 28px;
  padding: 0 10px;
  border-radius: 999px;
  background: rgba(59, 130, 246, 0.18);
  border: 1px solid rgba(96, 165, 250, 0.4);
  color: #BFDBFE;
  font-family: var(--font-mono);
  font-size: 11.5px;
  font-weight: 800;
}}

/* Hiệu ứng F5 Click-to-Reveal kiểu PowerPoint */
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

/* Ngăn Ghi Vở Cốt Lõi (Phím G) */
.notebook-drawer {{
  position: fixed;
  right: 22px;
  bottom: 68px;
  width: min(460px, calc(100vw - 32px));
  max-height: 62dvh;
  background: #FFFDF5;
  border: 2px solid #F59E0B;
  border-radius: 18px;
  box-shadow: 0 22px 50px rgba(2, 6, 23, 0.45);
  z-index: 80;
  display: none;
  flex-direction: column;
  overflow: hidden;
}}
.notebook-drawer.open {{ display: flex; }}
.nb-head {{
  padding: 11px 16px;
  background: linear-gradient(90deg, #FEF3C7, #FDE68A);
  border-bottom: 1px solid #FCD34D;
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 8px;
  font-weight: 800;
  color: #92400E;
  font-size: 14px;
}}
.nb-body {{
  padding: 13px 16px;
  overflow-y: auto;
  font-size: 14px;
  line-height: 1.55;
  color: #1E293B;
}}
.nb-body ul {{ margin: 4px 0 0; padding-left: 18px; }}
.nb-body li {{ margin-bottom: 6px; }}
.nb-tag {{
  display: inline-block;
  font-size: 11px;
  font-weight: 800;
  padding: 2px 8px;
  border-radius: 999px;
  background: #0F294A;
  color: #FFFFFF;
  margin-bottom: 6px;
}}

/* Bút trỏ Laser kiểu PowerPoint (Phím L) */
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
  .tiet-tabs, .step-chip, #btn-laser {{ display: none !important; }}
  .slide-inner {{
    border-radius: 14px;
    padding: 14px 12px;
    max-height: none;
    height: auto;
  }}
  .stage {{ padding: 0; }}
  .slide {{ padding: 10px 10px 84px; }}
}}
@media (prefers-reduced-motion: reduce) {{
  .ppt-f5-on .slide.active .ppt-step {{ transition: none !important; transform: none !important; }}
}}
</style>
"""

assert "</style>" in code, "Không tìm thấy </style>"
code = code.replace("</style>", ppt_css, 1)

# 3. Nâng cấp Topbar: thêm thanh chuyển nhanh Tiết 14 / Tiết 15 / Tiết 16, nút F5 từng bước, Ghi vở, Bút Laser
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
        <button type="button" class="tiet-tab" data-tiet="15" onclick="jumpTiet(15)" title="Tiết 15: Biến đổi chuyển động (Slide 9–10)">Tiết 15</button>
        <button type="button" class="tiet-tab" data-tiet="16" onclick="jumpTiet(16)" title="Tiết 16: Thực hành, Phiếu & Vận dụng (Slide 11–13)">Tiết 16</button>
      </div>
      <div class="stage-pill tone-sky hide-sm" id="hdr-stage">TIẾT 14 · MỞ ĐẦU</div>
    </div>

    <div class="top-actions">
      <button type="button" class="pill-btn active-tool" id="btn-f5-mode" title="Bật/tắt trình chiếu từng bước kiểu PowerPoint F5 (Phím F)">
        <span class="hide-sm">F5 Từng bước</span>
      </button>
      <button type="button" class="pill-btn" id="btn-notebook" title="Mở/đóng khung Ghi vở cốt lõi chuẩn SGK (Phím G)">
        {icon("regular:book-open", 16)}
        <span class="hide-sm">Ghi vở</span>
      </button>
      <button type="button" class="pill-btn" id="btn-laser" title="Bật/tắt bút trỏ Laser trình chiếu TV (Phím L)">
        <span>●</span>
        <span class="hide-sm">Laser</span>
      </button>
      <button type="button" class="pill-btn" id="btn-replay" title="Nghe lại lời giảng slide hiện tại">
        {icon("regular:arrow-counter-clockwise", 16)}
        <span class="hide-sm">Nghe lại</span>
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

# 4. Gắn thuộc tính data-tiet và data-sec chuẩn cho từng slide
slide_updates = [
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
    ('data-slide="11" data-sec="PHẦN III"', 'data-slide="11" data-tiet="16" data-sec="TIẾT 16 · THỰC HÀNH"'),
    ('data-slide="12" data-sec="PHIẾU HỌC TẬP"', 'data-slide="12" data-tiet="16" data-sec="TIẾT 16 · LUYỆN TẬP"'),
    ('data-slide="13" data-sec="TỔNG KẾT"', 'data-slide="13" data-tiet="16" data-sec="TIẾT 16 · VẬN DỤNG"'),
]
for old_s, new_s in slide_updates:
    assert old_s in code, f"Không tìm thấy {old_s}"
    code = code.replace(old_s, new_s, 1)

# 5. Chuẩn hóa 100% YCCĐ SGK Công nghệ 8 (KNTT) trên Slide 1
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
            <p style="margin:0;font-size:13.5px;color:var(--ink)">Trình bày được nội dung cơ bản của truyền và biến đổi chuyển động; cấu tạo, nguyên lí làm việc của một số cơ cấu truyền và biến đổi chuyển động.</p>
          </div>
          <div class="card tone-mint" style="padding:13px 16px">
            <div class="card-title-row">
              <div class="icon-box tone-mint">{icon("duotone:wrench", 24)}</div>
              <h3>YCCĐ 2 · Thực hành &amp; Tính toán</h3>
            </div>
            <p style="margin:0;font-size:13.5px;color:var(--ink)">Tháo lắp và tính toán được tỉ số truyền (<i>i</i> = <i>n</i><sub>1</sub>/<i>n</i><sub>2</sub> = <i>D</i><sub>2</sub>/<i>D</i><sub>1</sub> = <i>Z</i><sub>2</sub>/<i>Z</i><sub>1</sub>) của một số bộ truyền và biến đổi chuyển động.</p>
          </div>
          <div class="card tone-amber" style="padding:13px 16px">
            <div class="card-title-row">
              <div class="icon-box tone-amber">{icon("duotone:graduation-cap", 24)}</div>
              <h3>Phân bổ 3 tiết dạy (Tuần 14–16)</h3>
            </div>
            <p style="margin:0;font-size:13px;color:var(--ink)"><b>Tiết 14:</b> Khởi động &amp; Phần I (S1–8)<br><b>Tiết 15:</b> Phần II – Biến đổi CĐ (S9–10)<br><b>Tiết 16:</b> Thực hành, Phiếu &amp; Vận dụng (S11–13)</p>
          </div>
        </div>'''

assert old_s1_goals in code, "Không tìm thấy mục tiêu Slide 1 cũ!"
code = code.replace(old_s1_goals, new_s1_goals, 1)

# 5b. Gắn nút tải PowerPoint v9 & badge phiên bản mới nhất ngay trên Trang chủ Slide 1 + link về thư viện gốc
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

old_s1_badges = '''                <span class="badge tone-sky">CÔNG NGHỆ 8 · KẾT NỐI TRI THỨC</span>
                <span class="badge tone-mint">Tuần 14 – 16 · Tiết 14 – 16</span>'''
new_s1_badges = '''                <span class="badge tone-sky">CÔNG NGHỆ 8 · KẾT NỐI TRI THỨC</span>
                <span class="badge tone-mint">Tuần 14 – 16 · Tiết 14 – 16</span>
                <span class="badge tone-amber">HTML5 v2.0 · PPTX v9 · 09/12/2026</span>'''
assert old_s1_badges in code, "Không tìm thấy badge Slide 1 cũ!"
code = code.replace(old_s1_badges, new_s1_badges, 1)

old_s1_cta = '''                <button type="button" class="btn btn-soft" onclick="openToc()">
                  {icon("regular:book-open", 18)}
                  <span>Xem 13 chặng học</span>
                </button>'''
new_s1_cta = '''                <button type="button" class="btn btn-soft" onclick="openToc()">
                  {icon("regular:book-open", 18)}
                  <span>Xem 13 chặng học</span>
                </button>
                <a class="btn btn-pptx" href="downloads/b7_truyen_va_bien_doi_chuyen_dong_audio_v9.pptx" download="Bai7_Truyen_va_bien_doi_chuyen_dong_CN8_v9_TTS.pptx" title="Tải trực tiếp file PowerPoint bản v9 (52 slide, 34 audio TTS nhúng, chuẩn YCCĐ SGK)">
                  <span>📥 Tải PowerPoint v9 (Có TTS)</span>
                </a>'''
assert old_s1_cta in code, "Không tìm thấy CTA Slide 1 cũ!"
code = code.replace(old_s1_cta, new_s1_cta, 1)

# 6. Bổ sung Step Chip trên Dock và Ngăn Ghi Vở + Laser dot trước </body>
old_dock_pos = '<span class="pos-lbl" id="pos-lbl">01 / 13</span>'
new_dock_pos = '<span class="pos-lbl" id="pos-lbl">01 / 13</span>\n  <span class="step-chip" id="step-chip" title="Nhịp xuất hiện F5 trên slide hiện tại">Bước 1/1</span>'
assert old_dock_pos in code, "Không tìm thấy pos-lbl!"
code = code.replace(old_dock_pos, new_dock_pos, 1)

notebook_html = '''
<!-- NGĂN GHI VỞ CỐT LÕI (PHÍM G) -->
<aside class="notebook-drawer" id="notebook-drawer" aria-label="Nội dung ghi vở chuẩn SGK">
  <div class="nb-head">
    <span>✎ NỘI DUNG GHI VỞ CHUẨN SGK</span>
    <button type="button" onclick="toggleNotebook(false)" style="border:0;background:transparent;font-size:18px;font-weight:800;cursor:pointer;color:#92400E" aria-label="Đóng khung ghi vở">✕</button>
  </div>
  <div class="nb-body" id="nb-body"></div>
</aside>

<!-- BÚT TRỎ LASER (PHÍM L) -->
<div id="laser-dot" aria-hidden="true"></div>
'''

assert "<!-- MODAL: MỤC LỤC -->" in code, "Không tìm thấy modal-toc!"
code = code.replace("<!-- MODAL: MỤC LỤC -->", notebook_html + "\n<!-- MODAL: MỤC LỤC -->", 1)

# 7. Bổ sung JS điều khiển PowerPoint F5 (Click-to-Reveal), Phân tiết 14-15-16, Khung Ghi Vở, Laser Pointer
ppt_js = '''
// ================= 8. POWERPOINT INTERACTIVE CONTROLLER (V2) =================
const NOTEBOOK_SGK = {{
  1: {{ tag: 'Tiết 14 · Mở đầu', items: [
    '<b>Bài 7: Truyền và biến đổi chuyển động</b> (3 tiết: Tuần 14–16).',
    'YCCĐ 1: Trình bày được nội dung cơ bản, cấu tạo, nguyên lí làm việc của cơ cấu truyền và biến đổi chuyển động.',
    'YCCĐ 2: Tháo lắp và tính toán được tỉ số truyền của một số bộ truyền và biến đổi chuyển động.'
  ]}},
  2: {{ tag: 'Tiết 14 · Khởi động', items: [
    'Ở xe đạp, bộ phận truyền chuyển động từ bàn đạp đến bánh sau là <b>bộ truyền động xích</b> (đĩa xích – xích – líp).',
    'Vì các bộ phận máy đặt xa nhau và cần tốc độ quay khác nhau nên cần có cơ cấu truyền và biến đổi chuyển động.'
  ]}},
  3: {{ tag: 'Tiết 14 · Khái niệm', items: [
    '<b>I. Một số cơ cấu truyền chuyển động</b>',
    'Truyền chuyển động là truyền và biến đổi tốc độ giữa các bộ phận của máy đặt xa nhau.',
    'Gồm 2 dạng phổ biến: <b>Truyền động ma sát</b> (truyền động đai) và <b>Truyền động ăn khớp</b> (bánh răng, xích).'
  ]}},
  4: {{ tag: 'Tiết 14 · I.1 Truyền động ma sát', items: [
    '<b>1. Truyền động ma sát (Bộ truyền động đai)</b>',
    'Cấu tạo: Bánh dẫn (1), bánh bị dẫn (2) và dây đai mắc căng trên hai bánh.',
    'Nguyên lí: Nhờ lực ma sát giữa dây đai và bánh đai; mắc đai thẳng → quay <b>cùng chiều</b>, mắc đai chéo → quay <b>ngược chiều</b>.'
  ]}},
  5: {{ tag: 'Tiết 14 · Công thức tỉ số truyền đai', items: [
    'Công thức tỉ số truyền đai: <b>i = n₁ / n₂ = D₂ / D₁</b>.',
    'Trong đó: D₁, n₁ là đường kính và tốc độ quay bánh dẫn; D₂, n₂ là đường kính và tốc độ quay bánh bị dẫn.',
    'Nhận xét: Đường kính và tốc độ quay tỉ lệ nghịch (bánh có đường kính lớn hơn quay chậm hơn).'
  ]}},
  6: {{ tag: 'Tiết 14 · Ứng dụng truyền động đai', items: [
    'Ứng dụng: Máy khâu, máy khoan bàn, máy tiện, máy xay xát, máy kéo, ô tô...',
    'Dây đai làm từ da thuộc, vải dệt nhiều lớp hoặc vải đúc cao su.'
  ]}},
  7: {{ tag: 'Tiết 14 · I.2 Truyền động ăn khớp', items: [
    '<b>2. Truyền động ăn khớp (Bánh răng &amp; Xích)</b>',
    'Cấu tạo bánh răng: Bánh dẫn và bánh bị dẫn ăn khớp trực tiếp → quay <b>ngược chiều</b>.',
    'Cấu tạo truyền động xích: Đĩa dẫn, đĩa bị dẫn và xích → quay <b>cùng chiều</b>.'
  ]}},
  8: {{ tag: 'Tiết 14 · Công thức truyền động ăn khớp', items: [
    'Công thức tỉ số truyền ăn khớp: <b>i = n₁ / n₂ = Z₂ / Z₁</b> (Z₁, Z₂ là số răng).',
    'Bánh răng hoặc đĩa xích nào có số răng ít hơn thì quay nhanh hơn.',
    'Ứng dụng: Bánh răng (đồng hồ, hộp số xe máy); Xích (xe đạp, xe máy, xe nâng).'
  ]}},
  9: {{ tag: 'Tiết 15 · II.1 Tay quay – con trượt', items: [
    '<b>II. Một số cơ cấu biến đổi chuyển động</b>',
    '<b>1. Cơ cấu tay quay – con trượt:</b> Biến chuyển động quay thành tịnh tiến và ngược lại.',
    'Cấu tạo: Tay quay (1), thanh truyền (2), con trượt (3), giá đỡ (4). Con trượt – giá đỡ nối bằng khớp tịnh tiến; các chi tiết khác nối bằng khớp quay.',
    'Ứng dụng: Động cơ đốt trong, máy hơi nước, máy cưa gỗ, máy khâu đạp chân.'
  ]}},
  10: {{ tag: 'Tiết 15 · II.2 Tay quay – thanh lắc', items: [
    '<b>2. Cơ cấu tay quay – thanh lắc:</b> Biến chuyển động quay thành chuyển động lắc và ngược lại.',
    'Cấu tạo: Tay quay AB, thanh truyền BC, thanh lắc CD, giá đỡ AD (tất cả nối bằng khớp quay).',
    'Ứng dụng: Bàn đạp máy khâu (tay quay = vô lăng dẫn, thanh lắc = bàn đạp), máy dệt, xe tự đẩy.'
  ]}},
  11: {{ tag: 'Tiết 16 · Thực hành (SGK tr.41)', items: [
    '<b>III. Thực hành: Tháo lắp và tính tỉ số truyền</b>',
    'Bước 1: Đo đường kính bánh đai (D₁, D₂), đếm số răng bánh răng (Z₁, Z₂).',
    'Bước 2: Lắp ráp đúng trình tự, bảo đảm an toàn.',
    'Bước 3: Quay thử, đếm vòng quay thực tế và so sánh i lí thuyết với i thực tế.'
  ]}},
  12: {{ tag: 'Tiết 16 · Luyện tập & Phiếu tương tác', items: [
    'Hoàn thành bài tập phân loại 4 cơ cấu truyền/biến đổi chuyển động.',
    'Làm Phiếu học tập tương tác 16:9 (thang điểm 10) và gửi ảnh phiếu điểm qua Zalo cho giáo viên.'
  ]}},
  13: {{ tag: 'Tiết 16 · Vận dụng & Dặn dò', items: [
    'Tìm hiểu ứng dụng cơ cấu truyền và biến đổi chuyển động trong thiết bị gia đình.',
    'Ôn công thức tỉ số truyền và chuẩn bị trước <b>Bài 8: Gia công cơ khí bằng tay</b>.'
  ]}}
}};

let f5Mode = localStorage.getItem('b7_f5') !== '0';
let stepIdx = 0;
let stepEls = [];
let laserOn = false;

function initSlideSteps(slideEl) {{
  const inner = slideEl.querySelector('.slide-inner');
  if (!inner) return [];
  // Chọn các khối trực tiếp sau .slide-head làm từng nhịp F5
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
    stepIdx = 1; // Luôn hiện nhịp đầu tiên khi mở slide để không bao giờ bị màn hình trống
    stepEls.forEach((el, i) => el.classList.toggle('revealed', i < stepIdx));
  }}
  updateStepChip();
}}

function updateStepChip() {{
  const chip = document.getElementById('step-chip');
  if (!chip) return;
  if (!f5Mode) {{
    chip.textContent = 'Hiện hết';
  }} else {{
    chip.textContent = `Bước ${{Math.min(stepIdx, Math.max(1, stepEls.length))}}/${{Math.max(1, stepEls.length)}}`;
  }}
}}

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
    syncF5ForCurrentSlide(true);
  }}
}}

function jumpTiet(tiet) {{
  primeAudio();
  const map = {{ 14: 1, 15: 9, 16: 11 }};
  goSlide(map[tiet] || 1);
}}

function updateTietTabs() {{
  const actSlide = slides[cur - 1];
  const t = Number(actSlide?.dataset.tiet || 14);
  document.querySelectorAll('.tiet-tab').forEach(b => {{
    b.classList.toggle('active', Number(b.dataset.tiet) === t);
  }});
}}

function renderNotebook() {{
  const data = NOTEBOOK_SGK[cur] || NOTEBOOK_SGK[1];
  const box = document.getElementById('nb-body');
  if (!box) return;
  box.innerHTML = `<span class="nb-tag">${{data.tag}}</span><ul>` + data.items.map(x => `<li>${{x}}</li>`).join('') + '</ul>';
}}

function toggleNotebook(force) {{
  const dr = document.getElementById('notebook-drawer');
  const btn = document.getElementById('btn-notebook');
  const next = typeof force === 'boolean' ? force : !dr.classList.contains('open');
  dr.classList.toggle('open', next);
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

// Nối lại nút Tiến/Lùi để hỗ trợ nhịp F5 mượt mà
document.getElementById('btn-next').onclick = stepForward;
document.getElementById('btn-prev').onclick = stepBackward;

// Bọc goSlide để luôn đồng bộ tab Tiết, F5 step và khung Ghi vở
const _origGoSlide = goSlide;
goSlide = function(n, silentAudio = false) {{
  _origGoSlide(n, silentAudio);
  updateTietTabs();
  syncF5ForCurrentSlide(false);
  if (document.getElementById('notebook-drawer').classList.contains('open')) renderNotebook();
}};

// Phím tắt PowerPoint lớp học (F: F5 từng bước, G: Ghi vở, L: Laser, Space/ArrowRight: bước tiếp)
document.addEventListener('keydown', e => {{
  if (['INPUT', 'SELECT', 'TEXTAREA'].includes(e.target.tagName)) return;
  if (document.querySelector('.modal-bg.open')) return;
  if (e.key === 'f' || e.key === 'F') {{ e.preventDefault(); toggleF5Mode(); }}
  else if (e.key === 'g' || e.key === 'G') {{ e.preventDefault(); toggleNotebook(); }}
  else if (e.key === 'l' || e.key === 'L') {{ e.preventDefault(); toggleLaser(); }}
  else if (e.key === 'PageDown') {{ e.preventDefault(); primeAudio(); goSlide(cur + 1); }}
  else if (e.key === 'PageUp') {{ e.preventDefault(); primeAudio(); goSlide(cur - 1); }}
  else if (f5Mode && (e.key === 'ArrowRight' || e.key === ' ')) {{
    if (stepIdx < stepEls.length) {{
      e.preventDefault();
      e.stopImmediatePropagation();
      stepForward();
    }}
  }} else if (f5Mode && e.key === 'ArrowLeft') {{
    if (stepIdx > 1) {{
      e.preventDefault();
      e.stopImmediatePropagation();
      stepBackward();
    }}
  }}
}}, true);

// Khởi chạy đồng bộ lần đầu
updateTietTabs();
syncF5ForCurrentSlide(false);
renderNotebook();
'''

assert "</script>" in code, "Không tìm thấy </script>!"
code = code.replace("</script>", ppt_js + "\n</script>", 1)

with open(SRC_BUILD, "w", encoding="utf-8") as f:
    f.write(code)

print("Đã cập nhật build_b7cn8.py thành công!")
