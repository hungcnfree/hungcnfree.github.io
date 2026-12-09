const SPREADSHEET_ID = '1-wMsFTXo8yBPkjuQQFuytSv5GXQW_v3IZxbujzsX18U';
const FIREBASE_URL = 'https://a52627-default-rtdb.asia-southeast1.firebasedatabase.app';
const FIREBASE_SECRET = 'YOUR_FIREBASE_DATABASE_SECRET_HERE';
const TEACHER_EMAIL = 'nonghungcn@gmail.com';
const ADMIN_PIN = '8526';
const TZ = 'Asia/Ho_Chi_Minh';

const ROSTER_8A5 = [
  "Nguyễn Thị Quỳnh Anh", "Chu Gia Bảo", "Điểu Thị Bích", "Nguyễn Thanh Bo",
  "Thạch Thị Hoàng Châu", "Trương Trần Ngọc Diễm", "Lê Văn Dương", "Nguyễn Mậu Thùy Dương",
  "Điểu Thị Đào", "Điểu Đạt", "Trần Văn Thành Đạt", "Trần Thị Ngọc Hà",
  "Điểu Thị Hiền", "Nguyễn Lâm Hùng", "Đinh Đại Đức Huy", "Điểu Thị Hương",
  "Điểu Khôi", "Lương Tuấn Kiệt", "Mông Thị Kim Lành", "Đỗ Triệu Tuyền Linh",
  "Điểu Thị Mai", "Thạch Thị Xuân Mai", "Nguyễn Thế Minh", "Điểu Thị Na",
  "Lê Thị Bảo Ngân", "Nguyễn Thị Nhi", "Vũ Ngọc Bảo Như", "Phan Trần Tấn Phát",
  "Điểu Phong", "Nghiêm Duy Phúc", "Nguyễn Văn Phúc", "Điểu Thị Quỳnh",
  "Nguyễn Thị Diễm Quỳnh", "Nguyễn Tấn Tài", "Điểu Đình Tâm", "Nguyễn Vũ Khắc Thành",
  "Lê Trịnh Thanh Thảo", "Nguyễn Mạnh Trường Thăng", "Điểu Tiến", "Lê Như Toàn",
  "Điểu Thị Trúc", "Điểu Trư", "Điểu Viễn", "Vi Quốc Việt",
  "Đào Triệu Vy", "Nguyễn Thành An"
];

/* ======================== ENTRY POINTS ======================== */

function doGet(e) {
  if (e && e.parameter && e.parameter.api === '1') {
    const force = e.parameter.nocache === '1';
    const data = force ? syncIncremental() : (fbGet_('public') || syncIncremental());
    return jsonResponse_(data);
  }
  return HtmlService.createHtmlOutputFromFile('Index')
    .setTitle('8A5 - Điểm danh & Xin phép')
    .addMetaTag('viewport', 'width=device-width, initial-scale=1.0')
    .setXFrameOptionsMode(HtmlService.XFrameOptionsMode.ALLOWALL);
}

function doPost(e) {
  try {
    const raw = (e && e.postData && e.postData.contents) ? e.postData.contents : '{}';
    const body = JSON.parse(raw);
    const action = body.action || '';

    if (action === 'submit_leave') return jsonResponse_(handleSubmitLeave_(body));
    if (action === 'submit_report') return jsonResponse_(handleSubmitReport_(body));
    if (action === 'admin_dashboard') return jsonResponse_(handleAdminDashboard_(body));
    if (action === 'admin_get_media') return jsonResponse_(handleAdminGetMedia_(body));
    if (action === 'admin_decide_report') return jsonResponse_(handleAdminDecideReport_(body));
    if (action === 'admin_revoke_leave') return jsonResponse_(handleAdminRevokeLeave_(body));
    if (action === 'admin_sync') return jsonResponse_(handleAdminSync_(body));

    return jsonResponse_({ ok: false, error: 'Hành động không hợp lệ.' });
  } catch (err) {
    return jsonResponse_({ ok: false, error: 'Lỗi xử lý: ' + (err && err.message ? err.message : String(err)) });
  }
}

function getAttendanceData(forceRefresh) {
  return forceRefresh ? syncIncremental() : (fbGet_('public') || syncIncremental());
}

function jsonResponse_(obj) {
  return ContentService
    .createTextOutput(JSON.stringify(obj))
    .setMimeType(ContentService.MimeType.JSON);
}

/* ======================== FIREBASE HELPERS ======================== */

function fbRequest_(path, method, payload) {
  const cleanPath = String(path || '').replace(/^\/+/, '');
  const url = FIREBASE_URL + '/' + cleanPath + '.json?auth=' + encodeURIComponent(FIREBASE_SECRET);
  const options = {
    method: method || 'get',
    contentType: 'application/json',
    muteHttpExceptions: true
  };
  if (payload !== undefined) {
    options.payload = JSON.stringify(payload);
  }
  const resp = UrlFetchApp.fetch(url, options);
  const code = resp.getResponseCode();
  const text = resp.getContentText();
  if (code < 200 || code >= 300) {
    throw new Error('Firebase HTTP ' + code + ': ' + text);
  }
  return text ? JSON.parse(text) : null;
}

function fbGet_(path) { return fbRequest_(path, 'get'); }
function fbPut_(path, data) { return fbRequest_(path, 'put', data); }
function fbPatch_(path, data) { return fbRequest_(path, 'patch', data); }

