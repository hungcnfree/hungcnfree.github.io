const SPREADSHEET_ID = '1-wMsFTXo8yBPkjuQQFuytSv5GXQW_v3IZxbujzsX18U';
const ADMIN_PIN = '8526';
const FIREBASE_VAULT_TOKEN = 'YOUR_VAULT_TOKEN';
const MEDIA_HMAC_SECRET = 'YOUR_HMAC_SECRET';
const CACHE_KEY_FULL = 'ATTENDANCE_8A5_FULL_YEAR_V5';
const CACHE_TTL_SECONDS = 180;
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

function doGet(e) {
  if (e && e.parameter && e.parameter.api === '1') {
    const force = e.parameter.nocache === '1';
    const data = getAttendanceData(force);
    return jsonResponse_(data);
  }
  return HtmlService.createHtmlOutputFromFile('Index')
    .setTitle('8A5 - Điểm danh & Xin phép')
    .addMetaTag('viewport', 'width=device-width, initial-scale=1.0')
    .setXFrameOptionsMode(HtmlService.XFrameOptionsMode.ALLOWALL);
}

function computeMediaKey_(leaveId) {
  const sig = Utilities.computeHmacSha256Signature(String(leaveId || ''), MEDIA_HMAC_SECRET);
  return 'MK_' + sig.map(b => ('0' + (b & 0xff).toString(16)).slice(-2)).join('').slice(0, 40);
}

function doPost(e) {
  try {
    const raw = (e && e.postData && e.postData.contents) ? e.postData.contents : '{}';
    const body = JSON.parse(raw);
    const action = body.action || '';

    if (action === 'sign_leave_id') {
      const id = String(body.id || '').trim();
      if (!/^LV_\d+_[a-z0-9]+$/i.test(id)) return jsonResponse_({ ok: false, error: 'Mã đơn không hợp lệ.' });
      return jsonResponse_({ ok: true, mediaKey: computeMediaKey_(id) });
    }

    if (action === 'verify_pin') {
      if (String(body.pin || '').trim() !== ADMIN_PIN) {
        return jsonResponse_({ ok: false, error: 'Sai mã PIN Giáo viên chủ nhiệm.' });
      }
      return jsonResponse_({ ok: true, vaultToken: FIREBASE_VAULT_TOKEN });
    }

    if (action === 'admin_media_key') {
      if (String(body.pin || '').trim() !== ADMIN_PIN) {
        return jsonResponse_({ ok: false, error: 'Sai mã PIN Giáo viên chủ nhiệm.' });
      }
      return jsonResponse_({ ok: true, mediaKey: computeMediaKey_(body.id || '') });
    }

    if (action === 'admin_sync') {
      if (String(body.pin || '').trim() !== ADMIN_PIN) {
        return jsonResponse_({ ok: false, error: 'Sai mã PIN Giáo viên chủ nhiệm.' });
      }
      const data = getAttendanceData(true);
      return jsonResponse_({ ok: true, vaultToken: FIREBASE_VAULT_TOKEN, data: data });
    }

    return jsonResponse_({ ok: false, error: 'Hành động không hợp lệ.' });
  } catch (err) {
    return jsonResponse_({ ok: false, error: 'Lỗi xử lý: ' + (err && err.message ? err.message : String(err)) });
  }
}

function jsonResponse_(obj) {
  return ContentService
    .createTextOutput(JSON.stringify(obj))
    .setMimeType(ContentService.MimeType.JSON);
}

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

  const ALIASES = {
    'an': 'Nguyễn Thành An', 'thanh an': 'Nguyễn Thành An', 't an': 'Nguyễn Thành An',
    'anh': 'Nguyễn Thị Quỳnh Anh', 'quynh anh': 'Nguyễn Thị Quỳnh Anh', 'q anh': 'Nguyễn Thị Quỳnh Anh',
    'v duong': 'Lê Văn Dương', 'van duong': 'Lê Văn Dương', 'lv duong': 'Lê Văn Dương',
    't duong': 'Nguyễn Mậu Thùy Dương', 'thuy duong': 'Nguyễn Mậu Thùy Dương',
    'd dat': 'Điểu Đạt', 'dieu dat': 'Điểu Đạt',
    't dat': 'Trần Văn Thành Đạt', 'thanh dat': 'Trần Văn Thành Đạt',
    'd mai': 'Điểu Thị Mai', 'thi mai': 'Điểu Thị Mai',
    'x mai': 'Thạch Thị Xuân Mai', 'xuan mai': 'Thạch Thị Xuân Mai',
    'd phuc': 'Nghiêm Duy Phúc', 'duy phuc': 'Nghiêm Duy Phúc',
    'v phuc': 'Nguyễn Văn Phúc', 'van phuc': 'Nguyễn Văn Phúc',
    'd quynh': 'Điểu Thị Quỳnh', 'thi quynh': 'Điểu Thị Quỳnh',
    'diem quynh': 'Nguyễn Thị Diễm Quỳnh'
  };
  if (ALIASES[norm]) return ALIASES[norm];

  for (const full of ROSTER_8A5) {
    if (removeDiacritics_(full) === norm) return full;
  }

  const tokens = norm.split(' ').filter(Boolean);
  const lastWord = tokens[tokens.length - 1];
  const matches = ROSTER_8A5.filter(full => {
    const parts = removeDiacritics_(full).split(' ');
    return parts[parts.length - 1] === lastWord;
  });

  if (matches.length === 1) return matches[0];
  if (matches.length > 1) {
    if (tokens.length >= 2) {
      const suffix2 = tokens.slice(-2).join(' ');
      const bySuffix = matches.find(f => removeDiacritics_(f).endsWith(suffix2));
      if (bySuffix) return bySuffix;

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

  return ROSTER_8A5.find(f => removeDiacritics_(f).includes(norm)) || cleaned;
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
        if (sn.trim()) results.push({ name: matchStudentName_(sn), type: type, note: '' });
      });
    } else {
      results.push({ name: matchStudentName_(part), type: parseAbsenceType_(part), note: '' });
    }
  }
  return results;
}

