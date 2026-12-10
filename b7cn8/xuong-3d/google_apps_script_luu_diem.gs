/**
 * GOOGLE APPS SCRIPT ĐỒNG BỘ ĐIỂM TỰ ĐỘNG VÀO GOOGLE SHEETS TRONG THƯ MỤC "Điểm trên GitHub"
 * - Thư mục Google Drive: https://drive.google.com/drive/folders/1G8yOmhi0P0FSAGnIM5qE-RVXvAvGtkFa
 * - Bảng tính Google Sheets đã tạo sẵn: https://docs.google.com/spreadsheets/d/1F8FVKT0SmiOlhuCo8QCEkdchZquBri7T9lR3p95a26Q/edit
 * Bản quyền: © 2026 Thầy Nông Văn Hùng & Cộng đồng AI Giáo dục Đồng Nai
 */
const SPREADSHEET_ID = '1F8FVKT0SmiOlhuCo8QCEkdchZquBri7T9lR3p95a26Q';
const SHEET_NAME = 'Diem_CN8_Bai7';

function doPost(e) {
  try {
    const data = JSON.parse(e.postData.contents);
    const ss = SpreadsheetApp.openById(SPREADSHEET_ID);
    let sheet = ss.getSheetByName(SHEET_NAME) || ss.getSheets()[0];

    const values = sheet.getDataRange().getValues();
    let rowIndex = -1;
    for (let i = 1; i < values.length; i++) {
      if (String(values[i][1]) === String(data.className) && String(values[i][3]) === String(data.studentName)) {
        rowIndex = i + 1;
        break;
      }
    }

    const rowData = [
      data.timestamp || new Date().toLocaleString('vi-VN'),
      data.className || '',
      data.stt || '',
      data.studentName || '',
      data.baseScore || 0,
      data.bonusScore || 0,
      data.totalScore || 0,
      data.q1 || 0,
      data.q2 || 0,
      data.q3 || 0,
      data.q4 || 0,
      data.q5 || 0,
      data.lesson || 'CN8 - Bài 7'
    ];

    if (rowIndex > 0) {
      sheet.getRange(rowIndex, 1, 1, rowData.length).setValues([rowData]);
    } else {
      sheet.appendRow(rowData);
    }

    return ContentService.createTextOutput(JSON.stringify({ ok: true })).setMimeType(ContentService.MimeType.JSON);
  } catch (err) {
    return ContentService.createTextOutput(JSON.stringify({ ok: false, error: String(err) })).setMimeType(ContentService.MimeType.JSON);
  }
}