/* ======================== PARSING HELPERS ======================== */

function removeDiacritics_(str) {
  return String(str || '')
    .normalize('NFD')
    .replace(/[\u0300-\u036f]/g, '')
    .replace(/đ/g, 'd')
    .replace(/Đ/g, 'D')
    .toLowerCase()
    .trim();
}

function matchStudentName_(rawToken) {
  let cleaned = String(rawToken || '')
    .replace(/[\(\)\[\]\{\}\.\-:]/g, ' ')
    .replace(/\b(không phép|khong phep|có phép|co phep|phép|phep|không|khong|nghỉ|nghi|vắng|vang|bạn|ban|em|hs|kp|cp|op|p|k)\b/gi, ' ')
    .replace(/\s+/g, ' ')
    .trim();
  const norm = removeDiacritics_(cleaned);
  if (!norm) return String(rawToken || '').trim();

  // Ánh xạ nhanh các cách viết tắt phổ biến theo danh sách chuẩn 46 HS 8A5
  const ALIASES = {
    'an': 'Nguyễn Thành An',
    'thanh an': 'Nguyễn Thành An',
    't an': 'Nguyễn Thành An',
    'anh': 'Nguyễn Thị Quỳnh Anh',
    'quynh anh': 'Nguyễn Thị Quỳnh Anh',
    'q anh': 'Nguyễn Thị Quỳnh Anh',
    'v duong': 'Lê Văn Dương',
    'van duong': 'Lê Văn Dương',
    'lv duong': 'Lê Văn Dương',
    't duong': 'Nguyễn Mậu Thùy Dương',
    'thuy duong': 'Nguyễn Mậu Thùy Dương',
    'd dat': 'Điểu Đạt',
    'dieu dat': 'Điểu Đạt',
    't dat': 'Trần Văn Thành Đạt',
    'thanh dat': 'Trần Văn Thành Đạt',
    'd mai': 'Điểu Thị Mai',
    'thi mai': 'Điểu Thị Mai',
    'x mai': 'Thạch Thị Xuân Mai',
    'xuan mai': 'Thạch Thị Xuân Mai',
    'd phuc': 'Nghiêm Duy Phúc',
    'duy phuc': 'Nghiêm Duy Phúc',
    'v phuc': 'Nguyễn Văn Phúc',
    'van phuc': 'Nguyễn Văn Phúc',
    'd quynh': 'Điểu Thị Quỳnh',
    'thi quynh': 'Điểu Thị Quỳnh',
    'diem quynh': 'Nguyễn Thị Diễm Quỳnh'
  };
  if (ALIASES[norm]) return ALIASES[norm];

  // 1. Khớp chính xác toàn bộ họ tên (không dấu)
  for (const full of ROSTER_8A5) {
    if (removeDiacritics_(full) === norm) return full;
  }

  const tokens = norm.split(' ').filter(Boolean);
  const lastWord = tokens[tokens.length - 1];

  // 2. Lọc theo tên chính (từ cuối cùng)
  const matches = ROSTER_8A5.filter(full => {
    const parts = removeDiacritics_(full).split(' ');
    return parts[parts.length - 1] === lastWord;
  });

  if (matches.length === 1) return matches[0];
  if (matches.length > 1) {
    // Khớp 2 hoặc 3 từ cuối
    if (tokens.length >= 2) {
      const suffix2 = tokens.slice(-2).join(' ');
      const bySuffix = matches.find(f => removeDiacritics_(f).endsWith(suffix2));
      if (bySuffix) return bySuffix;

      // Khớp theo chữ cái đầu của họ/đệm (VD: "n v phuc", "t v t dat", "d t mai")
      const prefixTokens = tokens.slice(0, -1);
      const byInitial = matches.find(f => {
        const fParts = removeDiacritics_(f).split(' ').slice(0, -1);
        return prefixTokens.every(pt =>
          fParts.some(fp => fp === pt || (pt.length === 1 && fp.startsWith(pt)))
        );
      });
      if (byInitial) return byInitial;
    }
    return matches[0];
  }

  // 3. Khớp chứa chuỗi con
  const partial = ROSTER_8A5.find(f => removeDiacritics_(f).includes(norm));
  return partial || cleaned;
}

function parseAbsenceType_(rawToken) {
  const norm = removeDiacritics_(rawToken);
  return /(khong phep|\bkhong\b|\bkp\b|\bk\b)/.test(norm) ? 'K' : 'P';
}

function parseRawEntries_(rawText) {
  if (!rawText || !String(rawText).trim()) return [];
  const parts = String(rawText).split(/[,;\n]+/).map(s => s.trim()).filter(Boolean);
  const results = [];
  for (const part of parts) {
    const norm = removeDiacritics_(part);
    if (norm.includes(' va ')) {
      const type = parseAbsenceType_(part);
      part.split(/\s+(?:và|va)\s+/i).forEach(sn => {
        if (sn.trim()) results.push({ name: matchStudentName_(sn), type });
      });
    } else {
      results.push({ name: matchStudentName_(part), type: parseAbsenceType_(part) });
    }
  }
  return results;
}

function pad2_(n) { return n < 10 ? '0' + n : String(n); }
function toKeyId_(dateKey) { return String(dateKey || '').replace('/', '-'); }