function pad2_(n) { return n < 10 ? '0' + n : String(n); }

function getWeekdayLabel_(dateObj) {
  const names = ['Chủ Nhật', 'Thứ Hai', 'Thứ Ba', 'Thứ Tư', 'Thứ Năm', 'Thứ Sáu', 'Thứ Bảy'];
  const idx = parseInt(Utilities.formatDate(dateObj, TZ, 'u'), 10) % 7;
  return names[idx];
}

function schoolYearMonthOrder_(m) {
  return m >= 9 ? (m - 9) : (m + 3);
}

function getAttendanceData(forceRefresh) {
  const cache = CacheService.getScriptCache();
  if (!forceRefresh) {
    const cached = cache.get(CACHE_KEY_FULL);
    if (cached) {
      try { return JSON.parse(cached); } catch (e) {}
    }
  }

  const ss = SpreadsheetApp.openById(SPREADSHEET_ID);
  const sheets = ss.getSheets();
  const now = new Date();
  const yesterdayDate = new Date(now.getTime() - 86400000);

  const curMonth = parseInt(Utilities.formatDate(now, TZ, 'MM'), 10);
  const curYear = parseInt(Utilities.formatDate(now, TZ, 'yyyy'), 10);
  const todayKey = Utilities.formatDate(now, TZ, 'dd/MM');
  const yestKey = Utilities.formatDate(yesterdayDate, TZ, 'dd/MM');

  const dayMap = {};

  for (let i = 0; i < sheets.length; i++) {
    const sheet = sheets[i];
    const name = sheet.getName().trim();
    const m = name.match(/^(\d{1,2})[.,/\-](\d{1,2})$/);
    if (!m) continue;

    const d = parseInt(m[1], 10);
    const mo = parseInt(m[2], 10);
    const dateKey = pad2_(d) + '/' + pad2_(mo);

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

    dayMap[dateKey] = { date: dateKey, day: d, month: mo, morning: morning, afternoon: afternoon, correctedPresent: [] };
  }

  const isoDay = parseInt(Utilities.formatDate(now, TZ, 'u'), 10);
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
      correctedPresent: []
    });
  }

  const monthRecords = [];
  const yearMonthMap = {};
  const yearStudentMap = {};
  let yearTotal = 0, yearTotalP = 0, yearTotalK = 0;

  const allDaysSorted = Object.values(dayMap).sort((a, b) => {
    const moDiff = schoolYearMonthOrder_(a.month) - schoolYearMonthOrder_(b.month);
    return moDiff !== 0 ? moDiff : (a.day - b.day);
  });

  allDaysSorted.forEach(rec => {
    [
      { label: 'Sáng', list: rec.morning },
      { label: 'Chiều', list: rec.afternoon }
    ].forEach(s => {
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
        if (!yearStudentMap[it.name]) yearStudentMap[it.name] = { name: it.name, P: 0, K: 0, total: 0 };
        yearStudentMap[it.name].total++;
        yearStudentMap[it.name][it.type]++;
      });
    });
  });

  const payload = {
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
      monthly: Object.values(yearMonthMap).sort((a, b) => schoolYearMonthOrder_(a.month) - schoolYearMonthOrder_(b.month)),
      students: Object.values(yearStudentMap).sort((a, b) => (b.total - a.total) || (b.K - a.K) || a.name.localeCompare(b.name, 'vi'))
    },
    daysRaw: dayMap
  };

  try {
    cache.put(CACHE_KEY_FULL, JSON.stringify(payload), CACHE_TTL_SECONDS);
  } catch (e) {}

  return payload;
}
