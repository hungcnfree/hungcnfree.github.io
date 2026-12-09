const SPREADSHEET_ID = '1-wMsFTXo8yBPkjuQQFuytSv5GXQW_v3IZxbujzsX18U';
const CACHE_KEY = 'ATTENDANCE_8A5_V2';
const CACHE_TTL_SECONDS = 90;

const ROSTER_8A5 = [
  "Nguyễn Thị Quỳnh Anh", "Chu Gia Bảo", "Điểu Thị Bích", "Nguyễn Thanh Bo",
  "Thạch Thị Hoàng Châu", "Trương Trần Ngọc Diễm", "Nguyễn Mậu Thùy Dương", "Điểu Thị Đào",
  "Điểu Đạt", "Trần Văn Thành Đạt", "Trần Thị Ngọc Hà", "Điểu Thị Hiền",
  "Nguyễn Lâm Hùng", "Đinh Đại Đức Huy", "Điểu Thị Hương", "Nguyễn Thái Khang",
  "Điểu Khôi", "Lương Tuấn Kiệt", "Mông Thị Kim Lành", "Đỗ Triệu Tuyền Linh",
  "Điểu Thị Mai", "Thạch Thị Xuân Mai", "Nguyễn Thế Minh", "Điểu Thị Na",
  "Lê Thị Bảo Ngân", "Nguyễn Thị Nhi", "Vũ Ngọc Bảo Như", "Phan Trần Tấn Phát",
  "Điểu Phong", "Nghiêm Duy Phúc", "Nguyễn Văn Phúc", "Điểu Thị Quỳnh",
  "Nguyễn Thị Diễm Quỳnh", "Nguyễn Tấn Tài", "Điểu Đình Tâm", "Nguyễn Vũ Khắc Thành",
  "Lê Trịnh Thanh Thảo", "Nguyễn Mạnh Trường Thăng", "Nguyễn Thị Mĩ Tiên", "Điểu Tiến",
  "Lê Như Toàn", "Điểu Thị Trúc", "Điểu Trư", "Điểu Viễn",
  "Vi Quốc Việt", "Đào Triệu Vy"
];

function doGet(e) {
  if (e && e.parameter && e.parameter.api === '1') {
    const forceRefresh = e.parameter.nocache === '1';
    const data = getAttendanceData(forceRefresh);
    return ContentService
      .createTextOutput(JSON.stringify(data))
      .setMimeType(ContentService.MimeType.JSON);
  }
  return HtmlService.createHtmlOutputFromFile('Index')
    .setTitle('8A5 - Điểm danh')
    .addMetaTag('viewport', 'width=device-width, initial-scale=1.0')
    .setXFrameOptionsMode(HtmlService.XFrameOptionsMode.ALLOWALL);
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
    .replace(/(không phép|khong phep|có phép|co phep|\bkp\b|\bcp\b|\bop\b|\bp\b|\bk\b)/gi, ' ')
    .replace(/\s+/g, ' ')
    .trim();
  const norm = removeDiacritics_(cleaned);
  if (!norm) return String(rawToken || '').trim();

  if (norm === 'an' || norm === 'anh') return 'Nguyễn Thị Quỳnh Anh';
  if (norm === 'v duong' || norm === 'duong') return 'Nguyễn Mậu Thùy Dương';

  for (const full of ROSTER_8A5) {
    if (removeDiacritics_(full) === norm) return full;
  }
  const lastWord = norm.split(' ').pop();
  const matches = ROSTER_8A5.filter(full => {
    const parts = removeDiacritics_(full).split(' ');
    return parts[parts.length - 1] === lastWord;
  });
  if (matches.length === 1) return matches[0];
  if (matches.length > 1) {
    const twoWords = norm.split(' ').slice(-2).join(' ');
    return matches.find(f => removeDiacritics_(f).endsWith(twoWords)) || matches[0];
  }
  return ROSTER_8A5.find(f => removeDiacritics_(f).includes(norm)) || cleaned;
}

function parseAbsenceType_(rawToken) {
  const norm = removeDiacritics_(rawToken);
  return /(khong phep|\bkp\b|\bk\b)/.test(norm) ? 'K' : 'P';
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

function pad2_(n) {
  return n < 10 ? '0' + n : String(n);
}

function getAttendanceData(forceRefresh) {
  const cache = CacheService.getScriptCache();
  if (!forceRefresh) {
    const cachedJson = cache.get(CACHE_KEY);
    if (cachedJson) {
      try {
        return JSON.parse(cachedJson);
      } catch (err) {
        // Bỏ qua cache lỗi và đọc lại từ Sheet
      }
    }
  }

  const ss = SpreadsheetApp.openById(SPREADSHEET_ID);
  const sheets = ss.getSheets();
  const tz = 'Asia/Ho_Chi_Minh';
  const now = new Date();
  const yesterdayDate = new Date(now.getTime() - 86400000);

  const curMonth = parseInt(Utilities.formatDate(now, tz, 'MM'), 10);
  const todayKey = Utilities.formatDate(now, tz, 'dd/MM');
  const yestKey = Utilities.formatDate(yesterdayDate, tz, 'dd/MM');

  const dayMap = {};
  const monthRecords = [];

  for (let i = 0; i < sheets.length; i++) {
    const sheet = sheets[i];
    const name = sheet.getName().trim();
    const m = name.match(/^(\d{1,2})[.,/\-](\d{1,2})$/);
    if (!m) continue;

    const d = parseInt(m[1], 10);
    const mo = parseInt(m[2], 10);
    const dateKey = pad2_(d) + '/' + pad2_(mo);

    // Tối ưu: chỉ đọc những tab thuộc tháng hiện tại, hôm nay hoặc hôm qua
    if (mo !== curMonth && dateKey !== todayKey && dateKey !== yestKey) continue;

    const lastRow = sheet.getLastRow();
    if (lastRow < 1) continue;

    // Chỉ đọc đúng 6 cột B:G thay vì toàn bộ sheet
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

    dayMap[dateKey] = { date: dateKey, morning, afternoon };

    if (mo === curMonth) {
      if (morning && morning.length > 0) {
        monthRecords.push({ day: d, sessionOrder: 1, date: dateKey, session: 'Sáng', items: morning });
      }
      if (afternoon && afternoon.length > 0) {
        monthRecords.push({ day: d, sessionOrder: 2, date: dateKey, session: 'Chiều', items: afternoon });
      }
    }
  }

  // Sắp xếp chuẩn theo thứ tự ngày tăng dần trong tháng
  monthRecords.sort((a, b) => (a.day - b.day) || (a.sessionOrder - b.sessionOrder));

  const payload = {
    updatedAt: Utilities.formatDate(now, tz, 'HH:mm - dd/MM/yyyy'),
    today: dayMap[todayKey] || { date: todayKey, morning: null, afternoon: null },
    yesterday: dayMap[yestKey] || { date: yestKey, morning: null, afternoon: null },
    monthRecords: monthRecords.map(r => ({ date: r.date, session: r.session, items: r.items }))
  };

  try {
    cache.put(CACHE_KEY, JSON.stringify(payload), CACHE_TTL_SECONDS);
  } catch (err) {
    // Bỏ qua nếu vượt giới hạn kích thước cache
  }

  return payload;
}