function getWeekdayLabel_(dateObj) {
  const names = ['Chủ Nhật', 'Thứ Hai', 'Thứ Ba', 'Thứ Tư', 'Thứ Năm', 'Thứ Sáu', 'Thứ Bảy'];
  const idx = parseInt(Utilities.formatDate(dateObj, TZ, 'u'), 10) % 7;
  return names[idx];
}

function schoolYearMonthOrder_(m) {
  return m >= 9 ? (m - 9) : (m + 3);
}

/* ======================== SYNC SHEET -> FIREBASE ======================== */

function setupAutoSyncTrigger() {
  const triggers = ScriptApp.getProjectTriggers();
  triggers.forEach(t => {
    if (t.getHandlerFunction() === 'syncIncremental') {
      ScriptApp.deleteTrigger(t);
    }
  });
  ScriptApp.newTrigger('syncIncremental')
    .timeBased()
    .everyMinutes(10)
    .create();
  return syncAllFromSheet();
}

function syncAllFromSheet() {
  return runSync_(true);
}

function syncIncremental() {
  const data = runSync_(false);
  try {
    checkAndSendScheduledEmails_(data);
  } catch (err) {
    // Không làm gián đoạn luồng đồng bộ chính
  }
  return data;
}

function runSync_(fullRescan) {
  const ss = SpreadsheetApp.openById(SPREADSHEET_ID);
  const sheets = ss.getSheets();
  const now = new Date();
  const yesterdayDate = new Date(now.getTime() - 86400000);
  const todayKey = Utilities.formatDate(now, TZ, 'dd/MM');
  const yestKey = Utilities.formatDate(yesterdayDate, TZ, 'dd/MM');

  let historyDays = fullRescan ? {} : (fbGet_('private/historyDays') || {});
  const updatedDays = {};

  for (let i = 0; i < sheets.length; i++) {
    const sheet = sheets[i];
    const name = sheet.getName().trim();
    const m = name.match(/^(\d{1,2})[.,/\-](\d{1,2})$/);
    if (!m) continue;

    const d = parseInt(m[1], 10);
    const mo = parseInt(m[2], 10);
    const dateKey = pad2_(d) + '/' + pad2_(mo);
    const keyId = toKeyId_(dateKey);

    const mustRead = fullRescan || dateKey === todayKey || dateKey === yestKey || !historyDays[keyId];
    if (!mustRead) continue;

    const lastRow = sheet.getLastRow();
    if (lastRow < 1) continue;

    const values = sheet.getRange(1, 2, lastRow, 6).getValues();
    const row = values.find(r => String(r[0] || '').trim().toUpperCase() === '8A5');
    if (!row) continue;

    const mCount = row[2];
    const mText = row[3];
    const aCount = row[4];
    const aText = row[5];

    const morning = (mCount === '' || mCount === null) && !String(mText || '').trim()
      ? null
      : parseRawEntries_(mText);
    const afternoon = (aCount === '' || aCount === null) && !String(aText || '').trim()
      ? null
      : parseRawEntries_(aText);

    const record = { date: dateKey, day: d, month: mo, morning: morning, afternoon: afternoon };
    historyDays[keyId] = record;
    updatedDays[keyId] = record;
  }

  if (fullRescan) {
    fbPut_('private/historyDays', historyDays);
  } else if (Object.keys(updatedDays).length > 0) {
    fbPatch_('private/historyDays', updatedDays);
  }

  return rebuildPublicSnapshot_(historyDays);
}

/* ======================== RECONCILIATION ENGINE ======================== */

function cloneItems_(arr) {
  if (arr === null || arr === undefined) return null;
  return arr.map(it => ({ name: it.name, type: it.type, note: it.note || '' }));
}

