/* ============================================================================
 * XƯỞNG CƠ KHÍ TRUYỀN CHUYỂN ĐỘNG 3D (PHIÊN BẢN 2.0) – CÔNG NGHỆ 8 KNTT
 * 1. Bộ 5 Slide Trình chiếu SGK chữ cực lớn trượt ngang (1 · 2 · 3 · 4 · 5) chuẩn Bài 7 KNTT
 * 2. Bóng thoại đám mây kiểu Comic giải trình cấu tạo ① ② ③ cho 2 mô hình khởi đầu (Đai & Bánh răng)
 * 3. Kho Linh kiện Sáng tạo 3D: Icon Mô hình 3D thật + Tên gọn, Ẩn/Hiện thanh phải, Sọt rác kéo thả, Nhấn giữ 2s chỉnh cỡ
 * 4. Ghi danh Học sinh theo Lớp (8A1..8A7) + 5 Nhiệm vụ thang điểm 10 (+30% thưởng) + Điểm 3D bay vào Ví & Lưu Cloud / Google Sheets
 * Bản quyền: © 2026 Thầy Nông Văn Hùng & Cộng đồng AI Giáo dục Đồng Nai
 * ============================================================================ */
(function () {
  'use strict';

  const GDRIVE_FOLDER_URL = 'https://drive.google.com/drive/folders/1G8yOmhi0P0FSAGnIM5qE-RVXvAvGtkFa';
  const GSHEET_ID = '1F8FVKT0SmiOlhuCo8QCEkdchZquBri7T9lR3p95a26Q';
  const GSHEET_URL = `https://docs.google.com/spreadsheets/d/${GSHEET_ID}/edit`;
  const CLOUD_SCORE_API = 'https://diem-xuong-3d-cn8.nonghungcn.workers.dev';
  const DEFAULT_GAS_WEBHOOK = localStorage.getItem('CN8_B7_GAS_URL') || '';

  // ==========================================================================
  // 0. NẠP CSS NÂNG CẤP CHO 5 SLIDE CHỮ CỰC LỚN, BÓNG MÂY COMIC, SỌT RÁC, GIỮ 2S & VÍ ĐIỂM 3D
  // ==========================================================================
  function injectV2Styles() {
    if (document.getElementById('cn8-v2-styles')) return;
    const st = document.createElement('style');
    st.id = 'cn8-v2-styles';
    st.textContent = `
      /* 1. CỬA SỔ 5 SLIDE TRÌNH CHIẾU LỚP HỌC CHỮ CỰC LỚN (TRƯỢT NGANG) */
      .sgk-modal-box {
        width: 88vw !important;
        max-width: 1360px !important;
        height: 86vh !important;
        max-height: 90vh !important;
      }
      .sgk-slide-navrow {
        display: flex;
        align-items: center;
        justify-content: space-between;
        gap: 12px;
        flex-wrap: wrap;
      }
      .sgk-num-pills {
        display: flex;
        align-items: center;
        gap: 10px;
        flex-wrap: wrap;
      }
      .sgk-num-btn {
        min-width: 48px;
        height: 44px;
        padding: 0 16px;
        border-radius: 13px;
        border: 2px solid #CBD5E1;
        background: #FFFFFF;
        color: #1E293B;
        font-size: 18px;
        font-weight: 900;
        cursor: pointer;
        display: inline-flex;
        align-items: center;
        justify-content: center;
        gap: 7px;
        transition: all 0.16s ease;
      }
      .sgk-num-btn:hover {
        border-color: #2563EB;
        background: #EFF6FF;
        color: #1D4ED8;
      }
      .sgk-num-btn.active {
        background: #155EEF;
        border-color: #155EEF;
        color: #FFFFFF;
        box-shadow: 0 6px 16px rgba(21, 94, 239, 0.28);
        transform: translateY(-1px);
      }
      .sgk-modal-body {
        padding: 0 !important;
        display: block !important;
        position: relative;
        overflow: hidden !important;
        flex: 1;
        background: linear-gradient(180deg, #F8FAFC 0%, #FFFFFF 100%);
      }
      .sgk-slides-viewport {
        width: 100%;
        height: 100%;
        overflow: hidden;
        position: relative;
      }
      .sgk-slides-track {
        display: flex;
        width: 100%;
        height: 100%;
        transition: transform 0.44s cubic-bezier(0.22, 1, 0.36, 1);
      }
      .sgk-slide-page {
        min-width: 100%;
        width: 100%;
        height: 100%;
        padding: 24px 68px 28px;
        overflow-y: auto;
        display: flex;
        flex-direction: column;
        justify-content: flex-start;
        gap: 16px;
      }
      .sgk-slide-page > :first-child {
        margin-top: auto;
      }
      .sgk-slide-page > :last-child {
        margin-bottom: auto;
      }
      .sgk-part-badge {
        align-self: flex-start;
        padding: 6px 16px;
        border-radius: 999px;
        font-size: 17px;
        font-weight: 900;
        letter-spacing: 0.03em;
        text-transform: uppercase;
      }
      .sgk-slide-h1 {
        font-size: clamp(30px, 3.1vw, 42px);
        font-weight: 900;
        color: #002060;
        line-height: 1.2;
      }
      .sgk-slide-formula {
        font-size: clamp(24px, 2.5vw, 35px);
        font-weight: 900;
        color: #1D4ED8;
        background: linear-gradient(90deg, #EFF6FF 0%, #ECFEFF 100%);
        border: 3px solid #60A5FA;
        border-radius: 18px;
        padding: 14px 24px;
        text-align: center;
        box-shadow: 0 6px 18px rgba(37, 99, 235, 0.08);
      }
      .sgk-slide-rows {
        display: flex;
        flex-direction: column;
        gap: 14px;
      }
      .sgk-slide-row {
        background: #FFFFFF;
        border: 2px solid #E2E8F0;
        border-left: 8px solid #155EEF;
        border-radius: 16px;
        padding: 15px 22px;
        font-size: clamp(21px, 2.05vw, 28px);
        line-height: 1.46;
        color: #191D2B;
        box-shadow: 0 4px 12px rgba(15, 23, 42, 0.04);
      }
      .sgk-slide-row b {
        color: #002060;
        font-weight: 900;
      }
      .sgk-arrow-btn {
        position: absolute;
        top: 50%;
        transform: translateY(-50%);
        z-index: 10;
        width: 48px;
        height: 48px;
        border-radius: 50%;
        border: 2px solid #CBD5E1;
        background: rgba(255, 255, 255, 0.96);
        color: #0F172A;
        font-size: 26px;
        font-weight: 900;
        cursor: pointer;
        display: flex;
        align-items: center;
        justify-content: center;
        box-shadow: 0 8px 20px rgba(15, 23, 42, 0.14);
        transition: all 0.15s ease;
      }
      .sgk-arrow-btn:hover {
        background: #155EEF;
        border-color: #155EEF;
        color: #FFFFFF;
      }
      .sgk-arrow-prev { left: 12px; }
      .sgk-arrow-next { right: 12px; }

      /* 2. BÓNG THOẠI ĐÁM MÂY COMIC GIẢI TRÌNH CẤU TẠO (CHỈ Ở 2 MÔ HÌNH ĐẦU) */
      .comic-layer {
        position: absolute;
        inset: 0;
        pointer-events: none;
        z-index: 11;
        overflow: hidden;
      }
      .comic-cloud {
        position: absolute;
        transform: translate(-50%, -115%);
        background: #FFFFFF;
        border: 2.5px solid #1E293B;
        border-radius: 22px;
        padding: 6px 13px 6px 8px;
        box-shadow: 3px 4px 0px #1E293B;
        display: inline-flex;
        align-items: center;
        gap: 7px;
        font-size: 12.8px;
        font-weight: 900;
        color: #0F172A;
        white-space: nowrap;
        pointer-events: auto;
        cursor: pointer;
        transition: transform 0.15s ease;
      }
      .comic-cloud:hover {
        transform: translate(-50%, -120%) scale(1.06);
      }
      .comic-cloud::after {
        content: "";
        position: absolute;
        bottom: -9px;
        left: 50%;
        transform: translateX(-50%) rotate(45deg);
        width: 13px;
        height: 13px;
        background: #FFFFFF;
        border-right: 2.5px solid #1E293B;
        border-bottom: 2.5px solid #1E293B;
      }
      .comic-num {
        width: 22px;
        height: 22px;
        border-radius: 50%;
        display: inline-flex;
        align-items: center;
        justify-content: center;
        font-size: 12px;
        font-weight: 900;
        color: #FFFFFF;
        flex-shrink: 0;
      }
      .comic-toggle-pill {
        position: absolute;
        top: 72px;
        left: 16px;
        z-index: 12;
        padding: 5px 11px;
        border-radius: 999px;
        border: 1.5px solid #CBD5E1;
        background: rgba(255, 255, 255, 0.92);
        color: #334155;
        font-size: 11.5px;
        font-weight: 800;
        cursor: pointer;
        display: none;
        align-items: center;
        gap: 5px;
        box-shadow: 0 4px 12px rgba(15, 23, 42, 0.08);
      }
      .comic-toggle-pill.visible {
        display: inline-flex;
      }

      /* 3. SỌT RÁC KÉO THẢ BÊN PHẢI & HỘP TÙY CHỈNH KÍCH THƯỚC KHI NHẤN GIỮ 2S */
      .creative-trash-zone {
        position: absolute;
        right: 18px;
        bottom: 72px;
        z-index: 16;
        width: 66px;
        height: 66px;
        border-radius: 20px;
        border: 2px dashed #F87171;
        background: rgba(254, 242, 242, 0.95);
        color: #DC2626;
        display: none;
        flex-direction: column;
        align-items: center;
        justify-content: center;
        gap: 2px;
        font-size: 10.5px;
        font-weight: 900;
        box-shadow: 0 10px 24px rgba(220, 38, 38, 0.16);
        transition: all 0.18s cubic-bezier(0.34, 1.56, 0.64, 1);
      }
      .creative-trash-zone.visible {
        display: flex;
      }
      .creative-trash-zone.drag-over {
        transform: scale(1.22);
        border-style: solid;
        background: #DC2626;
        color: #FFFFFF;
        box-shadow: 0 0 0 8px rgba(220, 38, 38, 0.25);
      }

      .cr-gear-badge {
        position: absolute;
        z-index: 16;
        transform: translate(-50%, -50%);
        width: 32px;
        height: 32px;
        border-radius: 50%;
        border: 2px solid #FFFFFF;
        background: #6D44A6;
        color: #FFFFFF;
        display: none;
        align-items: center;
        justify-content: center;
        cursor: pointer;
        box-shadow: 0 6px 16px rgba(109, 68, 166, 0.35);
        transition: transform 0.14s ease;
      }
      .cr-gear-badge:hover {
        transform: translate(-50%, -50%) scale(1.14);
        background: #155EEF;
      }

      .hold-ring-indicator {
        position: fixed;
        z-index: 1300;
        width: 54px;
        height: 54px;
        border-radius: 50%;
        border: 4px solid rgba(21, 94, 239, 0.25);
        border-top-color: #155EEF;
        transform: translate(-50%, -50%);
        pointer-events: none;
        display: none;
        animation: cn8SpinHold 0.9s linear infinite;
      }
      @keyframes cn8SpinHold {
        from { transform: translate(-50%, -50%) rotate(0deg); }
        to   { transform: translate(-50%, -50%) rotate(360deg); }
      }

      .cr-floating-sizer {
        position: absolute;
        z-index: 25;
        min-width: 248px;
        background: rgba(255, 255, 255, 0.98);
        backdrop-filter: blur(12px);
        border: 2px solid #818CF8;
        border-radius: 16px;
        padding: 12px 14px;
        box-shadow: 0 18px 40px rgba(15, 23, 42, 0.24);
        display: none;
        flex-direction: column;
        gap: 9px;
      }
      .cr-floating-sizer.open {
        display: flex;
      }
      .sizer-step-row {
        display: flex;
        align-items: center;
        justify-content: space-between;
        gap: 6px;
      }
      .sizer-pm-btn {
        width: 34px;
        height: 32px;
        border-radius: 9px;
        border: 1.5px solid #CBD5E1;
        background: #F8FAFC;
        color: #0F172A;
        font-size: 17px;
        font-weight: 900;
        cursor: pointer;
      }
      .sizer-pm-btn:hover {
        background: #EEF4FF;
        border-color: #3B82F6;
        color: #1D4ED8;
      }

      /* 4. HUY HIỆU ĐIỂM 3D NỔI BẬT BAY VỀ VÍ ĐIỂM BÊN PHẢI & MODAL GHI DANH + 5 NHIỆM VỤ */
      .floating-coin-3d {
        position: fixed;
        z-index: 2200;
        pointer-events: none;
        padding: 12px 24px;
        border-radius: 999px;
        background: radial-gradient(circle at 30% 25%, #FEF08A 0%, #F59E0B 55%, #B45309 100%);
        border: 3px solid #FFFFFF;
        color: #FFFFFF;
        font-size: 24px;
        font-weight: 900;
        text-shadow: 0 2px 6px rgba(120, 53, 15, 0.65);
        box-shadow: 0 18px 38px rgba(245, 158, 11, 0.52), inset 0 2px 6px rgba(255, 255, 255, 0.8);
        transform: translate(-50%, -50%) perspective(500px) rotateY(-18deg) scale(0.3);
        opacity: 0;
        transition: transform 0.95s cubic-bezier(0.22, 1, 0.36, 1), left 0.95s cubic-bezier(0.42, 0, 0.2, 1), top 0.95s cubic-bezier(0.2, 0.8, 0.2, 1), opacity 0.25s ease;
      }

      .quest-modal-overlay {
        position: fixed;
        inset: 0;
        z-index: 1250;
        background: rgba(15, 23, 42, 0.55);
        backdrop-filter: blur(6px);
        display: none;
        align-items: center;
        justify-content: center;
        padding: 18px;
      }
      .quest-modal-overlay.open {
        display: flex;
      }
      .quest-modal-box {
        width: min(860px, 94vw);
        max-height: 88vh;
        background: #FFFFFF;
        border-radius: 22px;
        border: 2px solid #FCD34D;
        box-shadow: 0 24px 60px rgba(15, 23, 42, 0.3);
        display: flex;
        flex-direction: column;
        overflow: hidden;
      }
      .quest-modal-head {
        padding: 16px 22px;
        background: linear-gradient(90deg, #FFFBEB 0%, #FEF3C7 100%);
        border-bottom: 1.5px solid #FDE68A;
        display: flex;
        align-items: center;
        justify-content: space-between;
        gap: 12px;
      }
      .quest-modal-body {
        padding: 18px 22px;
        overflow-y: auto;
        display: flex;
        flex-direction: column;
        gap: 14px;
      }
      .roster-bar {
        background: #F8FAFC;
        border: 1.5px solid #CBD5E1;
        border-radius: 16px;
        padding: 13px 15px;
        display: grid;
        grid-template-columns: 165px 1fr auto;
        gap: 10px;
        align-items: end;
      }
      @media (max-width: 720px) {
        .roster-bar { grid-template-columns: 1fr; }
      }
      .roster-field {
        display: flex;
        flex-direction: column;
        gap: 4px;
      }
      .roster-field label {
        font-size: 11.5px;
        font-weight: 800;
        color: #475569;
      }
      .roster-select {
        height: 38px;
        border-radius: 10px;
        border: 1.5px solid #94A3B8;
        background: #FFFFFF;
        padding: 0 10px;
        font-family: inherit;
        font-size: 13.5px;
        font-weight: 700;
        color: #0F172A;
        outline: none;
      }
      .roster-select:focus {
        border-color: #155EEF;
        box-shadow: 0 0 0 3px rgba(21, 94, 239, 0.15);
      }
      .quest-list {
        display: flex;
        flex-direction: column;
        gap: 9px;
      }
      .quest-item {
        display: flex;
        align-items: center;
        justify-content: space-between;
        gap: 12px;
        padding: 11px 14px;
        border-radius: 14px;
        border: 1.5px solid #E2E8F0;
        background: #FFFFFF;
        transition: all 0.14s ease;
      }
      .quest-item.done {
        border-color: #6EE7B7;
        background: #ECFDF5;
      }
      .quest-item.bonus {
        border-style: dashed;
        border-color: #C4B5FD;
        background: #FAF5FF;
      }
      .quest-item.bonus.done {
        border-style: solid;
        border-color: #A855F7;
        background: #F3E8FF;
      }
      .quest-pts-pill {
        padding: 4px 10px;
        border-radius: 999px;
        font-size: 12px;
        font-weight: 900;
        white-space: nowrap;
      }
    `;
    document.head.appendChild(st);
  }

  // ==========================================================================
  // PHẦN I: 5 SLIDE TRÌNH CHIẾU LỚP HỌC CHỮ CỰC LỚN (TRƯỢT NGANG 1 · 2 · 3 · 4 · 5)
  // BÁM SÁT 100% SGK CÔNG NGHỆ 8 – KẾT NỐI TRI THỨC (BÀI 7: TRUYỀN VÀ BIẾN ĐỔI CHUYỂN ĐỘNG)
  // ==========================================================================
  const SGK_SLIDES = [
    {
      num: 1,
      shortTab: '1. Vì sao cần truyền CĐ?',
      partBadge: 'I. MỘT SỐ CƠ CẤU TRUYỀN CHUYỂN ĐỘNG',
      badgeBg: '#DBEAFE',
      badgeFg: '#1D4ED8',
      title: '1. Vì sao cần truyền chuyển động?',
      formula: 'Tỉ số truyền chung:   i = n₁ / n₂   (n₁: tốc độ bánh dẫn · n₂: tốc độ bánh bị dẫn)',
      rows: [
        '<b>• Khái niệm:</b> Truyền chuyển động là truyền và biến đổi tốc độ giữa các bộ phận của máy đặt xa nhau.',
        '<b>• Vì sao cần truyền chuyển động?</b> Các bộ phận của máy thường đặt <b>xa nhau</b> và cần có <b>tốc độ quay khác nhau</b> so với nguồn dẫn động ban đầu.',
        '<b>• Hai dạng truyền động phổ biến:</b> <b>1. Truyền động ma sát</b> (truyền động đai) và <b>2. Truyền động ăn khớp</b> (bánh răng, xích).'
      ]
    },
    {
      num: 2,
      shortTab: '2. Truyền động ma sát (Đai)',
      partBadge: 'I. MỘT SỐ CƠ CẤU TRUYỀN CHUYỂN ĐỘNG',
      badgeBg: '#CCFBF1',
      badgeFg: '#0F766E',
      title: '2. Truyền động ma sát – Bộ truyền động đai',
      formula: 'i = n₁ / n₂ = D₂ / D₁   ⇒   n₂ = n₁ · (D₁ / D₂)',
      rows: [
        '<b>1. Khái niệm &amp; Cấu tạo:</b> Truyền chuyển động nhờ <b>lực ma sát</b>. Gồm: <b>bánh dẫn (D₁)</b>, <b>bánh bị dẫn (D₂)</b> và <b>dây đai</b> (làm bằng da thuộc, vải dệt nhiều lớp hoặc vải đúc cao su).',
        '<b>2. Nguyên lí làm việc:</b> Bánh có đường kính lớn hơn thì quay chậm hơn. Mắc <b>dây đai thẳng</b>: hai bánh quay <b>cùng chiều</b>; mắc <b>dây đai chéo</b>: hai bánh quay <b>ngược chiều</b>.',
        '<b>3. Ứng dụng:</b> Máy khâu, máy khoan, máy xay xát, ô tô, máy kéo.'
      ]
    },
    {
      num: 3,
      shortTab: '3. Truyền động ăn khớp',
      partBadge: 'I. MỘT SỐ CƠ CẤU TRUYỀN CHUYỂN ĐỘNG',
      badgeBg: '#FEF3C7',
      badgeFg: '#B45309',
      title: '3. Truyền động ăn khớp – Bánh răng & Xích',
      formula: 'i = n₁ / n₂ = Z₂ / Z₁   (Z₁: số răng bánh/đĩa dẫn · Z₂: số răng bánh/đĩa bị dẫn)',
      rows: [
        '<b>1. Cấu tạo:</b> Truyền chuyển động nhờ sự <b>ăn khớp của răng hoặc mắt xích</b>. <i>Bộ truyền bánh răng:</i> bánh dẫn (Z₁), bánh bị dẫn (Z₂). <i>Bộ truyền xích:</i> đĩa dẫn (Z₁), đĩa bị dẫn / líp (Z₂) và xích.',
        '<b>2. Nguyên lí làm việc:</b> Chi tiết ít răng hơn thì quay nhanh hơn. <b>Bánh răng</b> dùng cho hai trục gần nhau (quay <b>ngược chiều</b>); <b>Xích</b> dùng cho hai trục xa nhau (quay <b>cùng chiều</b>).',
        '<b>3. Ứng dụng:</b> <i>Bánh răng:</i> đồng hồ, hộp số xe máy, ô tô · <i>Xích:</i> xe đạp, xe máy, máy nâng chuyển.'
      ]
    },
    {
      num: 4,
      shortTab: '4. Tay quay – con trượt',
      partBadge: 'II. MỘT SỐ CƠ CẤU BIẾN ĐỔI CHUYỂN ĐỘNG',
      badgeBg: '#FCE7F3',
      badgeFg: '#BE185D',
      title: '4. Cơ cấu tay quay – con trượt (Quay ↔ Tịnh tiến)',
      formula: 'Biến đổi chuyển động quay tròn   ↔   Chuyển động tịnh tiến qua lại',
      rows: [
        '<b>1. Cấu tạo (4 bộ phận):</b> Gồm <b>tay quay</b>, <b>thanh truyền</b>, <b>con trượt</b> và <b>giá đỡ</b> (con trượt nối với giá đỡ bằng khớp tịnh tiến, các khâu khác nối bằng khớp quay).',
        '<b>2. Nguyên lí làm việc:</b> Khi tay quay quay tròn quanh trục, đầu thanh truyền chuyển động tròn làm con trượt chuyển động <b>tịnh tiến qua lại</b> trên giá đỡ (và ngược lại).',
        '<b>3. Ứng dụng:</b> Động cơ đốt trong (ô tô, xe máy), máy khâu đạp chân, máy cưa gỗ.'
      ]
    },
    {
      num: 5,
      shortTab: '5. Tay quay – thanh lắc',
      partBadge: 'II. MỘT SỐ CƠ CẤU BIẾN ĐỔI CHUYỂN ĐỘNG',
      badgeBg: '#EDE9FE',
      badgeFg: '#6D28D9',
      title: '5. Cơ cấu tay quay – thanh lắc (Quay ↔ Lắc)',
      formula: 'Tay quay quay đều toàn vòng (360°)   ↔   Thanh lắc lắc qua lắc lại',
      rows: [
        '<b>1. Cấu tạo (4 bộ phận):</b> Gồm <b>tay quay</b>, <b>thanh truyền</b>, <b>thanh lắc</b> và <b>giá đỡ</b> (tất cả nối với nhau bằng các khớp quay).',
        '<b>2. Nguyên lí làm việc:</b> Khi tay quay quay đều quanh trục cố định, thông qua thanh truyền sẽ làm thanh lắc <b>lắc qua lắc lại</b> quanh trục của nó một góc xác định (và ngược lại).',
        '<b>3. Ứng dụng:</b> Cần gạt mưa ô tô, bàn đạp máy khâu, máy dệt, quạt điện đảo chiều.'
      ]
    }
  ];

  let currentSlideIdx = 0;

  function modeToSlideIdx(mode) {
    if (mode === 'belt') return 1;
    if (mode === 'gears' || mode === 'chain') return 2;
    if (mode === 'engine') return 3;
    if (mode === 'rocker') return 4;
    return 0;
  }

  function initSgkSlideDeckModal() {
    const overlay = document.getElementById('sgk-modal-overlay');
    const bodyEl = document.getElementById('sgk-modal-body');
    const titleEl = document.getElementById('sgk-modal-title');
    const tabsWrap = document.getElementById('sgk-modal-tabs');
    const closeBtn = document.getElementById('sgk-modal-close');
    const cardTrigger = document.getElementById('sgk-note-card');
    const hudTrigger = document.getElementById('btn-open-sgk-hud');

    if (!overlay || !bodyEl) return;

    if (titleEl) {
      titleEl.textContent = 'Trình Chiếu Kiến Thức Cốt Lõi – Bài 7: Truyền & Biến Đổi Chuyển Động (CN8)';
    }

    // Dựng thanh nút số Slide 1 · 2 · 3 · 4 · 5 rõ nét
    if (tabsWrap) {
      tabsWrap.className = 'sgk-slide-navrow';
      tabsWrap.innerHTML = `
        <div class="sgk-num-pills" id="sgk-num-pills">
          ${SGK_SLIDES.map((s, idx) => `
            <button type="button" class="sgk-num-btn ${idx === 0 ? 'active' : ''}" data-slide-idx="${idx}">
              <span>Slide ${s.num}</span>
            </button>
          `).join('')}
        </div>
        <span style="font-size:14px; font-weight:800; color:#475569;" id="sgk-slide-counter">Slide 1 / 5 · Dùng phím ← → hoặc vuốt ngang</span>
      `;
    }

    // Dựng băng trượt ngang 5 Slide chữ cực to
    bodyEl.innerHTML = `
      <div class="sgk-slides-viewport" id="sgk-slides-viewport">
        <button type="button" class="sgk-arrow-btn sgk-arrow-prev" id="sgk-prev-btn" aria-label="Slide trước">‹</button>
        <div class="sgk-slides-track" id="sgk-slides-track">
          ${SGK_SLIDES.map((s) => `
            <section class="sgk-slide-page">
              <span class="sgk-part-badge" style="background:${s.badgeBg}; color:${s.badgeFg};">${s.partBadge}</span>
              <h3 class="sgk-slide-h1">${s.title}</h3>
              <div class="sgk-slide-formula">${s.formula}</div>
              <div class="sgk-slide-rows">
                ${s.rows.map((r) => `<div class="sgk-slide-row" style="border-left-color:${s.badgeFg};">${r}</div>`).join('')}
              </div>
            </section>
          `).join('')}
        </div>
        <button type="button" class="sgk-arrow-btn sgk-arrow-next" id="sgk-next-btn" aria-label="Slide tiếp theo">›</button>
      </div>
    `;

    const trackEl = document.getElementById('sgk-slides-track');
    const counterEl = document.getElementById('sgk-slide-counter');

    function goToSlide(idx) {
      currentSlideIdx = (idx + SGK_SLIDES.length) % SGK_SLIDES.length;
      if (trackEl) {
        trackEl.style.transform = `translateX(-${currentSlideIdx * 100}%)`;
      }
      if (tabsWrap) {
        tabsWrap.querySelectorAll('[data-slide-idx]').forEach((b) => {
          b.classList.toggle('active', Number(b.dataset.slideIdx) === currentSlideIdx);
        });
      }
      if (counterEl) {
        counterEl.textContent = `Slide ${currentSlideIdx + 1} / ${SGK_SLIDES.length} — ${SGK_SLIDES[currentSlideIdx].shortTab}`;
      }
    }

    if (tabsWrap) {
      tabsWrap.querySelectorAll('[data-slide-idx]').forEach((b) => {
        b.addEventListener('click', () => goToSlide(Number(b.dataset.slideIdx)));
      });
    }
    document.getElementById('sgk-prev-btn').addEventListener('click', () => goToSlide(currentSlideIdx - 1));
    document.getElementById('sgk-next-btn').addEventListener('click', () => goToSlide(currentSlideIdx + 1));

    // Hỗ trợ vuốt ngang cảm ứng / kéo chuột trượt Slide mượt mà
    const vp = document.getElementById('sgk-slides-viewport');
    let swipeStartX = null;
    vp.addEventListener('pointerdown', (e) => {
      if (e.target.closest('button')) return;
      swipeStartX = e.clientX;
    });
    vp.addEventListener('pointerup', (e) => {
      if (swipeStartX === null) return;
      const dx = e.clientX - swipeStartX;
      swipeStartX = null;
      if (Math.abs(dx) > 45) {
        goToSlide(dx < 0 ? currentSlideIdx + 1 : currentSlideIdx - 1);
      }
    });

    function openModal(customIdx = null) {
      const APP = window.CN8_APP;
      const idx = (typeof customIdx === 'number')
        ? customIdx
        : modeToSlideIdx(APP && APP.STATE ? APP.STATE.mode : 'belt');
      goToSlide(idx);
      overlay.classList.add('open');
      markQuestEvent('opened_sgk');
    }

    function closeModal() {
      overlay.classList.remove('open');
    }

    if (cardTrigger) {
      cardTrigger.addEventListener('click', () => openModal(null));
      cardTrigger.addEventListener('keydown', (e) => {
        if (e.key === 'Enter' || e.key === ' ') {
          e.preventDefault();
          openModal(null);
        }
      });
    }
    if (hudTrigger) hudTrigger.addEventListener('click', () => openModal(null));
    if (closeBtn) closeBtn.addEventListener('click', closeModal);
    overlay.addEventListener('click', (e) => { if (e.target === overlay) closeModal(); });

    window.addEventListener('keydown', (e) => {
      if (!overlay.classList.contains('open')) return;
      if (e.key === 'Escape') closeModal();
      else if (e.key === 'ArrowRight') goToSlide(currentSlideIdx + 1);
      else if (e.key === 'ArrowLeft') goToSlide(currentSlideIdx - 1);
    });

    window.CN8_OPEN_SGK_SLIDE = openModal;
  }

  // ==========================================================================
  // PHẦN II: BÓNG THOẠI ĐÁM MÂY COMIC GIẢI TRÌNH CẤU TẠO ① ② ③
  // (CHỈ HIỂN THỊ Ở 2 MÔ HÌNH KHỞI ĐẦU: TRUYỀN ĐỘNG ĐAI & TRUYỀN ĐỘNG BÁNH RĂNG)
  // ==========================================================================
  let showComicNotes = true;
  let comicLayerEl = null;
  let comicToggleBtn = null;
  let comicItems = [];

  function initComicCallouts() {
    const stageArea = document.querySelector('.stage-area');
    if (!stageArea) return;

    comicLayerEl = document.createElement('div');
    comicLayerEl.className = 'comic-layer';
    comicLayerEl.id = 'comic-callouts-layer';
    stageArea.appendChild(comicLayerEl);

    comicToggleBtn = document.createElement('button');
    comicToggleBtn.type = 'button';
    comicToggleBtn.className = 'comic-toggle-pill';
    comicToggleBtn.innerHTML = `
      <svg width="14" height="14" viewBox="0 0 256 256" fill="currentColor" aria-hidden="true"><path d="M216,48H40A16,16,0,0,0,24,64V192a15.84,15.84,0,0,0,9.25,14.5A16.05,16.05,0,0,0,40,208a15.89,15.89,0,0,0,10.25-3.78L83.07,176H216a16,16,0,0,0,16-16V64A16,16,0,0,0,216,48ZM40,192V64H216v96H80a8,8,0,0,0-5.13,1.85L40,192Z"/></svg>
      <span id="comic-toggle-txt">Ẩn chú thích cấu tạo</span>
    `;
    comicToggleBtn.addEventListener('click', () => {
      showComicNotes = !showComicNotes;
      document.getElementById('comic-toggle-txt').textContent = showComicNotes ? 'Ẩn chú thích cấu tạo' : 'Hiện chú thích cấu tạo';
      rebuildComicCalloutsForMode();
    });
    stageArea.appendChild(comicToggleBtn);
  }

  function rebuildComicCalloutsForMode() {
    const APP = window.CN8_APP;
    if (!APP || !comicLayerEl || !comicToggleBtn) return;
    comicLayerEl.innerHTML = '';
    comicItems = [];

    const st = APP.STATE;
    // Chỉ hiển thị ở 2 mô hình khởi đầu (1. Truyền động đai & 2. Truyền động bánh răng), tắt ở các mô hình sau!
    const eligible = !st.creativeMode && !st.assemblyMode &&
      ((st.mode === 'belt' && st.beltType !== 'compare') || st.mode === 'gears');

    comicToggleBtn.classList.toggle('visible', eligible);
    if (!eligible || !showComicNotes) return;

    let defs = [];
    if (st.mode === 'belt') {
      const r1 = st.beltD1 / 2;
      const r2 = st.beltD2 / 2;
      const cd = Math.max(136, r1 + r2 + 64);
      const x1 = -cd / 2;
      const x2 = +cd / 2;
      defs = [
        { num: '1', color: '#155EEF', text: `Bánh dẫn (D₁ = ${st.beltD1} mm)`, pos: new THREE.Vector3(x1, r1 + 11, 10) },
        { num: '2', color: '#D97706', text: `Bánh bị dẫn (D₂ = ${st.beltD2} mm)`, pos: new THREE.Vector3(x2, r2 + 11, 10) },
        { num: '3', color: '#0F766E', text: st.beltType === 'crossed' ? 'Dây đai thang (mắc chéo)' : 'Dây đai thang (mắc thẳng)', pos: new THREE.Vector3(0, -(Math.min(r1, r2) + 14), 10) }
      ];
    } else if (st.mode === 'gears') {
      const r1 = 1.5 * st.gearZ1;
      const r2 = 1.5 * st.gearZ2;
      const cd = r1 + r2 + 0.28;
      defs = [
        { num: '1', color: '#155EEF', text: `Bánh răng dẫn (Z₁ = ${st.gearZ1} răng)`, pos: new THREE.Vector3(-cd / 2, r1 + 12, 11) },
        { num: '2', color: '#D97706', text: `Bánh răng bị dẫn (Z₂ = ${st.gearZ2} răng)`, pos: new THREE.Vector3(+cd / 2, r2 + 12, 11) }
      ];
    }

    defs.forEach((d) => {
      const el = document.createElement('div');
      el.className = 'comic-cloud';
      el.innerHTML = `<span class="comic-num" style="background:${d.color};">${d.num}</span><span>${d.text}</span>`;
      el.addEventListener('click', () => {
        APP.showAssemblyToast(`Chi tiết số ${d.num} (SGK): ${d.text}`, 'info');
      });
      comicLayerEl.appendChild(el);
      comicItems.push({ el, worldPos: d.pos });
    });
  }

  const tmpProjVec = new THREE.Vector3();
  function updateComicCalloutsProjection() {
    const APP = window.CN8_APP;
    if (!APP || comicItems.length === 0) return;
    const rect = APP.renderer.domElement.getBoundingClientRect();
    if (rect.width <= 0 || rect.height <= 0) return;

    for (const item of comicItems) {
      tmpProjVec.copy(item.worldPos).project(APP.camera);
      if (tmpProjVec.z > 1) {
        item.el.style.display = 'none';
        continue;
      }
      const x = (tmpProjVec.x * 0.5 + 0.5) * rect.width;
      const y = (-tmpProjVec.y * 0.5 + 0.5) * rect.height;
      item.el.style.display = 'inline-flex';
      item.el.style.left = `${Math.max(75, Math.min(rect.width - 75, x))}px`;
      item.el.style.top = `${Math.max(82, Math.min(rect.height - 65, y))}px`;
    }
  }

  // ==========================================================================
  // PHẦN III: RENDER ICON MÔ HÌNH 3D THẬT TỪ THREE.JS / SCULTA CHO KHO LINH KIỆN
  // ==========================================================================
  function generate3DPartThumbnails() {
    const APP = window.CN8_APP;
    if (!APP || !APP.renderer) return;
    const imgs = document.querySelectorAll('img[data-thumb3d]');
    if (!imgs.length) return;

    const thumbSize = 96;
    const c2d = document.createElement('canvas');
    c2d.width = thumbSize;
    c2d.height = thumbSize;
    const ctx = c2d.getContext('2d');

    const tScene = new THREE.Scene();
    tScene.add(new THREE.HemisphereLight(0xffffff, 0x94a3b8, 0.9));
    const l1 = new THREE.DirectionalLight(0xffffff, 1.5);
    l1.position.set(80, 110, 140);
    tScene.add(l1);
    const l2 = new THREE.DirectionalLight(0xbfdbfe, 0.7);
    l2.position.set(-90, -60, 80);
    tScene.add(l2);

    const tCam = new THREE.PerspectiveCamera(34, 1, 1, 1000);
    const prevClearColor = new THREE.Color();
    APP.renderer.getClearColor(prevClearColor);
    const prevClearAlpha = APP.renderer.getClearAlpha();
    const prevShadow = APP.renderer.shadowMap.enabled;
    APP.renderer.shadowMap.enabled = false;
    APP.renderer.setSize(thumbSize, thumbSize, false);
    APP.renderer.setClearColor(0x000000, 0);

    function buildThumbModel(kind) {
      const g = new THREE.Group();
      if (kind === 'gear_driver') {
        const m = APP.getGearPart(16, 0x1A73E8);
        APP.attachDriverHandCrank3D(m, 24, false);
        g.add(m);
      } else if (kind === 'gear_driven') {
        g.add(APP.getGearPart(20, 0xEA8C15));
      } else if (kind === 'pulley_driver') {
        const p = APP.getPulleyPart(50, 0x1A73E8);
        APP.attachDriverHandCrank3D(p, 25, false);
        g.add(p);
      } else if (kind === 'pulley_driven') {
        g.add(APP.getPulleyPart(60, 0xEA8C15));
      } else if (kind === 'sprocket_driver') {
        g.add(APP.getSprocketPart(20, 0x1A73E8));
      } else if (kind === 'sprocket_driven') {
        g.add(APP.getSprocketPart(16, 0xEA8C15));
      } else if (kind === 'belt_v') {
        const loop = APP.sampleClosedBeltPoints(-24, 24, 14, 18, false, 0);
        const curve = new THREE.CatmullRomCurve3(loop.pts, true);
        const geom = APP.createTrapezoidVBeltGeometry(curve, 90, 6.2, 2.6, 3.8);
        g.add(new THREE.Mesh(geom, new THREE.MeshStandardMaterial({ color: 0x1E293B, roughness: 0.4, metalness: 0.25 })));
      } else if (kind === 'chain_loop') {
        for (let i = 0; i < 5; i++) {
          const lk = APP.instantiateScultaPart('chain_link');
          lk.position.set((i - 2) * 8.5, (i % 2) * 1.2, 0);
          g.add(lk);
        }
      } else if (kind === 'crank_part') {
        g.add(APP.instantiateScultaPart('rocker_crank_r18'));
      } else if (kind === 'conrod_part') {
        g.add(APP.instantiateScultaPart('ic_conrod'));
      } else if (kind === 'piston_out') {
        g.add(APP.instantiateScultaPart('ic_piston'));
      } else if (kind === 'rocker_out') {
        g.add(APP.instantiateScultaPart('rocker_arm'));
      } else {
        g.add(buildPillowBlockBearing3D(false));
        g.add(APP.instantiateScultaPart('shaft_unit'));
      }
      g.rotation.set(-0.52, 0.44, 0.16);
      return g;
    }

    const cache = {};
    imgs.forEach((img) => {
      const key = img.dataset.thumb3d;
      if (!cache[key]) {
        const model = buildThumbModel(key);
        tScene.add(model);
        const box = new THREE.Box3().setFromObject(model);
        const sphere = new THREE.Sphere();
        box.getBoundingSphere(sphere);
        const center = sphere.center;
        const radius = Math.max(8, sphere.radius);
        const dist = radius / Math.sin((tCam.fov * Math.PI) / 360) * 1.08;
        tCam.position.set(center.x, center.y - dist * 0.12, center.z + dist);
        tCam.lookAt(center);
        tCam.updateProjectionMatrix();

        APP.renderer.clear();
        APP.renderer.render(tScene, tCam);
        ctx.clearRect(0, 0, thumbSize, thumbSize);
        ctx.drawImage(APP.renderer.domElement, 0, 0, thumbSize, thumbSize);
        cache[key] = c2d.toDataURL('image/png');
        tScene.remove(model);
      }
      img.src = cache[key];
    });

    APP.renderer.setClearColor(prevClearColor, prevClearAlpha);
    APP.renderer.shadowMap.enabled = prevShadow;
    APP.syncCanvasSize();
  }

  // ==========================================================================
  // PHẦN IV: HỆ THỐNG GHI DANH HỌC SINH + 5 NHIỆM VỤ THANG 10 (+30% THƯỞNG) + ĐIỂM 3D BAY VỀ VÍ & GOOGLE SHEETS
  // ==========================================================================
  const QUEST_DEFS = [
    {
      id: 'q1_sgk',
      title: 'Nhiệm vụ 1: Khám phá mô hình & Xem Slide kiến thức SGK',
      desc: 'Quan sát mô hình chuyển động và bấm mở Bảng 5 Slide trình chiếu SGK để nắm vững kiến thức cốt lõi.',
      points: 2.0,
      isBonus: false,
      actionLabel: 'Mở Slide SGK',
      onAction: () => { if (window.CN8_OPEN_SGK_SLIDE) window.CN8_OPEN_SGK_SLIDE(0); }
    },
    {
      id: 'q2_ratio',
      title: 'Nhiệm vụ 2: Chỉnh tỉ số truyền giảm tốc i = 2,00',
      desc: 'Thay đổi đường kính bánh đai hoặc số răng bánh răng để đạt tỉ số truyền i = 2 (VD: D₂ = 80, D₁ = 40 hoặc Z₂ = 24, Z₁ = 12).',
      points: 2.0,
      isBonus: false,
      actionLabel: 'Đến Truyền đai',
      onAction: () => switchToLessonMode('belt')
    },
    {
      id: 'q3_assembly',
      title: 'Nhiệm vụ 3: Thực hành Tháo – Lắp đúng quy trình cơ khí',
      desc: 'Bấm "Tháo rời các chi tiết", sau đó tự kéo lắp Trục vào lỗ khuyết trước rồi lắp Bánh & Đai/Xích hoàn chỉnh.',
      points: 2.5,
      isBonus: false,
      actionLabel: 'Vào Tháo – Lắp',
      onAction: () => {
        switchToLessonMode('gears');
        document.getElementById('btn-explode').click();
      }
    },
    {
      id: 'q4_transform',
      title: 'Nhiệm vụ 4: Khảo sát 2 cơ cấu Biến đổi chuyển động',
      desc: 'Khám phá đủ cả 2 mô hình: Tay quay – con trượt (Động cơ đốt trong) và Tay quay – thanh lắc (Gạt mưa ô tô).',
      points: 3.5,
      isBonus: false,
      actionLabel: 'Xem Biến đổi CĐ',
      onAction: () => switchToLessonMode('engine')
    },
    {
      id: 'q5_creative',
      title: 'Nhiệm vụ 5 (Thưởng +30%): Kĩ sư Chế tạo Sáng tạo 3D',
      desc: 'Vào Chế độ Sáng tạo, lắp ghép một hệ cơ khí có từ 3 cụm linh kiện chuyển động trở lên trên Giá đỡ!',
      points: 3.0,
      isBonus: true,
      actionLabel: 'Mở Sáng tạo 3D',
      onAction: () => enterCreativeMode()
    }
  ];

  const STUDENT_STATE = {
    className: localStorage.getItem('CN8_B7_CLASS') || '',
    stt: Number(localStorage.getItem('CN8_B7_STT') || 0),
    studentName: localStorage.getItem('CN8_B7_NAME') || '',
    completed: JSON.parse(localStorage.getItem('CN8_B7_DONE') || '{}'),
    visitedModes: { belt: true },
    explodedOnce: false,
    manualReassembled: false,
    changedParamOnce: false,
    questModalEl: null
  };

  function switchToLessonMode(modeKey) {
    const APP = window.CN8_APP;
    if (!APP) return;
    if (STUDENT_STATE.questModalEl) STUDENT_STATE.questModalEl.classList.remove('open');
    if (APP.STATE.creativeMode) exitCreativeMode(false, true);
    const btn = document.querySelector(`.nav-item[data-mode="${modeKey}"]`);
    if (btn) btn.click();
  }

  function calcScores() {
    let base = 0;
    let bonus = 0;
    let doneCount = 0;
    for (const q of QUEST_DEFS) {
      if (STUDENT_STATE.completed[q.id]) {
        doneCount++;
        if (q.isBonus) bonus += q.points;
        else base += q.points;
      }
    }
    return {
      base: Number(base.toFixed(1)),
      bonus: Number(bonus.toFixed(1)),
      total: Number((base + bonus).toFixed(1)),
      doneCount
    };
  }

  function updateWalletAndQuestUI() {
    const sc = calcScores();
    const walletScoreEl = document.getElementById('wallet-score-text');
    const walletNameEl = document.getElementById('wallet-student-short');
    const sbBadge = document.getElementById('sidebar-quest-badge');
    const sbStatus = document.getElementById('sidebar-quest-status');

    const bonusTxt = sc.bonus > 0 ? ` (+${sc.bonus}đ)` : '';
    if (walletScoreEl) walletScoreEl.textContent = `${sc.base.toFixed(1)}/10đ${bonusTxt}`;
    if (walletNameEl) {
      if (STUDENT_STATE.studentName) {
        const parts = STUDENT_STATE.studentName.split(' ');
        const shortName = parts.slice(-2).join(' ');
        walletNameEl.textContent = `${STUDENT_STATE.className} · ${shortName}`;
      } else {
        walletNameEl.textContent = 'Ghi danh Lớp';
      }
    }
    if (sbBadge) sbBadge.textContent = `${sc.doneCount}/5`;
    if (sbStatus) {
      sbStatus.textContent = STUDENT_STATE.studentName
        ? `${STUDENT_STATE.className} – ${STUDENT_STATE.studentName}: ${sc.base}/10đ${bonusTxt}`
        : `Đã đạt ${sc.base}/10đ${bonusTxt} · Bấm ghi danh lưu điểm`;
    }
  }

  // Hiệu ứng Huy hiệu Điểm Vàng 3D bật nổi giữa màn hình và trôi về Ví Điểm bên tay phải
  function spawnFloating3DReward(pointsText) {
    const walletBtn = document.getElementById('score-wallet-btn');
    const coin = document.createElement('div');
    coin.className = 'floating-coin-3d';
    coin.textContent = pointsText;
    const startX = window.innerWidth * 0.5;
    const startY = window.innerHeight * 0.46;
    coin.style.left = `${startX}px`;
    coin.style.top = `${startY}px`;
    document.body.appendChild(coin);

    // Pha 1: Bật nổi 3D rực rỡ giữa màn hình
    requestAnimationFrame(() => {
      coin.style.opacity = '1';
      coin.style.transform = 'translate(-50%, -50%) perspective(500px) rotateY(0deg) scale(1.14)';
    });

    // Pha 2: Trôi mượt về phía bên phải chui gọn vào Ví Điểm
    setTimeout(() => {
      let targetX = window.innerWidth - 90;
      let targetY = 36;
      if (walletBtn) {
        const r = walletBtn.getBoundingClientRect();
        if (r.width > 0) {
          targetX = r.left + r.width * 0.5;
          targetY = r.top + r.height * 0.5;
        }
      }
      coin.style.left = `${targetX}px`;
      coin.style.top = `${targetY}px`;
      coin.style.transform = 'translate(-50%, -50%) perspective(500px) rotateY(25deg) scale(0.26)';
      coin.style.opacity = '0.2';
    }, 780);

    setTimeout(() => {
      if (coin.parentNode) coin.parentNode.removeChild(coin);
      if (walletBtn) {
        walletBtn.classList.add('wallet-hit');
        setTimeout(() => walletBtn.classList.remove('wallet-hit'), 520);
      }
      updateWalletAndQuestUI();
    }, 1720);
  }

  function syncScoreToCloudAndSheets() {
    if (!STUDENT_STATE.className || !STUDENT_STATE.studentName) return;
    const sc = calcScores();
    const payload = {
      timestamp: new Date().toLocaleString('vi-VN'),
      isoTime: new Date().toISOString(),
      className: STUDENT_STATE.className,
      stt: STUDENT_STATE.stt,
      studentName: STUDENT_STATE.studentName,
      baseScore: sc.base,
      bonusScore: sc.bonus,
      totalScore: sc.total,
      q1: STUDENT_STATE.completed.q1_sgk ? 2.0 : 0,
      q2: STUDENT_STATE.completed.q2_ratio ? 2.0 : 0,
      q3: STUDENT_STATE.completed.q3_assembly ? 2.5 : 0,
      q4: STUDENT_STATE.completed.q4_transform ? 3.5 : 0,
      q5: STUDENT_STATE.completed.q5_creative ? 3.0 : 0,
      spreadsheetId: GSHEET_ID,
      lesson: 'CN8 - Bài 7: Truyền và biến đổi chuyển động'
    };

    // 1. Lưu trực tiếp thời gian thực lên Cloud D1 (tự động đồng bộ sang Google Sheets qua IMPORTDATA)
    fetch(`${CLOUD_SCORE_API}/api/score`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(payload)
    }).catch(() => {});

    // 2. Đồng bộ trực tiếp sang Google Apps Script Webhook (nếu cấu hình bổ sung)
    const gasUrl = localStorage.getItem('CN8_B7_GAS_URL') || DEFAULT_GAS_WEBHOOK;
    if (gasUrl) {
      fetch(gasUrl, {
        method: 'POST',
        mode: 'no-cors',
        headers: { 'Content-Type': 'text/plain;charset=utf-8' },
        body: JSON.stringify(payload)
      }).catch(() => {});
    }
  }

  function completeQuest(questId) {
    if (STUDENT_STATE.completed[questId]) return;
    const q = QUEST_DEFS.find((x) => x.id === questId);
    if (!q) return;

    STUDENT_STATE.completed[questId] = true;
    localStorage.setItem('CN8_B7_DONE', JSON.stringify(STUDENT_STATE.completed));

    const label = q.isBonus ? `+${q.points.toFixed(1)} ĐIỂM THƯỞNG!` : `+${q.points.toFixed(1)} ĐIỂM!`;
    spawnFloating3DReward(label);
    if (window.CN8_APP) {
      window.CN8_APP.showAssemblyToast(`Hoàn thành ${q.title} (${label})`, 'success');
    }
    syncScoreToCloudAndSheets();
    if (STUDENT_STATE.questModalEl && STUDENT_STATE.questModalEl.classList.contains('open')) {
      renderQuestModalBody();
    }
  }

  function markQuestEvent(evType) {
    const APP = window.CN8_APP;
    if (!APP) return;
    const st = APP.STATE;

    if (evType === 'opened_sgk') {
      completeQuest('q1_sgk');
    }
    if (evType === 'mode_changed') {
      STUDENT_STATE.visitedModes[st.mode] = true;
      if (STUDENT_STATE.visitedModes.engine && STUDENT_STATE.visitedModes.rocker) {
        completeQuest('q4_transform');
      }
    }
    if (evType === 'param_changed') {
      STUDENT_STATE.changedParamOnce = true;
      let ratio = 0;
      if (st.mode === 'belt') ratio = st.beltD2 / st.beltD1;
      else if (st.mode === 'gears') ratio = st.gearZ2 / st.gearZ1;
      else if (st.mode === 'chain') ratio = st.chainZ2 / st.chainZ1;
      if (Math.abs(ratio - 2.0) < 0.02 || st.beltType === 'compare') {
        completeQuest('q2_ratio');
      }
    }
    if (evType === 'exploded') {
      STUDENT_STATE.explodedOnce = true;
    }
    if (evType === 'manual_snap_done' && STUDENT_STATE.explodedOnce && APP.areAllPartsAssembled()) {
      completeQuest('q3_assembly');
    }
    if (evType === 'creative_updated') {
      const movingNodes = CR.nodes.filter((n) => Math.abs(n.omega || 0) > 1e-4);
      if (movingNodes.length >= 3 || (movingNodes.length >= 2 && CR.nodes.some((n) => n.attachment))) {
        completeQuest('q5_creative');
      }
    }
  }

  function renderQuestModalBody() {
    const modal = STUDENT_STATE.questModalEl;
    if (!modal) return;
    const body = modal.querySelector('#quest-modal-body');
    if (!body) return;

    const roster = window.CN8_STUDENT_ROSTER || {};
    const taught = window.CN8_TAUGHT_CLASSES || ['8A1', '8A5', '8A6', '8A7'];
    const classes = Object.keys(roster);
    const selClass = STUDENT_STATE.className || taught[0] || classes[0] || '8A5';
    const students = roster[selClass] || [];
    const sc = calcScores();

    body.innerHTML = `
      <div class="roster-bar">
        <div class="roster-field">
          <label for="sel-student-class">1. Chọn Lớp học</label>
          <select id="sel-student-class" class="roster-select">
            ${classes.map((c) => `
              <option value="${c}" ${c === selClass ? 'selected' : ''}>
                Lớp ${c}${taught.includes(c) ? ' (Thầy Hùng dạy)' : ''}
              </option>
            `).join('')}
          </select>
        </div>
        <div class="roster-field">
          <label for="sel-student-name">2. Chọn Họ và tên Học sinh (Sổ điểm Khối 8)</label>
          <select id="sel-student-name" class="roster-select">
            <option value="">-- Chọn đúng họ tên của em (${students.length} HS) --</option>
            ${students.map((s) => `
              <option value="${s.stt}|${s.name}" ${s.name === STUDENT_STATE.studentName ? 'selected' : ''}>
                ${String(s.stt).padStart(2, '0')}. ${s.name}
              </option>
            `).join('')}
          </select>
        </div>
        <button type="button" class="action-btn primary" id="btn-save-roster" style="height:38px; padding:0 16px;">
          <span>Vào làm bài &amp; Lưu điểm</span>
        </button>
      </div>

      <div style="display:flex; align-items:center; justify-content:space-between; flex-wrap:wrap; gap:8px; background:#F0FDF4; border:1.5px solid #86EFAC; border-radius:13px; padding:10px 14px;">
        <div style="font-size:13.5px; font-weight:800; color:#166534;">
          ${STUDENT_STATE.studentName
            ? `Học sinh: <b>${STUDENT_STATE.className} – ${STUDENT_STATE.studentName}</b> · Điểm chuẩn: <b>${sc.base}/10đ</b> · Thưởng: <b>+${sc.bonus}đ</b>`
            : 'Hãy chọn Lớp và Họ tên ở trên để gửi điểm thực hành về cho Thầy!'}
        </div>
        <div style="display:flex; gap:6px; flex-wrap:wrap;">
          <button type="button" class="mini-btn" id="btn-send-score-teacher" style="font-size:12.5px; padding:6px 14px; background:#2563EB; color:#FFFFFF; border-color:#1D4ED8; font-weight:800;">
            <span>Gửi điểm đạt được về cho Thầy</span>
          </button>
        </div>
      </div>

      <div class="quest-list">
        ${QUEST_DEFS.map((q) => {
          const isDone = Boolean(STUDENT_STATE.completed[q.id]);
          return `
            <div class="quest-item ${q.isBonus ? 'bonus' : ''} ${isDone ? 'done' : ''}">
              <div style="display:flex; flex-direction:column; gap:3px;">
                <strong style="font-size:13.8px; color:#0F172A;">
                  ${isDone ? '✓ ' : ''}${q.title}
                </strong>
                <span style="font-size:12px; color:#475569;">${q.desc}</span>
              </div>
              <div style="display:flex; align-items:center; gap:8px; flex-shrink:0;">
                <span class="quest-pts-pill" style="background:${isDone ? '#10B981' : (q.isBonus ? '#E9D5FF' : '#FEF3C7')}; color:${isDone ? '#FFFFFF' : (q.isBonus ? '#6B21A8' : '#B45309')};">
                  ${q.isBonus ? `+${q.points}đ Thưởng` : `${q.points} điểm`}
                </span>
                ${!isDone ? `<button type="button" class="mini-btn" data-quest-go="${q.id}">${q.actionLabel} →</button>` : ''}
              </div>
            </div>
          `;
        }).join('')}
      </div>
    `;

    const clsSel = body.querySelector('#sel-student-class');
    const nameSel = body.querySelector('#sel-student-name');
    clsSel.addEventListener('change', () => {
      STUDENT_STATE.className = clsSel.value;
      STUDENT_STATE.studentName = '';
      STUDENT_STATE.stt = 0;
      renderQuestModalBody();
    });

    body.querySelector('#btn-save-roster').addEventListener('click', () => {
      const cVal = clsSel.value;
      const nVal = nameSel.value;
      if (!nVal) {
        if (window.CN8_APP) window.CN8_APP.showAssemblyToast('Em hãy chọn đúng Họ và tên của mình trong danh sách lớp nhé!', 'warn');
        return;
      }
      const [sttStr, fullName] = nVal.split('|');
      STUDENT_STATE.className = cVal;
      STUDENT_STATE.stt = Number(sttStr) || 0;
      STUDENT_STATE.studentName = fullName;
      localStorage.setItem('CN8_B7_CLASS', cVal);
      localStorage.setItem('CN8_B7_STT', String(STUDENT_STATE.stt));
      localStorage.setItem('CN8_B7_NAME', fullName);
      updateWalletAndQuestUI();
      syncScoreToCloudAndSheets();
      renderQuestModalBody();
      if (window.CN8_APP) {
        window.CN8_APP.showAssemblyToast(`Đã ghi danh: ${cVal} – ${fullName}! Điểm thực hành sẽ tự động gửi về cho Thầy.`, 'success');
      }
      setTimeout(() => {
        if (STUDENT_STATE.questModalEl) STUDENT_STATE.questModalEl.classList.remove('open');
      }, 450);
    });

    body.querySelectorAll('[data-quest-go]').forEach((b) => {
      b.addEventListener('click', () => {
        const q = QUEST_DEFS.find((x) => x.id === b.dataset.questGo);
        if (q && q.onAction) q.onAction();
      });
    });

    const btnSendTeacher = body.querySelector('#btn-send-score-teacher');
    if (btnSendTeacher) {
      btnSendTeacher.addEventListener('click', () => {
        if (!STUDENT_STATE.studentName) {
          if (window.CN8_APP) window.CN8_APP.showAssemblyToast('Em hãy chọn đúng Lớp và Họ tên ở trên trước khi gửi điểm về cho Thầy!', 'warn');
          return;
        }
        syncScoreToCloudAndSheets();
        if (window.CN8_APP) window.CN8_APP.showAssemblyToast(`Đã gửi điểm đạt được của ${STUDENT_STATE.className} – ${STUDENT_STATE.studentName} về cho Thầy!`, 'success');
      });
    }
  }

  function initQuestAndWalletSystem() {
    const modal = document.createElement('div');
    modal.className = 'quest-modal-overlay';
    modal.id = 'quest-modal-overlay';
    modal.innerHTML = `
      <div class="quest-modal-box" role="dialog" aria-modal="true" aria-labelledby="quest-modal-title">
        <div class="quest-modal-head">
          <div style="display:flex; align-items:center; gap:10px;">
            <span class="nav-badge" style="background:#F59E0B; color:#FFFFFF;">
              <svg width="21" height="21" viewBox="0 0 256 256" fill="currentColor"><path d="M216,72H56a8,8,0,0,1,0-16H192a8,8,0,0,0,0-16H56A24,24,0,0,0,32,64V192a24,24,0,0,0,24,24H216a16,16,0,0,0,16-16V88A16,16,0,0,0,216,72Zm-48,80a12,12,0,1,1,12-12A12,12,0,0,1,168,152Z"/></svg>
            </span>
            <div>
              <h2 id="quest-modal-title" style="font-size:18px; font-weight:900; color:#78350F;">Ghi Danh Học Sinh &amp; 5 Nhiệm Vụ Tích Điểm (Thang 10 + 30% Thưởng)</h2>
              <p style="font-size:12px; color:#92400E;">Điểm hoàn thành sẽ bật nổi 3D bay vào Ví và đồng bộ về Thư mục "Điểm trên GitHub" của Thầy</p>
            </div>
          </div>
          <button type="button" class="sgk-modal-close" id="quest-modal-close" style="font-size:13.5px; padding:7px 14px;">Đóng</button>
        </div>
        <div class="quest-modal-body" id="quest-modal-body"></div>
      </div>
    `;
    document.body.appendChild(modal);
    STUDENT_STATE.questModalEl = modal;

    function openQuestModal() {
      renderQuestModalBody();
      modal.classList.add('open');
    }

    const wBtn = document.getElementById('score-wallet-btn');
    const lBtn = document.getElementById('btn-open-quests-left');
    if (wBtn) wBtn.addEventListener('click', openQuestModal);
    if (lBtn) lBtn.addEventListener('click', openQuestModal);
    modal.querySelector('#quest-modal-close').addEventListener('click', () => modal.classList.remove('open'));
    modal.addEventListener('click', (e) => { if (e.target === modal) modal.classList.remove('open'); });

    updateWalletAndQuestUI();

    const params = new URLSearchParams(window.location.search);
    if (params.get('register') === '1' && !STUDENT_STATE.studentName && params.get('embed') !== '1') {
      setTimeout(openQuestModal, 320);
    }
  }

  // ==========================================================================
  // PHẦN V: CHẾ ĐỘ SÁNG TẠO 3D (GIÁ ĐỠ 45 LỖ + ICON 3D + SỌT RÁC KÉO THẢ + NHẤN GIỮ 2 GIÂY CHỈNH CỠ)
  // ==========================================================================
  const MAX_CREATIVE_UNITS = 8;
  const BOARD_W = 324;
  const BOARD_H = 204;
  const GRID_STEP = 30;
  const TIER_Z = [0.0, 11.4];

  const CR = {
    initialized: false,
    nextId: 1,
    nodes: [],
    links: [],
    selectedNodeId: null,
    selectedTier: 0,
    pendingLinkTool: null,
    draggingNode: null,
    dragPointerId: null,
    dragOffsetXY: new THREE.Vector2(),
    boardGroup: null,
    nodesGroup: null,
    linksGroup: null,
    paletteDrag: null,
    trashEl: null,
    gearBadgeEl: null,
    floatingSizerEl: null,
    holdRingEl: null,
    holdTimer: null
  };

  function getWheelRadius(wheel) {
    if (!wheel) return 15;
    if (wheel.kind === 'pulley') return wheel.size * 0.5;
    return 1.5 * wheel.size;
  }

  function countCreativeUnits() {
    let total = 0;
    for (const n of CR.nodes) {
      total += Math.max(1, n.wheels.filter(Boolean).length);
      if (n.attachment) total += 1;
    }
    total += CR.links.length;
    return total;
  }

  function buildPillowBlockBearing3D(isMotor) {
    const g = new THREE.Group();
    const flange = new THREE.Mesh(
      new THREE.BoxGeometry(26, 15, 3.2),
      new THREE.MeshStandardMaterial({ color: isMotor ? 0x1D4ED8 : 0x475569, metalness: 0.65, roughness: 0.32 })
    );
    flange.position.set(0, 0, -0.1);
    flange.castShadow = true;
    flange.receiveShadow = true;
    g.add(flange);

    const housing = new THREE.Mesh(
      new THREE.CylinderGeometry(8.2, 9.0, 4.4, 24).rotateX(Math.PI / 2),
      new THREE.MeshStandardMaterial({ color: 0xCBD5E1, metalness: 0.82, roughness: 0.24 })
    );
    housing.position.set(0, 0, 1.0);
    g.add(housing);

    const boltGeom = new THREE.CylinderGeometry(2.1, 2.1, 2.8, 6).rotateX(Math.PI / 2);
    const boltMat = new THREE.MeshStandardMaterial({ color: 0xFACC15, metalness: 0.78, roughness: 0.25 });
    const b1 = new THREE.Mesh(boltGeom, boltMat);
    b1.position.set(-9.8, 0, 1.8);
    const b2 = new THREE.Mesh(boltGeom, boltMat);
    b2.position.set(9.8, 0, 1.8);
    g.add(b1, b2);
    return g;
  }

  function buildAttachment3D(att) {
    const root = new THREE.Group();
    const R = att.R || 16;
    const L = att.L || 64;
    const dirRad = ((att.angleDeg || 0) * Math.PI) / 180;
    const zPlane = 23.5;

    const post = new THREE.Mesh(
      new THREE.CylinderGeometry(4.2, 4.2, 16, 20).rotateX(Math.PI / 2),
      new THREE.MeshStandardMaterial({ color: 0x94A3B8, metalness: 0.85, roughness: 0.22 })
    );
    post.position.set(0, 0, 17);
    root.add(post);

    // 1. Tay quay
    const crankArm = new THREE.Group();
    crankArm.position.set(0, 0, zPlane);
    const bar = new THREE.Mesh(
      new THREE.BoxGeometry(R + 8, 7.2, 3.2),
      new THREE.MeshStandardMaterial({ color: 0x2563EB, metalness: 0.62, roughness: 0.28 })
    );
    bar.position.set(R * 0.5, 0, 0);
    bar.castShadow = true;
    crankArm.add(bar);
    const crankPin = new THREE.Mesh(
      new THREE.CylinderGeometry(2.8, 2.8, 6.2, 18).rotateX(Math.PI / 2),
      new THREE.MeshStandardMaterial({ color: 0xF8FAFC, metalness: 0.85, roughness: 0.2 })
    );
    crankPin.position.set(R, 0, 2.2);
    crankArm.add(crankPin);
    root.add(crankArm);

    if (att.kind === 'crank_only') {
      return {
        root,
        update(theta) { crankArm.rotation.z = theta; }
      };
    }

    // 2. Thanh truyền
    const rodGroup = new THREE.Group();
    rodGroup.position.set(R, 0, zPlane + 3.0);
    const rodMesh = new THREE.Mesh(
      new THREE.BoxGeometry(L, 5.4, 2.8),
      new THREE.MeshStandardMaterial({ color: 0x10B981, metalness: 0.55, roughness: 0.3 })
    );
    rodMesh.position.set(L * 0.5, 0, 0);
    rodMesh.castShadow = true;
    rodGroup.add(rodMesh);
    const eyeA = new THREE.Mesh(
      new THREE.CylinderGeometry(4.2, 4.2, 3.4, 18).rotateX(Math.PI / 2),
      new THREE.MeshStandardMaterial({ color: 0x059669, metalness: 0.6, roughness: 0.28 })
    );
    const eyeB = eyeA.clone();
    eyeB.position.set(L, 0, 0);
    rodGroup.add(eyeA, eyeB);
    root.add(rodGroup);

    if (att.kind === 'piston_out' || att.kind === 'conrod_only') {
      const guideGroup = new THREE.Group();
      guideGroup.rotation.z = dirRad;
      const railCenterDist = L;
      const railLen = 2 * R + 34;

      for (const sgn of [-1, 1]) {
        const leg = new THREE.Mesh(
          new THREE.BoxGeometry(8, 18, zPlane - 1),
          new THREE.MeshStandardMaterial({ color: 0x334155, metalness: 0.55, roughness: 0.4 })
        );
        leg.position.set(railCenterDist + sgn * (railLen * 0.38), 0, (zPlane - 1) * 0.5);
        guideGroup.add(leg);
      }
      const railWallMat = new THREE.MeshStandardMaterial({ color: 0x475569, metalness: 0.6, roughness: 0.35 });
      const wallTop = new THREE.Mesh(new THREE.BoxGeometry(railLen, 3.2, 11), railWallMat);
      wallTop.position.set(railCenterDist, 11.2, zPlane + 2.5);
      const wallBot = new THREE.Mesh(new THREE.BoxGeometry(railLen, 3.2, 11), railWallMat);
      wallBot.position.set(railCenterDist, -11.2, zPlane + 2.5);
      guideGroup.add(wallTop, wallBot);
      if (att.kind === 'piston_out') root.add(guideGroup);

      const sliderMesh = new THREE.Mesh(
        new THREE.BoxGeometry(20, 17.2, 9.5),
        new THREE.MeshStandardMaterial({ color: 0xEA580C, metalness: 0.48, roughness: 0.3 })
      );
      sliderMesh.castShadow = true;
      sliderMesh.visible = (att.kind === 'piston_out');
      root.add(sliderMesh);

      return {
        root,
        update(theta) {
          crankArm.rotation.z = theta;
          const ax = R * Math.cos(theta);
          const ay = R * Math.sin(theta);
          const ux = Math.cos(dirRad);
          const uy = Math.sin(dirRad);
          const along = ax * ux + ay * uy;
          const perp = -ax * uy + ay * ux;
          const sDist = along + Math.sqrt(Math.max(4, L * L - perp * perp));
          const bx = sDist * ux;
          const by = sDist * uy;
          rodGroup.position.set(ax, ay, zPlane + 3.0);
          rodGroup.rotation.z = Math.atan2(by - ay, bx - ax);
          sliderMesh.position.set(bx, by, zPlane + 3.0);
          sliderMesh.rotation.z = dirRad;
        }
      };
    } else {
      const ux = Math.cos(dirRad);
      const uy = Math.sin(dirRad);
      const pivotDist = Math.max(L + 8, 72);
      const px = pivotDist * ux;
      const py = pivotDist * uy;
      const rockerArmLen = 54;

      const pivotPost = new THREE.Mesh(
        new THREE.CylinderGeometry(5.5, 7.0, zPlane + 4, 22).rotateX(Math.PI / 2),
        new THREE.MeshStandardMaterial({ color: 0x475569, metalness: 0.65, roughness: 0.35 })
      );
      pivotPost.position.set(px, py, (zPlane + 4) * 0.5);
      root.add(pivotPost);

      const rockerGroup = new THREE.Group();
      rockerGroup.position.set(px, py, zPlane + 3.0);
      const blade = new THREE.Mesh(
        new THREE.BoxGeometry(rockerArmLen + 26, 6.4, 3.4),
        new THREE.MeshStandardMaterial({ color: 0xB9467B, metalness: 0.48, roughness: 0.3 })
      );
      blade.position.set((rockerArmLen + 26) * 0.5, 0, 0);
      blade.castShadow = true;
      rockerGroup.add(blade);
      root.add(rockerGroup);

      return {
        root,
        update(theta) {
          crankArm.rotation.z = theta;
          const ax = R * Math.cos(theta);
          const ay = R * Math.sin(theta);
          const dx = px - ax;
          const dy = py - ay;
          const d = Math.hypot(dx, dy) || 1e-5;
          const clampedD = Math.min(L + rockerArmLen - 0.5, Math.max(Math.abs(L - rockerArmLen) + 0.5, d));
          const aLen = (L * L - rockerArmLen * rockerArmLen + clampedD * clampedD) / (2 * clampedD);
          const hLen = Math.sqrt(Math.max(0, L * L - aLen * aLen));
          const xm = ax + aLen * (dx / d);
          const ym = ay + aLen * (dy / d);
          const bx = xm - hLen * (dy / d);
          const by = ym + hLen * (dx / d);
          rodGroup.position.set(ax, ay, zPlane + 3.0);
          rodGroup.rotation.z = Math.atan2(by - ay, bx - ax);
          rockerGroup.rotation.z = Math.atan2(by - py, bx - px);
        }
      };
    }
  }

  function createCreativeBoard3D() {
    const APP = window.CN8_APP;
    if (CR.boardGroup) APP.mechanismRoot.remove(CR.boardGroup);
    CR.boardGroup = new THREE.Group();
    APP.mechanismRoot.add(CR.boardGroup);

    const holes = [];
    for (let gx = -120; gx <= 120; gx += GRID_STEP) {
      for (let gy = -60; gy <= 60; gy += GRID_STEP) {
        holes.push({ x: gx, y: gy, r: 4.5, isDriver: false });
      }
    }
    CR.boardGroup.add(APP.createBasePlate(BOARD_W, BOARD_H, -0.8, holes));

    const footGeom = new THREE.CylinderGeometry(9, 10.5, 10, 22).rotateX(Math.PI / 2);
    const footMat = new THREE.MeshStandardMaterial({ color: 0x0F172A, roughness: 0.75, metalness: 0.2 });
    for (const [fx, fy] of [[-144, -84], [144, -84], [-144, 84], [144, 84]]) {
      const f = new THREE.Mesh(footGeom, footMat);
      f.position.set(fx, fy, -14);
      CR.boardGroup.add(f);
    }

    CR.nodesGroup = new THREE.Group();
    CR.linksGroup = new THREE.Group();
    CR.boardGroup.add(CR.nodesGroup);
    CR.boardGroup.add(CR.linksGroup);
  }

  function rebuildNodeVisual(node) {
    const APP = window.CN8_APP;
    if (!CR.nodesGroup) return;
    if (node.group) CR.nodesGroup.remove(node.group);

    const group = new THREE.Group();
    group.position.set(node.x, node.y, 0);
    group.add(buildPillowBlockBearing3D(node.isMotor));
    if (node.isMotor) group.add(APP.createDriverUnderMotor3D(0, 0, -0.8));

    const shaft = APP.instantiateScultaPart('shaft_unit');
    if (node.wheels[1] || node.attachment) shaft.scale.set(1, 1, 1.85);
    group.add(shaft);

    const rotGroup = new THREE.Group();
    group.add(rotGroup);

    let maxWheelR = 14;
    for (let t = 0; t < 2; t++) {
      const w = node.wheels[t];
      if (!w) continue;
      const tint = node.isMotor
        ? 0x1A73E8
        : (t === 1 ? 0x7C3AED : (w.kind === 'pulley' ? 0xEA8C15 : 0xEA8C15));
      let mesh;
      if (w.kind === 'gear') mesh = APP.getGearPart(w.size, tint);
      else if (w.kind === 'pulley') mesh = APP.getPulleyPart(w.size, tint);
      else mesh = APP.getSprocketPart(w.size, tint);

      mesh.position.z = TIER_Z[t];
      mesh.traverse((c) => {
        if (c.isMesh) {
          c.userData.crNodeId = node.id;
          c.userData.crTier = t;
        }
      });
      rotGroup.add(mesh);
      maxWheelR = Math.max(maxWheelR, getWheelRadius(w));
    }

    if (node.isMotor && !node.attachment) {
      const topZ = node.wheels[1] ? 11.4 : 0;
      const crankHolder = new THREE.Group();
      crankHolder.position.z = topZ;
      APP.attachDriverHandCrank3D(crankHolder, maxWheelR, false);
      rotGroup.add(crankHolder);
    }

    node.attRig = null;
    if (node.attachment) {
      node.attRig = buildAttachment3D(node.attachment);
      group.add(node.attRig.root);
    }

    node.maxWheelR = maxWheelR;
    const ringGeom = new THREE.RingGeometry(maxWheelR + 4.5, maxWheelR + 7.5, 48);
    const ringMat = new THREE.MeshBasicMaterial({
      color: 0x7C3AED,
      side: THREE.DoubleSide,
      transparent: true,
      opacity: 0.88,
      depthTest: false
    });
    const selectRing = new THREE.Mesh(ringGeom, ringMat);
    selectRing.position.z = 1.2;
    selectRing.renderOrder = 25;
    selectRing.visible = (CR.selectedNodeId === node.id);
    group.add(selectRing);

    group.traverse((c) => {
      if (c.isMesh && c !== selectRing) {
        c.userData.crNodeId = node.id;
        if (typeof c.userData.crTier !== 'number') c.userData.crTier = 0;
      }
    });

    node.group = group;
    node.rotGroup = rotGroup;
    node.selectRing = selectRing;
    CR.nodesGroup.add(group);
  }

  function rebuildAllLinks3D() {
    const APP = window.CN8_APP;
    if (!CR.linksGroup) return;
    while (CR.linksGroup.children.length > 0) CR.linksGroup.remove(CR.linksGroup.children[0]);

    CR.links = CR.links.filter((lnk) => {
      const nA = CR.nodes.find((n) => n.id === lnk.nodeAId);
      const nB = CR.nodes.find((n) => n.id === lnk.nodeBId);
      if (!nA || !nB || nA === nB) return false;
      const wA = nA.wheels[lnk.tier];
      const wB = nB.wheels[lnk.tier];
      if (!wA || !wB) return false;
      if (lnk.type === 'chain' && (wA.kind !== 'sprocket' || wB.kind !== 'sprocket')) return false;
      if (lnk.type !== 'chain' && (wA.kind !== 'pulley' || wB.kind !== 'pulley')) return false;
      return true;
    });

    for (const lnk of CR.links) {
      const nA = CR.nodes.find((n) => n.id === lnk.nodeAId);
      const nB = CR.nodes.find((n) => n.id === lnk.nodeBId);
      const wA = nA.wheels[lnk.tier];
      const wB = nB.wheels[lnk.tier];
      const dx = nB.x - nA.x;
      const dy = nB.y - nA.y;
      const dist = Math.hypot(dx, dy);
      if (dist < 18) continue;

      const ang = Math.atan2(dy, dx);
      const rA = getWheelRadius(wA) + (lnk.type === 'chain' ? 0.4 : -0.55);
      const rB = getWheelRadius(wB) + (lnk.type === 'chain' ? 0.4 : -0.55);
      const zMid = TIER_Z[lnk.tier] + 5.0;
      const isCrossed = (lnk.type === 'belt_crossed');

      const holder = new THREE.Group();
      holder.position.set(nA.x, nA.y, 0);
      holder.rotation.z = ang;

      const loop = APP.sampleClosedBeltPoints(0, dist, rA, rB, isCrossed, zMid);
      lnk.loop = loop;
      lnk.rA = rA;
      lnk.markers = [];

      if (lnk.type === 'chain') {
        const count = Math.max(14, Math.round(loop.totalLength / (Math.PI * 3.0)));
        for (let i = 0; i < count; i++) {
          const m = APP.instantiateScultaPart('chain_link');
          if (i % 2 === 1) m.scale.set(0.96, 0.88, 0.84);
          holder.add(m);
          lnk.markers.push(m);
        }
      } else {
        const curve = new THREE.CatmullRomCurve3(loop.pts, true, 'centripetal', 0.15);
        const beltGeom = APP.createTrapezoidVBeltGeometry(curve, 180, 6.8, 2.8, 4.0);
        const beltMat = new THREE.MeshStandardMaterial({
          color: isCrossed ? 0x4C1D95 : 0x334155,
          roughness: 0.42,
          metalness: 0.24
        });
        const beltMesh = new THREE.Mesh(beltGeom, beltMat);
        beltMesh.castShadow = true;
        holder.add(beltMesh);

        const markerCount = Math.max(10, Math.round(loop.totalLength / 28));
        const mGeom = new THREE.BoxGeometry(3.6, 4.3, 7.1);
        const mMat = new THREE.MeshStandardMaterial({ color: 0xFACC15, roughness: 0.3, metalness: 0.22 });
        for (let i = 0; i < markerCount; i++) {
          const mk = new THREE.Mesh(mGeom, mMat);
          holder.add(mk);
          lnk.markers.push(mk);
        }
      }
      lnk.group = holder;
      CR.linksGroup.add(holder);
    }
  }

  function snapNodePosition(node, rawX, rawY) {
    let x = Math.max(-136, Math.min(136, rawX));
    let y = Math.max(-74, Math.min(74, rawY));

    for (let t = 0; t < 2; t++) {
      const myW = node.wheels[t];
      if (!myW || myW.kind !== 'gear') continue;
      const rMy = getWheelRadius(myW);
      let bestOther = null;
      let bestErr = 18.0;

      for (const other of CR.nodes) {
        if (other.id === node.id) continue;
        const oW = other.wheels[t];
        if (!oW || oW.kind !== 'gear') continue;
        const targetDist = rMy + getWheelRadius(oW) + 0.3;
        const curDist = Math.hypot(x - other.x, y - other.y);
        const err = Math.abs(curDist - targetDist);
        if (err < bestErr) {
          bestErr = err;
          bestOther = { other, targetDist };
        }
      }

      if (bestOther) {
        let ang = Math.atan2(y - bestOther.other.y, x - bestOther.other.x);
        for (const sa of [0, Math.PI / 2, Math.PI, -Math.PI, -Math.PI / 2]) {
          if (Math.abs(ang - sa) < 0.14) { ang = sa; break; }
        }
        x = bestOther.other.x + bestOther.targetDist * Math.cos(ang);
        y = bestOther.other.y + bestOther.targetDist * Math.sin(ang);
        return { x: Math.max(-142, Math.min(142, x)), y: Math.max(-78, Math.min(78, y)), meshed: true };
      }
    }

    const gx = Math.round(x / GRID_STEP) * GRID_STEP;
    const gy = Math.round(y / GRID_STEP) * GRID_STEP;
    if (Math.hypot(x - gx, y - gy) < 9.5 && Math.abs(gx) <= 120 && Math.abs(gy) <= 60) {
      const occupied = CR.nodes.some((o) => o.id !== node.id && Math.hypot(o.x - gx, o.y - gy) < 16);
      if (!occupied) { x = gx; y = gy; }
    }

    for (const other of CR.nodes) {
      if (other.id === node.id) continue;
      const dx = x - other.x;
      const dy = y - other.y;
      const d = Math.hypot(dx, dy);
      if (d < 24) {
        const pushAng = d < 0.1 ? 0 : Math.atan2(dy, dx);
        x = other.x + 26 * Math.cos(pushAng);
        y = other.y + 26 * Math.sin(pushAng);
      }
    }
    return { x, y, meshed: false };
  }

  function solveAndStepKinematics() {
    const APP = window.CN8_APP;
    if (!APP) return;
    const baseOmega = (APP.STATE.rpm1 / 60) * Math.PI * 2 * APP.STATE.dir;
    const baseTheta = APP.STATE.theta1;

    const visited = new Set();
    const queue = [];

    for (const n of CR.nodes) {
      if (n.isMotor) {
        n.omega = baseOmega;
        n.theta = baseTheta;
        visited.add(n.id);
        queue.push(n);
      } else {
        n.omega = 0;
        if (typeof n.theta !== 'number') n.theta = 0;
      }
    }

    while (queue.length > 0) {
      const cur = queue.shift();

      for (let t = 0; t < 2; t++) {
        const wA = cur.wheels[t];
        if (!wA || wA.kind !== 'gear') continue;
        const rA = getWheelRadius(wA);
        for (const nb of CR.nodes) {
          if (visited.has(nb.id)) continue;
          const wB = nb.wheels[t];
          if (!wB || wB.kind !== 'gear') continue;
          const rB = getWheelRadius(wB);
          const dist = Math.hypot(nb.x - cur.x, nb.y - cur.y);
          if (Math.abs(dist - (rA + rB)) < 4.2) {
            const ratio = wA.size / wB.size;
            const phi = Math.atan2(nb.y - cur.y, nb.x - cur.x);
            nb.omega = -cur.omega * ratio;
            nb.theta = phi + Math.PI - (cur.theta - phi) * ratio + (Math.PI / wB.size);
            visited.add(nb.id);
            queue.push(nb);
          }
        }
      }

      for (const lnk of CR.links) {
        let otherId = null;
        if (lnk.nodeAId === cur.id) otherId = lnk.nodeBId;
        else if (lnk.nodeBId === cur.id) otherId = lnk.nodeAId;
        if (!otherId || visited.has(otherId)) continue;
        const nb = CR.nodes.find((n) => n.id === otherId);
        if (!nb) continue;
        const wCur = cur.wheels[lnk.tier];
        const wNb = nb.wheels[lnk.tier];
        if (!wCur || !wNb) continue;
        const ratio = wCur.size / wNb.size;
        const sign = (lnk.type === 'belt_crossed') ? -1 : +1;
        nb.omega = sign * cur.omega * ratio;
        nb.theta = sign * cur.theta * ratio;
        visited.add(nb.id);
        queue.push(nb);
      }
    }

    for (const n of CR.nodes) {
      if (n.rotGroup) n.rotGroup.rotation.z = n.theta || 0;
      if (n.attRig) n.attRig.update(n.theta || 0);
    }

    for (const lnk of CR.links) {
      if (!lnk.loop || !lnk.markers || !lnk.markers.length) continue;
      const nA = CR.nodes.find((n) => n.id === lnk.nodeAId);
      if (!nA) continue;
      const travel = (nA.theta || 0) * (lnk.rA || 20);
      const count = lnk.markers.length;
      const spacing = lnk.loop.totalLength / count;
      for (let i = 0; i < count; i++) {
        const s = lnk.loop.sampleAtS(i * spacing + travel);
        lnk.markers[i].position.copy(s.pos);
        lnk.markers[i].rotation.z = Math.atan2(s.tan.y, s.tan.x);
      }
    }
  }

  function applyNodeWheelResize(node, tier, rawVal) {
    const wheel = node.wheels[tier];
    if (!wheel) return;
    const minV = wheel.kind === 'pulley' ? 24 : 8;
    const maxV = wheel.kind === 'pulley' ? 140 : 64;
    const next = Math.max(minV, Math.min(maxV, Math.round(rawVal)));
    if (!Number.isFinite(next)) return;
    const prevSize = wheel.size;
    wheel.size = next;

    if (wheel.kind === 'gear') {
      const oldR = 1.5 * prevSize;
      for (const other of CR.nodes) {
        if (other.id === node.id) continue;
        const oW = other.wheels[tier];
        if (!oW || oW.kind !== 'gear') continue;
        const oR = getWheelRadius(oW);
        const curDist = Math.hypot(node.x - other.x, node.y - other.y);
        if (Math.abs(curDist - (oldR + oR)) < 4.5 && !node.isMotor) {
          const ang = Math.atan2(node.y - other.y, node.x - other.x);
          const newDist = getWheelRadius(wheel) + oR + 0.3;
          node.x = other.x + newDist * Math.cos(ang);
          node.y = other.y + newDist * Math.sin(ang);
          break;
        }
      }
    }
    rebuildNodeVisual(node);
    rebuildAllLinks3D();
    solveAndStepKinematics();
    syncSelectionVisuals();
  }

  // Hộp nổi tùy chỉnh kích thước ngay cạnh linh kiện trên bàn 3D (mở khi nhấn giữ 2s hoặc bấm nút ⚙/+)
  function openFloatingSizerForSelected() {
    const APP = window.CN8_APP;
    if (!APP || !CR.floatingSizerEl) return;
    const node = CR.nodes.find((n) => n.id === CR.selectedNodeId);
    if (!node) return;

    let tier = CR.selectedTier;
    if (!node.wheels[tier] && node.wheels[0]) tier = 0;
    else if (!node.wheels[tier] && node.wheels[1]) tier = 1;
    const wheel = node.wheels[tier];

    const rect = APP.renderer.domElement.getBoundingClientRect();
    tmpProjVec.set(node.x, node.y, 12).project(APP.camera);
    const sx = (tmpProjVec.x * 0.5 + 0.5) * rect.width;
    const sy = (-tmpProjVec.y * 0.5 + 0.5) * rect.height;

    CR.floatingSizerEl.style.left = `${Math.max(16, Math.min(rect.width - 266, sx + 22))}px`;
    CR.floatingSizerEl.style.top = `${Math.max(66, Math.min(rect.height - 210, sy - 40))}px`;

    let html = `
      <div style="display:flex; align-items:center; justify-content:space-between; gap:8px;">
        <strong style="font-size:13px; color:#1E3A8A;">Tùy chỉnh kích thước #${node.id}</strong>
        <button type="button" class="popover-close" id="cr-float-close">Đóng</button>
      </div>
    `;

    if (wheel) {
      const isPulley = wheel.kind === 'pulley';
      const step = isPulley ? 10 : 4;
      const presets = isPulley ? [30, 40, 60, 80, 100] : [12, 16, 20, 24, 36, 48];
      html += `
        <div style="font-size:11.5px; font-weight:700; color:#475569;">
          ${isPulley ? 'Đường kính bánh đai D (mm):' : 'Số răng Z (răng):'}
        </div>
        <div class="sizer-step-row">
          <button type="button" class="sizer-pm-btn" id="fl-btn-minus">−</button>
          <input type="number" class="cr-num-input" id="fl-inp-size" value="${wheel.size}" style="flex:1;" />
          <button type="button" class="sizer-pm-btn" id="fl-btn-plus">+</button>
        </div>
        <div class="cr-mini-chips">
          ${presets.map((p) => `<button type="button" class="cr-mini-chip ${p === wheel.size ? 'active' : ''}" data-fl-preset="${p}">${p}</button>`).join('')}
        </div>
      `;
    }

    if (node.attachment) {
      html += `
        <div style="font-size:11.5px; font-weight:700; color:#9A3412; margin-top:2px;">
          Tay quay R = ${node.attachment.R} mm · Thanh truyền L = ${node.attachment.L} mm
        </div>
        <div class="sizer-step-row">
          <span style="font-size:11.5px; font-weight:700;">Bán kính R:</span>
          <input type="number" class="cr-num-input" id="fl-inp-r" min="10" max="26" value="${node.attachment.R}" />
        </div>
      `;
    }

    CR.floatingSizerEl.innerHTML = html;
    CR.floatingSizerEl.classList.add('open');

    CR.floatingSizerEl.querySelector('#cr-float-close').addEventListener('click', () => {
      CR.floatingSizerEl.classList.remove('open');
    });

    if (wheel) {
      const step = wheel.kind === 'pulley' ? 10 : 4;
      const inp = CR.floatingSizerEl.querySelector('#fl-inp-size');
      CR.floatingSizerEl.querySelector('#fl-btn-minus').addEventListener('click', () => {
        applyNodeWheelResize(node, tier, wheel.size - step);
        openFloatingSizerForSelected();
      });
      CR.floatingSizerEl.querySelector('#fl-btn-plus').addEventListener('click', () => {
        applyNodeWheelResize(node, tier, wheel.size + step);
        openFloatingSizerForSelected();
      });
      inp.addEventListener('change', () => {
        applyNodeWheelResize(node, tier, Number(inp.value));
        openFloatingSizerForSelected();
      });
      CR.floatingSizerEl.querySelectorAll('[data-fl-preset]').forEach((b) => {
        b.addEventListener('click', () => {
          applyNodeWheelResize(node, tier, Number(b.dataset.flPreset));
          openFloatingSizerForSelected();
        });
      });
    }

    const inpR = CR.floatingSizerEl.querySelector('#fl-inp-r');
    if (inpR && node.attachment) {
      inpR.addEventListener('change', () => {
        node.attachment.R = Math.max(10, Math.min(26, Math.round(Number(inpR.value) || 16)));
        rebuildNodeVisual(node);
        solveAndStepKinematics();
        syncSelectionVisuals();
        openFloatingSizerForSelected();
      });
    }
  }

  function updateFloatingGearBadgePosition() {
    const APP = window.CN8_APP;
    if (!APP || !CR.gearBadgeEl) return;
    if (!APP.STATE.creativeMode || !CR.selectedNodeId || CR.draggingNode) {
      CR.gearBadgeEl.style.display = 'none';
      return;
    }
    const node = CR.nodes.find((n) => n.id === CR.selectedNodeId);
    if (!node) {
      CR.gearBadgeEl.style.display = 'none';
      return;
    }
    const rect = APP.renderer.domElement.getBoundingClientRect();
    const r = (node.maxWheelR || 18) + 8;
    tmpProjVec.set(node.x + r * 0.75, node.y + r * 0.75, 12).project(APP.camera);
    if (tmpProjVec.z > 1) {
      CR.gearBadgeEl.style.display = 'none';
      return;
    }
    CR.gearBadgeEl.style.display = 'inline-flex';
    CR.gearBadgeEl.style.left = `${(tmpProjVec.x * 0.5 + 0.5) * rect.width}px`;
    CR.gearBadgeEl.style.top = `${(-tmpProjVec.y * 0.5 + 0.5) * rect.height}px`;
  }

  function syncSelectionVisuals() {
    for (const n of CR.nodes) {
      if (n.selectRing) n.selectRing.visible = (n.id === CR.selectedNodeId);
    }
    const counterEl = document.getElementById('cr-part-counter');
    if (counterEl) {
      counterEl.textContent = `${Math.min(MAX_CREATIVE_UNITS, countCreativeUnits())} / ${MAX_CREATIVE_UNITS} cụm`;
    }
    renderSelectedConfigPanel();
    updateCreativeHud();
    markQuestEvent('creative_updated');
  }

  function renderSelectedConfigPanel() {
    const titleEl = document.getElementById('cr-sel-title');
    const rpmEl = document.getElementById('cr-sel-rpm');
    const bodyEl = document.getElementById('cr-config-body');
    if (!titleEl || !bodyEl) return;

    const node = CR.nodes.find((n) => n.id === CR.selectedNodeId);
    if (!node) {
      titleEl.textContent = 'Chạm hoặc giữ 2s trên linh kiện';
      if (rpmEl) rpmEl.textContent = '--';
      bodyEl.innerHTML = 'Nhấn giữ 2 giây trên linh kiện (hoặc bấm nút ⚙) để chỉnh kích thước; kéo thả vào Sọt rác để xóa.';
      return;
    }

    const rpmVal = Math.abs((node.omega || 0) * 60 / (2 * Math.PI));
    if (rpmEl) rpmEl.textContent = `${rpmVal.toFixed(1)} v/p`;

    let activeTier = CR.selectedTier;
    if (!node.wheels[activeTier] && node.wheels[0]) activeTier = 0;
    else if (!node.wheels[activeTier] && node.wheels[1]) activeTier = 1;
    const wheel = node.wheels[activeTier];

    titleEl.textContent = node.isMotor ? `Nguồn dẫn #${node.id}` : `Cụm trục #${node.id}`;
    let html = `
      <div class="cr-config-row">
        <span>Nguồn phát động lực:</span>
        <button type="button" class="cr-mini-chip ${node.isMotor ? 'active' : ''}" id="cr-cfg-toggle-motor">
          ${node.isMotor ? 'Đang là Bánh/Trục Dẫn' : 'Đặt làm Bánh/Trục Dẫn'}
        </button>
      </div>
    `;

    if (wheel) {
      const label = wheel.kind === 'pulley' ? 'Đường kính D (mm)' : 'Số răng Z (răng)';
      html += `
        <div class="cr-config-row">
          <label for="cr-inp-wheel-size">${label}:</label>
          <input type="number" class="cr-num-input" id="cr-inp-wheel-size" value="${wheel.size}" />
        </div>
      `;
    }

    // Nếu cụm này đang nối Dây đai thang, cho phép bấm đổi Đai thẳng <-> Đai chéo ngay
    const beltLink = CR.links.find((l) => l.type !== 'chain' && (l.nodeAId === node.id || l.nodeBId === node.id));
    if (beltLink) {
      html += `
        <div class="cr-config-row">
          <span>Kiểu mắc dây đai:</span>
          <div class="cr-mini-chips">
            <button type="button" class="cr-mini-chip ${beltLink.type === 'belt_straight' ? 'active' : ''}" data-btype="belt_straight">Thẳng</button>
            <button type="button" class="cr-mini-chip ${beltLink.type === 'belt_crossed' ? 'active' : ''}" data-btype="belt_crossed">Chéo (X)</button>
          </div>
        </div>
      `;
    }

    bodyEl.innerHTML = html;

    const btnM = document.getElementById('cr-cfg-toggle-motor');
    if (btnM) {
      btnM.addEventListener('click', () => {
        node.isMotor = !node.isMotor;
        rebuildNodeVisual(node);
        solveAndStepKinematics();
        syncSelectionVisuals();
      });
    }
    const inpW = document.getElementById('cr-inp-wheel-size');
    if (inpW) {
      inpW.addEventListener('change', () => applyNodeWheelResize(node, activeTier, Number(inpW.value)));
    }
    bodyEl.querySelectorAll('[data-btype]').forEach((b) => {
      b.addEventListener('click', () => {
        if (!beltLink) return;
        beltLink.type = b.dataset.btype;
        rebuildAllLinks3D();
        solveAndStepKinematics();
        syncSelectionVisuals();
      });
    });
  }

  function updateCreativeHud() {
    const APP = window.CN8_APP;
    if (!APP || !APP.STATE.creativeMode) return;

    const hbs = document.getElementById('hud-belt-switch');
    if (hbs) hbs.classList.remove('visible');

    APP.hudTitleEl.textContent = 'Sáng tạo 3D';
    const motors = CR.nodes.filter((n) => n.isMotor);
    const movingDriven = CR.nodes.filter((n) => !n.isMotor && Math.abs(n.omega || 0) > 1e-4);

    if (motors.length === 0) {
      APP.hudFormulaEl.innerHTML = `<span style="color:#B45309;">Hãy thả 1 Bánh dẫn (màu xanh) lên Giá đỡ để cấp nguồn quay!</span>`;
    } else if (movingDriven.length === 0) {
      APP.hudFormulaEl.innerHTML = `<span><b style="color:var(--blue-fg);">n₁ = ${APP.STATE.rpm1} v/p</b> · Thả Bánh bị dẫn sát bên hoặc nối Đai / Xích</span>`;
    } else {
      const lastNode = movingDriven[movingDriven.length - 1];
      const nOut = Math.abs((lastNode.omega * 60) / (2 * Math.PI));
      const iTotal = nOut > 1e-3 ? (APP.STATE.rpm1 / nOut) : 0;
      const sameDir = (lastNode.omega * motors[0].omega) > 0;
      APP.hudFormulaEl.innerHTML = `
        <span><b style="color:var(--blue-fg);">n₁ = ${APP.STATE.rpm1} v/p</b></span>
        <span>→</span>
        <span class="ratio-big" style="font-size:14px; padding:2px 8px;">i = ${iTotal.toFixed(2)}</span>
        <span>→</span>
        <span><b style="color:#B45309;">n<sub>ra</sub> = ${nOut.toFixed(1)} v/p</b> (${sameDir ? 'Cùng chiều' : 'Ngược chiều'})</span>
      `;
    }

    APP.hudBadgesEl.innerHTML = `
      <span class="status-pill" style="background: var(--lav-bg); color: var(--lav-fg);">${Math.min(MAX_CREATIVE_UNITS, countCreativeUnits())}/${MAX_CREATIVE_UNITS} cụm</span>
    `;
  }

  function findFreeHoleNear(prefX, prefY) {
    let best = { x: prefX, y: prefY };
    let bestD = Infinity;
    for (let gx = -120; gx <= 120; gx += GRID_STEP) {
      for (let gy = -60; gy <= 60; gy += GRID_STEP) {
        if (CR.nodes.some((n) => Math.hypot(n.x - gx, n.y - gy) < 25)) continue;
        const d = Math.hypot(gx - prefX, gy - prefY);
        if (d < bestD) { bestD = d; best = { x: gx, y: gy }; }
      }
    }
    return best;
  }

  function spawnCreativeItem(spawnType, sizeVal, dropWorldXY = null) {
    const APP = window.CN8_APP;
    if (!APP) return;
    if (CR.floatingSizerEl) CR.floatingSizerEl.classList.remove('open');

    // Nhóm khâu Biến đổi chuyển động: Tay quay, Thanh truyền, Con trượt, Thanh lắc
    if (['crank_part', 'conrod_part', 'piston_out', 'rocker_out'].includes(spawnType)) {
      let target = null;
      if (dropWorldXY) {
        target = CR.nodes.find((n) => Math.hypot(n.x - dropWorldXY.x, n.y - dropWorldXY.y) < 28);
      }
      if (!target) {
        target = CR.nodes.find((n) => n.id === CR.selectedNodeId) || CR.nodes[CR.nodes.length - 1];
      }
      if (!target) {
        // Nếu bàn đang trống mà học sinh thả Tay quay -> tự dựng luôn 1 trục dẫn gắn Tay quay!
        const pos = dropWorldXY || { x: -30, y: 0 };
        target = {
          id: CR.nextId++,
          x: pos.x,
          y: pos.y,
          isMotor: true,
          wheels: [null, null],
          attachment: null,
          omega: 0,
          theta: 0
        };
        CR.nodes.push(target);
      }

      const prevAtt = target.attachment;
      if (spawnType === 'crank_part') {
        target.attachment = { kind: prevAtt ? prevAtt.kind : 'crank_only', R: 16, L: 64, angleDeg: 0 };
        APP.showAssemblyToast('Đã lắp Tay quay lên trục! Hãy thả tiếp Thanh truyền và Con trượt (hoặc Thanh lắc).', 'info');
      } else if (spawnType === 'conrod_part') {
        target.attachment = { kind: (prevAtt && prevAtt.kind === 'rocker_out') ? 'rocker_out' : 'conrod_only', R: (prevAtt && prevAtt.R) || 16, L: 64, angleDeg: 0 };
        APP.showAssemblyToast('Đã nối Thanh truyền vào Tay quay! Hãy thả tiếp Con trượt hoặc Thanh lắc.', 'info');
      } else {
        target.attachment = {
          kind: spawnType,
          R: (prevAtt && prevAtt.R) || 16,
          L: (prevAtt && prevAtt.L) || 64,
          angleDeg: target.x > 45 ? 180 : 0
        };
        APP.showAssemblyToast(
          spawnType === 'piston_out'
            ? 'Hoàn chỉnh cơ cấu Tay quay – Thanh truyền – Con trượt trên Giá đỡ!'
            : 'Hoàn chỉnh cơ cấu Tay quay – Thanh truyền – Thanh lắc trên Giá đỡ!',
          'success'
        );
      }

      CR.selectedNodeId = target.id;
      rebuildNodeVisual(target);
      solveAndStepKinematics();
      syncSelectionVisuals();
      return;
    }

    if (countCreativeUnits() >= MAX_CREATIVE_UNITS) {
      APP.showAssemblyToast(`Giới hạn tối đa ${MAX_CREATIVE_UNITS} cụm linh kiện trên Giá đỡ — Hãy kéo bớt vào Sọt rác nhé!`, 'warn');
      return;
    }

    if (spawnType === 'shaft') {
      const pos = dropWorldXY
        ? snapNodePosition({ id: -1, wheels: [null, null] }, dropWorldXY.x, dropWorldXY.y)
        : findFreeHoleNear(0, 0);
      const node = {
        id: CR.nextId++,
        x: pos.x,
        y: pos.y,
        isMotor: false,
        wheels: [null, null],
        attachment: null,
        omega: 0,
        theta: 0
      };
      CR.nodes.push(node);
      CR.selectedNodeId = node.id;
      rebuildNodeVisual(node);
      solveAndStepKinematics();
      syncSelectionVisuals();
      APP.showAssemblyToast('Đã bắt Gối ổ trục mới lên lỗ khuyết Giá đỡ!', 'info');
      return;
    }

    // Các bánh truyền động phân biệt rõ Dẫn (isDriver=true) vs Bị dẫn (isDriver=false)
    const isDriver = spawnType.endsWith('_driver');
    const baseKind = spawnType.replace('_driver', '').replace('_driven', ''); // 'gear' | 'pulley' | 'sprocket'
    const wheelObj = { kind: baseKind, size: Number(sizeVal) || 20 };

    // Kiểm tra thả chồng đồng trục lên trục đã có
    let hostNode = null;
    if (dropWorldXY) {
      hostNode = CR.nodes.find((n) => Math.hypot(n.x - dropWorldXY.x, n.y - dropWorldXY.y) < 22);
    } else {
      const sel = CR.nodes.find((n) => n.id === CR.selectedNodeId);
      if (sel && !sel.wheels[0] && !sel.wheels[1]) hostNode = sel;
    }

    if (hostNode) {
      if (isDriver) hostNode.isMotor = true;
      if (!hostNode.wheels[0]) { hostNode.wheels[0] = wheelObj; CR.selectedTier = 0; }
      else if (!hostNode.wheels[1]) {
        hostNode.wheels[1] = wheelObj;
        CR.selectedTier = 1;
        APP.showAssemblyToast('Đã lắp chồng đồng trục Tầng 2 (truyền động đa cấp)!', 'success');
      } else {
        hostNode.wheels[CR.selectedTier] = wheelObj;
      }
      CR.selectedNodeId = hostNode.id;
      rebuildNodeVisual(hostNode);
      rebuildAllLinks3D();
      solveAndStepKinematics();
      syncSelectionVisuals();
      return;
    }

    const anchor = CR.nodes.find((n) => n.id === CR.selectedNodeId) || CR.nodes[CR.nodes.length - 1];
    let targetX = isDriver ? -60 : 30;
    let targetY = 0;
    let targetTier = 0;

    if (dropWorldXY) {
      targetX = dropWorldXY.x;
      targetY = dropWorldXY.y;
    } else if (anchor) {
      targetTier = (anchor.wheels[1] && anchor.wheels[1].kind === baseKind) ? 1 : 0;
      const anchorW = anchor.wheels[targetTier] || anchor.wheels[0];
      if (baseKind === 'gear' && anchorW && anchorW.kind === 'gear') {
        const meshDist = getWheelRadius(anchorW) + getWheelRadius(wheelObj) + 0.3;
        targetX = anchor.x + meshDist;
        targetY = anchor.y;
        if (targetX > 136) { targetX = anchor.x; targetY = anchor.y + (anchor.y <= 0 ? meshDist : -meshDist); }
      } else {
        const free = findFreeHoleNear(anchor.x + 90, anchor.y);
        targetX = free.x;
        targetY = free.y;
      }
    }

    const tempWheels = [null, null];
    tempWheels[targetTier] = wheelObj;
    const node = {
      id: CR.nextId++,
      x: targetX,
      y: targetY,
      isMotor: isDriver || CR.nodes.length === 0,
      wheels: tempWheels,
      attachment: null,
      omega: 0,
      theta: 0
    };
    const snapped = snapNodePosition(node, targetX, targetY);
    node.x = snapped.x;
    node.y = snapped.y;

    CR.nodes.push(node);
    CR.selectedNodeId = node.id;
    CR.selectedTier = targetTier;
    rebuildNodeVisual(node);
    solveAndStepKinematics();
    syncSelectionVisuals();
    APP.showAssemblyToast('Đã đặt lên Giá đỡ! Nhấn giữ linh kiện 2 giây để mở bảng tùy chỉnh kích thước.', 'info');
  }

  function clearLinkToolButtons() {
    CR.pendingLinkTool = null;
    ['tool-belt-toggle', 'tool-chain-link'].forEach((id) => {
      const el = document.getElementById(id);
      if (el) el.classList.remove('active-tool');
    });
  }

  function handleBeltToolClick() {
    const APP = window.CN8_APP;
    const pulleys = [];
    for (const n of CR.nodes) {
      for (let t = 0; t < 2; t++) {
        if (n.wheels[t] && n.wheels[t].kind === 'pulley') pulleys.push({ node: n, tier: t });
      }
    }
    if (pulleys.length < 2) {
      APP.showAssemblyToast('Hãy thả Bánh đai dẫn và Bánh đai bị dẫn lên Giá đỡ trước khi mắc Dây đai thang!', 'warn');
      return;
    }
    if (pulleys.length === 2 && pulleys[0].tier === pulleys[1].tier) {
      const aId = pulleys[0].node.id;
      const bId = pulleys[1].node.id;
      const t = pulleys[0].tier;
      const existing = CR.links.find((l) => l.tier === t && l.type !== 'chain' &&
        ((l.nodeAId === aId && l.nodeBId === bId) || (l.nodeAId === bId && l.nodeBId === aId)));
      if (existing) {
        existing.type = (existing.type === 'belt_straight') ? 'belt_crossed' : 'belt_straight';
        rebuildAllLinks3D();
        solveAndStepKinematics();
        syncSelectionVisuals();
        APP.showAssemblyToast(
          existing.type === 'belt_crossed'
            ? 'Đã chuyển sang Dây đai thang Chéo (X) — Hai bánh quay ngược chiều!'
            : 'Đã chuyển sang Dây đai thang Thẳng — Hai bánh quay cùng chiều!',
          'success'
        );
        return;
      }
      CR.links.push({ id: CR.nextId++, type: 'belt_straight', nodeAId: aId, nodeBId: bId, tier: t });
      rebuildAllLinks3D();
      solveAndStepKinematics();
      syncSelectionVisuals();
      APP.showAssemblyToast('Đã mắc Dây đai hình thang Thẳng! (Bấm nút Dây đai lần nữa để đổi sang Đai chéo X)', 'success');
      return;
    }

    CR.pendingLinkTool = { type: 'belt_straight', firstNodeId: null, firstTier: 0 };
    document.getElementById('tool-belt-toggle').classList.add('active-tool');
    APP.showAssemblyToast('Chạm chọn Bánh đai thứ 1 rồi chạm Bánh đai thứ 2 để mắc dây đai...', 'info');
  }

  function handleChainToolClick() {
    const APP = window.CN8_APP;
    const sprockets = [];
    for (const n of CR.nodes) {
      for (let t = 0; t < 2; t++) {
        if (n.wheels[t] && n.wheels[t].kind === 'sprocket') sprockets.push({ node: n, tier: t });
      }
    }
    if (sprockets.length < 2) {
      APP.showAssemblyToast('Hãy thả Đĩa xích dẫn và Đĩa líp bị dẫn lên Giá đỡ trước khi nối Chuỗi dây xích!', 'warn');
      return;
    }
    if (sprockets.length === 2 && sprockets[0].tier === sprockets[1].tier) {
      const aId = sprockets[0].node.id;
      const bId = sprockets[1].node.id;
      const t = sprockets[0].tier;
      CR.links = CR.links.filter((l) => !(l.tier === t && ((l.nodeAId === aId && l.nodeBId === bId) || (l.nodeAId === bId && l.nodeBId === aId))));
      CR.links.push({ id: CR.nextId++, type: 'chain', nodeAId: aId, nodeBId: bId, tier: t });
      rebuildAllLinks3D();
      solveAndStepKinematics();
      syncSelectionVisuals();
      APP.showAssemblyToast('Đã nối Chuỗi dây xích 3D ăn khớp hai đĩa xích!', 'success');
      return;
    }
    CR.pendingLinkTool = { type: 'chain', firstNodeId: null, firstTier: 0 };
    document.getElementById('tool-chain-link').classList.add('active-tool');
    APP.showAssemblyToast('Chạm chọn Đĩa xích thứ 1 rồi chạm Đĩa xích thứ 2...', 'info');
  }

  function loadCreativePreset(presetKey) {
    const APP = window.CN8_APP;
    clearLinkToolButtons();
    if (CR.floatingSizerEl) CR.floatingSizerEl.classList.remove('open');
    CR.nodes = [];
    CR.links = [];
    createCreativeBoard3D();

    if (presetKey === '3gears') {
      const r1 = 18, r2 = 30, r3 = 42;
      const x1 = -82;
      const x2 = x1 + r1 + r2 + 0.3;
      const x3 = x2 + r2 + r3 + 0.3;
      CR.nodes.push(
        { id: CR.nextId++, x: x1, y: 0, isMotor: true,  wheels: [{ kind: 'gear', size: 12 }, null], attachment: null, omega: 0, theta: 0 },
        { id: CR.nextId++, x: x2, y: 0, isMotor: false, wheels: [{ kind: 'gear', size: 20 }, null], attachment: null, omega: 0, theta: 0 },
        { id: CR.nextId++, x: x3, y: 0, isMotor: false, wheels: [{ kind: 'gear', size: 28 }, null], attachment: null, omega: 0, theta: 0 }
      );
    } else if (presetKey === 'hybrid') {
      const n1 = { id: CR.nextId++, x: -115, y: -18, isMotor: true, wheels: [{ kind: 'pulley', size: 40 }, null], attachment: null, omega: 0, theta: 0 };
      const n2 = { id: CR.nextId++, x: -15,  y: -18, isMotor: false, wheels: [{ kind: 'pulley', size: 80 }, { kind: 'gear', size: 16 }], attachment: null, omega: 0, theta: 0 };
      const dist23 = 1.5 * 16 + 1.5 * 24 + 0.3;
      const n3 = { id: CR.nextId++, x: -15 + dist23, y: -18, isMotor: false, wheels: [null, { kind: 'gear', size: 24 }], attachment: { kind: 'piston_out', R: 15, L: 62, angleDeg: 90 }, omega: 0, theta: 0 };
      CR.nodes.push(n1, n2, n3);
      CR.links.push({ id: CR.nextId++, type: 'belt_straight', nodeAId: n1.id, nodeBId: n2.id, tier: 0 });
    } else {
      const dist = 1.5 * 16 + 1.5 * 24 + 0.3;
      CR.nodes.push(
        { id: CR.nextId++, x: -dist * 0.5, y: 0, isMotor: true,  wheels: [{ kind: 'gear', size: 16 }, null], attachment: null, omega: 0, theta: 0 },
        { id: CR.nextId++, x: +dist * 0.5, y: 0, isMotor: false, wheels: [{ kind: 'gear', size: 24 }, null], attachment: null, omega: 0, theta: 0 }
      );
    }

    CR.nodes.forEach(rebuildNodeVisual);
    rebuildAllLinks3D();
    CR.selectedNodeId = CR.nodes.length ? CR.nodes[CR.nodes.length - 1].id : null;
    CR.selectedTier = 0;
    solveAndStepKinematics();
    syncSelectionVisuals();
  }

  function toggleCreativeDrawerCollapsed(forceCollapsed) {
    const APP = window.CN8_APP;
    if (!APP || !APP.appShellEl) return;
    const next = (typeof forceCollapsed === 'boolean')
      ? forceCollapsed
      : !APP.appShellEl.classList.contains('creative-collapsed');
    APP.appShellEl.classList.toggle('creative-collapsed', next);
  }

  function enterCreativeMode() {
    const APP = window.CN8_APP;
    if (!APP) return;
    APP.closeFormulaPopover();
    APP.STATE.creativeMode = true;
    APP.STATE.assemblyMode = false;
    APP.toggleSidebarCollapsed(true);
    APP.appShellEl.classList.add('creative-open');
    APP.appShellEl.classList.remove('creative-collapsed');
    APP.syncAssemblyModeTabs();
    rebuildComicCalloutsForMode();

    if (CR.trashEl) CR.trashEl.classList.add('visible');

    APP.clearStage();
    APP.setRequiredCamZ(395);
    APP.camera.position.set(0, -105, 385);
    APP.controls.target.set(0, 4, 5);
    APP.controls.update();

    loadCreativePreset('starter');
    APP.STATE.playing = true;
    updateCreativeHud();
    APP.showAssemblyToast('Chế độ Sáng tạo 3D: Kéo Icon 3D thả lên Giá đỡ · Nhấn giữ 2s chỉnh kích thước · Thả Sọt rác để xóa!', 'info');
  }

  function exitCreativeMode(enterAssembly = false, silentRebuild = false) {
    const APP = window.CN8_APP;
    if (!APP || !APP.STATE.creativeMode) return;
    clearLinkToolButtons();
    CR.draggingNode = null;
    if (CR.trashEl) CR.trashEl.classList.remove('visible');
    if (CR.gearBadgeEl) CR.gearBadgeEl.style.display = 'none';
    if (CR.floatingSizerEl) CR.floatingSizerEl.classList.remove('open');

    APP.STATE.creativeMode = false;
    APP.STATE.assemblyMode = Boolean(enterAssembly);
    APP.appShellEl.classList.remove('creative-open', 'creative-collapsed');
    APP.toggleSidebarCollapsed(false);
    APP.resetFormulaCache();
    APP.syncAssemblyModeTabs();

    if (!silentRebuild) {
      APP.renderParamControls();
      APP.rebuildActiveScene(true);
      APP.setPlayingState(!enterAssembly);
      APP.updateHud(true);
      rebuildComicCalloutsForMode();
    }
  }

  function removeCreativeNodeById(nodeId, msg) {
    const APP = window.CN8_APP;
    const idx = CR.nodes.findIndex((n) => n.id === nodeId);
    if (idx < 0) return;
    const removed = CR.nodes[idx];
    if (removed.group && CR.nodesGroup) CR.nodesGroup.remove(removed.group);
    CR.nodes.splice(idx, 1);
    if (CR.floatingSizerEl) CR.floatingSizerEl.classList.remove('open');
    CR.selectedNodeId = CR.nodes.length ? CR.nodes[CR.nodes.length - 1].id : null;
    rebuildAllLinks3D();
    solveAndStepKinematics();
    syncSelectionVisuals();
    if (APP && msg) APP.showAssemblyToast(msg, 'info');
  }

  function initCreativePointerAndWidgets() {
    const APP = window.CN8_APP;
    if (!APP) return;
    const stageArea = document.querySelector('.stage-area');
    const dom = APP.renderer.domElement;

    // 1. Tạo Sọt rác kéo thả góc dưới phải màn hình 3D
    CR.trashEl = document.createElement('div');
    CR.trashEl.className = 'creative-trash-zone';
    CR.trashEl.id = 'creative-trash-zone';
    CR.trashEl.title = 'Kéo thả linh kiện vào Sọt rác này để xóa';
    CR.trashEl.innerHTML = `
      <svg width="26" height="26" viewBox="0 0 256 256" fill="currentColor" aria-hidden="true"><path d="M216,48H176V40a24,24,0,0,0-24-24H104A24,24,0,0,0,80,40v8H40a8,8,0,0,0,0,16h8V208a16,16,0,0,0,16,16H192a16,16,0,0,0,16-16V64h8a8,8,0,0,0,0-16ZM96,40a8,8,0,0,1,8-8h48a8,8,0,0,1,8,8v8H96Zm96,168H64V64H192ZM112,104v64a8,8,0,0,1-16,0V104a8,8,0,0,1,16,0Zm48,0v64a8,8,0,0,1-16,0V104a8,8,0,0,1,16,0Z"/></svg>
      <span>Sọt rác</span>
    `;
    stageArea.appendChild(CR.trashEl);

    // 2. Nút bánh răng ⚙/+ nổi cạnh linh kiện đang chọn + Hộp chỉnh cỡ + Vòng đếm nhấn giữ 2s
    CR.gearBadgeEl = document.createElement('button');
    CR.gearBadgeEl.type = 'button';
    CR.gearBadgeEl.className = 'cr-gear-badge';
    CR.gearBadgeEl.title = 'Tùy chỉnh kích thước linh kiện (hoặc nhấn giữ 2 giây)';
    CR.gearBadgeEl.innerHTML = `<svg width="17" height="17" viewBox="0 0 256 256" fill="currentColor"><path d="M128,80a48,48,0,1,0,48,48A48,48,0,0,0,128,80Zm0,64a16,16,0,1,1,16-16A16,16,0,0,1,128,144Zm109.94-36.79a8,8,0,0,0-3.89-5.4l-29.83-17-.12-33.62a8,8,0,0,0-2.83-6.08,111.91,111.91,0,0,0-36.72-20.67,8,8,0,0,0-6.46.59L128,41.85,97.88,25a8,8,0,0,0-6.47-.6A111.92,111.92,0,0,0,54.73,45.15a8,8,0,0,0-2.83,6.07l-.15,33.65-29.83,17a8,8,0,0,0-3.89,5.4,106.47,106.47,0,0,0,0,41.56,8,8,0,0,0,3.89,5.4l29.83,17,.12,33.62a8,8,0,0,0,2.83,6.08,111.91,111.91,0,0,0,36.72,20.67,8,8,0,0,0,6.46-.59L128,214.15,158.12,231a8,8,0,0,0,6.47.58,112.1,112.1,0,0,0,36.68-20.73,8,8,0,0,0,2.83-6.07l.15-33.65,29.83-17a8,8,0,0,0,3.89-5.4A106.47,106.47,0,0,0,237.94,107.21Z"/></svg>`;
    CR.gearBadgeEl.addEventListener('click', (e) => {
      e.stopPropagation();
      openFloatingSizerForSelected();
    });
    stageArea.appendChild(CR.gearBadgeEl);

    CR.floatingSizerEl = document.createElement('div');
    CR.floatingSizerEl.className = 'cr-floating-sizer';
    stageArea.appendChild(CR.floatingSizerEl);

    CR.holdRingEl = document.createElement('div');
    CR.holdRingEl.className = 'hold-ring-indicator';
    document.body.appendChild(CR.holdRingEl);

    const raycaster = new THREE.Raycaster();
    const ndc = new THREE.Vector2();
    const boardPlane = new THREE.Plane(new THREE.Vector3(0, 0, 1), 0);
    const hitPt = new THREE.Vector3();

    function clientToBoardXY(clientX, clientY) {
      const rect = dom.getBoundingClientRect();
      if (clientX < rect.left || clientX > rect.right || clientY < rect.top || clientY > rect.bottom) return null;
      ndc.x = ((clientX - rect.left) / rect.width) * 2 - 1;
      ndc.y = -((clientY - rect.top) / rect.height) * 2 + 1;
      raycaster.setFromCamera(ndc, APP.camera);
      return raycaster.ray.intersectPlane(boardPlane, hitPt) ? new THREE.Vector2(hitPt.x, hitPt.y) : null;
    }

    function pickNodeAtEvent(e) {
      if (!CR.nodesGroup) return null;
      const rect = dom.getBoundingClientRect();
      ndc.x = ((e.clientX - rect.left) / rect.width) * 2 - 1;
      ndc.y = -((e.clientY - rect.top) / rect.height) * 2 + 1;
      raycaster.setFromCamera(ndc, APP.camera);
      const hits = raycaster.intersectObjects(CR.nodesGroup.children, true);
      for (const h of hits) {
        if (h.object && typeof h.object.userData.crNodeId === 'number') {
          const node = CR.nodes.find((n) => n.id === h.object.userData.crNodeId);
          if (node) return { node, tier: h.object.userData.crTier || 0 };
        }
      }
      return null;
    }

    function isOverTrash(clientX, clientY) {
      if (!CR.trashEl || !CR.trashEl.classList.contains('visible')) return false;
      const r = CR.trashEl.getBoundingClientRect();
      return clientX >= r.left - 12 && clientX <= r.right + 12 && clientY >= r.top - 12 && clientY <= r.bottom + 12;
    }

    function cancelHoldTimer() {
      if (CR.holdTimer) {
        clearTimeout(CR.holdTimer);
        CR.holdTimer = null;
      }
      if (CR.holdRingEl) CR.holdRingEl.style.display = 'none';
    }

    let downClientX = 0;
    let downClientY = 0;

    dom.addEventListener('pointerdown', (e) => {
      if (!APP.STATE.creativeMode) return;
      if (CR.floatingSizerEl && !CR.floatingSizerEl.contains(e.target)) {
        CR.floatingSizerEl.classList.remove('open');
      }
      const picked = pickNodeAtEvent(e);
      if (!picked) return;

      e.preventDefault();
      const { node, tier } = picked;
      CR.selectedNodeId = node.id;
      CR.selectedTier = tier;
      downClientX = e.clientX;
      downClientY = e.clientY;

      if (CR.pendingLinkTool) {
        const needed = CR.pendingLinkTool.type === 'chain' ? 'sprocket' : 'pulley';
        const mTier = node.wheels.findIndex((w) => w && w.kind === needed);
        if (mTier < 0) {
          APP.showAssemblyToast('Trục này không có bánh phù hợp!', 'warn');
          return;
        }
        if (!CR.pendingLinkTool.firstNodeId) {
          CR.pendingLinkTool.firstNodeId = node.id;
          CR.pendingLinkTool.firstTier = mTier;
          APP.showAssemblyToast('Chạm bánh thứ 2 để nối...', 'info');
        } else if (CR.pendingLinkTool.firstNodeId !== node.id) {
          CR.links.push({ id: CR.nextId++, type: CR.pendingLinkTool.type, nodeAId: CR.pendingLinkTool.firstNodeId, nodeBId: node.id, tier: CR.pendingLinkTool.firstTier });
          clearLinkToolButtons();
          rebuildAllLinks3D();
          solveAndStepKinematics();
        }
        syncSelectionVisuals();
        return;
      }

      // Khởi động bộ đếm nhấn giữ 1.6 - 2 giây để mở hộp tùy chỉnh kích thước ngay tại chỗ!
      cancelHoldTimer();
      CR.holdRingEl.style.left = `${e.clientX}px`;
      CR.holdRingEl.style.top = `${e.clientY}px`;
      CR.holdRingEl.style.display = 'block';
      CR.holdTimer = setTimeout(() => {
        cancelHoldTimer();
        CR.draggingNode = null;
        APP.controls.enabled = true;
        openFloatingSizerForSelected();
      }, 1650);

      const pt = clientToBoardXY(e.clientX, e.clientY);
      if (pt) {
        CR.draggingNode = node;
        CR.dragPointerId = e.pointerId;
        CR.dragOffsetXY.set(node.x - pt.x, node.y - pt.y);
        APP.controls.enabled = false;
        try { dom.setPointerCapture(e.pointerId); } catch (_) {}
      }
      syncSelectionVisuals();
    });

    dom.addEventListener('pointermove', (e) => {
      if (!APP.STATE.creativeMode) return;
      if (!CR.draggingNode) {
        dom.style.cursor = pickNodeAtEvent(e) ? 'grab' : 'default';
        return;
      }
      if (e.pointerId !== CR.dragPointerId) return;

      // Nếu người dùng di chuyển quá 8px -> hiểu là kéo di chuyển linh kiện, hủy bộ đếm đứng yên 2s
      if (Math.hypot(e.clientX - downClientX, e.clientY - downClientY) > 8) {
        cancelHoldTimer();
      }

      const overTrash = isOverTrash(e.clientX, e.clientY);
      if (CR.trashEl) CR.trashEl.classList.toggle('drag-over', overTrash);

      const pt = clientToBoardXY(e.clientX, e.clientY);
      if (!pt) return;
      const snapped = snapNodePosition(CR.draggingNode, pt.x + CR.dragOffsetXY.x, pt.y + CR.dragOffsetXY.y);
      CR.draggingNode.x = snapped.x;
      CR.draggingNode.y = snapped.y;
      if (CR.draggingNode.group) CR.draggingNode.group.position.set(snapped.x, snapped.y, 0);
      rebuildAllLinks3D();
      solveAndStepKinematics();
      updateCreativeHud();
    });

    function endDrag(e) {
      cancelHoldTimer();
      if (!CR.draggingNode) return;
      if (CR.dragPointerId !== null && e.pointerId !== CR.dragPointerId) return;
      const dragged = CR.draggingNode;
      CR.draggingNode = null;
      CR.dragPointerId = null;
      APP.controls.enabled = true;
      if (CR.trashEl) CR.trashEl.classList.remove('drag-over');
      try { dom.releasePointerCapture(e.pointerId); } catch (_) {}

      if (isOverTrash(e.clientX, e.clientY)) {
        removeCreativeNodeById(dragged.id, 'Đã thả vào Sọt rác và xóa linh kiện gọn gàng!');
        return;
      }
      syncSelectionVisuals();
    }

    dom.addEventListener('pointerup', endDrag);
    dom.addEventListener('pointercancel', endDrag);

    // Ẩn / Hiện thanh Kho linh kiện bên phải
    const btnColR = document.getElementById('btn-collapse-creative');
    const btnExpR = document.getElementById('btn-expand-creative');
    if (btnColR) btnColR.addEventListener('click', () => toggleCreativeDrawerCollapsed(true));
    if (btnExpR) btnExpR.addEventListener('click', () => toggleCreativeDrawerCollapsed(false));

    const btnCreativeBottom = document.getElementById('btn-mode-creative');
    const btnCreativeLeft = document.getElementById('btn-open-creative-left');
    const btnExitCreative = document.getElementById('btn-exit-creative');
    if (btnCreativeBottom) btnCreativeBottom.addEventListener('click', enterCreativeMode);
    if (btnCreativeLeft) btnCreativeLeft.addEventListener('click', enterCreativeMode);
    if (btnExitCreative) btnExitCreative.addEventListener('click', () => exitCreativeMode(false));

    // Kéo thả & bấm chọn Icon 3D từ Kho linh kiện bên phải
    const ghostChip = document.getElementById('drag-ghost-chip');
    document.querySelectorAll('#creative-drawer [data-spawn]').forEach((btn) => {
      let startX = 0, startY = 0, moved = false;
      btn.addEventListener('pointerdown', (e) => {
        startX = e.clientX; startY = e.clientY; moved = false;
        const strong = btn.querySelector('strong');
        CR.paletteDrag = {
          type: btn.dataset.spawn,
          size: Number(btn.dataset.size || 0),
          label: strong ? strong.textContent.trim() : btn.textContent.trim(),
          pointerId: e.pointerId
        };
      });
      window.addEventListener('pointermove', (e) => {
        if (!CR.paletteDrag || e.pointerId !== CR.paletteDrag.pointerId) return;
        if (!moved && Math.hypot(e.clientX - startX, e.clientY - startY) > 7) moved = true;
        if (moved && ghostChip) {
          ghostChip.textContent = CR.paletteDrag.label;
          ghostChip.style.left = `${e.clientX}px`;
          ghostChip.style.top = `${e.clientY}px`;
          ghostChip.style.display = 'block';
        }
      });
      window.addEventListener('pointerup', (e) => {
        if (!CR.paletteDrag || e.pointerId !== CR.paletteDrag.pointerId) return;
        const info = CR.paletteDrag;
        CR.paletteDrag = null;
        if (ghostChip) ghostChip.style.display = 'none';
        if (moved) {
          const boardPt = clientToBoardXY(e.clientX, e.clientY);
          if (boardPt) spawnCreativeItem(info.type, info.size, boardPt);
        } else if (btn.contains(e.target)) {
          spawnCreativeItem(info.type, info.size, null);
        }
      });
    });

    const btnBelt = document.getElementById('tool-belt-toggle');
    const btnChain = document.getElementById('tool-chain-link');
    if (btnBelt) btnBelt.addEventListener('click', handleBeltToolClick);
    if (btnChain) btnChain.addEventListener('click', handleChainToolClick);

    const crSlider = document.getElementById('cr-rpm-slider');
    const crPlayBtn = document.getElementById('cr-btn-play');
    const crRevBtn = document.getElementById('cr-btn-reverse');
    if (crSlider) crSlider.addEventListener('input', (e) => { APP.setRpm(Number(e.target.value)); updateCreativeHud(); });
    if (crPlayBtn) crPlayBtn.addEventListener('click', () => { APP.STATE.playing = !APP.STATE.playing; updateCreativeHud(); });
    if (crRevBtn) crRevBtn.addEventListener('click', () => { APP.STATE.dir *= -1; solveAndStepKinematics(); syncSelectionVisuals(); });

    const btnP1 = document.getElementById('btn-preset-3gears');
    const btnP2 = document.getElementById('btn-preset-hybrid');
    const btnDel = document.getElementById('btn-cr-delete');
    const btnClr = document.getElementById('btn-cr-clear');
    if (btnP1) btnP1.addEventListener('click', () => loadCreativePreset('3gears'));
    if (btnP2) btnP2.addEventListener('click', () => loadCreativePreset('hybrid'));
    if (btnDel) btnDel.addEventListener('click', () => {
      if (CR.selectedNodeId) removeCreativeNodeById(CR.selectedNodeId, 'Đã xóa linh kiện đang chọn.');
    });
    if (btnClr) btnClr.addEventListener('click', () => {
      clearLinkToolButtons();
      CR.nodes = [];
      CR.links = [];
      CR.selectedNodeId = null;
      if (CR.floatingSizerEl) CR.floatingSizerEl.classList.remove('open');
      createCreativeBoard3D();
      syncSelectionVisuals();
      APP.showAssemblyToast('Đã làm trống Giá đỡ!', 'info');
    });

    window.addEventListener('keydown', (e) => {
      if (!APP.STATE.creativeMode) return;
      const tag = (e.target && e.target.tagName) ? e.target.tagName.toLowerCase() : '';
      if (tag === 'input' || tag === 'textarea' || tag === 'select') return;
      if (e.key === 'Delete' || e.key === 'Backspace') {
        if (CR.selectedNodeId) removeCreativeNodeById(CR.selectedNodeId, 'Đã xóa linh kiện đang chọn.');
      } else if (e.key === '+' || e.key === '=' || e.key === 'Enter') {
        openFloatingSizerForSelected();
      }
    });
  }

  // Bắt các sự kiện thay đổi mô hình, thông số và tháo lắp để tự chấm điểm 5 nhiệm vụ & cập nhật Bóng thoại Comic
  function wireLessonHooks() {
    const APP = window.CN8_APP;
    if (!APP) return;

    const origRebuild = APP.rebuildActiveScene;
    const origUpdateHud = APP.updateHud;

    document.querySelectorAll('.nav-item').forEach((btn) => {
      btn.addEventListener('click', () => {
        setTimeout(() => {
          rebuildComicCalloutsForMode();
          markQuestEvent('mode_changed');
        }, 20);
      });
    });

    document.getElementById('dynamic-params').addEventListener('click', () => {
      setTimeout(() => {
        rebuildComicCalloutsForMode();
        markQuestEvent('param_changed');
      }, 30);
    });

    document.getElementById('hud-formula').addEventListener('input', () => {
      setTimeout(() => {
        rebuildComicCalloutsForMode();
        markQuestEvent('param_changed');
      }, 40);
    });

    const hbs = document.getElementById('hud-belt-switch');
    if (hbs) {
      hbs.addEventListener('click', () => {
        setTimeout(() => {
          rebuildComicCalloutsForMode();
          markQuestEvent('param_changed');
        }, 30);
      });
    }

    document.getElementById('btn-mode-assembly').addEventListener('click', () => setTimeout(rebuildComicCalloutsForMode, 20));
    document.getElementById('btn-mode-run').addEventListener('click', () => setTimeout(rebuildComicCalloutsForMode, 20));
    document.getElementById('btn-explode').addEventListener('click', () => {
      markQuestEvent('exploded');
      setTimeout(rebuildComicCalloutsForMode, 20);
    });

    APP.renderer.domElement.addEventListener('pointerup', () => {
      if (APP.STATE.assemblyMode && !APP.STATE.creativeMode) {
        setTimeout(() => markQuestEvent('manual_snap_done'), 60);
      }
    });
  }

  window.CN8_CREATIVE = {
    init() {
      if (CR.initialized) return;
      CR.initialized = true;
      injectV2Styles();
      initSgkSlideDeckModal();
      initComicCallouts();
      initQuestAndWalletSystem();
      try {
        generate3DPartThumbnails();
      } catch (err) {
        console.warn('3D thumbnail fallback:', err);
      }
      initCreativePointerAndWidgets();
      wireLessonHooks();
      rebuildComicCalloutsForMode();
    },
    stepCreative() {
      solveAndStepKinematics();
    },
    onFrameHook() {
      updateComicCalloutsProjection();
      updateFloatingGearBadgePosition();
    },
    updateCreativeHud,
    enterCreativeMode,
    exitCreativeMode
  };

  if (window.CN8_SCULTA_READY && window.CN8_APP) {
    window.CN8_CREATIVE.init();
  }
})();