function rebuildPublicSnapshot_(preloadedHistory) {
  const now = new Date();
  const yesterdayDate = new Date(now.getTime() - 86400000);
  const curMonth = parseInt(Utilities.formatDate(now, TZ, 'MM'), 10);
  const curYear = parseInt(Utilities.formatDate(now, TZ, 'yyyy'), 10);
  const todayKey = Utilities.formatDate(now, TZ, 'dd/MM');
  const yestKey = Utilities.formatDate(yesterdayDate, TZ, 'dd/MM');

  const historyDays = preloadedHistory || fbGet_('private/historyDays') || {};
  const reportsObj = fbGet_('private/reports') || {};
  const leavesObj = fbGet_('private/leaves') || {};

  const reports = Object.keys(reportsObj).map(k => reportsObj[k]).filter(Boolean);
  const leaves = Object.keys(leavesObj).map(k => leavesObj[k]).filter(Boolean);

  // Tạo bản sao dữ liệu gốc để hợp nhất (tuyệt đối không sửa Sheet gốc)
  const dayMap = {};
  Object.keys(historyDays).forEach(k => {
    const rec = historyDays[k];
    if (!rec || !rec.date) return;
    dayMap[rec.date] = {
      date: rec.date,
      day: rec.day,
      month: rec.month,
      morning: cloneItems_(rec.morning),
      afternoon: cloneItems_(rec.afternoon),
      correctedPresent: []
    };
  });

  function ensureDay_(dateKey) {
    if (!dayMap[dateKey]) {
      const p = dateKey.split('/');
      dayMap[dateKey] = {
        date: dateKey,
        day: parseInt(p[0], 10),
        month: parseInt(p[1], 10),
        morning: null,
        afternoon: null,
        correctedPresent: []
      };
    }
    return dayMap[dateKey];
  }

  // 1. Liên thông ĐƠN XIN PHÉP NGHỈ (tự động thông qua P khi có ảnh + chữ ký)
  const leavesSummary = [];
  leaves.forEach(lv => {
    if (lv.status !== 'approved') return;
    leavesSummary.push({
      id: lv.id,
      dateKey: lv.dateKey,
      weekday: lv.weekday || '',
      sessions: lv.sessions || [],
      studentName: lv.studentName,
      parentName: lv.parentName || '',
      reason: lv.reason || '',
      createdAt: lv.createdAt || ''
    });

    const dayRec = ensureDay_(lv.dateKey);
    (lv.sessions || []).forEach(sess => {
      const field = sess === 'Sáng' ? 'morning' : 'afternoon';
      if (dayRec[field] === null) dayRec[field] = [];
      const existing = dayRec[field].find(it => it.name === lv.studentName);
      if (existing) {
        existing.type = 'P';
        existing.note = 'Có đơn xin phép';
      } else {
        dayRec[field].push({ name: lv.studentName, type: 'P', note: 'Có đơn xin phép' });
      }
    });
  });

  // 2. Hợp nhất BÁO CÁO SAI SÓT ĐÃ ĐƯỢC GVCN DUYỆT (quyền tối cao)
  const pendingReports = [];
  reports.forEach(rp => {
    if (rp.status === 'pending') {
      pendingReports.push({
        dateKey: rp.dateKey,
        session: rp.session,
        studentName: rp.studentName,
        actionType: rp.actionType
      });
      return;
    }
    if (rp.status !== 'approved') return;

    const dayRec = ensureDay_(rp.dateKey);
    const field = rp.session === 'Sáng' ? 'morning' : 'afternoon';
    if (dayRec[field] === null) dayRec[field] = [];

    const idx = dayRec[field].findIndex(it => it.name === rp.studentName);
    if (rp.actionType === 'present') {
      if (idx !== -1) dayRec[field].splice(idx, 1);
      dayRec.correctedPresent.push({ session: rp.session, name: rp.studentName });
    } else if (rp.actionType === 'to_P') {
      if (idx !== -1) {
        dayRec[field][idx].type = 'P';
        dayRec[field][idx].note = 'Đã đính chính (K→P)';
      } else {
        dayRec[field].push({ name: rp.studentName, type: 'P', note: 'Đã đính chính' });
      }
    } else if (rp.actionType === 'to_K') {
      if (idx !== -1) {
        dayRec[field][idx].type = 'K';
        dayRec[field][idx].note = 'Đã đính chính (P→K)';
      } else {
        dayRec[field].push({ name: rp.studentName, type: 'K', note: 'Đã đính chính' });
      }
    } else if (rp.actionType === 'add_P' || rp.actionType === 'add_K') {
      const t = rp.actionType === 'add_K' ? 'K' : 'P';
      if (idx !== -1) {
        dayRec[field][idx].type = t;
        dayRec[field][idx].note = 'Đã đính chính';
      } else {
        dayRec[field].push({ name: rp.studentName, type: t, note: 'Đã đính chính' });
      }
    }
  });

  // 3. Tính Tuần này (Thứ Hai -> Chủ Nhật)
  const isoDay = parseInt(Utilities.formatDate(now, TZ, 'u'), 10); // 1=Mon .. 7=Sun
  const mondayMs = now.getTime() - (isoDay - 1) * 86400000;
  const weekRecords = [];
  for (let offset = 0; offset < 7; offset++) {
    const dt = new Date(mondayMs + offset * 86400000);
    const dk = Utilities.formatDate(dt, TZ, 'dd/MM');
    const rec = dayMap[dk] || { date: dk, morning: null, afternoon: null, correctedPresent: [] };
    weekRecords.push({
      date: dk,
      weekday: getWeekdayLabel_(dt),
      isToday: dk === todayKey,
      morning: rec.morning,
      afternoon: rec.afternoon,
      correctedPresent: rec.correctedPresent || []
    });
  }

  // 4. Tính Tháng này & Tổng kết từ đầu năm học
  const monthRecords = [];
  const yearMonthMap = {};
  const yearStudentMap = {};
  let yearTotal = 0, yearTotalP = 0, yearTotalK = 0;

  const allDaysSorted = Object.values(dayMap).sort((a, b) => {
    const moDiff = schoolYearMonthOrder_(a.month) - schoolYearMonthOrder_(b.month);
    return moDiff !== 0 ? moDiff : (a.day - b.day);
  });

  allDaysSorted.forEach(rec => {
    const sessions = [
      { label: 'Sáng', list: rec.morning },
      { label: 'Chiều', list: rec.afternoon }
    ];
    sessions.forEach(s => {
      if (!s.list || s.list.length === 0) return;

      if (rec.month === curMonth) {
        monthRecords.push({ date: rec.date, session: s.label, items: s.list });
      }

      if (!yearMonthMap[rec.month]) {
        yearMonthMap[rec.month] = { month: rec.month, label: 'Tháng ' + rec.month, P: 0, K: 0, total: 0 };
      }

      s.list.forEach(it => {
        yearTotal++;
        if (it.type === 'K') yearTotalK++; else yearTotalP++;
        yearMonthMap[rec.month].total++;
        yearMonthMap[rec.month][it.type]++;

        if (!yearStudentMap[it.name]) {
          yearStudentMap[it.name] = { name: it.name, P: 0, K: 0, total: 0 };
        }
        yearStudentMap[it.name].total++;
        yearStudentMap[it.name][it.type]++;
      });
    });
  });

  const yearMonthlyStats = Object.values(yearMonthMap).sort(
    (a, b) => schoolYearMonthOrder_(a.month) - schoolYearMonthOrder_(b.month)
  );
  const yearStudentStats = Object.values(yearStudentMap).sort(
    (a, b) => (b.total - a.total) || (b.K - a.K) || a.name.localeCompare(b.name, 'vi')
  );

  const publicPayload = {
    version: 2,
    updatedAt: Utilities.formatDate(now, TZ, 'HH:mm - dd/MM/yyyy'),
    curMonth: curMonth,
    curYear: curYear,
    today: dayMap[todayKey] || { date: todayKey, morning: null, afternoon: null, correctedPresent: [] },
    yesterday: dayMap[yestKey] || { date: yestKey, morning: null, afternoon: null, correctedPresent: [] },
    weekRecords: weekRecords,
    monthRecords: monthRecords,
    yearSummary: {
      total: yearTotal,
      totalP: yearTotalP,
      totalK: yearTotalK,
      monthly: yearMonthlyStats,
      students: yearStudentStats
    },
    pendingReports: pendingReports,
    leavesSummary: leavesSummary.slice(-50).reverse()
  };

  fbPut_('public', publicPayload);
  return publicPayload;
}

/* ======================== HANDLERS: XIN PHÉP NGHỈ ======================== */

function dataUrlToBlob_(dataUrl, baseName) {
  const m = String(dataUrl || '').match(/^data:(image\/[a-zA-Z0-9.+-]+);base64,(.+)$/);
  if (!m) return null;
  const mime = m[1];
  const ext = mime.indexOf('png') !== -1 ? 'png' : 'jpg';
  const bytes = Utilities.base64Decode(m[2]);
  return Utilities.newBlob(bytes, mime, baseName + '.' + ext);
}

function handleSubmitLeave_(body) {
  const studentName = String(body.studentName || '').trim();
  const dateKey = String(body.dateKey || '').trim();
  const weekday = String(body.weekday || '').trim();
  const sessions = Array.isArray(body.sessions) ? body.sessions.filter(s => s === 'Sáng' || s === 'Chiều') : [];
  const reason = String(body.reason || '').trim();
  const parentName = String(body.parentName || '').trim();
  const photoDataUrl = String(body.photoDataUrl || '');
  const signatureDataUrl = String(body.signatureDataUrl || '');

  if (ROSTER_8A5.indexOf(studentName) === -1) return { ok: false, error: 'Vui lòng chọn đúng họ tên học sinh lớp 8A5.' };
  if (!/^\d{2}\/\d{2}$/.test(dateKey)) return { ok: false, error: 'Ngày xin nghỉ không hợp lệ.' };
  if (sessions.length === 0) return { ok: false, error: 'Vui lòng tích chọn ít nhất 1 buổi nghỉ (Sáng hoặc Chiều).' };
  if (!reason) return { ok: false, error: 'Vui lòng nhập lý do xin nghỉ.' };
  if (!photoDataUrl.startsWith('data:image/')) return { ok: false, error: 'Ảnh chụp minh chứng là bắt buộc.' };
  if (!signatureDataUrl.startsWith('data:image/')) return { ok: false, error: 'Chữ ký phụ huynh là bắt buộc.' };

  const now = new Date();
  const id = 'LV_' + now.getTime() + '_' + Math.floor(Math.random() * 1000);
  const createdAt = Utilities.formatDate(now, TZ, 'HH:mm - dd/MM/yyyy');

  const leaveMeta = {
    id: id,
    createdAt: createdAt,
    dateKey: dateKey,
    weekday: weekday,
    sessions: sessions,
    studentName: studentName,
    className: '8A5',
    reason: reason,
    parentName: parentName || 'Phụ huynh học sinh',
    status: 'approved', // Tự động thông qua P khi đã có đủ ảnh minh chứng + chữ ký
    hasPhoto: true,
    hasSignature: true
  };

  fbPut_('private/leaves/' + id, leaveMeta);
  fbPut_('private/leaveMedia/' + id, {
    photoDataUrl: photoDataUrl,
    signatureDataUrl: signatureDataUrl
  });

  // Cập nhật ngay nhánh /public để liên thông tức thì với bảng điểm danh
  const publicData = rebuildPublicSnapshot_();

  // Gửi Email tự động về cho GVCN kèm Ảnh minh chứng & Chữ ký
  let emailSent = false;
  try {
    const attachments = [];
    const photoBlob = dataUrlToBlob_(photoDataUrl, 'MinhChung_' + removeDiacritics_(studentName).replace(/\s+/g, '_'));
    const sigBlob = dataUrlToBlob_(signatureDataUrl, 'ChuKy_' + removeDiacritics_(studentName).replace(/\s+/g, '_'));
    if (photoBlob) attachments.push(photoBlob);
    if (sigBlob) attachments.push(sigBlob);

    const subject = '[8A5 - Xin phép nghỉ] ' + studentName + ' — ' + (weekday ? weekday + ', ' : '') + dateKey + ' (' + sessions.join(' & ') + ')';
    const htmlBody =
      '<div style="font-family:Arial,sans-serif;max-width:560px;line-height:1.6;color:#1e293b;">' +
      '<h2 style="color:#e11d48;margin-bottom:8px;">📋 ĐƠN XIN PHÉP NGHỈ HỌC — LỚP 8A5</h2>' +
      '<p style="margin:4px 0;">Hệ thống vừa tiếp nhận đơn xin phép nghỉ (đã tự động cập nhật trạng thái <b>Nghỉ có phép - P</b> trên bảng điểm danh lớp):</p>' +
      '<table style="width:100%;border-collapse:collapse;margin:12px 0;font-size:14px;">' +
      '<tr><td style="padding:6px 8px;border:1px solid #e2e8f0;background:#f8fafc;width:36%;"><b>Học sinh</b></td><td style="padding:6px 8px;border:1px solid #e2e8f0;"><b>' + studentName + '</b> (Lớp 8A5)</td></tr>' +
      '<tr><td style="padding:6px 8px;border:1px solid #e2e8f0;background:#f8fafc;"><b>Ngày nghỉ</b></td><td style="padding:6px 8px;border:1px solid #e2e8f0;">' + (weekday ? weekday + ', ' : '') + dateKey + '</td></tr>' +
      '<tr><td style="padding:6px 8px;border:1px solid #e2e8f0;background:#f8fafc;"><b>Buổi nghỉ</b></td><td style="padding:6px 8px;border:1px solid #e2e8f0;">' + sessions.join(', ') + '</td></tr>' +
      '<tr><td style="padding:6px 8px;border:1px solid #e2e8f0;background:#f8fafc;"><b>Lý do</b></td><td style="padding:6px 8px;border:1px solid #e2e8f0;">' + reason + '</td></tr>' +
      '<tr><td style="padding:6px 8px;border:1px solid #e2e8f0;background:#f8fafc;"><b>Phụ huynh ký</b></td><td style="padding:6px 8px;border:1px solid #e2e8f0;">' + leaveMeta.parentName + '</td></tr>' +
      '<tr><td style="padding:6px 8px;border:1px solid #e2e8f0;background:#f8fafc;"><b>Thời gian gửi</b></td><td style="padding:6px 8px;border:1px solid #e2e8f0;">' + createdAt + '</td></tr>' +
      '</table>' +
      '<p style="font-size:13px;color:#475569;">📎 Ảnh chụp minh chứng và chữ ký phụ huynh được đính kèm trực tiếp trong email này. Thầy có thể xem lại hoặc thu hồi đơn bất kỳ lúc nào trong mục <b>🔒 GVCN</b> trên web.</p>' +
      '</div>';

    MailApp.sendEmail({
      to: TEACHER_EMAIL,
      subject: subject,
      htmlBody: htmlBody,
      attachments: attachments
    });
    emailSent = true;
  } catch (mailErr) {
    // Không làm hỏng đơn nếu lỗi gửi mail
  }

  return { ok: true, id: id, emailSent: emailSent, data: publicData };
}

/* ======================== HANDLERS: BÁO CÁO SAI SÓT (CHỐNG SPAM) ======================== */

function sanitizeKey_(str) {
  return String(str || '').replace(/[^a-zA-Z0-9_-]/g, '_').slice(0, 64);
}

function handleSubmitReport_(body) {
  const studentName = String(body.studentName || '').trim();
  const dateKey = String(body.dateKey || '').trim();
  const session = String(body.session || '').trim();
  const actionType = String(body.actionType || '').trim();
  const reason = String(body.reason || '').trim();
  const reporterName = String(body.reporterName || '').trim();
  const deviceId = sanitizeKey_(body.deviceId || '');
  const ipHash = sanitizeKey_(body.ipHash || '');

  if (ROSTER_8A5.indexOf(studentName) === -1) return { ok: false, error: 'Vui lòng chọn đúng học sinh lớp 8A5.' };
  if (!/^\d{2}\/\d{2}$/.test(dateKey)) return { ok: false, error: 'Ngày báo sai sót không hợp lệ.' };
  if (session !== 'Sáng' && session !== 'Chiều') return { ok: false, error: 'Buổi không hợp lệ.' };
  if (['present', 'to_P', 'to_K', 'add_P', 'add_K'].indexOf(actionType) === -1) return { ok: false, error: 'Loại điều chỉnh không hợp lệ.' };
  if (!reason) return { ok: false, error: 'Vui lòng mô tả ngắn gọn nội dung sai sót.' };

  const now = new Date();
  const todayYMD = Utilities.formatDate(now, TZ, 'yyyy-MM-dd');

  // Chống spam lớp 1: 1 lần / ngày / thiết bị
  if (deviceId) {
    const devUsed = fbGet_('private/rateLimits/' + todayYMD + '/dev_' + deviceId);
    if (devUsed) {
      return { ok: false, error: 'Thiết bị này hôm nay đã gửi 1 báo cáo sai sót (giới hạn 1 lần/ngày để tránh spam).' };
    }
  }

  // Chống spam lớp 2: 1 lần / ngày / IP
  if (ipHash) {
    const ipUsed = fbGet_('private/rateLimits/' + todayYMD + '/ip_' + ipHash);
    if (ipUsed) {
      return { ok: false, error: 'Địa chỉ IP này hôm nay đã gửi 1 báo cáo sai sót (giới hạn 1 lần/ngày).' };
    }
  }

  // Chống spam lớp 3: Không trùng phiếu đang chờ duyệt cho cùng (HS + Ngày + Buổi)
  const existingReports = fbGet_('private/reports') || {};
  const duplicate = Object.values(existingReports).some(
    r => r && r.status === 'pending' && r.dateKey === dateKey && r.session === session && r.studentName === studentName
  );
  if (duplicate) {
    return { ok: false, error: 'Đã có phiếu báo sai sót cho em ' + studentName + ' (' + session + ' ' + dateKey + ') đang chờ GVCN xử lý.' };
  }

  const id = 'RP_' + now.getTime() + '_' + Math.floor(Math.random() * 1000);
  const createdAt = Utilities.formatDate(now, TZ, 'HH:mm - dd/MM/yyyy');

  const report = {
    id: id,
    createdAt: createdAt,
    dateKey: dateKey,
    session: session,
    studentName: studentName,
    actionType: actionType,
    reason: reason,
    reporterName: reporterName || 'Phụ huynh / Học sinh',
    deviceId: deviceId,
    ipHash: ipHash,
    status: 'pending'
  };

  fbPut_('private/reports/' + id, report);
  if (deviceId) fbPut_('private/rateLimits/' + todayYMD + '/dev_' + deviceId, createdAt);
  if (ipHash) fbPut_('private/rateLimits/' + todayYMD + '/ip_' + ipHash, createdAt);

  const publicData = rebuildPublicSnapshot_();
  return { ok: true, id: id, data: publicData };
}

/* ======================== HANDLERS: CỔNG QUẢN TRỊ GVCN ======================== */

function verifyPin_(pin) {
  return String(pin || '').trim() === ADMIN_PIN;
}

function handleAdminDashboard_(body) {
  if (!verifyPin_(body.pin)) return { ok: false, error: 'Sai mã PIN GVCN.' };
  const reportsObj = fbGet_('private/reports') || {};
  const leavesObj = fbGet_('private/leaves') || {};
  const reports = Object.values(reportsObj).filter(Boolean).reverse();
  const leaves = Object.values(leavesObj).filter(Boolean).reverse();
  return { ok: true, reports: reports, leaves: leaves };
}

function handleAdminGetMedia_(body) {
  if (!verifyPin_(body.pin)) return { ok: false, error: 'Sai mã PIN GVCN.' };
  const id = sanitizeKey_(body.id || '');
  const media = fbGet_('private/leaveMedia/' + id);
  return { ok: true, media: media || null };
}

function handleAdminDecideReport_(body) {
  if (!verifyPin_(body.pin)) return { ok: false, error: 'Sai mã PIN GVCN.' };
  const id = sanitizeKey_(body.id || '');
  const decision = body.decision === 'approved' ? 'approved' : 'rejected';
  fbPatch_('private/reports/' + id, {
    status: decision,
    decidedAt: Utilities.formatDate(new Date(), TZ, 'HH:mm - dd/MM/yyyy')
  });
  const publicData = rebuildPublicSnapshot_();
  return { ok: true, data: publicData };
}

function handleAdminRevokeLeave_(body) {
  if (!verifyPin_(body.pin)) return { ok: false, error: 'Sai mã PIN GVCN.' };
  const id = sanitizeKey_(body.id || '');
  const newStatus = body.status === 'approved' ? 'approved' : 'revoked';
  fbPatch_('private/leaves/' + id, { status: newStatus });
  const publicData = rebuildPublicSnapshot_();
  return { ok: true, data: publicData };
}

function handleAdminSync_(body) {
  if (!verifyPin_(body.pin)) return { ok: false, error: 'Sai mã PIN GVCN.' };
  const full = Boolean(body.full);
  const publicData = full ? syncAllFromSheet() : syncIncremental();
  return { ok: true, data: publicData };
}

/* ======================== EMAIL BÁO DANH ĐỊNH KỲ ======================== */
// Buổi Sáng: 07:45 (Thứ Hai - Thứ Sáu)
// Buổi Chiều: 14:30 (Thứ Hai - Thứ Tư)

function checkAndSendScheduledEmails_(publicData) {
  if (!publicData || !publicData.today) return;
  const now = new Date();
  const isoDay = parseInt(Utilities.formatDate(now, TZ, 'u'), 10); // 1=T2 .. 7=CN
  const hh = parseInt(Utilities.formatDate(now, TZ, 'HH'), 10);
  const mm = parseInt(Utilities.formatDate(now, TZ, 'mm'), 10);
  const mins = hh * 60 + mm;
  const todayYMD = Utilities.formatDate(now, TZ, 'yyyy-MM-dd');

  // 1. Buổi Sáng: 07:45 (T2 - T6). Nếu 07:45 sổ chưa nhập, tự đợi tới tối đa 08:15
  if (isoDay >= 1 && isoDay <= 5 && mins >= 465 && mins <= 570) {
    const hasData = publicData.today.morning !== null && publicData.today.morning !== undefined;
    if (hasData || mins >= 495) {
      const sent = fbGet_('private/emailLog/' + todayYMD + '/morning');
      if (!sent) {
        sendSessionEmail_('Sáng', publicData.today.date, publicData.today.morning);
        fbPut_('private/emailLog/' + todayYMD + '/morning', Utilities.formatDate(now, TZ, 'HH:mm:ss'));
      }
    }
  }

  // 2. Buổi Chiều: 14:30 (T2 - T4). Nếu 14:30 sổ chưa nhập, tự đợi tới tối đa 15:00
  if (isoDay >= 1 && isoDay <= 3 && mins >= 870 && mins <= 990) {
    const hasData = publicData.today.afternoon !== null && publicData.today.afternoon !== undefined;
    if (hasData || mins >= 900) {
      const sent = fbGet_('private/emailLog/' + todayYMD + '/afternoon');
      if (!sent) {
        sendSessionEmail_('Chiều', publicData.today.date, publicData.today.afternoon);
        fbPut_('private/emailLog/' + todayYMD + '/afternoon', Utilities.formatDate(now, TZ, 'HH:mm:ss'));
      }
    }
  }
}

function sendSessionEmail_(sessionLabel, dateKey, list) {
  const totalClass = ROSTER_8A5.length;
  const now = new Date();
  const weekday = getWeekdayLabel_(now);
  let subject = '';
  let bodyHtml = '';

  if (list === null || list === undefined) {
    subject = '[8A5 - ' + sessionLabel + ' ' + dateKey + '] Chưa cập nhật sổ điểm danh';
    bodyHtml =
      '<div style="font-family:Arial,sans-serif;font-size:14px;color:#1e293b;line-height:1.6;">' +
      '<p><b>Điểm danh lớp 8A5 — Buổi ' + sessionLabel + ' (' + weekday + ', ' + dateKey + ')</b></p>' +
      '<p style="color:#64748b;">Hiện sổ điểm danh chưa có dữ liệu buổi ' + sessionLabel.toLowerCase() + '.</p>' +
      '<p style="font-size:12px;"><a href="https://hungcnfree.github.io/8A5-2627/">Xem trang điểm danh 8A5</a></p>' +
      '</div>';
  } else {
    const pList = list.filter(x => x.type !== 'K');
    const kList = list.filter(x => x.type === 'K');
    const present = totalClass - list.length;

    if (list.length === 0) {
      subject = '[8A5 - ' + sessionLabel + ' ' + dateKey + '] Sĩ số ' + totalClass + '/' + totalClass + ' (Đi học đủ)';
      bodyHtml =
        '<div style="font-family:Arial,sans-serif;font-size:14px;color:#1e293b;line-height:1.6;">' +
        '<p><b>Điểm danh lớp 8A5 — Buổi ' + sessionLabel + ' (' + weekday + ', ' + dateKey + ')</b></p>' +
        '<p style="color:#059669;font-weight:bold;">✅ Sĩ số: ' + totalClass + '/' + totalClass + ' — Đi học đầy đủ (0 vắng).</p>' +
        '<p style="font-size:12px;"><a href="https://hungcnfree.github.io/8A5-2627/">Xem chi tiết trên web 8A5</a></p>' +
        '</div>';
    } else {
      subject = '[8A5 - ' + sessionLabel + ' ' + dateKey + '] ' + present + '/' + totalClass + ' — Vắng ' + list.length + ' (' + pList.length + ' P, ' + kList.length + ' K)';
      const fmtList = arr => arr.map(x => '• <b>' + x.name + '</b>' + (x.note ? ' <i>(' + x.note + ')</i>' : '')).join('<br/>');
      bodyHtml =
        '<div style="font-family:Arial,sans-serif;font-size:14px;color:#1e293b;line-height:1.6;">' +
        '<p><b>Điểm danh lớp 8A5 — Buổi ' + sessionLabel + ' (' + weekday + ', ' + dateKey + ')</b></p>' +
        '<p><b>Sĩ số:</b> ' + present + '/' + totalClass + ' &nbsp;|&nbsp; <b>Vắng:</b> ' + list.length + ' (' + pList.length + ' P, ' + kList.length + ' K)</p>' +
        (kList.length > 0 ? '<p style="color:#dc2626;margin:6px 0;"><b>❌ Không phép (' + kList.length + '):</b><br/>' + fmtList(kList) + '</p>' : '') +
        (pList.length > 0 ? '<p style="color:#0f766e;margin:6px 0;"><b>📝 Có phép (' + pList.length + '):</b><br/>' + fmtList(pList) + '</p>' : '') +
        '<p style="font-size:12px;margin-top:10px;"><a href="https://hungcnfree.github.io/8A5-2627/">Mở cổng 8A5-2627</a></p>' +
        '</div>';
    }
  }

  MailApp.sendEmail({
    to: TEACHER_EMAIL,
    subject: subject,
    htmlBody: bodyHtml
  });
}

function testSendMorningEmail() {
  const data = fbGet_('public') || syncIncremental();
  sendSessionEmail_('Sáng', data.today.date, data.today.morning);
}

function testSendAfternoonEmail() {
  const data = fbGet_('public') || syncIncremental();
  sendSessionEmail_('Chiều', data.today.date, data.today.afternoon);
}
